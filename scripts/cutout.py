"""Prepare generated art for the web app (art/ -> art/web/).
characters (+ poses): remove the plain white background (flood fill from the border; small enclosed gaps below the neck too),
  then crop ALL images of one character to ONE shared box and scale, so the character never jumps or resizes between poses.
icons: remove all white (incl. enclosed holes), crop each, resize.
scenes: resize and save as JPEG."""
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


def to_rgba(src, hole_limit=9000):
    im = Image.open(src).convert('RGB'); w, h = im.size; work = im.copy()
    for pt in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1)]:
        if work.getpixel(pt) != SENT:
            ImageDraw.floodfill(work, pt, SENT, thresh=48)
    r, g, b = work.split()
    bg = ImageChops.multiply(ImageChops.multiply(r.point(lambda v: 255 if v == 255 else 0), g.point(lambda v: 255 if v == 0 else 0)), b.point(lambda v: 255 if v == 255 else 0))
    bb = ImageChops.invert(bg).getbbox(); ymin = bb[1] + 0.30 * (bb[3] - bb[1]) if bb and hole_limit else 0
    bgm = holes_mask(im, bytearray(bg.tobytes()), hole_limit, ymin)
    alpha = ImageChops.invert(Image.frombytes('L', (w, h), bytes(bgm)))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))  # eat the white fringe, soften edge
    out = im.convert('RGBA'); out.putalpha(alpha)
    return out


def bbox(im):
    return im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()


def save(im, dst, box, scale_h, pad=6, target=760):
    """Crop to box (+pad) and scale so that a box of height `scale_h` source px becomes 760 px high (same factor for a whole character)."""
    w, h = im.size
    box = (max(0, box[0] - pad), max(0, box[1] - pad), min(w, box[2] + pad), min(h, box[3] + pad))
    out = im.crop(box); f = min(1.0, target / (scale_h + 2 * pad))
    if f < 1: out = out.resize((round(out.width * f), round(out.height * f)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True); out.save(dst, optimize=True)
    return out.size


def union(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def scene(src, dst, width=1400):
    im = Image.open(src).convert('RGB'); im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True); im.save(dst, quality=88, optimize=True); return im.size


chars_dir, poses_dir = os.path.join(ART, 'characters'), os.path.join(ART, 'characters', 'poses')
for name in sorted(f for f in os.listdir(chars_dir) if f.endswith('.png')):
    key = name[:-4]; limit = 0 if key in ('amani', 'owl') else 9000  # white shirt / eyes must stay
    items = {key: to_rgba(os.path.join(chars_dir, name), limit)}
    if os.path.isdir(poses_dir):
        for pn in sorted(os.listdir(poses_dir)):
            if pn.startswith(key + '-') and pn.endswith('.png'): items[pn[:-4]] = to_rgba(os.path.join(poses_dir, pn), limit)
    box = union([bbox(i) for i in items.values()])
    for k, im in items.items(): print('character', k, save(im, os.path.join(WEB, 'characters', k + '.png'), box, box[3] - box[1]))
icons = os.path.join(ART, 'icons')
for name in sorted(os.listdir(icons)) if os.path.isdir(icons) else []:
    if name.endswith('.png'):
        im = to_rgba(os.path.join(icons, name), None); b = bbox(im); print('icon', name, save(im, os.path.join(WEB, 'icons', name), b, b[3] - b[1], target=320))
for name in sorted(os.listdir(os.path.join(ART, 'scenes'))):
    if name.endswith('.png'):
        print('scene', name, scene(os.path.join(ART, 'scenes', name), os.path.join(WEB, 'scenes', name.replace('.png', '.jpg'))))
