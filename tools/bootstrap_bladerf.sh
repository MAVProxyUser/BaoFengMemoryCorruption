#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$root/dependencies"
cd "$root/dependencies"
if [ ! -d bladerf-host/.git ]; then
  git clone --branch 2025.10 --depth 1 https://github.com/Nuand/bladeRF.git bladerf-host
fi
[ "$(git -C bladerf-host rev-parse HEAD)" = fcf9423325ae49f5fdd2e5b52ab68bfc2576ad47 ]
git -C bladerf-host submodule update --init --recursive --depth 1
sdk_args=()
if [ "$(uname -s)" = Darwin ]; then sdk_args=(-DCMAKE_OSX_SYSROOT="$(xcrun --show-sdk-path)"); fi
cmake -S bladerf-host/host -B bladerf-host/build -G Ninja -DCMAKE_BUILD_TYPE=Release "${sdk_args[@]}" -DBUILD_BLADERF_CLI_INTERACTIVE_HELP=OFF -DTREAT_WARNINGS_AS_ERRORS=OFF
cmake --build bladerf-host/build --target bladeRF-cli -j6
mkdir -p firmware
curl --fail --location https://www.nuand.com/fpga/v0.16.0/hostedxA9.rbf -o firmware/hostedxA9.rbf
python3 - <<'PY'
from pathlib import Path
import hashlib
p=Path('firmware/hostedxA9.rbf')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3004467110e2b2790c8f6128f998c2149905a88eed91a87f11af3db524d60c65'
print('Verified',p)
PY
