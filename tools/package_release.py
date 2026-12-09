#!/usr/bin/env python3
"""Atomically package a replacement repository and verify every manifest hash."""
import argparse,hashlib,json,os,tarfile
from pathlib import Path
def digest(stream):return hashlib.file_digest(stream,'sha256').hexdigest()
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('release',type=Path);p.add_argument('output',type=Path);a=p.parse_args();root=a.release.resolve();manifest=json.loads((root/'MANIFEST.json').read_text());names=sorted(manifest['files']);temporary=a.output.with_name(a.output.name+'.partial')
 if temporary.exists():p.error('temporary output already exists')
 with tarfile.open(temporary,'w:gz',compresslevel=6) as tar:
  for name in ['MANIFEST.json',*names]:
   source=root/name
   if not source.is_file() or not source.resolve().is_relative_to(root):raise RuntimeError('Invalid release member '+name)
   tar.add(source,arcname='./'+name,recursive=False)
 seen=set()
 with tarfile.open(temporary,'r|gz') as tar:
  for member in tar:
   name=member.name.removeprefix('./')
   if not member.isfile() or name in seen:raise RuntimeError('Unexpected archive member '+name)
   seen.add(name)
   with tar.extractfile(member) as f:
    if name=='MANIFEST.json':
     if json.load(f)!=manifest:raise RuntimeError('Manifest differs')
    elif name not in manifest['files'] or digest(f)!=manifest['files'][name]:raise RuntimeError('Hash differs: '+name)
 if seen!=set(names)|{'MANIFEST.json'}:raise RuntimeError('Archive member set differs')
 os.replace(temporary,a.output)
 with a.output.open('rb') as f:sha=digest(f)
 a.output.with_name(a.output.name+'.sha256').write_text(sha+'  '+a.output.name+'\n')
 print(json.dumps({'archive':str(a.output.resolve()),'bytes':a.output.stat().st_size,'sha256':sha,'files':len(seen),'markdown':sum(n.endswith('.md') for n in names),'all_manifest_hashes_verified':True},indent=2))
if __name__=='__main__':main()
