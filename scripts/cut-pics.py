"""Makes every fetched picture transparent (rembg) and trims it: art/sourced-pics/<key>.jpg -> art/web/cut/x_<key>.png.
Usage: tools/venv/Scripts/python.exe scripts/cut-pics.py [key ...]   (no keys = every picture that has no cut-out yet)"""
import os, sys
from PIL import Image
from rembg import remove, new_session
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); SRC = os.path.join(R, 'art', 'sourced-pics'); OUT = os.path.join(R, 'art', 'web', 'cut'); os.makedirs(OUT, exist_ok=True)
keys = sys.argv[1:] or sorted(os.path.splitext(f)[0] for f in os.listdir(SRC) if f.lower().endswith('.jpg'))
sess = None
for k in keys:
    dest = os.path.join(OUT, 'x_' + k + '.png')
    if os.path.exists(dest) and not sys.argv[1:]: continue
    if sess is None: sess = new_session('u2net')
    im = Image.open(os.path.join(SRC, k + '.jpg')).convert('RGB'); im.thumbnail((1200, 1200))
    out = remove(im, session=sess, alpha_matting=False); bb = out.getchannel('A').point(lambda a: 255 if a > 40 else 0).getbbox()
    if bb: out = out.crop(bb)
    out.thumbnail((700, 700)); out.save(dest, optimize=True); print(k, out.size, flush=True)
