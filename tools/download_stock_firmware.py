#!/usr/bin/env python3
"""Fetch hash-pinned DM32 stock images, or inventory the current stock branches."""
import argparse,hashlib,io,json,re,urllib.parse,urllib.request,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REPO='M7OCM/DM-32UV'
BRANCHES={'original':'DM-32UV-Firmware-(most-common)','hr-vocoder':'HR-Vocoder-DM-32UV-Firmware','official':'Official-Baofeng-downloads'}
def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(url):
 req=urllib.request.Request(url,headers={'User-Agent':'DM32-firmware-research','Accept':'application/vnd.github+json' if 'api.github.com/' in url else '*/*'})
 with urllib.request.urlopen(req,timeout=60) as f:return f.read()
def api(path):return json.loads(fetch('https://api.github.com/repos/'+REPO+'/'+path))
def rawurl(commit,name):return 'https://raw.githubusercontent.com/'+REPO+'/'+commit+'/'+urllib.parse.quote(name,safe='/')
def candidate(b):
 if not(b.startswith(b'BFUV32-V2') or b[:16]==bytes.fromhex('2c1101c02064ec119f6fec1107c02164') or b[0xc000:0xc010]==bytes.fromhex('2c1101c02064ec119f6fec1107c02164')):return None
 v=re.findall(rb'(?:DM32|UV32)\.[0-9A-Z.]{7,24}',b)
 return v[-1].decode() if v else None
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);p.add_argument('--catalog',type=Path,default=ROOT/'firmware/catalog.json');p.add_argument('--refresh',action='store_true',help='inventory current upstream stock branches');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);catalog=json.loads(a.catalog.read_text());entries=[];downloads={};branches=catalog['branches']
 def get(url):
  if url not in downloads:downloads[url]=fetch(url.replace('https://github.com/','https://raw.githubusercontent.com/').replace('/blob/','/') if '/blob/' in url else url)
  return downloads[url]
 def save(row,b):
  if sha(b)!=row['sha256']:raise ValueError('image hash mismatch: '+row['source_url'])
  path=a.out/row['path'];path.parent.mkdir(parents=True,exist_ok=True)
  if path.exists() and path.read_bytes()!=b:raise ValueError('existing file differs: '+str(path))
  path.write_bytes(b);entries.append(row)
 if not a.refresh:
  for row in catalog['images']:
   existing=a.out/row['path']
   if existing.is_file() and sha(existing.read_bytes())==row['sha256']:entries.append(row);continue
   b=get(row['source_url']);member=row.get('archive_member')
   if member:
    with zipfile.ZipFile(io.BytesIO(b)) as z:b=z.read(member.split('!',1)[1])
   save(row,b)
 else:
  branches={}
  for family,branch in BRANCHES.items():
   commit=api('branches/'+urllib.parse.quote(branch,safe=''))['commit']['sha'];branches[family]=commit
   for item in api('git/trees/'+commit+'?recursive=1')['tree']:
    name=item['path']
    if 'no_check_alpu' in name.lower():continue
    if item['type']!='blob' or not name.lower().endswith(('.bin','.zip')):continue
    url=rawurl(commit,name);raw=get(url);members=[(None,raw)]
    if name.lower().endswith('.zip'):
     with zipfile.ZipFile(io.BytesIO(raw)) as z:members=[(name+'!'+n,z.read(n)) for n in z.namelist() if n.lower().endswith('.bin')]
    for member,b in members:
     version=candidate(b)
     if not version:continue
     h=sha(b);save({'family':family,'version':version,'path':'stock-images/'+version+'-'+h[:12]+'.bin','bytes':len(b),'sha256':h,'git_blob':item['sha'],'source_commit':commit,'source_url':url,'archive_member':member},b)
  # Retain the independently pinned raw HR-vocoder reference from dm32uv-re.
  for row in catalog['images']:
   if 'github.com/awkaplan/' in row['source_url']:
    save(row,get(row['source_url']))
 out={'repository':catalog['repository'],'branches':branches,'images':entries};(a.out/'catalog.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'catalog':str(a.out/'catalog.json'),'entries':len(entries),'distinct_images':len({x['sha256'] for x in entries})},indent=2))
if __name__=='__main__':main()
