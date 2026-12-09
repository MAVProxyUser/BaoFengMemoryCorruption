#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$root/dependencies"
cd "$root/dependencies"
checkout() {
    local name="$1" url="$2" pin="$3"
    if [ ! -d "$name/.git" ]; then
        git init "$name"
        git -C "$name" remote add origin "$url"
        git -C "$name" fetch --depth 1 origin "$pin"
        git -C "$name" checkout --detach FETCH_HEAD
    fi
    test "$(git -C "$name" rev-parse HEAD)" = "$pin" || {
        echo "$name is at another revision; use a separate checkout" >&2; exit 1;
    }
}
checkout dm32uv-qemu https://github.com/awkaplan/dm32uv-qemu.git 6c1cbe1e497a2ce3fc5e1de5f9af5c4a17df4626
checkout csky-qemu https://github.com/awkaplan/csky-qemu.git 74ec08fbc9f894fc43e766cdafc0d3483dbe54e5
checkout qemu https://github.com/qemu/qemu.git 022aa313628fd74154d21de13d7bd66db46c044e
if git -C csky-qemu apply --check "$root/tools/csky-access-error.patch" 2>/dev/null; then
    git -C csky-qemu apply "$root/tools/csky-access-error.patch"
elif ! git -C csky-qemu apply --reverse --check "$root/tools/csky-access-error.patch" 2>/dev/null; then
    echo 'access-error patch conflicts with local CPU changes' >&2; exit 1
fi
./csky-qemu/install.sh qemu
./dm32uv-qemu/install.sh qemu
if git -C qemu apply --check "$root/tools/qemu-dmr-link.patch" 2>/dev/null; then
    git -C qemu apply "$root/tools/qemu-dmr-link.patch"
elif ! git -C qemu apply --reverse --check "$root/tools/qemu-dmr-link.patch" 2>/dev/null; then
    echo "DMR link patch conflicts with local board changes" >&2; exit 1
fi
cd qemu
flags=()
if [ "$(uname -s)" = Darwin ]; then
    flags+=("--extra-cflags=-Wno-unused-function -Wno-parentheses-equality")
fi
./configure --target-list=cskyv2-softmmu --disable-docs --enable-werror "${flags[@]}"
ninja -C build qemu-system-cskyv2
mkdir -p "$root/dependencies"
cd "$root/dependencies"
./dm32uv-qemu/tests/run-smoke.sh qemu/build/qemu-system-cskyv2
