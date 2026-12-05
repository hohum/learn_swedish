//! Story packs: one `.zip` per story, the same file for Windows and Ubuntu.
//!
//! A pack holds `<name>.xml` at the top and, optionally, the story's picture folder `<name>/`.
//! Entries are stored without compression (pictures are JPEG already), so no inflate library is
//! needed; `scripts/build_story_pack.py` writes packs this way. Installing unpacks into a private
//! staging folder, checks the story loads, then swaps it in. The story's own `local/` pictures
//! are kept across updates.

use std::fs::{self, File};
use std::io::{self, Read, Seek, SeekFrom, Write};
use std::path::{Path, PathBuf};

use crate::adventure::Story;

const PICTURE_EXTENSIONS: [&str; 3] = ["jpg", "jpeg", "png"];

#[derive(Debug)]
pub struct InstalledPack {
    pub xml_path: PathBuf,
    pub title: String,
    pub release: Option<String>,
    pub pictures: usize,
    /// The release that was installed before, if this replaced a story.
    pub replaced: Option<Option<String>>,
}

struct Entry {
    name: String,
    crc: u32,
    size: u64,
    data_offset: u64,
}

fn u16_at(b: &[u8], at: usize) -> u16 {
    u16::from_le_bytes([b[at], b[at + 1]])
}

fn u32_at(b: &[u8], at: usize) -> u32 {
    u32::from_le_bytes([b[at], b[at + 1], b[at + 2], b[at + 3]])
}

fn crc32_table() -> [u32; 256] {
    let mut table = [0u32; 256];
    for (i, slot) in table.iter_mut().enumerate() {
        let mut c = i as u32;
        for _ in 0..8 {
            c = if c & 1 != 0 {
                0xEDB8_8320 ^ (c >> 1)
            } else {
                c >> 1
            };
        }
        *slot = c;
    }
    table
}

fn crc32_update(table: &[u32; 256], crc: u32, data: &[u8]) -> u32 {
    let mut c = !crc;
    for &byte in data {
        c = table[((c ^ u32::from(byte)) & 0xFF) as usize] ^ (c >> 8);
    }
    !c
}

/// Read the central directory and check each entry is a plain stored file.
fn read_entries(file: &mut File) -> Result<Vec<Entry>, String> {
    let bad = |what: &str| format!("This is not a story pack ({what}).");
    let length = file.seek(SeekFrom::End(0)).map_err(|e| e.to_string())?;
    let tail_len = length.min(22 + 65_535);
    let mut tail = vec![0u8; tail_len as usize];
    file.seek(SeekFrom::Start(length - tail_len))
        .map_err(|e| e.to_string())?;
    file.read_exact(&mut tail).map_err(|e| e.to_string())?;
    let end = (0..tail.len().saturating_sub(21))
        .rev()
        .find(|&i| u32_at(&tail, i) == 0x0605_4b50)
        .ok_or_else(|| bad("not a zip file"))?;
    let count = u16_at(&tail, end + 10) as usize;
    let dir_size = u32_at(&tail, end + 12) as u64;
    let dir_offset = u32_at(&tail, end + 16) as u64;
    if dir_offset == 0xFFFF_FFFF || dir_offset + dir_size > length {
        return Err(bad("unsupported or damaged zip file"));
    }
    let mut dir = vec![0u8; dir_size as usize];
    file.seek(SeekFrom::Start(dir_offset))
        .map_err(|e| e.to_string())?;
    file.read_exact(&mut dir).map_err(|e| e.to_string())?;

    let mut entries = Vec::with_capacity(count);
    let mut at = 0usize;
    for _ in 0..count {
        if at + 46 > dir.len() || u32_at(&dir, at) != 0x0201_4b50 {
            return Err(bad("damaged zip directory"));
        }
        let flags = u16_at(&dir, at + 8);
        let method = u16_at(&dir, at + 10);
        let crc = u32_at(&dir, at + 16);
        let packed = u32_at(&dir, at + 20) as u64;
        let size = u32_at(&dir, at + 24) as u64;
        let name_len = u16_at(&dir, at + 28) as usize;
        let extra_len = u16_at(&dir, at + 30) as usize;
        let comment_len = u16_at(&dir, at + 32) as usize;
        let local = u32_at(&dir, at + 42) as u64;
        let name_bytes = dir
            .get(at + 46..at + 46 + name_len)
            .ok_or_else(|| bad("damaged zip directory"))?;
        let name =
            String::from_utf8(name_bytes.to_vec()).map_err(|_| bad("file name is not UTF-8"))?;
        at += 46 + name_len + extra_len + comment_len;
        if flags & 1 != 0 {
            return Err(bad("encrypted"));
        }
        if name.ends_with('/') {
            continue; // folder entry
        }
        if method != 0 || packed != size {
            return Err(format!(
                "{name} in this zip is compressed. Story packs store files uncompressed; \
                 use the pack from the release downloads or scripts/build_story_pack.py."
            ));
        }
        if local == 0xFFFF_FFFF || size == 0xFFFF_FFFF {
            return Err(bad("zip64 is not supported"));
        }
        let mut header = [0u8; 30];
        file.seek(SeekFrom::Start(local))
            .map_err(|e| e.to_string())?;
        file.read_exact(&mut header)
            .map_err(|_| bad("damaged zip file"))?;
        if u32_at(&header, 0) != 0x0403_4b50 {
            return Err(bad("damaged zip file"));
        }
        let data_offset = local + 30 + u16_at(&header, 26) as u64 + u16_at(&header, 28) as u64;
        if data_offset + size > length {
            return Err(bad("damaged zip file"));
        }
        entries.push(Entry {
            name,
            crc,
            size,
            data_offset,
        });
    }
    Ok(entries)
}

