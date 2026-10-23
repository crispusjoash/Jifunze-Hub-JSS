"""Prepare sourced (free-licence) pictures for the app: copy SVGs, and give photos the ICT Learning look
(square crop, purple/amber colour grade, soft rounded frame) so they sit comfortably next to the cartoon art.
Reads art/sourced, writes art/web/sourced and art/web/photos. Originals are never modified."""
import os, shutil
from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC, WEB = os.path.join(ROOT, 'art', 'sourced'), os.path.join(ROOT, 'art', 'web')
os.makedirs(os.path.join(WEB, 'sourced'), exist_ok=True); os.makedirs(os.path.join(WEB, 'photos'), exist_ok=True)
for f in os.listdir(SRC):
    if f.lower().endswith('.svg'): shutil.copy2(os.path.join(SRC, f), os.path.join(WEB, 'sourced', f))

PURPLE, AMBER, CREAM = (36, 17, 61), (232, 164, 43), (255, 244, 222)

def grade(im, size=520, strength=0.38, radius=48):
    im = ImageOps.exif_transpose(im).convert('RGB'); s = min(im.size); l, t = (im.width - s) // 2, (im.height - s) // 2
    im = im.crop((l, t, l + s, t + s)).resize((size, size), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.85)).enhance(1.12)
    duo = ImageOps.colorize(ImageOps.grayscale(im), black=PURPLE, white=CREAM, mid=AMBER)  # purple -> amber -> cream tone map
    im = Image.blend(im, duo, strength)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius, fill=255)
    out = im.convert('RGBA'); out.putalpha(mask)
    border = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(border).rounded_rectangle([3, 3, size - 4, size - 4], radius - 3, outline=AMBER + (255,), width=6)
    return Image.alpha_composite(out, border)

for f in os.listdir(SRC):
    if f.lower().endswith(('.jpg', '.jpeg')):
        out = grade(Image.open(os.path.join(SRC, f)))
        name = {'Kerosene-lamp-01.JPG': 'kerosene-lamp.png'}.get(f, os.path.splitext(f)[0].lower() + '.png')
        out.save(os.path.join(WEB, 'photos', name), optimize=True); print('photo', f, '->', name)
print('prepared sourced images')
