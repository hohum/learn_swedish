"""Build the Ubuntu 26.04 amd64 package, without credentials or voice models."""

import hashlib
import platform
import shutil
import subprocess
import tarfile
import tempfile
import tomllib
from pathlib import Path


# Keyboard voices, from the v0.2.0 GitHub release.
SPEECH = "learn-swedish-speech-0.2.0.tar.gz"
SPEECH_SHA256 = "d431ecfa0ee9a9faa6b7c8cb7ae520ed1354f16c799eb6f3ce1304b10bfdbb8b"
SPEECH_FOLDER = "speech/azure-release-v0.2.0/"


def sha256(path: Path) -> str:
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def main() -> None:
    system = platform.freedesktop_os_release()
    if system["ID"] != "ubuntu" or system["VERSION_ID"] != "26.04" or platform.machine() != "x86_64":
        raise RuntimeError("Build these release downloads on Ubuntu 26.04 x86_64")
    root = Path(__file__).resolve().parents[1]
    with (root / "Cargo.toml").open("rb") as manifest:
        version = tomllib.load(manifest)["package"]["version"]
    speech = root / "dist" / SPEECH
    if not speech.is_file() or sha256(speech) != SPEECH_SHA256:
        raise RuntimeError(f"Download the published {SPEECH} to dist first (see README)")
    subprocess.run(["cargo", "build", "--locked", "--release"], cwd=root, check=True)
    output = root / "dist"
    output.mkdir(exist_ok=True)
    deb = output / f"learn-swedish_{version}_ubuntu26.04_amd64.deb"
    with tempfile.TemporaryDirectory(prefix="learn-swedish-release-") as temporary:
        staging = Path(temporary)
        binary = root / "target/release/learn-swedish"
        story_files = sorted(
            path.relative_to(root / "stories")
            for path in (root / "stories").rglob("*")
            if path.is_file() and path.suffix in {".xml", ".xsd", ".png", ".jpg", ".jpeg"}
            and path.parent.name != "local"  # private pictures
        )
        package = staging / "debian"
        for directory in [
            "DEBIAN", "usr/bin", "usr/share/applications",
            "usr/share/doc/learn-swedish", "usr/share/learn-swedish/stories",
        ]:
            (package / directory).mkdir(parents=True, exist_ok=True)
        shutil.copyfile(binary, package / "usr/bin/learn-swedish")
        (package / "usr/bin/learn-swedish").chmod(0o755)
        shutil.copyfile(
            root / "packaging/io.github.hohum.LearnSwedish.desktop",
            package / "usr/share/applications/io.github.hohum.LearnSwedish.desktop",
        )
        shutil.copyfile(root / "LICENSE", package / "usr/share/doc/learn-swedish/copyright")
        shutil.copyfile(root / "README.md", package / "usr/share/doc/learn-swedish/README.md")
        shutil.copyfile(
            root / "docs/story-xml-spec.md",
            package / "usr/share/doc/learn-swedish/story-xml-spec.md",
        )
        shutil.copyfile(
            root / "scripts/requirements-azure.txt",
            package / "usr/share/learn-swedish/requirements-azure.txt",
        )
        for story_file in story_files:
            target = package / "usr/share/learn-swedish/stories" / story_file
            target.parent.mkdir(exist_ok=True)
            shutil.copyfile(root / "stories" / story_file, target)
        voices = package / "usr/share/learn-swedish/speech/azure-sv-SE-SofieNeural"
        voices.mkdir(parents=True)
        with tarfile.open(speech) as tar:
            for member in tar:
                if member.isfile() and member.name.startswith(SPEECH_FOLDER):
                    with tar.extractfile(member) as source, (voices / Path(member.name).name).open("wb") as target:
                        shutil.copyfileobj(source, target)
        installed_bytes = sum(path.stat().st_size for path in package.rglob("*") if path.is_file())
        (package / "DEBIAN/control").write_text(
            f"Package: learn-swedish\n"
            f"Version: {version}\n"
            "Architecture: amd64\n"
            "Maintainer: hohum <hohum@users.noreply.github.com>\n"
            "Section: education\n"
            "Priority: optional\n"
            f"Installed-Size: {(installed_bytes + 1023) // 1024 + 96}\n"
            "Depends: libc6 (>= 2.43), libgcc-s1, libgtk-4-1 (>= 4.22), "
            "libadwaita-1-0 (>= 1.9), libgstreamer1.0-0 (>= 1.28), "
            "gstreamer1.0-plugins-base, gstreamer1.0-plugins-good\n"
            "Recommends: python3-venv\n"
            "Homepage: https://github.com/hohum/learn_swedish\n"
            "Description: Swedish keyboard and pronunciation practice\n"
            " Native GNOME keyboard practice with bilingual follow-along text.\n"
            " Includes an illustrated story adventure and offline keyboard voices.\n",
            encoding="utf-8",
        )
        subprocess.run(["dpkg-deb", "--root-owner-group", "--build", str(package), str(deb)], check=True)
    print(f"Built {deb}")
    # The Windows ZIP is built separately; include it when it is already there.
    downloads = [deb, output / f"learn-swedish-{version}-windows-x64.zip"]
    (output / "SHA256SUMS").write_text(
        "".join(f"{sha256(path)}  {path.name}\n" for path in downloads if path.is_file()), encoding="ascii"
    )


if __name__ == "__main__":
    main()