/// The pack's story name and the files to unpack (relative paths), rejecting anything unsafe.
fn plan(entries: &[Entry]) -> Result<(String, Vec<usize>), String> {
    for entry in entries {
        let name = &entry.name;
        let unsafe_name = name.starts_with('/')
            || name.contains('\\')
            || name.contains(':')
            || name
                .split('/')
                .any(|part| part.is_empty() || part == "." || part == "..");
        if unsafe_name {
            return Err(format!(
                "The story pack contains an unsafe file name: {name:?}"
            ));
        }
    }
    let stories: Vec<&str> = entries
        .iter()
        .filter(|e| !e.name.contains('/') && e.name.to_ascii_lowercase().ends_with(".xml"))
        .map(|e| e.name.as_str())
        .collect();
    let [story] = stories[..] else {
        return Err(format!(
            "A story pack holds exactly one story .xml file at the top; this one has {}.",
            stories.len()
        ));
    };
    let stem = story[..story.len() - 4].to_owned();
    let folder = format!("{stem}/");
    let mut keep = Vec::new();
    for (index, entry) in entries.iter().enumerate() {
        let name = &entry.name;
        if name == story {
            keep.push(index);
        } else if let Some(inside) = name.strip_prefix(&folder) {
            if inside.starts_with("local/") {
                continue; // private pictures never come from a pack
            }
            let extension = inside.rsplit('.').next().unwrap_or("").to_ascii_lowercase();
            if !PICTURE_EXTENSIONS.contains(&extension.as_str()) {
                return Err(format!(
                    "The story pack contains a file that is not a picture: {name}"
                ));
            }
            keep.push(index);
        } else {
            return Err(format!("{name} is outside the story's folder {folder}"));
        }
    }
    Ok((stem, keep))
}

