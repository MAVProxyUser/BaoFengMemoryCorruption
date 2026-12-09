#!/usr/bin/env python3
"""Install this release into an existing Git worktree, backing up replaced files."""
import argparse,datetime,hashlib,json,os,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def checked_name(n):
 p=Path(n)
 if p.is_absolute() or '..' in p.parts or not p.parts or p.parts[0]=='.git':raise ValueError('Invalid member: '+n)
 return p
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--destination',type=Path,required=True);p.add_argument('--backup',type=Path);p.add_argument('--apply',action='store_true');a=p.parse_args();dest=a.destination.resolve()
 if dest==ROOT or not (dest/'.git').exists():p.error('destination must be a separate existing Git worktree')
 manifest=json.loads((ROOT/'MANIFEST.json').read_text());members=set(manifest['files'])|{'MANIFEST.json'}
 for n,want in manifest['files'].items():
  path=ROOT/checked_name(n)
  if not path.resolve().is_relative_to(ROOT) or not path.is_file() or sha(path)!=want:raise SystemExit('Release integrity failure: '+n)
 tracked=subprocess.check_output(['git','-C',str(dest),'ls-files','-z']).decode().split('\0');known={n for n in tracked if n}
 previous=dest/'MANIFEST.json'
 if previous.is_file():known.update(json.loads(previous.read_text()).get('files',{}))
 for n in known|members:
  if not (dest/checked_name(n)).resolve().is_relative_to(dest):p.error('destination path escapes the worktree: '+n)
 obsolete=sorted(n for n in known-members if (dest/checked_name(n)).is_file())
 replaced=sorted(n for n in members if (dest/checked_name(n)).exists())
 backup=(a.backup or dest.with_name(dest.name+'.before-stock-release-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))).resolve()
 if backup.exists() or backup.is_relative_to(dest) or backup.is_relative_to(ROOT):p.error('backup must be a new directory outside both worktrees')
 print(json.dumps({'destination':str(dest),'backup':str(backup),'files_to_install':len(members),'obsolete_files':obsolete,'replaced_files':len(replaced),'applying':a.apply},indent=2))
 if not a.apply:return
 backup.mkdir(parents=True)
 for n in sorted(set(obsolete+replaced)):
  old=dest/checked_name(n);saved=backup/n
  if not old.is_file() or old.is_symlink():raise SystemExit('Refusing non-regular destination: '+n)
  saved.parent.mkdir(parents=True,exist_ok=True);os.replace(old,saved)
 for n in sorted(members):
  target=dest/checked_name(n);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/n,target)
 for n in sorted(obsolete,key=lambda x:-len(Path(x).parts)):
  parent=(dest/n).parent
  while parent!=dest:
   try:parent.rmdir()
   except OSError:break
   parent=parent.parent
 print('Installed release; original files are preserved in '+str(backup))
if __name__=='__main__':main()
