"""Turns the downloaded background photos (art/sourced-bg, listed in art/photo-map.json) into web backgrounds:
cover-cropped to the app frame, lightly colour-graded to the Jifunze purple/amber palette. Writes art/web/photos/bg-<key>.jpg and art/web/photos/index.json (credit text per key)."""
import json, os
from PIL import Image, ImageEnhance, ImageOps
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
M = json.load(open(os.path.join(R, 'art', 'photo-map.json'), encoding='utf-8'))
L = {e['file']: e for e in json.load(open(os.path.join(R, 'art', 'licence-log.json'), encoding='utf-8-sig'))}
OUT = os.path.join(R, 'art', 'web', 'photos'); os.makedirs(OUT, exist_ok=True)
W, H = 1014, 560; PURPLE, AMBER, CREAM = (36, 17, 61), (232, 164, 43), (255, 244, 222); idx = {}
for key, e in M.items():
    src = os.path.join(R, e['file'])
    if not os.path.exists(src): continue
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); l, t = (im.width - W) // 2, int((im.height - H) * 0.45); im = im.crop((l, t, l + W, t + H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.92)).enhance(1.06)
    duo = ImageOps.colorize(ImageOps.grayscale(im), black=PURPLE, white=CREAM, mid=AMBER); im = Image.blend(im, duo, 0.14)
    im.save(os.path.join(OUT, f'bg-{key}.jpg'), quality=80, optimize=True)
    lg = L.get(e['file'], {}); au = (lg.get('author') or 'Unknown').split('\n')[0][:48]; idx[key] = f"Photo: {au}, {e.get('lic', '')} (Wikimedia Commons)"
json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8'), indent=0)
print(len(idx), 'backgrounds prepared')