fn extract(
    file: &mut File,
    entry: &Entry,
    target: &Path,
    table: &[u32; 256],
) -> Result<(), String> {
    if let Some(parent) = target.parent() {
        fs::create_dir_all(parent)
            .map_err(|e| format!("Could not create {}: {e}", parent.display()))?;
    }
    file.seek(SeekFrom::Start(entry.data_offset))
        .map_err(|e| e.to_string())?;
    let mut out =
        File::create(target).map_err(|e| format!("Could not write {}: {e}", target.display()))?;
    let mut remaining = entry.size;
    let mut crc = 0u32;
    let mut buffer = vec![0u8; 1 << 16];
    while remaining > 0 {
        let chunk = remaining.min(buffer.len() as u64) as usize;
        file.read_exact(&mut buffer[..chunk])
            .map_err(|_| format!("{} is cut short in the zip", entry.name))?;
        crc = crc32_update(table, crc, &buffer[..chunk]);
        out.write_all(&buffer[..chunk])
            .map_err(|e| format!("Could not write {}: {e}", target.display()))?;
        remaining -= chunk as u64;
    }
    if crc != entry.crc {
        return Err(format!(
            "{} is damaged in the zip (checksum mismatch)",
            entry.name
        ));
    }
    Ok(())
}

fn remove_if_present(path: &Path) -> io::Result<()> {
    match fs::symlink_metadata(path) {
        Ok(meta) if meta.is_dir() => fs::remove_dir_all(path),
        Ok(_) => fs::remove_file(path),
        Err(e) if e.kind() == io::ErrorKind::NotFound => Ok(()),
        Err(e) => Err(e),
    }
}

/// Install (or update) the story in `pack` into `stories_dir`.
pub fn install(pack: &Path, stories_dir: &Path) -> Result<InstalledPack, String> {
    let mut file =
        File::open(pack).map_err(|e| format!("Could not open {}: {e}", pack.display()))?;
    let entries = read_entries(&mut file)?;
    let (stem, keep) = plan(&entries)?;
    fs::create_dir_all(stories_dir)
        .map_err(|e| format!("Could not create {}: {e}", stories_dir.display()))?;

    let staging = stories_dir.join(format!(".installing-{stem}-{}", std::process::id()));
    remove_if_present(&staging).map_err(|e| e.to_string())?;
    let result = (|| {
        let table = crc32_table();
        for &index in &keep {
            let entry = &entries[index];
            extract(&mut file, entry, &staging.join(&entry.name), &table)?;
        }
        let xml_name = format!("{stem}.xml");
        let story = Story::from_xml_file(&staging.join(&xml_name))?;

        let xml_path = stories_dir.join(&xml_name);
        let folder = stories_dir.join(&stem);
        let replaced = xml_path.is_file().then(|| {
            Story::from_xml_file(&xml_path)
                .ok()
                .and_then(|old| old.release)
        });
        let new_folder = staging.join(&stem);
        let local = folder.join("local");
        if local.is_dir() {
            fs::create_dir_all(&new_folder).map_err(|e| e.to_string())?;
            fs::rename(&local, new_folder.join("local"))
                .map_err(|e| format!("Could not keep your local pictures: {e}"))?;
        }
        remove_if_present(&folder)
            .map_err(|e| format!("Could not replace {}: {e}", folder.display()))?;
        if new_folder.is_dir() {
            fs::rename(&new_folder, &folder)
                .map_err(|e| format!("Could not install {}: {e}", folder.display()))?;
        }
        remove_if_present(&xml_path).map_err(|e| e.to_string())?;
        fs::rename(staging.join(&xml_name), &xml_path)
            .map_err(|e| format!("Could not install {}: {e}", xml_path.display()))?;
        Ok(InstalledPack {
            xml_path,
            title: story.title,
            release: story.release,
            pictures: keep.len() - 1,
            replaced,
        })
    })();
    let _ = remove_if_present(&staging);
    result
}

#[cfg(test)]
mod tests {
    use super::*;

