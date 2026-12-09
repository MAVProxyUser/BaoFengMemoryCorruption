#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
mkdir -p dependencies
mkdir -p dependencies
archive=dependencies/binutils-2.43.1.tar.xz
if [ ! -f "$archive" ]; then
  curl -fL --retry 2 https://ftp.gnu.org/gnu/binutils/binutils-2.43.1.tar.xz -o "$archive"
fi
python3 - "$archive" <<'PY'
import hashlib,sys
assert hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest()=='13f74202a3c4c51118b797a39ea4200d3f6cfbe224da6d1d95bb938480132dfd'
PY
if [ ! -d dependencies/binutils-2.43.1 ]; then tar -xf "$archive" -C dependencies; fi
mkdir -p dependencies/binutils-build
cd dependencies/binutils-build
../binutils-2.43.1/configure --target=csky-elf --disable-nls --disable-werror \
  --disable-gdb --disable-gprofng --disable-sim --disable-shared --with-system-zlib \
  > configure.log 2>&1
make -j8 MAKEINFO=true all-gas all-ld all-binutils > build.log 2>&1
gas/as-new --version
