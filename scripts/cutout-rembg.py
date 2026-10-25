"""Removes backgrounds with rembg (U2-Net) and trims to the object: art/sourced-cut/*.jpg (+ chosen local sourced photos) -> art/web/cut/<name>.png.
Usage: tools/venv/Scripts/python.exe scripts/cutout-rembg.py [name ...]"""
import os, sys
from PIL import Image
from rembg import remove, new_session
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(R, 'art', 'web', 'cut'); os.makedirs(OUT, exist_ok=True)
SRC = {  # name -> source file (relative to art/)
 'hammer': 'sourced/Claw-hammer.jpg', 'spanner': 'sourced/Late_20th_century_Matador_Mercedes_Benz_11_x_13_mm_DIN_895_double_open_end_spanner_made_in_Germany_view_1.jpg',
 'mallet': 'sourced/Mallet_(AM_621358).jpg', 'punch': 'sourced/Centre_Punch.jpg', 'pliers': 'sourced/PINZE_UNIV_VARIE.jpg', 'clamp': 'sourced/Charade_20_answer.jpg', 'vice': 'sourced/Old_vice._.jpg',
 'tongs': 'sourced/Tongs_steel.JPG', 'clip': 'sourced/Office_stainless_steel_clamp_2017.jpg', 'toolbox': 'sourced/Toolbox_(49985663631).jpg', 'battery': 'sourced/Photo-CarBattery.jpg'}
for f in os.listdir(os.path.join(R, 'art', 'sourced-cut')):
    if f.lower().endswith('.jpg'): SRC[os.path.splitext(f)[0]] = 'sourced-cut/' + f
want = sys.argv[1:] or sorted(SRC); sess = new_session('u2net')
for n in want:
    p = os.path.join(R, 'art', SRC[n]); im = Image.open(p).convert('RGB'); im.thumbnail((1400, 1400))
    out = remove(im, session=sess, alpha_matting=False); bb = out.getchannel('A').point(lambda a: 255 if a > 40 else 0).getbbox()
    if bb: out = out.crop(bb)
    out.thumbnail((700, 700)); out.save(os.path.join(OUT, n + '.png'), optimize=True); print(n, out.size, flush=True)