    const STORY: &str = r#"<?xml version="1.0" encoding="UTF-8"?>
<story version="1.0" release="2026.12.05" id="kort-fika">
  <meta><title>En kort fika</title></meta>
  <cast protagonist="you" responder="barista" narrator="narrator">
    <actor id="narrator" label="Berättaren" role="lead" voices="mattias"/>
    <actor id="you" label="Du" role="lead" voices="mattias"/>
    <actor id="barista" label="Baristan" role="guest" voices="hillevi"/>
  </cast>
  <pages>
    <page id="counter" scene="city">
      <title><sv>Disken</sv></title>
      <setup><line actor="narrator"><sv>Det doftar kaffe.</sv><en>It smells of coffee.</en></line></setup>
      <question><sv>Vad vill du ha?</sv><en>What would you like?</en></question>
      <choices>
        <choice next="done">
          <say><sv>En kaffe, tack.</sv><en>A coffee, please.</en></say>
          <reply><sv>Varsågod!</sv><en>Here you go!</en></reply>
        </choice>
        <choice>
          <say><sv>En cykel, tack.</sv><en>A bicycle, please.</en></say>
          <reply><sv>Vi säljer bara fika.</sv><en>We only sell fika.</en></reply>
        </choice>
      </choices>
    </page>
  </pages>
</story>"#;

    /// Write a stored (uncompressed) zip, the way build_story_pack.py does.
    fn write_zip(path: &Path, files: &[(&str, &[u8])]) {
        let table = crc32_table();
        let mut out = Vec::new();
        let mut dir = Vec::new();
        for (name, data) in files {
            let crc = crc32_update(&table, 0, data);
            let offset = out.len() as u32;
            let size = data.len() as u32;
            out.extend_from_slice(&0x0403_4b50u32.to_le_bytes());
            out.extend_from_slice(&[20, 0, 0, 0, 0, 0, 0, 0, 0x21, 0]);
            for v in [crc, size, size] {
                out.extend_from_slice(&v.to_le_bytes());
            }
            out.extend_from_slice(&(name.len() as u16).to_le_bytes());
            out.extend_from_slice(&0u16.to_le_bytes());
            out.extend_from_slice(name.as_bytes());
            out.extend_from_slice(data);
            dir.extend_from_slice(&0x0201_4b50u32.to_le_bytes());
            dir.extend_from_slice(&[20, 0, 20, 0, 0, 0, 0, 0, 0, 0, 0x21, 0]);
            for v in [crc, size, size] {
                dir.extend_from_slice(&v.to_le_bytes());
            }
            dir.extend_from_slice(&(name.len() as u16).to_le_bytes());
            dir.extend_from_slice(&[0; 12]);
            dir.extend_from_slice(&offset.to_le_bytes());
            dir.extend_from_slice(name.as_bytes());
        }
        let dir_offset = out.len() as u32;
        out.extend_from_slice(&dir);
        out.extend_from_slice(&0x0605_4b50u32.to_le_bytes());
        out.extend_from_slice(&[0; 4]);
        out.extend_from_slice(&(files.len() as u16).to_le_bytes());
        out.extend_from_slice(&(files.len() as u16).to_le_bytes());
        out.extend_from_slice(&(dir.len() as u32).to_le_bytes());
        out.extend_from_slice(&dir_offset.to_le_bytes());
        out.extend_from_slice(&0u16.to_le_bytes());
        fs::write(path, out).unwrap();
    }

    fn temp(name: &str) -> PathBuf {
        let dir = std::env::temp_dir().join(format!("story-pack-{name}-{}", std::process::id()));
        let _ = fs::remove_dir_all(&dir);
        fs::create_dir_all(&dir).unwrap();
        dir
    }

    /// A pack made by scripts/build_story_pack.py:
    /// LEARN_SWEDISH_PACK=dist/story-….zip cargo test --lib -- --ignored built_pack
    #[test]
    #[ignore]
    fn installs_a_pack_built_by_the_python_script() {
        let pack =
            PathBuf::from(std::env::var("LEARN_SWEDISH_PACK").expect("set LEARN_SWEDISH_PACK"));
        let dir = temp("built");
        let installed = install(&pack, &dir.join("stories")).unwrap();
        assert!(installed.pictures > 0 && installed.release.is_some());
        let story = Story::from_xml_file(&installed.xml_path).unwrap();
        println!(
            "{} {:?}: {} pictures",
            story.title, installed.release, installed.pictures
        );
        fs::remove_dir_all(dir).unwrap();
    }

