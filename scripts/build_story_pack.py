"""Build a story pack: one .zip that works on Windows and Ubuntu (Stories > Install story pack...).

python scripts/build_story_pack.py                       every story in stories/
python scripts/build_story_pack.py stories/my-story.xml  just this one

The pack holds <name>.xml and the picture folder <name>/ (without the private local/ pictures),
stored uncompressed (JPEG does not compress) with fixed timestamps, so the same story gives the
same bytes. Output: dist/story-<name>-<release>.zip and its .sha256. The release comes from
<story release="..."> and must be raised whenever the story or its pictures change.
"""

import argparse
import hashlib
import sys
import time
import xml.etree.ElementTree as ElementTree
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PICTURES = {".jpg", ".jpeg", ".png"}
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def build(story: Path, output: Path) -> Path:
    root = ElementTree.parse(story).getroot()
    if root.tag != "story":
        raise SystemExit(f"{story}: not a story file")
    release = root.get("release")
    if not release:
        raise SystemExit(f'{story}: add release="YYYY.MM.DD" to <story> before packing')
    folder = story.with_suffix("")
    pictures = sorted(
        path for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in PICTURES
        and "local" not in path.relative_to(folder).parts
    ) if folder.is_dir() else []
    pack = output / f"story-{story.stem}-{release}.zip"
    temporary = pack.with_suffix(".tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_STORED) as archive:
        for path in [story, *pictures]:
            info = zipfile.ZipInfo(path.relative_to(story.parent).as_posix(), FIXED_TIME)
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    for attempt in range(10):  # on Windows a virus scanner may still hold the old pack open
        try:
            temporary.replace(pack)
            break
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(1)
    digest = hashlib.sha256(pack.read_bytes()).hexdigest()
    pack.with_name(pack.name + ".sha256").write_text(f"{digest}  {pack.name}\n", encoding="ascii", newline="\n")
    size = pack.stat().st_size / 2**20
    print(f"Built {pack.relative_to(ROOT)}: {len(pictures)} pictures, {size:.0f} MB")
    return pack


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stories", nargs="*", type=Path)
    args = parser.parse_args()
    stories = args.stories or sorted((ROOT / "stories").glob("*.xml"))
    if not stories:
        sys.exit("No story XML files found")
    output = ROOT / "dist"
    output.mkdir(exist_ok=True)
    for story in stories:
        build(story.resolve(), output)


if __name__ == "__main__":
    main()
