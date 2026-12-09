#!/usr/bin/env python3
"""Compare independently decoded RF blocks with a generated GPS installer."""
import argparse, hashlib, json, re
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('log', type=Path)
    p.add_argument('--bundle', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    manifest = json.loads((a.bundle / 'manifest.json').read_text())
    expected = {}
    for name in manifest['messages']:
        raw = (a.bundle / name / 'dmr-records.bin').read_bytes()[-1008:]
        expected[name] = [raw[i + 2:i + 12] for i in range(12, 1008, 12)]
    records = [bytes.fromhex(''.join(re.findall(r'\[([0-9A-Fa-f]{2})\]', line)))
               for line in a.log.read_text(errors='replace').splitlines()
               if 'DMR PDU Payload' in line]
    packets = []
    for i, h in enumerate(records):
        if len(h) != 12 or h[0] & 15 != 3 or h[8] & 127 != 83:
            continue
        got = records[i + 1:i + 84]
        scores = {name: sum(x == y for x, y in zip(got, want))
                  for name, want in expected.items()}
        name = max(scores, key=scores.get)
        packets.append({'header_hex': h.hex(),
                        'source': int.from_bytes(h[5:8], 'big'),
                        'destination': int.from_bytes(h[2:5], 'big'),
                        'send_sequence': h[9] >> 4 & 7,
                        'best_payload': name, 'matching_blocks': scores[name],
                        'complete': got == expected[name],
                        'decoded_data_sha256': hashlib.sha256(b''.join(got)).hexdigest()})
    result = {'boundary': 'HackRF IQ decoded by DSD-FME; compare every ten-byte confirmed-block payload',
              'decoded_records': len(records), 'packets': packets,
              'complete_payloads': sorted({x['best_payload'] for x in packets if x['complete']})}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'decoded_records': len(records), 'complete_payloads': result['complete_payloads']}))

if __name__ == '__main__':
    main()
