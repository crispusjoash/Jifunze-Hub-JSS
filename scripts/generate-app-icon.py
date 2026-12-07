from pathlib import Path
import json
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[1]
cfg=json.loads((root/'branding/icon.json').read_text())
out=root/'branding';out.mkdir(exist_ok=True)
color=cfg['color']; dark=cfg['dark']
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><rect x="8" y="8" width="240" height="240" rx="54" fill="{color}"/><rect x="43" y="57" width="170" height="118" rx="17" fill="{dark}" stroke="white" stroke-width="8"/><path d="M111 86l49 30-49 30z" fill="white"/><path d="M128 179v21m-35 0h70" stroke="white" stroke-width="12" stroke-linecap="round"/></svg>'
(out/'icon.svg').write_text(svg)
s=4;im=Image.new('RGBA',(256*s,256*s));d=ImageDraw.Draw(im)
def box(rect):return tuple(x*s for x in rect)
d.rounded_rectangle(box((8,8,248,248)),radius=54*s,fill=color)
d.rounded_rectangle(box((43,57,213,175)),radius=17*s,fill=dark,outline='white',width=8*s)
d.polygon([(111*s,86*s),(160*s,116*s),(111*s,146*s)],fill='white')
d.line([(128*s,179*s),(128*s,200*s)],fill='white',width=12*s)
d.rounded_rectangle(box((87,194,169,206)),radius=6*s,fill='white')
im=im.resize((512,512),Image.Resampling.LANCZOS);im.save(out/'icon.png');im.save(out/'icon.ico',sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
for relative in cfg.get('pngTargets',[]):
 dest=root/relative;dest.parent.mkdir(parents=True,exist_ok=True);im.save(dest)
for relative in cfg.get('icoTargets',[]):
 dest=root/relative;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((out/'icon.ico').read_bytes())
res=root/'platforms/android-build/android/app/src/main/res'
if res.exists():
 for folder,size in [('mipmap-mdpi',48),('mipmap-hdpi',72),('mipmap-xhdpi',96),('mipmap-xxhdpi',144),('mipmap-xxxhdpi',192)]:
  for name in ['ic_launcher.png','ic_launcher_round.png']:
   im.resize((size,size),Image.Resampling.LANCZOS).save(res/folder/name)
  fg=Image.new('RGBA',(size*3,size*3));badge=im.resize((int(size*1.8),int(size*1.8)),Image.Resampling.LANCZOS);fg.alpha_composite(badge,((fg.width-badge.width)//2,(fg.height-badge.height)//2));fg.save(res/folder/'ic_launcher_foreground.png')
print('Generated '+cfg['app']+' icon '+color)
