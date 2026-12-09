#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dest="$root/dependencies/dm32uv-re"
pin=024a0a9ad269f725d24534d355b0f5c975ddb292
if [ ! -d "$dest/.git" ]; then
  mkdir -p "$root/dependencies"
  git init "$dest"
  git -C "$dest" remote add origin https://github.com/awkaplan/dm32uv-re.git
  git -C "$dest" fetch --depth 1 origin "$pin"
  git -C "$dest" checkout --detach FETCH_HEAD
fi
test "$(git -C "$dest" rev-parse HEAD)" = "$pin" || {
  echo 'dm32uv-re is at another revision; use a separate checkout' >&2
  exit 1
}
