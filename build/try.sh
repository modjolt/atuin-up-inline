#!/usr/bin/env bash
# Tries a download on this system: unpacks it, checks its version, and runs the mod's checks with it.
# Usage: build/try.sh <folder with the downloads>
set -euo pipefail
dist=$(cd "$1" && pwd); here=$(cd "$(dirname "$0")/.." && pwd); work=$(mktemp -d)
case "$(uname -s)/$(uname -m)" in
  Linux/x86_64) f=atuin-up-inline_linux_amd64 ;;
  Linux/aarch64) f=atuin-up-inline_linux_arm64 ;;
  Darwin/x86_64) f=atuin-up-inline_darwin_amd64 ;;
  Darwin/arm64) f=atuin-up-inline_darwin_arm64 ;;
  *) echo "no download for $(uname -s)/$(uname -m)"; exit 1 ;;
esac
tar -xzf "$dist/$f.tar.gz" -C "$work"
v=$("$work/atuin/atuin" --version); echo "$v"
grep -qF 'atuin 18.29.0' <<< "$v"
export ATUIN_BIN="$work/atuin/atuin"
python3 "$here/up-inline/checks/inline.py" zsh
python3 "$here/up-inline/checks/inline.py" bash
python3 "$here/up-inline/checks/inline.py" stock
