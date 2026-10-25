"""Builds a labelled contact sheet from tools/sheets/<name>: python scripts/sheet-img.py <name> [start] [count]"""
import json, os, sys
from PIL import Image, ImageDraw
n = sys.argv[1]; d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools', 'sheets', n); L = json.load(open(os.path.join(d, 'list.json'), encoding='utf-8'))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; c = int(sys.argv[3]) if len(sys.argv) > 3 else 30; L = L[a:a + c]; cols = 6; W, H = 250, 215
sh = Image.new('RGB', (cols * W, ((len(L) + cols - 1) // cols) * H), 'white'); dr = ImageDraw.Draw(sh)
for i, e in enumerate(L):
    im = Image.open(os.path.join(d, f"{e['k']}.jpg")).convert('RGB'); im.thumbnail((W - 6, 160)); x, y = (i % cols) * W, (i // cols) * H; sh.paste(im, (x + 3, y + 3))
    dr.text((x + 4, y + 166), f"#{e['k']} {e['lic']} {e['q'][:22]}", fill='black'); dr.text((x + 4, y + 180), e['title'][:40], fill='gray'); dr.text((x + 4, y + 194), e['title'][40:80], fill='gray')
sh.save(os.path.join(d, f'sheet_{a}.png')); print(len(L), 'tiles')
