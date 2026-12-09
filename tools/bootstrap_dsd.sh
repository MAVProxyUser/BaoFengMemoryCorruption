#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$root/dependencies"
cd "$root/dependencies"
dsd_rev=cb579258e11d489693005683388384a7de24896b
mbe_rev=34adf9f054bc5650ace162a4917dcbc2cfa6102e
if [ ! -d dsd-fme/.git ]; then git clone https://github.com/lwvmobile/dsd-fme.git dsd-fme; fi
if [ ! -d mbelib/.git ]; then git clone https://github.com/lwvmobile/mbelib.git mbelib; fi
git -C dsd-fme cat-file -e "$dsd_rev^{commit}" || git -C dsd-fme fetch origin "$dsd_rev"
git -C mbelib cat-file -e "$mbe_rev^{commit}" || git -C mbelib fetch origin "$mbe_rev"
test "$(git -C dsd-fme rev-parse HEAD)" = "$dsd_rev" || git -C dsd-fme checkout --detach "$dsd_rev"
test "$(git -C mbelib rev-parse HEAD)" = "$mbe_rev" || git -C mbelib checkout --detach "$mbe_rev"
docker build --build-context mbelib=./mbelib -f "$root/tools/DSD.Dockerfile" -t baofeng-dsd-fme:cb579258 ./dsd-fme
