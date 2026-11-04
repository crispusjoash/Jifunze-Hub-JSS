"""Puts back pictures whose cut-out went wrong: background removal left a smear or an almost empty strip although the sourced photo (art/sourced-pics/<key>.jpg) is fine.
The whole photo is used instead of the cut-out, with rounded corners like the other photos.  CROP (fractions of the photo: left, top, right, bottom) keeps only the useful part.
Reviewed by eye on 4 Nov 2026.  Usage: python scripts/fix-bad-cuts.py"""
import os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
KEYS = 'careers banknote haybale stageplay twill watertank workers wreath singer landscape fish gallery pyramid tank2 tasbih neem gede gethsemane tana'.split()
CROP = {'neem': (.52, .26, 1, .98), 'tasbih': (.2, .05, .8, .95)}       # neem: leaves out the phone clock and caption on the photo; tasbih: the beads, not the ground
MAXW = 700
for k in KEYS:
    src = os.path.join(R, 'art', 'sourced-pics', k + '.jpg'); src = src if os.path.exists(src) else src[:-3] + 'png'
    im = Image.open(src).convert('RGB')
    if k in CROP:
        a, b, c, d = CROP[k]; w, h = im.size; im = im.crop((int(a * w), int(b * h), int(c * w), int(d * h)))
    im.thumbnail((MAXW, MAXW), Image.LANCZOS)
    m = Image.new('L', (im.width * 2, im.height * 2), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], 44, fill=255); m = m.resize(im.size, Image.LANCZOS)
    im = im.convert('RGBA'); im.putalpha(m); im.save(os.path.join(R, 'art', 'web', 'cut', 'x_%s.png' % k), optimize=True)
print('restored', len(KEYS), 'pictures from their photos')
