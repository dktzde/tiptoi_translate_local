#!/bin/bash
# Baut tttool für Windows mit Unterstützung für Spiele und eingebettete Programme → tools/tttool/tttool-git.exe
# Start in Git Bash: bash tools/tttool_bauen_windows.sh [ORDNER]   (Standard: ~/hs)
# Kein Admin nötig. Rund 5 GB, beim ersten Mal etwa 25 min. GHC, cabal und alle Pakete liegen nur in ORDNER.
# Quelle: tip-toi-reveng master (2026-07-20) + Branch "binaries", Konflikte gelöst in tttool_binaries.patch.
set -e -o pipefail
COMMIT="${COMMIT:-3044719c5e704380a0fbb2bf79ea1876b59cbceb}"
TOOLS="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "${1:-$HOME/hs}"; H="$(cd "${1:-$HOME/hs}" && pwd)"; mkdir -p "$H/dl" "$H/bin"
G=ghc-9.2.8-x86_64-unknown-mingw32; Z=cabal-install-3.12.1.0-x86_64-windows.zip
export CABAL_DIR="$(cygpath -w "$H/cabal")"   # mit Backslashes, sonst bricht cabal ab
export PATH="$H/$G/bin:$H/bin:$PATH"

laden() {   # URL SHA256: laden, prüfen, nach $3 entpacken (tar von Windows kann zip und xz)
  local f="$H/dl/${1##*/}"
  curl -fSL -C - --retry 5 -o "$f" "$1"
  echo "$2  $f" | sha256sum -c
  /c/Windows/System32/tar.exe -xf "$(cygpath -w "$f")" -C "$(cygpath -w "$3")"
}
[ -f "$H/bin/cabal.exe" ] || laden "https://downloads.haskell.org/~cabal/cabal-install-3.12.1.0/$Z" \
  96854db86ba3ac90dd1a94ec2960311b3885da6d91ed7641f06d84c8e2eebdec "$H/bin"
[ -f "$H/$G/bin/ghc.exe" ] || laden "https://downloads.haskell.org/~ghc/9.2.8/$G.tar.xz" \
  f11c7270839c50fda44f98b54254ae50340bb58b04f8d81ebcbe67a2827bd511 "$H"

[ -d "$H/src" ] || git clone -q -c core.autocrlf=false https://github.com/entropia/tip-toi-reveng.git "$H/src"
cd "$H/src"
git checkout -q -f "$COMMIT"; git clean -fdq src
git apply --whitespace=nowarn "$TOOLS/tttool_binaries.patch"
[ -d "$H/cabal/packages" ] || cabal update
cabal build -j2 exe:tttool --ghc-options=-O1
mkdir -p "$TOOLS/tttool"
cp "$(cygpath -u "$(cabal list-bin -v0 exe:tttool | tail -1 | tr -d '\r')")" "$TOOLS/tttool/tttool-git.exe"
"$TOOLS/tttool/tttool-git.exe" --help | sed -n 4p
echo "Fertig: $TOOLS/tttool/tttool-git.exe"
