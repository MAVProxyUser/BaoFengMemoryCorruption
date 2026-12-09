#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
mkdir -p dependencies
archive=dependencies/gcc-14.2.0.tar.xz
if [ ! -f "$archive" ]; then
  curl -fL --retry 2 https://ftp.gnu.org/gnu/gcc/gcc-14.2.0/gcc-14.2.0.tar.xz -o "$archive"
fi
python3 - "$archive" <<'PY'
import hashlib,sys
assert hashlib.file_digest(open(sys.argv[1],'rb'),'sha512').hexdigest()=='932bdef0cda94bacedf452ab17f103c0cb511ff2cec55e9112fc0328cbf1d803b42595728ea7b200e0a057c03e85626f937012e49a7515bc5dd256b2bf4bc396'
PY
if [ ! -d dependencies/gcc-14.2.0 ]; then tar -xf "$archive" -C dependencies; fi
gmp_args=()
if command -v brew >/dev/null 2>&1; then
  gmp_args=("--with-gmp=$(brew --prefix gmp)" "--with-mpfr=$(brew --prefix mpfr)" "--with-mpc=$(brew --prefix libmpc)")
fi
mkdir -p dependencies/gcc-build
cd dependencies/gcc-build
../gcc-14.2.0/configure --target=csky-elf --disable-bootstrap --enable-languages=c \
  --without-headers --disable-multilib --disable-nls --disable-shared --disable-threads \
  --disable-libssp --disable-libquadmath --disable-libgomp --disable-libatomic \
  --disable-libsanitizer --with-system-zlib "${gmp_args[@]}" > configure.log 2>&1
make -j8 MAKEINFO=true all-gcc > build.log 2>&1
gcc/xgcc -B gcc -v
