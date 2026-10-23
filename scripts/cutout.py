"""Prepare generated art for the web app.
characters/props: remove the plain white background (flood fill from the border only, so white clothes stay), crop, resize.
scenes: resize and save as JPEG.
Reads art/{characters,icons,scenes}; writes art/web/ (served by the app)."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ART, WEB = os.path.join(ROOT, 'art'), os.path.join(ROOT, 'art', 'web')
SENT = (255, 0, 255)


def holes_mask(im, bgmask, limit, ymin=0):
    """Enclosed near-white regions (gaps between arm and body, ladder frame) -> background. limit=None removes all of them."""
    w, h = im.size; px = im.tobytes(); white = bytearray(w * h)
    for i in range(w * h):
        if px[3*i] >= 244 and px[3*i+1] >= 244 and px[3*i+2] >= 244 and bgmask[i] == 0: white[i] = 1
    seen = bytearray(w * h); out = bytearray(bgmask)
    for st in range(w * h):
        if not white[st] or seen[st]: continue
        comp = [st]; seen[st] = 1; k = 0
        while k < len(comp):
            c = comp[k]; k += 1; x, y = c % w, c // w
            for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if 0 <= nx < w and 0 <= ny < h:
                    n = ny * w + nx
                    if white[n] and not seen[n]: seen[n] = 1; comp.append(n)
        cy = sum(c // w for c in comp) / len(comp)
        if cy >= ymin and (limit is None or len(comp) < limit):  # ymin keeps eye whites in the head
            for c in comp: out[c] = 255
    return out


def cutout(src, dst, max_h, hole_limit=9000):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    work = im.copy()
    for pt in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1)]:
        if work.getpixel(pt) != SENT:
            ImageDraw.floodfill(work, pt, SENT, thresh=48)
    # alpha: 0 where flood-filled
    r, g, b = work.split()
    bg = ImageChops.multiply(ImageChops.multiply(r.point(lambda v: 255 if v == 255 else 0), g.point(lambda v: 255 if v == 0 else 0)), b.point(lambda v: 255 if v == 255 else 0))
    bb = ImageChops.invert(bg).getbbox(); ymin = bb[1] + 0.30 * (bb[3] - bb[1]) if bb and hole_limit else 0
    bgm = bytearray(bg.tobytes()); bgm = holes_mask(im, bgm, hole_limit, ymin)
    bg = Image.frombytes('L', (w, h), bytes(bgm))
    alpha = ImageChops.invert(bg)
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))  # eat the white fringe, soften edge
    out = im.convert('RGBA'); out.putalpha(alpha)
    box = alpha.point(lambda v: 255 if v > 24 else 0).getbbox()
    pad = 6
    out = out.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(w, box[2] + pad), min(h, box[3] + pad)))
    if out.height > max_h:
        out = out.resize((round(out.width * max_h / out.height), max_h), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    out.save(dst, optimize=True)
    return out.size


def scene(src, dst, width=1400):
    im = Image.open(src).convert('RGB')
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, quality=88, optimize=True)
    return im.size


for name in sorted(os.listdir(os.path.join(ART, 'characters'))):
    if name.endswith('.png'):
        print('character', name, cutout(os.path.join(ART, 'characters', name), os.path.join(WEB, 'characters', name), 760, 0 if name in ('amani.png', 'owl.png') else 9000))  # white shirt/eyes must stay
icons = os.path.join(ART, 'icons')
for name in sorted(os.listdir(icons)) if os.path.isdir(icons) else []:
    if name.endswith('.png'):
        print('prop', name, cutout(os.path.join(icons, name), os.path.join(WEB, 'props', name), 520, None))
for name in sorted(os.listdir(os.path.join(ART, 'scenes'))):
    if name.endswith('.png'):
        print('scene', name, scene(os.path.join(ART, 'scenes', name), os.path.join(WEB, 'scenes', name.replace('.png', '.jpg'))))
