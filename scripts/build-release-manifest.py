"""Inventory the offline payload for a future APK/Windows packager.

Only app/, art/web/ and active grade folders are eligible. Inaccessible archives,
source generators, temporary frames and developer reports cannot enter payloads.
This produces a manifest, not a signed installer.
"""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def files():
 for directory in [ROOT/'app',ROOT/'art/web',*(ROOT/f'content/grade{g}'for g in (7,8,9))]:
  for file in sorted(directory.rglob('*')):
   if not file.is_file():continue
   rel=file.relative_to(ROOT)
   if any(part.startswith(('_','.'))or part=='__pycache__'for part in rel.parts):continue
   if file.suffix.lower()in ('.pyc','.tmp','.bak'):continue
   if file.name.startswith('jss-image-review.'):continue
   yield file

def main():
 entries=[]
 for file in files():
  digest=hashlib.sha256()
  with file.open('rb')as handle:
   while chunk:=handle.read(1024*1024):digest.update(chunk)
  entries.append({'path':file.relative_to(ROOT).as_posix(),'bytes':file.stat().st_size,'sha256':digest.hexdigest()})
 assert entries and not any('/_prekit/'in e['path']for e in entries)
 out=ROOT/'test_screenshots/release-repairs/bundle-manifest.json';out.parent.mkdir(parents=True,exist_ok=True)
 report={'entry':'app/index.html','files':entries,'totalBytes':sum(e['bytes']for e in entries),'installerBuilt':False}
 out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'payloadFiles':len(entries),'totalBytes':report['totalBytes'],'archivedPrekitIncluded':False}))
if __name__=='__main__':main()
