#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dest="$root/dependencies/RadioFoundry"
pin=a4b7d594fcb15f3c8d8ff6f99311c251f1bcf783
if [ ! -d "$dest/.git" ]; then
  mkdir -p "$root/dependencies"
  git init "$dest"
  git -C "$dest" remote add origin https://github.com/RadioFoundry/RadioFoundry.git
  git -C "$dest" fetch --depth 1 origin "$pin"
  git -C "$dest" checkout --detach FETCH_HEAD
fi
test "$(git -C "$dest" rev-parse HEAD)" = "$pin" || {
  echo 'RadioFoundry is at another revision; use a separate checkout' >&2
  exit 1
}
if git -C "$dest" apply --check "$root/tools/rfoundry-digirig.patch" 2>/dev/null; then
  git -C "$dest" apply "$root/tools/rfoundry-digirig.patch"
else
  git -C "$dest" apply --reverse --check "$root/tools/rfoundry-digirig.patch"
fi
"${PYTHON:-python3}" -m pip install -e "$dest/tools/rfoundry"