    #[test]
    fn crc32_matches_the_standard_check_value() {
        assert_eq!(crc32_update(&crc32_table(), 0, b"123456789"), 0xCBF4_3926);
    }

    #[test]
    fn installs_and_updates_a_pack_keeping_local_pictures() {
        let dir = temp("install");
        let stories = dir.join("stories");
        let pack = dir.join("pack.zip");
        write_zip(
            &pack,
            &[
                ("kort-fika.xml", STORY.as_bytes()),
                ("kort-fika/counter.jpg", b"one"),
            ],
        );
        let installed = install(&pack, &stories).unwrap();
        assert_eq!(installed.title, "En kort fika");
        assert_eq!(installed.release.as_deref(), Some("2026.12.05"));
        assert_eq!(installed.pictures, 1);
        assert!(installed.replaced.is_none());
        assert_eq!(
            fs::read(stories.join("kort-fika/counter.jpg")).unwrap(),
            b"one"
        );

        fs::create_dir_all(stories.join("kort-fika/local")).unwrap();
        fs::write(stories.join("kort-fika/local/counter.jpg"), b"mine").unwrap();
        let newer = STORY.replace("2026.12.05", "2026.12.24");
        write_zip(
            &pack,
            &[
                ("kort-fika.xml", newer.as_bytes()),
                ("kort-fika/city.jpg", b"two"),
            ],
        );
        let updated = install(&pack, &stories).unwrap();
        assert_eq!(updated.replaced, Some(Some("2026.12.05".into())));
        assert_eq!(updated.release.as_deref(), Some("2026.12.24"));
        assert!(
            !stories.join("kort-fika/counter.jpg").exists(),
            "old pictures are replaced"
        );
        assert_eq!(
            fs::read(stories.join("kort-fika/city.jpg")).unwrap(),
            b"two"
        );
        assert_eq!(
            fs::read(stories.join("kort-fika/local/counter.jpg")).unwrap(),
            b"mine"
        );
        let leftovers: Vec<_> = fs::read_dir(&stories)
            .unwrap()
            .flatten()
            .filter(|e| e.file_name().to_string_lossy().starts_with(".installing"))
            .collect();
        assert!(leftovers.is_empty());
        fs::remove_dir_all(dir).unwrap();
    }

    #[test]
    fn rejects_unsafe_and_wrong_packs_without_touching_installed_stories() {
        let dir = temp("reject");
        let stories = dir.join("stories");
        let pack = dir.join("pack.zip");
        write_zip(&pack, &[("kort-fika.xml", STORY.as_bytes())]);
        install(&pack, &stories).unwrap();
        type Files<'a> = Vec<(&'a str, &'a [u8])>;
        let cases: Vec<(Files, &str)> = vec![
            (
                vec![("kort-fika.xml", STORY.as_bytes()), ("../evil.jpg", b"x")],
                "unsafe",
            ),
            (
                vec![
                    ("kort-fika.xml", STORY.as_bytes()),
                    ("kort-fika/run.exe", b"x"),
                ],
                "not a picture",
            ),
            (
                vec![("kort-fika.xml", STORY.as_bytes()), ("other/a.jpg", b"x")],
                "outside",
            ),
            (
                vec![("a.xml", STORY.as_bytes()), ("b.xml", STORY.as_bytes())],
                "exactly one",
            ),
            (
                vec![("kort-fika.xml", b"<story version=\"2.0\"/>")],
                "newer version of Learn Swedish",
            ),
        ];
        for (files, expected) in cases {
            write_zip(&pack, &files);
            let error = install(&pack, &stories).unwrap_err();
            assert!(error.contains(expected), "{error}");
            assert!(Story::from_xml_file(&stories.join("kort-fika.xml")).is_ok());
        }
        fs::write(&pack, b"not a zip").unwrap();
        assert!(
            install(&pack, &stories)
                .unwrap_err()
                .contains("not a story pack")
        );
        fs::remove_dir_all(dir).unwrap();
    }
}
