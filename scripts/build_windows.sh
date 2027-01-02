#!/usr/bin/env bash
# Run from MSYS2 UCRT64.
set -euo pipefail
[[ ${MSYSTEM:-} == UCRT64 ]] || { echo "Run this in MSYS2 UCRT64" >&2; exit 1; }
cd "$(dirname "$0")/.."
root=$PWD
version=$(sed -nE 's/^version = "([^"]+)"$/\1/p' Cargo.toml)
name="learn-swedish-$version-windows-x64"
# Keyboard voices, from the v0.2.0 GitHub release.
speech="$root/dist/learn-swedish-speech-0.2.0.tar.gz"
speech_sha256=d431ecfa0ee9a9faa6b7c8cb7ae520ed1354f16c799eb6f3ce1304b10bfdbb8b
[[ -f $speech ]] || { echo "Download $speech first (see README)" >&2; exit 1; }
# Private Python for story read-aloud (Azure Speech SDK); downloaded once into dist.
python_version=3.13.17
python_zip="$root/dist/python-$python_version-embed-amd64.zip"
python_sha256=9e35319bffedab8b36ad44d8f377cb4f1733bcec257a0b6d04d94f01486ddb38
[[ -f $python_zip ]] || curl -fL -o "$python_zip" \
    "https://www.python.org/ftp/python/$python_version/python-$python_version-embed-amd64.zip"
echo "$python_sha256 *$python_zip" | sha256sum -c -
# Inno Setup compiler; set ISCC to override.
iscc=${ISCC:-}
if [[ -z $iscc ]]; then
    for candidate in "$(command -v ISCC.exe || true)" \
        "${LOCALAPPDATA:-}/Programs/Inno Setup 7/ISCC.exe" \
        "${PROGRAMFILES:-}/Inno Setup 7/ISCC.exe" \
        "${LOCALAPPDATA:-}/Programs/Inno Setup 6/ISCC.exe" \
        "${PROGRAMFILES:-} (x86)/Inno Setup 6/ISCC.exe"; do
        if [[ -n $candidate && -f $(cygpath -u "$candidate") ]]; then
            iscc=$(cygpath -u "$candidate")
            break
        fi
    done
fi
[[ -n $iscc ]] || { echo "Install Inno Setup (see README) or set ISCC" >&2; exit 1; }
cargo build --locked --release --target-dir target/windows-ucrt64

work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
bundle="$work/$name"
mkdir -p "$bundle/bin" "$bundle/licenses" "$root/dist"
system32="$(cygpath -u "$SYSTEMROOT")/System32"
declare -A packages

copy_from_prefix() {
    local relative=$1 owner
    install -D "/ucrt64/$relative" "$bundle/$relative"
    owner=$(pacman -Qoq "/ucrt64/$relative")
    packages[$owner]=1
}

include_imports() {
    local imports dll source
    imports=$(objdump -p "$1")
    while IFS= read -r dll; do
        if [[ -f "$bundle/bin/$dll" ]]; then
            continue
        fi
        source="/ucrt64/bin/$dll"
        if [[ -f "$source" ]]; then
            copy_from_prefix "bin/$dll"
            include_imports "$bundle/bin/$dll"
        elif [[ ! ${dll,,} =~ ^(api-ms-win-|ext-ms-win-) && ! -f "$system32/$dll" ]]; then
            printf 'Missing Windows import %s (%s)\n' "$dll" "$1" >&2
            return 1
        fi
    done < <(awk '/DLL Name:/ {print $3}' <<< "$imports")
}

cp target/windows-ucrt64/release/learn-swedish.exe "$bundle/bin/"
include_imports "$bundle/bin/learn-swedish.exe"
for plugin in coreelements wavparse audioconvert audioresample directsound; do
    relative="lib/gstreamer-1.0/libgst$plugin.dll"
    copy_from_prefix "$relative"
    include_imports "$bundle/$relative"
done

relative=libexec/gstreamer-1.0/gst-plugin-scanner.exe
copy_from_prefix "$relative"
include_imports "$bundle/$relative"

for theme in Adwaita hicolor; do
    copy_from_prefix "share/icons/$theme/index.theme"
    if [[ -d "/ucrt64/share/icons/$theme/symbolic" ]]; then
        cp -RL "/ucrt64/share/icons/$theme/symbolic" "$bundle/share/icons/$theme/"
    fi
done

for schema in /ucrt64/share/glib-2.0/schemas/org.gtk.gtk4.*.gschema.xml; do
    copy_from_prefix "${schema#/ucrt64/}"
done
glib-compile-schemas --strict "$bundle/share/glib-2.0/schemas"

