"""Losslessly shrink large cut-outs in generated Android assets; source art is untouched."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image
from io import BytesIO
import json,re,time,sys,hashlib
ROOT=Path(__file__).resolve().parents[1]
STAGE=(ROOT/'platforms/android-build/www').resolve()
CUT=(STAGE/'art/web/cut').resolve()
assert CUT.is_relative_to(STAGE) and CUT.is_dir() and not CUT.is_symlink()
files=list(CUT.rglob('*.png'))
selected=[] if '--refresh-only' in sys.argv else [p for p in files if p.stat().st_size>=128*1024]
CACHE=ROOT/'platforms/android-build/webp-cache';CACHE.mkdir(exist_ok=True)
before=sum(p.stat().st_size for p in CUT.rglob('*') if p.is_file())
print('Checking '+str(len(selected))+' large PNGs out of '+str(len(files))+' staged cut-outs',flush=True)
start=time.monotonic()
def convert(src):
 assert src.resolve().is_relative_to(CUT)
 png=src.read_bytes();cached=CACHE/(hashlib.sha256(png).hexdigest()+'.webp')
 with Image.open(BytesIO(png)) as opened:
  original=opened.convert('RGBA')
  if cached.exists():data=cached.read_bytes()
  else:
   out=BytesIO();original.save(out,format='WEBP',lossless=True,method=1,exact=True);data=out.getvalue()
  if len(data)>=len(png):return None
  with Image.open(BytesIO(data)) as decoded:
   if decoded.convert('RGBA').tobytes()!=original.tobytes():raise ValueError('Pixel mismatch: '+str(src))
 if not cached.exists():cached.write_bytes(data)
 dest=src.with_suffix('.webp');assert dest.resolve().is_relative_to(CUT);dest.write_bytes(data)
 return (src,dest,len(png),len(data))

converted=[]
with ThreadPoolExecutor(max_workers=4) as pool:
 futures=[pool.submit(convert,p) for p in selected]
 for i,future in enumerate(as_completed(futures),1):
  row=future.result()
  if row:converted.append(row)
  if i%100==0:print('Checked '+str(i)+'/'+str(len(selected)),flush=True)
index=STAGE/'app/cut-formats.js'
existing=json.loads(index.read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
for src,dest,old,new in converted:existing[src.relative_to(CUT).with_suffix('').as_posix().lower()]=dest.relative_to(CUT).as_posix()
index.write_text('window.ICTL_CUT_FORMATS = '+json.dumps(existing,separators=(',',':'))+';\n',encoding='utf-8')
pattern=re.compile(r"(art/web/cut/)([^\s\"'<>]+?)\.png",re.I)
for folder in ['app','content']:
 for file in (STAGE/folder).rglob('*'):
  if file.suffix.lower() not in {'.js','.json','.html','.css'}:continue
  text=file.read_text(encoding='utf-8')
  def replace(m):
   target=existing.get(m.group(2).lower())
   return m.group(1)+target if target else m.group(0)
  updated=pattern.sub(replace,text)
  if updated!=text:file.write_text(updated,encoding='utf-8')
# Commit the storage saving only after the format index and every URL are ready.
for src,dest,old,new in converted:
 assert src.resolve().is_relative_to(CUT) and dest.exists()
 src.unlink()
after=sum(p.stat().st_size for p in CUT.rglob('*') if p.is_file())
report={'checkedLargeImages':len(selected),'converted':len(converted),'allConvertedPixelExact':True,'cutoutBytesBefore':before,'cutoutBytesAfter':after,'bytesSaved':before-after,'seconds':round(time.monotonic()-start,1),'webpKeys':existing}
if converted or not (ROOT/'android-image-optimization.json').exists():
 (ROOT/'android-image-optimization.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('Lossless bytes saved: '+str(before-after)+' across '+str(len(converted))+' images',flush=True)
