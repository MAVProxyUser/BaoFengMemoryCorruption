#!/usr/bin/env bash
set -euo pipefail
research_root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$research_root/dependencies"
cd "$research_root/dependencies"
hackrf_commit=1cfe7dfe98d333450217d50e3f3a1ad0702e000f
if [ ! -d hackrf-host/.git ]; then
  git clone --depth 1 --branch v2026.01.3 https://github.com/greatscottgadgets/hackrf.git hackrf-host
fi
test "$(git -C hackrf-host rev-parse HEAD)" = "$hackrf_commit"
cmake -S hackrf-host/host -B hackrf-host/build -G Ninja \
  -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$research_root/dependencies/hackrf-host/local"
cmake --build hackrf-host/build --target hackrf_info hackrf_transfer
hackrf-host/build/hackrf-tools/src/hackrf_info