# SVG icons can be loaded dynamically; these imports are not visible in GTK's PE headers.
for loader in /ucrt64/lib/gdk-pixbuf-2.0/*/loaders/*svg*.dll; do
    [[ -f "$loader" ]] || continue
    relative=${loader#/ucrt64/}
    copy_from_prefix "$relative"
    include_imports "$bundle/$relative"
done

{
    printf 'Bundled MSYS2 UCRT64 packages (including unmodified redistributable DLLs):\n\n'
    for package in $(printf '%s\n' "${!packages[@]}" | LC_ALL=C sort); do
        pacman -Qi "$package" | sed -nE '/^(Name|Version|URL|Licenses) +:/p'
        printf 'Package / corresponding source: https://packages.msys2.org/package/%s\n\n' "$package"
        license_dir="/ucrt64/share/licenses/${package#mingw-w64-ucrt-x86_64-}"
        if [[ -d "$license_dir" ]]; then
            cp -R "$license_dir" "$bundle/licenses/"
        fi
    done
} > "$bundle/THIRD-PARTY.txt"
cp /ucrt64/share/licenses/glib2/COPYING "$bundle/licenses/LGPL-2.1.txt"

cargo vendor --locked --versioned-dirs "$work/crates" > /dev/null
for crate in "$work"/crates/*; do
    while IFS= read -r file; do
        install -D "$file" "$bundle/licenses/rust/${crate##*/}/${file##*/}"
    done < <(find "$crate" -maxdepth 1 -type f \
        \( -iname 'license*' -o -iname 'copying*' -o -iname 'notice*' -o -iname 'copyright*' \))
done
cp README.md LICENSE "$bundle/"

# Windows tar replaces characters that Windows file names cannot contain; the app expects that.
echo "$speech_sha256 *$speech" | sha256sum -c -
mkdir "$work/speech"
"$system32/tar.exe" -xzf "$(cygpath -w "$speech")" -C "$(cygpath -w "$work/speech")" speech/azure-release-v0.2.0
mkdir "$bundle/speech"
mv "$work/speech/speech/azure-release-v0.2.0" "$bundle/speech/azure-sv-SE-SofieNeural"
# Stories are not part of the engine: they ship as story packs (scripts/build_story_pack.py).
mkdir -p "$bundle/docs"
cp docs/story-xml-spec.md "$bundle/docs/"

# Story read-aloud: embeddable CPython plus the hash-locked Azure Speech SDK in <install>\python.
python_dir="$bundle/python"
mkdir "$python_dir"
"$system32/tar.exe" -xf "$(cygpath -w "$python_zip")" -C "$(cygpath -w "$python_dir")"
printf 'Lib\\site-packages\n' >> "$python_dir/python313._pth"
python -m pip install --quiet --disable-pip-version-check --no-deps --require-hashes --no-compile \
    --only-binary=:all: --platform win_amd64 --python-version 3.13 --implementation cp \
    --target "$python_dir/Lib/site-packages" -r scripts/requirements-azure-windows.txt
rm -rf "$python_dir/Lib/site-packages/bin"
# The Speech SDK needs the Visual C++ runtime, which Windows does not always include; ship it app-locally.
for dll in msvcp140.dll msvcp140_codecvt_ids.dll vcruntime140.dll vcruntime140_1.dll; do
    [[ -f "$system32/$dll" ]] || { echo "Install the Visual C++ x64 runtime for $dll" >&2; exit 1; }
    cp "$system32/$dll" "$python_dir/"
done
"$python_dir/python.exe" -B -c 'import azure.cognitiveservices.speech as s; s.SpeechConfig(subscription="0", region="swedencentral"); print("Bundled Azure Speech SDK", s.__version__)'
{
    printf '\nBundled for story read-aloud (python\\):\n\n'
    printf 'Python %s embeddable package, https://www.python.org (python\\LICENSE.txt)\n' "$python_version"
    printf 'Microsoft Visual C++ runtime DLLs (redistributable)\n'
    sed -E 's/ --hash=.*//; /^#/d' scripts/requirements-azure-windows.txt
    printf '(licenses in python\\Lib\\site-packages\\*.dist-info)\n'
} >> "$bundle/THIRD-PARTY.txt"

# Users accept the app's and the redistributed Speech SDK's terms in the installer.
sdk_license=("$python_dir"/Lib/site-packages/azure_cognitiveservices_speech-*.dist-info/licenses/licensefiles/speech/LICENSE.md)
{
    printf '\xEF\xBB\xBF'
    cat LICENSE
    printf '\n\n----------------------------------------------------------------------\n'
    printf 'This installer includes the Microsoft Azure Cognitive Services Speech SDK,\n'
    printf 'which is licensed to you under the following Microsoft terms:\n\n'
    cat "${sdk_license[0]}"
} > "$work/installer-license.txt"

MSYS2_ARG_CONV_EXCL='*' "$iscc" /Q "/DAppVersion=$version" "/DBundleDir=$(cygpath -w "$bundle")" \
    "/DLicenseFile=$(cygpath -w "$work/installer-license.txt")" \
    "/DOutputDir=$(cygpath -w "$root/dist")" "/DOutputBaseFilename=$name-setup" \
    "$(cygpath -w "$root/packaging/learn-swedish.iss")"
printf 'Built dist/%s-setup.exe\n' "$name"
