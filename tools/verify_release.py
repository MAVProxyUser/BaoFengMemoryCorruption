#!/usr/bin/env python3
"""Verify every file in the replacement repository manifest."""
import argparse,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--allow-missing-iq',action='store_true');a=p.parse_args();m=json.loads((ROOT/'MANIFEST.json').read_text());missing=[];bad=[]
 for name,want in m['files'].items():
  path=ROOT/name
  if not path.is_relative_to(ROOT) or '..' in Path(name).parts:raise SystemExit('Unsafe manifest path')
  if not path.is_file():
   if a.allow_missing_iq and path.suffix=='.sc16q11':continue
   missing.append(name)
  elif sha(path)!=want:bad.append(name)
 print(json.dumps({'upstream_commit':m['upstream_commit'],'files':len(m['files']),'missing':missing,'hash_mismatches':bad},indent=2))
 if missing or bad:raise SystemExit(1)
if __name__=='__main__':main()
