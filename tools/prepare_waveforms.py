#!/usr/bin/env python3
"""Materialize and verify bladeRF waveforms from the release's exact DMR records."""
import argparse, hashlib, json, os, tempfile
from pathlib import Path
import compile_dmr_packet as C
from inspect_dmr_packet import read_plan, inspect
from inspect_aprs_packet import inspect as inspect_aprs

ROOT = Path(__file__).resolve().parents[1]

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def prepare(path, write):
    meta, frames, kinds = read_plan(path)
    aprs = meta['schema'] == 'dm32-aprs-experiment/1'
    report = inspect_aprs(path.parent) if aprs else inspect(path)
    if not report['passed']:
        raise ValueError('Packet validation failed: ' + str(path))
    old = meta.get('iq')
    if old and old['format'] != 'sc16q11':
        raise ValueError('Non-bladeRF IQ in plan: ' + str(path))
    name = path.name.removesuffix('plan.json') + 'transmit.sc16q11'
    target = path.parent / name
    if old:
        recorded = Path(old['path'])
        if recorded.name != name:
            raise ValueError('Unexpected waveform filename: ' + str(recorded))
    lfs_pointer = False
    if target.is_file() and target.stat().st_size < 1024:
        lfs_pointer = target.read_bytes().startswith(b'version https://git-lfs.github.com/spec/v1\n')
    if not target.exists() or lfs_pointer:
        if not write:
            raise FileNotFoundError(str(target) + '; run with --write')
        fd, temporary = tempfile.mkstemp(prefix='.waveform-', dir=path.parent)
        os.close(fd)
        temporary = Path(temporary)
        try:
            meta['frame_kinds'] = kinds
            iq = C.encode_iq(meta, frames, temporary, 'sc16q11',
                             old['amplitude'] if old else (.65 if aprs else .9))
            if old and iq['sha256'] != old['sha256']:
                raise ValueError('Recorded waveform hash differs: ' + str(path))
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
    else:
        digest = sha(target)
        if old and digest != old['sha256']:
            raise ValueError('Waveform hash differs: ' + str(target))
        if not old:
            raise ValueError('Uncataloged waveform already exists: ' + str(target))
        iq = dict(old)
    iq['path'] = name
    if write:
        meta['iq'] = iq
        path.write_text(json.dumps(meta, indent=2) + '\n')
    return {'plan': str(path.relative_to(ROOT)),
            'waveform': str(target.relative_to(ROOT)),
            'frames_sha256': meta['frame_bytes_sha256'],
            'iq_sha256': iq['sha256'], 'samples': iq['samples'],
            'sample_rate': iq['sample_rate'], 'amplitude': iq['amplitude'],
            'duration_seconds': iq['duration_seconds'],
            'provenance': meta.get('iq_provenance', 'recorded IQ hash' if old else
                          're-encoded exact archived records; no original IQ hash retained')}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--all-plans', action='store_true', help='also encode source-only research variants')
    p.add_argument('--write', action='store_true', help='create missing IQ and update relative plan paths')
    p.add_argument('--out', type=Path)
    a = p.parse_args()
    if a.all_plans:
        paths = list((ROOT/'payloads').rglob('*plan.json'))
    else:
        catalog=json.loads((ROOT/'proofs/waveform-index.json').read_text())
        paths=[ROOT/row['plan'] for row in catalog['waveforms']]
    rows = []
    for path in sorted(paths):
        meta = json.loads(path.read_text())
        if meta.get('schema') not in ('dm32-packet-lab/1', 'dm32-aprs-experiment/1'):
            continue
        # Persist the distinction between a measured waveform hash and a
        # newly encoded equivalent; subsequent verification must retain it.
        if a.write and 'iq_provenance' not in meta:
            meta['iq_provenance'] = ('recorded IQ hash' if meta.get('iq') else
                're-encoded exact archived records; no original IQ hash retained')
            path.write_text(json.dumps(meta, indent=2) + '\n')
        row = prepare(path, a.write)
        rows.append(row)
        print(row['plan'] + ': ' + row['iq_sha256'], flush=True)
    report = {'schema':'dm32-waveform-index/1', 'waveforms':rows,
              'count':len(rows), 'all_packet_crcs_passed':True}
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(report, indent=2) + '\n')
    print('Verified', len(rows), 'bladeRF waveforms')

if __name__ == '__main__':
    main()
