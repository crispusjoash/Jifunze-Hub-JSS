"""Diagrams for the right-hand panel of the maths Notes cards (light theme, bold, large; saved as art/web/cut/g<grade>c_<gen>_<hash>.png).
    spec(grade, module id, topic number, question, answer) -> (generator, args)   the diagram that fits that topic, drawn for the example's own numbers when they can be read
    make(spec, grade) -> image key (file is written once)"""
import os, re, json, math, hashlib
from PIL import Image, ImageDraw, ImageFont

CUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'art', 'web', 'cut')
W, H = 1000, 640
INK, BL, OR, GR, PK, PU, GY = (25, 25, 25), (20, 70, 190), (215, 95, 0), (10, 125, 45), (190, 20, 110), (100, 40, 190), (205, 210, 220)
M = '\u2212'
_f = {}
_SUPCH = {'ᵐ': 'm', 'ⁿ': 'n', '⁺': '+', '⁻': M, '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', 'ˣ': 'x', 'ⁱ': 'i'}
def F(sz):
    sz = int(sz)
    if sz not in _f: _f[sz] = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', sz)
    return _f[sz]

class Cv:
    def __init__(s): s.im = Image.new('RGB', (W, H), (255, 255, 255)); s.d = ImageDraw.Draw(s.im)
    def line(s, a, b, c=INK, w=7): s.d.line([tuple(a), tuple(b)], fill=c, width=w)
    def poly(s, pts, c=INK, w=7, fill=None, close=True):
        pts = [tuple(p) for p in pts]
        if fill: s.d.polygon(pts, fill=fill)
        s.d.line(pts + ([pts[0]] if close else []), fill=c, width=w, joint='curve')
    def dash(s, a, b, c=INK, w=5, n=18):
        for i in range(n):
            if i % 2 == 0: s.line((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n), c, w)
    def text(s, xy, t, sz=40, c=INK, anchor='mm'):
        if any(ch in _SUPCH for ch in t): return s._rich(xy, t, sz, c, anchor)
        s.d.text(xy, t, font=F(sz), fill=c, anchor=anchor)
    def _rich(s, xy, t, sz, c, anchor):
        # superscript characters (including + and the minus sign, which the font lacks) are drawn as small raised normal characters
        runs = []
        for ch in t:
            up = ch in _SUPCH; ch = _SUPCH.get(ch, ch)
            if runs and runs[-1][1] == up: runs[-1][0] += ch
            else: runs.append([ch, up])
        fonts = [(F(sz * 0.62) if up else F(sz)) for _, up in runs]
        widths = [s.d.textlength(r[0], font=f) for r, f in zip(runs, fonts)]; tot = sum(widths)
        x = xy[0] - (tot / 2 if anchor[0] == 'm' else tot if anchor[0] == 'r' else 0); base = xy[1] + sz * 0.34
        for (txt, up), f, w in zip(runs, fonts, widths):
            s.d.text((x, base - (sz * 0.40 if up else 0)), txt, font=f, fill=c, anchor='ls'); x += w
    def dot(s, p, c=INK, r=11): s.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
    def ring(s, p, c=INK, r=13, w=6): s.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=(255, 255, 255), outline=c, width=w)
    def arrow(s, a, b, c=INK, w=7, h=26):
        s.line(a, b, c, w); ang = math.atan2(b[1] - a[1], b[0] - a[0])
        s.d.polygon([b, (b[0] - h * math.cos(ang - .45), b[1] - h * math.sin(ang - .45)), (b[0] - h * math.cos(ang + .45), b[1] - h * math.sin(ang + .45))], fill=c)
    def arc(s, box, a0, a1, c=INK, w=7): s.d.arc(box, a0, a1, fill=c, width=w)
    def title(s, t, c=PU): s.text((W / 2, 46), t, 46, c)

def _fmt(v): return (M if v < 0 else '') + ('%g' % abs(v))

# ------------------------------------------------------------------ generators
def numberline(lo=-6, hi=6, jumps=(), points=(), rays=(), title=''):
    c = Cv(); n = hi - lo; step = 1 if n <= 24 else 2 if n <= 48 else 5 if n <= 120 else 10
    x0, x1, y = 70, W - 70, 400; sx = (x1 - x0) / n; X = lambda v: x0 + (v - lo) * sx
    if title: c.title(title)
    c.arrow((x0 - 30, y), (x1 + 30, y), INK, 8); c.line((x0 - 30, y), (x0 - 4, y), INK, 8)
    c.arrow((x0 + 30, y), (x0 - 30, y), INK, 8)
    v = lo
    while v <= hi + 1e-9:
        big = v == 0
        c.line((X(v), y - (22 if big else 14)), (X(v), y + (22 if big else 14)), INK, 6 if big else 4)
        c.text((X(v), y + 52), _fmt(v), 34 if n <= 16 else 28, PK if big else INK)
        v += step
    cols = [BL, OR, GR, PK, PU]
    for i, (a, b, lab) in enumerate(jumps):
        col = cols[i % 5]; up = (i % 2 == 0); h = 130 + 20 * (i % 3); m = (X(a) + X(b)) / 2; sgn = -1 if up else 1
        pts = [(X(a) + (X(b) - X(a)) * t / 24, y + sgn * (14 + h * math.sin(math.pi * t / 24))) for t in range(25)]
        c.d.line(pts, fill=col, width=8, joint='curve'); c.arrow(pts[-3], pts[-1], col, 8, 30)
        c.text((m, y + sgn * (h + 52)), lab, 36, col)
    for (a, lab) in points:
        c.dot((X(a), y), PK, 15); c.text((X(a), y - 64), lab, 36, PK)
    for (a, closed, d, lab) in rays:
        end = X(hi + 0.6) if d > 0 else X(lo - 0.6)
        c.line((X(a), y - 48), (end, y - 48), OR, 12); c.arrow((end - d * 30, y - 48), (end, y - 48), OR, 12, 30)
        (c.dot if closed else c.ring)((X(a), y - 48), OR, 17); c.text((X(a), y - 100), lab, 38, OR)
    return c.im

def grid(xr=(-6, 6), yr=(-6, 6), lines=(), pts=(), title=''):
    c = Cv(); gx0, gx1, gy0, gy1 = 120, 880, 70, 590
    if title: c.title(title)
    nx, ny = xr[1] - xr[0], yr[1] - yr[0]; sx, sy = (gx1 - gx0) / nx, (gy1 - gy0) / ny
    P = lambda x, y: (gx0 + (x - xr[0]) * sx, gy1 - (y - yr[0]) * sy)
    for i in range(nx + 1): c.line(P(xr[0] + i, yr[0]), P(xr[0] + i, yr[1]), GY, 2)
    for j in range(ny + 1): c.line(P(xr[0], yr[0] + j), P(xr[1], yr[0] + j), GY, 2)
    ox, oy = P(0, 0)
    c.arrow((gx0 - 20, oy), (gx1 + 30, oy), INK, 7); c.arrow((ox, gy1 + 20), (ox, gy0 - 25), INK, 7)
    st = max(1, nx // 12)
    for i in range(xr[0], xr[1] + 1, st):
        if i: c.text((P(i, 0)[0], oy + 28), _fmt(i), 24)
    for j in range(yr[0], yr[1] + 1, max(1, ny // 12)):
        if j: c.text((ox - 26, P(0, j)[1]), _fmt(j), 24)
    cols = [BL, OR, GR, PK]
    for i, (m, k, lab) in enumerate(lines):
        col = cols[i % 4]; xs = [xr[0], xr[1]]; pp = [P(x, m * x + k) for x in xs]
        c.d.line([(pp[0][0], max(gy0 - 10, min(gy1 + 10, pp[0][1]))) if False else pp[0], pp[1]], fill=col, width=8)
        c.text((P(xr[1] - 0.2, m * (xr[1] - 0.2) + k)[0] - 10, P(xr[1] - 0.2, m * (xr[1] - 0.2) + k)[1] - 34), lab, 34, col, 'rm')
    for (x, y, lab) in pts:
        c.dot(P(x, y), PK, 13); c.text((P(x, y)[0] + 20, P(x, y)[1] - 28), lab, 32, PK, 'lm')
    return c.im

def bars(labels=('A', 'B', 'C', 'D'), values=(4, 7, 3, 6), title='', unit=''):
    c = Cv(); x0, y0, x1, y1 = 130, 540, 930, 110; mx = max(values) * 1.15; n = len(values)
    if title: c.title(title)
    c.arrow((x0, y0), (x0, y1 - 20), INK, 7); c.arrow((x0, y0), (x1 + 20, y0), INK, 7)
    for t in range(0, int(math.ceil(mx)) + 1, max(1, int(mx // 6))):
        y = y0 - (y0 - y1) * t / mx; c.line((x0 - 10, y), (x0 + 10, y), INK, 4); c.text((x0 - 40, y), '%d' % t, 26)
    bw = (x1 - x0) / n * 0.6; cols = [BL, OR, GR, PK, PU]
    for i, (lab, v) in enumerate(zip(labels, values)):
        cx = x0 + (x1 - x0) * (i + 0.5) / n; top = y0 - (y0 - y1) * v / mx
        c.d.rectangle([cx - bw / 2, top, cx + bw / 2, y0], fill=cols[i % 5], outline=INK, width=4)
        c.text((cx, top - 24), ('%g' % v) + unit, 30); c.text((cx, y0 + 34), str(lab), 28)
    return c.im

def fractionbar(num=3, den=4, other=None, title=''):
    c = Cv()
    if title: c.title(title)
    rows = [(num, den)] + ([other] if other else [])
    for r, (a, b) in enumerate(rows):
        y = 190 + r * 190; w = 800 / b
        for i in range(b):
            c.d.rectangle([100 + i * w, y, 100 + (i + 1) * w, y + 120], fill=(BL if i < a else (235, 240, 250)), outline=INK, width=6)
        c.text((500, y + 165), '%d out of %d equal parts = %d/%d' % (a, b, a, b), 36, BL)
    return c.im

def ratiobar(parts=(2, 3), total='', labels=None, title=''):
    c = Cv(); tot = sum(parts); cols = [BL, OR, GR, PK, PU]
    if title: c.title(title)
    x = 80
    for i, p in enumerate(parts):
        w = 840 * p / tot; c.d.rectangle([x, 220, x + w, 340], fill=cols[i % 5], outline=INK, width=6)
        c.text((x + w / 2, 280), (labels[i] if labels else str(p)), 46, (255, 255, 255)); x += w
    c.line((80, 400), (920, 400), INK, 5); c.line((80, 385), (80, 415), INK, 5); c.line((920, 385), (920, 415), INK, 5)
    c.text((500, 450), 'whole = %s parts%s' % (tot, (' = ' + total) if total else ''), 40, INK)
    return c.im

def formula(title='', lines=(), note=''):
    c = Cv(); c.d.rounded_rectangle([60, 90, 940, 570], radius=34, fill=(246, 241, 255), outline=PU, width=8)
    c.text((500, 150), title, 44, PU); cols = [BL, OR, GR, PK, INK]
    y = 240
    for i, l in enumerate(lines):
        c.text((500, y), l, 46 if len(l) < 24 else 36, cols[i % 5]); y += 82
    if note: c.text((500, 535), note, 30, GY if False else (90, 90, 100))
    return c.im

def rect(w=8, h=5, unit='cm', title='', area=True):
    c = Cv(); sw = 560 * (w / max(w, h)) if w >= h else 560 * (w / h) * 1.0; sw = 560 * min(1, w / h) if w < h else 560; sh = sw * h / w if w >= h else 460
    sw, sh = (560, 560 * h / w) if w >= h else (460 * w / h, 460)
    x0, y0 = 500 - sw / 2, 320 - sh / 2
    if title: c.title(title)
    c.d.rectangle([x0, y0, x0 + sw, y0 + sh], fill=(225, 236, 255), outline=BL, width=8)
    c.text((500, y0 + sh + 44), '%g %s' % (w, unit), 40, OR); c.text((x0 - 20, y0 + sh / 2), '%g %s' % (h, unit), 40, OR, 'rm')
    if area: c.text((500, y0 + sh / 2), 'A = %g \u00d7 %g' % (w, h), 44, BL)
    return c.im

def triangle(b=8, h=5, unit='cm', title=''):
    c = Cv(); sw, sh = (620, 620 * h / b) if b >= h else (460 * b / h, 460)
    x0, y0 = 500 - sw / 2, 330 + sh / 2 - 30
    if title: c.title(title)
    pts = [(x0, y0), (x0 + sw, y0), (x0 + sw * .35, y0 - sh)]
    c.poly(pts, BL, 8, (225, 236, 255)); c.dash((x0 + sw * .35, y0 - sh), (x0 + sw * .35, y0), OR, 6)
    c.text((500, y0 + 46), 'base %g %s' % (b, unit), 38, OR); c.text((x0 + sw * .35 + 18, y0 - sh / 2), 'h = %g' % h, 36, OR, 'lm')
    c.text((500, 90 if not title else 100), 'Area = \u00bd \u00d7 base \u00d7 height', 38, BL)
    return c.im

def circle(r=7, unit='cm', title='', parts=True):
    c = Cv(); R = 200; cx, cy = 500, 340
    if title: c.title(title)
    c.d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(225, 236, 255), outline=BL, width=8)
    c.line((cx, cy), (cx + R * .8, cy - R * .6), OR, 7); c.dot((cx, cy), INK, 10)
    c.text((cx + R * .5, cy - R * .55 - 28), 'r = %g %s' % (r, unit), 34, OR)
    if parts:
        c.line((cx - R, cy + 60), (cx + R, cy + 60), PK, 6) if False else None
        c.text((cx, cy + R + 50), 'circumference = 2\u03c0r        area = \u03c0r\u00b2', 34, BL)
    return c.im

def cuboid(l=6, w=4, h=3, unit='cm', title='', labels=True):
    c = Cv(); s = 38; dx, dy = 130, 90; x0, y0 = 250, 250
    if title: c.title(title)
    L, Hh = l * s, h * s
    a = (x0, y0 + Hh); b = (x0 + L, y0 + Hh); cc = (x0 + L, y0); d = (x0, y0)
    off = lambda p: (p[0] + dx, p[1] - dy)
    c.poly([d, cc, off(cc), off(d)], BL, 7, (205, 222, 250)); c.poly([cc, b, off(b), off(cc)], BL, 7, (190, 210, 245)); c.poly([d, cc, b, a], BL, 7, (230, 240, 255))
    if labels:
        c.text(((a[0] + b[0]) / 2, a[1] + 40), '%g %s' % (l, unit), 36, OR); c.text((a[0] - 14, (a[1] + d[1]) / 2), '%g' % h, 36, OR, 'rm'); c.text((b[0] + dx / 2 + 40, b[1] - dy / 2 + 14), '%g' % w, 36, OR, 'lm')
    return c.im

def cylinder(r=3, h=8, unit='cm', title=''):
    c = Cv(); x0, x1, yt, yb = 330, 670, 170, 470
    if title: c.title(title)
    c.d.rectangle([x0, yt, x1, yb], fill=(225, 236, 255)); c.line((x0, yt), (x0, yb), BL, 8); c.line((x1, yt), (x1, yb), BL, 8)
    c.d.ellipse([x0, yb - 55, x1, yb + 55], fill=(225, 236, 255), outline=BL, width=8); c.d.rectangle([x0 + 5, yt, x1 - 5, yb - 4], fill=(225, 236, 255))
    c.d.ellipse([x0, yt - 55, x1, yt + 55], fill=(205, 222, 250), outline=BL, width=8); c.line((x0, yt), (x0, yb), BL, 8); c.line((x1, yt), (x1, yb), BL, 8)
    c.line((500, yt), (x1, yt), OR, 6); c.text((585, yt - 30), 'r = %g' % r, 34, OR); c.text((x1 + 30, (yt + yb) / 2), 'h = %g %s' % (h, unit), 34, OR, 'lm')
    return c.im

def cone(r=3, h=4, l=5, unit='cm', title=''):
    c = Cv()
    if title: c.title(title)
    c.poly([(330, 460), (670, 460), (500, 130)], BL, 8, (225, 236, 255)); c.d.ellipse([330, 420, 670, 500], outline=BL, width=8)
    c.dash((500, 130), (500, 460), OR, 6); c.line((500, 460), (670, 460), OR, 6)
    c.text((585, 500), 'r = %g' % r, 34, OR); c.text((470, 300), 'h = %g' % h, 34, OR, 'rm'); c.text((630, 270), 'l = %g' % l, 34, PK, 'lm')
    return c.im

def sphere(r=7, unit='cm', title=''):
    c = Cv(); cx, cy, R = 500, 340, 210
    if title: c.title(title)
    c.d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(225, 236, 255), outline=BL, width=8)
    c.d.arc([cx - R, cy - 60, cx + R, cy + 60], 0, 180, fill=BL, width=5); c.dash((cx - R, cy), (cx + R, cy), BL, 4, 24)
    c.line((cx, cy), (cx + R, cy), OR, 7); c.dot((cx, cy), INK, 9); c.text((cx + R / 2, cy - 34), 'r = %g %s' % (r, unit), 34, OR)
    return c.im

def pyramid(base=6, l=5, unit='cm', title=''):
    c = Cv()
    if title: c.title(title)
    a, b, cc, d, apex = (300, 450), (620, 450), (720, 380), (400, 380), (510, 130)
    c.poly([a, b, cc, d], BL, 7, (235, 242, 255)); c.poly([a, b, apex], BL, 7, (205, 222, 250)); c.poly([b, cc, apex], BL, 7, (190, 210, 245)); c.line(d, apex, BL, 5)
    c.text((460, 490), '%g %s' % (base, unit), 34, OR); c.text((640, 260), 'slant', 32, PK, 'lm')
    return c.im

def righttri(theta='\u03b8', opp='opposite', adj='adjacent', hyp='hypotenuse', title='', vals=None):
    c = Cv(); A, B, C = (170, 500), (800, 500), (800, 160)
    if title: c.title(title)
    c.poly([A, B, C], BL, 8, (225, 236, 255)); c.poly([(B[0] - 40, B[1]), (B[0] - 40, B[1] - 40), (B[0], B[1] - 40)], INK, 5, None, False)
    c.arc([A[0] - 70, A[1] - 70, A[0] + 70, A[1] + 70], -28, 0, PK, 7); c.text((A[0] + 100, A[1] - 22), theta, 40, PK)
    v = vals or {}
    c.text((820, 330), v.get('opp', opp), 34, GR, 'lm'); c.text((485, 548), v.get('adj', adj), 34, OR); c.text((430, 290), v.get('hyp', hyp), 34, PU, 'rm')
    return c.im

def compass(bearing=60, dist='', title='', frm='A', to='B'):
    c = Cv(); cx, cy, R = 500, 360, 230
    if title: c.title(title)
    c.d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GY, width=5)
    c.arrow((cx, cy), (cx, cy - R - 40), INK, 7); c.text((cx, cy - R - 76), 'N', 42, INK)
    a = math.radians(bearing); p = (cx + R * math.sin(a), cy - R * math.cos(a))
    c.arrow((cx, cy), p, OR, 9, 32); c.arc([cx - 110, cy - 110, cx + 110, cy + 110], -90, bearing - 90, PK, 8)
    c.dot((cx, cy), INK, 12); c.text((cx - 24, cy + 30), frm, 36, INK, 'rm'); c.text((p[0] + 24 * math.sin(a) + 14, p[1] - 24 * math.cos(a)), to, 36, OR)
    c.text((cx + 140 * math.sin(a / 2) + 40, cy - 140 * math.cos(a / 2) - 14), '%03d\u00b0' % bearing, 38, PK)
    if dist: c.text((cx, cy + R + 56), dist, 34, BL)
    return c.im

def probscale(title='', mark=None, lab=''):
    c = Cv(); x0, x1, y = 90, 910, 360
    if title: c.title(title)
    c.line((x0, y), (x1, y), INK, 8)
    for v, t in [(0, '0\nimpossible'), (.25, '\u00bc\nunlikely'), (.5, '\u00bd\neven chance'), (.75, '\u00be\nlikely'), (1, '1\ncertain')]:
        x = x0 + (x1 - x0) * v; c.line((x, y - 22), (x, y + 22), INK, 6); a, b = t.split('\n'); c.text((x, y + 56), a, 40, BL); c.text((x, y + 104), b, 27, (90, 90, 100))
    if mark is not None:
        x = x0 + (x1 - x0) * mark; c.arrow((x, y - 130), (x, y - 26), PK, 9, 30); c.text((x, y - 160), lab or ('P = %g' % mark), 38, PK)
    return c.im

def matrix(rows=((1, 2), (3, 4)), title='', label='', hl=None):
    c = Cv(); n, m = len(rows), len(rows[0]); cw, ch = 130, 100; w, h = m * cw, n * ch; x0, y0 = 500 - w / 2, 330 - h / 2
    if title: c.title(title)
    for xx, sg in ((x0 - 28, 1), (x0 + w + 28, -1)):
        c.line((xx, y0 - 12), (xx, y0 + h + 12), INK, 8); c.line((xx, y0 - 12), (xx + sg * 24, y0 - 12), INK, 8); c.line((xx, y0 + h + 12), (xx + sg * 24, y0 + h + 12), INK, 8)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            if hl == (i, j): c.d.rounded_rectangle([x0 + j * cw + 8, y0 + i * ch + 8, x0 + (j + 1) * cw - 8, y0 + (i + 1) * ch - 8], 16, fill=(255, 235, 205), outline=OR, width=5)
            c.text((x0 + (j + .5) * cw, y0 + (i + .5) * ch), str(v), 50, BL)
    c.text((500, y0 + h + 90), label or 'order %d \u00d7 %d (rows \u00d7 columns)' % (n, m), 38, PK)
    return c.im

def balance(left='x + 3', right='7', title='Keep both sides equal'):
    c = Cv()
    if title: c.title(title)
    c.line((500, 230), (500, 520), INK, 10); c.line((300, 520), (700, 520), INK, 12); c.line((160, 260), (840, 260), OR, 12); c.dot((500, 260), OR, 16)
    for x, t in ((230, left), (770, right)):
        c.line((x, 260), (x - 80, 380), INK, 5); c.line((x, 260), (x + 80, 380), INK, 5); c.d.rounded_rectangle([x - 110, 380, x + 110, 440], 20, fill=(225, 236, 255), outline=BL, width=7); c.text((x, 412), t, 44, BL)
    return c.im

def table(cols=('x', 'y'), rows=((1, 2), (2, 4)), title=''):
    c = Cv(); n = len(cols); cw = min(220, 840 // n); x0 = 500 - n * cw / 2; y0 = 130
    if title: c.title(title)
    for j, h in enumerate(cols): c.d.rectangle([x0 + j * cw, y0, x0 + (j + 1) * cw, y0 + 80], fill=PU, outline=INK, width=4); c.text((x0 + (j + .5) * cw, y0 + 40), str(h), 36, (255, 255, 255))
    for i, r in enumerate(rows):
        for j, v in enumerate(r): c.d.rectangle([x0 + j * cw, y0 + 80 + i * 70, x0 + (j + 1) * cw, y0 + 150 + i * 70], fill=(246, 241, 255) if i % 2 == 0 else (255, 255, 255), outline=INK, width=3); c.text((x0 + (j + .5) * cw, y0 + 115 + i * 70), str(v), 34, INK)
    return c.im

def clock(h=3, m=0, title=''):
    c = Cv(); cx, cy, R = 500, 340, 230
    if title: c.title(title)
    c.d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(246, 241, 255), outline=PU, width=10)
    for i in range(12):
        a = math.radians(i * 30); c.line((cx + (R - 30) * math.sin(a), cy - (R - 30) * math.cos(a)), (cx + (R - 6) * math.sin(a), cy - (R - 6) * math.cos(a)), INK, 6)
        c.text((cx + (R - 62) * math.sin(a), cy - (R - 62) * math.cos(a)), str(i or 12), 36)
    ha = math.radians(((h % 12) + m / 60) * 30); ma = math.radians(m * 6)
    c.line((cx, cy), (cx + 120 * math.sin(ha), cy - 120 * math.cos(ha)), BL, 14); c.line((cx, cy), (cx + 180 * math.sin(ma), cy - 180 * math.cos(ma)), OR, 9); c.dot((cx, cy), INK, 14)
    return c.im

def worldstrip(title='Every 15\u00b0 of longitude is 1 hour'):
    c = Cv(); c.title(title)
    for i, lon in enumerate(range(-90, 91, 30)):
        x = 80 + i * 120; c.d.rectangle([x, 230, x + 120, 400], fill=(225, 236, 255) if i % 2 == 0 else (205, 222, 250), outline=INK, width=4)
        c.text((x, 440), '%d\u00b0%s' % (abs(lon), 'E' if lon > 0 else 'W' if lon < 0 else ''), 30, BL); c.text((x + 60, 315), '%+d h' % (lon // 15), 34, OR)
    c.text((500, 540), 'east is ahead of Greenwich, west is behind', 34, PU)
    return c.im

def dtgraph(points=((0, 0), (2, 100), (3, 100), (5, 0)), xl='time (h)', yl='distance (km)', title=''):
    c = Cv(); x0, y0, x1, y1 = 150, 530, 900, 100; mx = max(p[0] for p in points) * 1.1; my = max(p[1] for p in points) * 1.15 or 1
    if title: c.title(title)
    c.arrow((x0, y0), (x0, y1 - 20), INK, 7); c.arrow((x0, y0), (x1 + 20, y0), INK, 7)
    P = lambda x, y: (x0 + (x1 - x0) * x / mx, y0 - (y0 - y1) * y / my)
    for i in range(len(points) - 1): c.line(P(*points[i]), P(*points[i + 1]), BL, 9)
    for p in points: c.dot(P(*p), PK, 11)
    c.text((520, y0 + 56), xl, 32, INK); c.text((x0 + 10, y1 - 44), yl, 30, INK, 'lm')
    return c.im

def freqtable(labels, freq, title=''):
    return bars(labels, freq, title)


def polygon(n=6, side=6, unit='cm', title=''):
    c = Cv(); cx, cy, R = 500, 350, 215
    if title: c.title(title)
    pts = [(cx + R * math.sin(2 * math.pi * i / n), cy - R * math.cos(2 * math.pi * i / n)) for i in range(n)]
    c.poly(pts, BL, 8, (225, 236, 255))
    for p_ in pts: c.line((cx, cy), p_, GY, 4)
    c.dot((cx, cy), INK, 9); mid = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
    c.line((cx, cy), mid, OR, 7); c.text((mid[0] + 20, mid[1] - 30), 'side %g %s' % (side, unit), 32, OR, 'lm'); c.text((cx - 10, cy + 60), '%d equal triangles' % n, 32, PU)
    return c.im

def sector(r=6, theta=60, title=''):
    c = Cv(); cx, cy, R = 380, 420, 250
    if title: c.title(title)
    c.d.pieslice([cx - R, cy - R, cx + R, cy + R], -theta, 0, fill=(255, 225, 190), outline=OR, width=8)
    a = math.radians(theta); p1 = (cx + R, cy); p2 = (cx + R * math.cos(a), cy - R * math.sin(a))
    c.poly([(cx, cy), p1, p2], BL, 6, None); c.dot((cx, cy), INK, 9)
    c.text((cx + 90, cy - 30), '%d°' % theta, 36, PK); c.text((cx + R / 2, cy + 44), 'r = %g' % r, 34, OR)
    c.text((760, 300), 'sector', 36, OR); c.text((760, 360), 'triangle', 36, BL); c.text((760, 420), 'segment = sector − triangle', 30, PU, 'mm')
    return c.im

def trio(top='M', left='D', right='V', title='Cover the one you want'):
    c = Cv(); c.title(title); c.poly([(500, 130), (230, 540), (770, 540)], PU, 8, (246, 241, 255)); c.line((300, 400), (700, 400), PU, 6); c.line((500, 400), (500, 540), PU, 6)
    c.text((500, 300), top, 90, BL); c.text((380, 475), left, 90, OR); c.text((620, 475), right, 90, GR)
    return c.im

def simtri(k=2, title='Similar shapes: same angles, sides in the same ratio'):
    c = Cv(); c.title(title); c.poly([(90, 520), (330, 520), (200, 340)], BL, 8, (225, 236, 255)); c.poly([(430, 520), (910, 520), (650, 160)], OR, 8, (255, 232, 205))
    c.text((210, 565), 'a', 36, BL); c.text((670, 565), 'ka', 36, OR); c.text((500, 150), 'scale factor k = %g' % k, 38, PU, 'mm')
    return c.im

GEN = dict(polygon=polygon, sector=sector, trio=trio, simtri=simtri, numberline=numberline, grid=grid, bars=bars, fractionbar=fractionbar, ratiobar=ratiobar, formula=formula, rect=rect, triangle=triangle, circle=circle, cuboid=cuboid, cylinder=cylinder,
           cone=cone, sphere=sphere, pyramid=pyramid, righttri=righttri, compass=compass, probscale=probscale, matrix=matrix, balance=balance, table=table, clock=clock, worldstrip=worldstrip, dtgraph=dtgraph)

def make(spec, grade=9):
    gen, args = spec; key = 'g%dc_%s_%s' % (grade, gen, hashlib.md5(json.dumps([gen, args], sort_keys=True, default=list).encode()).hexdigest()[:8])
    path = os.path.join(CUT, key + '.png')
    if not os.path.exists(path):
        im = GEN[gen](**args); bb = Image.eval(im.convert('L'), lambda v: 255 - v).getbbox()
        if bb: pad = 24; im = im.crop((max(0, bb[0] - pad), max(0, bb[1] - pad), min(W, bb[2] + pad), min(H, bb[3] + pad)))
        im.save(path, optimize=True)
    return key

# ------------------------------------------------------------------ which diagram fits which topic
def _num(s): return float(s.replace(M, '-').replace('\u2212', '-'))
_NUM = r'[\u2212-]?\d+(?:\.\d+)?'

def _jumps(text):
    """a + b, a - b, a + (-b) ... read from the example: (start, [(from, to, label)], lo, hi)"""
    m = re.search(r'(%s)\s*([+\u2212-])\s*\(?\s*(%s)\)?' % (_NUM, _NUM), text.replace('\u2212', '-'))
    if not m: return None
    a, op, b = _num(m.group(1)), m.group(2), _num(m.group(3))
    d = b if op == '+' else -b; lo, hi = int(min(a, a + d, 0) - 2), int(max(a, a + d, 0) + 2)
    lab = ('%s%g' % ('+' if d >= 0 else M, abs(d)))
    return dict(lo=lo, hi=hi, jumps=[(a, a + d, lab)], points=[(a, _fmt(a))])

def _ineq(text):
    t = text.replace('\u2212', '-'); m = re.search(r'x\s*([<>\u2264\u2265])\s*(-?\d+(?:\.\d+)?)', t)
    if not m: return None
    op, v = m.group(1), float(m.group(2)); d = 1 if op in '>\u2265' else -1; closed = op in '\u2264\u2265'
    return dict(lo=int(v) - 6, hi=int(v) + 6, rays=[(v, closed, d, 'x %s %g' % (op, v))])

def _line(text):
    t = text.replace('\u2212', '-').replace(' ', ''); m = re.search(r'y=(-?\d*\.?\d*)x([+-]\d+\.?\d*)?', t)
    if not m: return None
    ms = m.group(1); mm = -1.0 if ms == '-' else 1.0 if ms in ('', '+') else float(ms); cc = float(m.group(2) or 0)
    return dict(xr=(-5, 5), yr=(-6, 8) if abs(mm) <= 2 else (-8, 8), lines=[(mm, cc, 'y = %sx %s %g' % ('' if mm == 1 else ('-' if mm == -1 else '%g' % mm), '+' if cc >= 0 else '-', abs(cc)))])

FORM = {
    ('1-2', 1): ('formula', dict(title='Cubes', lines=['n\u00b3 = n \u00d7 n \u00d7 n', '2\u00b3 = 2 \u00d7 2 \u00d7 2 = 8', '(\u22123)\u00b3 = \u221227'], note='the sign of a cube is the sign of the number')),
    ('1-2', 3): ('formula', dict(title='Cube roots by factors', lines=['216 = 2\u00d72\u00d72 \u00d7 3\u00d73\u00d73', 'group the factors in threes', '\u221b216 = 2 \u00d7 3 = 6'])),
    ('1-3', 1): ('formula', dict(title='Index form', lines=['8 = 2 \u00d7 2 \u00d7 2 = 2\u00b3', 'base 2, index 3', 'a\u1d50 means a multiplied m times'])),
    ('1-3', 2): ('formula', dict(title='Laws of indices', lines=['a\u1d50 \u00d7 a\u207f = a\u1d50\u207a\u207f', 'a\u1d50 \u00f7 a\u207f = a\u1d50\u207b\u207f', '(a\u1d50)\u207f = a\u1d50\u207f', 'a\u2070 = 1'])),
    ('1-3', 3): ('formula', dict(title='Laws of indices', lines=['a\u1d50 \u00d7 a\u207f = a\u1d50\u207a\u207f', 'a\u1d50 \u00f7 a\u207f = a\u1d50\u207b\u207f', '(a\u1d50)\u207f = a\u1d50\u207f'])),
    ('1-3', 4): ('formula', dict(title='Common logarithms', lines=['10\u00b3 = 1 000  \u2192  log 1 000 = 3', '10\u00b2 = 100  \u2192  log 100 = 2', '10\u2070 = 1  \u2192  log 1 = 0'])),
    ('2-1', 6): ('formula', dict(title='Multiplying matrices', lines=['row \u00d7 column', 'multiply along the row', 'and down the column, then add'])),
    ('2-1', 7): ('formula', dict(title='Determinant and inverse', lines=['det (a b ; c d) = ad \u2212 bc', 'swap a and d', 'change the signs of b and c', 'divide by the determinant'])),
    ('3-1', 1): ('formula', dict(title='Regular polygons', lines=['split into equal triangles', 'area of one = \u00bd \u00d7 base \u00d7 height', 'multiply by the number of sides'])),
    ('3-1', 4): ('formula', dict(title='Sector and segment', lines=['sector = \u03b8/360 \u00d7 \u03c0r\u00b2', 'segment = sector \u2212 triangle', 'triangle = \u00bd r\u00b2 sin \u03b8'])),
    ('3-3', 3): ('formula', dict(title='Density', lines=['density = mass \u00f7 volume', 'mass = density \u00d7 volume', 'volume = mass \u00f7 density'], note='g/cm\u00b3  or  kg/m\u00b3')),
    ('3-4', 1): ('formula', dict(title='Speed, distance, time', lines=['speed = distance \u00f7 time', 'distance = speed \u00d7 time', 'time = distance \u00f7 speed', '1 m/s = 3.6 km/h'])),
    ('3-4', 4): ('formula', dict(title='Acceleration', lines=['a = (v \u2212 u) \u00f7 t', 'u = starting speed', 'v = final speed', 'unit: m/s\u00b2'])),
    ('3-5', 7): ('formula', dict(title='Interest', lines=['simple: I = P \u00d7 R \u00d7 T \u00f7 100', 'compound: A = P(1 + R/100)\u207f', 'interest = A \u2212 P'])),
    ('3-5', 6): ('formula', dict(title='Profit, loss, discount', lines=['profit = selling \u2212 buying', '% profit = profit \u00f7 buying \u00d7 100', 'discount = marked \u2212 selling', 'commission = rate \u00d7 sales'])),
    ('3-5', 5): ('formula', dict(title='Value added tax (VAT)', lines=['VAT = 16% of the price', 'price with VAT = 116%', 'price without VAT = \u00f7 1.16'])),
    ('3-6', 3): ('formula', dict(title='Percentage error', lines=['error = |estimate \u2212 actual|', '% error = error \u00f7 actual \u00d7 100'])),
    ('4-3', 5): ('formula', dict(title='Scale factors', lines=['linear scale factor k = new \u00f7 old', 'area scale factor = k\u00b2', 'volume scale factor = k\u00b3'])),
    ('4-4', 2): ('righttri', dict(title='SOH  CAH  TOA', vals=dict(opp='sin \u03b8 = opp \u00f7 hyp', adj='cos = adj \u00f7 hyp', hyp='tan = opp \u00f7 adj'))),
    ('5-1', 4): ('formula', dict(title='Mean of grouped data', lines=['midpoint of each class', 'f \u00d7 midpoint = fx', 'mean = \u03a3fx \u00f7 \u03a3f'])),
    ('5-1', 5): ('formula', dict(title='Median of grouped data', lines=['n \u00f7 2 = position', 'cumulative frequency', 'median class = first total \u2265 n \u00f7 2'])),
    ('5-2', 1): ('formula', dict(title='Probability', lines=['P(event) = favourable \u00f7 total', 'die: P(4) = 1/6', 'coin: P(head) = 1/2'])),
}


FORM.update({
    ('1-2', 1): ('cuboid', dict(l=3, w=3, h=3, title='A cube: 3³ = 27 small cubes')),
    ('1-2', 5): ('cuboid', dict(l=3, w=3, h=3, title='A cube: all edges equal')),
    ('3-1', 1): ('polygon', dict(n=6, side=6, title='Regular hexagon: 6 equal triangles')),
    ('3-1', 4): ('sector', dict(r=6, theta=60, title='Sector = θ/360 × πr²')),
    ('3-3', 3): ('trio', dict(top='M', left='D', right='V', title='Density = mass ÷ volume')),
    ('3-3', 4): ('trio', dict(top='M', left='D', right='V', title='Density triangle')),
    ('3-4', 1): ('trio', dict(top='D', left='S', right='T', title='Speed = distance ÷ time')),
    ('3-5', 9): ('table', dict(cols=['item', 'price (Ksh)'], rows=[['bread', '60'], ['milk', '55'], ['sugar', '170']], title='Prices and budgets')),
    ('4-3', 5): ('simtri', dict(k=2)),
})

def spec(grade, mid, t, q='', ans='', name=''):
    """the diagram for one worked example (or, with q='', for the topic)"""
    txt = q + ' ' + ans
    if grade == 9:
        if mid == '1-1': j = _jumps(q) or _jumps(ans); return ('numberline', j) if j else ('numberline', dict(lo=-8, hi=8, points=[(-3, M + '3'), (4, '4')]))
        if mid == '2-3':
            r = _ineq(ans) or _ineq(q); return ('numberline', r) if r else ('numberline', dict(lo=-6, hi=6, rays=[(2, False, 1, 'x > 2')]))
        if mid == '2-2' or (mid == '4-1' and t in (2, 4, 5, 6, 7, 8, 9, 10)):
            l = _line(ans) or _line(q); return ('grid', l) if l else ('grid', dict(xr=(-5, 5), yr=(-5, 7), lines=[(2, 1, 'y = 2x + 1')]))
        if mid == '4-1' and t == 11: return ('grid', dict(xr=(-4, 4), yr=(-1, 10), pts=[(x, x * x, '') for x in range(-3, 4)]))
        if mid == '4-1': return ('grid', dict(xr=(-5, 5), yr=(-5, 5), pts=[(2, 3, 'A(2, 3)'), (-3, 1, 'B(' + M + '3, 1)')]))
        if mid == '1-4': return ('ratiobar', dict(parts=[2, 3], labels=['2 parts', '3 parts'], title='Sharing in a ratio'))
        if mid == '2-1' and t <= 3: return ('matrix', dict(rows=[[2, 5, 8], [1, 4, 9]], hl=(0, 2) if t == 3 else None))
        if mid == '2-1': return ('matrix', dict(rows=[[3, 2], [1, 4]], label='2 \u00d7 2 matrix'))
        if mid == '3-1' and t in (2, 3): return ('cuboid', dict(l=6, w=4, h=3, title='Surface area: add the areas of all faces'))
        if mid == '3-1' and t == 5: return ('cone', dict(r=3, h=4, l=5, title='Cone: \u03c0r\u00b2 + \u03c0rl'))
        if mid == '3-1' and t == 6: return ('sphere', dict(title='Sphere: 4\u03c0r\u00b2'))
        if mid == '3-1' and t == 7: return ('grid', dict(xr=(0, 8), yr=(0, 6), pts=[(0, 0, ''), (2, 3, ''), (5, 4, ''), (8, 0, '')], title='Irregular shape: use strips'))
        if mid == '3-2' and t == 1: return ('cuboid', dict(l=6, w=4, h=3, title='Prism: area of end \u00d7 length'))
        if mid == '3-2' and t == 2: return ('pyramid', dict(title='Pyramid: \u2153 \u00d7 base area \u00d7 height'))
        if mid == '3-2' and t in (3, 4): return ('cone', dict(r=3, h=4, l=5, title='Cone: \u2153\u03c0r\u00b2h'))
        if mid == '3-2' and t == 5: return ('sphere', dict(title='Sphere: 4/3 \u03c0r\u00b3'))
        if mid == '3-3' and t in (1, 2): return ('formula', dict(title='Mass and weight', lines=['1 kg = 1 000 g', '1 tonne = 1 000 kg', 'weight = mass \u00d7 10 (N)']))
        if mid == '3-4' and t in (5,): return ('dtgraph', dict(title='Distance-time graph: gradient = speed'))
        if mid == '3-4' and t == 6: return ('dtgraph', dict(points=[(0, 0), (5, 20), (15, 20), (20, 0)], xl='time (s)', yl='speed (m/s)', title='Velocity-time: area = distance'))
        if mid == '3-4' and t in (8, 9, 10): return ('worldstrip', dict())
        if mid == '3-4' and t == 7: return ('numberline', dict(lo=0, hi=300, jumps=[(0, 240, 'one car'), (300, 60, 'other car')], title='Moving towards each other'))
        if mid == '3-4' and t in (2, 3): return ('dtgraph', dict(points=[(0, 0), (1, 60), (3, 150)], title='Total distance \u00f7 total time'))
        if mid == '3-5' and t == 9: return ('table', dict(cols=['item', 'price (Ksh)'], rows=[['bread', '60'], ['milk', '55'], ['sugar', '170']], title='Prices and budgets'))
        if mid == '3-5' and t in (2, 3, 4): return ('table', dict(cols=['currency', 'in Ksh'], rows=[['1 US dollar', '130'], ['1 pound', '165'], ['1 euro', '140']], title='Exchange rates'))
        if mid == '3-6': return ('numberline', dict(lo=0, hi=10, points=[(4.6, '4.6'), (5.0, '5')], title='Rounding and errors'))
        if mid == '4-2' and t in (1, 2, 3, 4, 5, 6):
            mb = re.search(r'(\d{3})\s*\u00b0', txt); return ('compass', dict(bearing=int(mb.group(1)) if mb else 60, dist='bearing = angle clockwise from north', title='True bearings'))
        if mid == '4-2' and t in (7, 8, 9, 10): return ('righttri', dict(theta='\u03b8', opp='height', adj='distance along the ground', hyp='line of sight', title='Elevation and depression'))
        if mid == '4-2': return ('rect', dict(w=8, h=5, unit='cm', title='Scale drawing: 1 cm : 5 m'))
        if mid == '4-3': return ('triangle', dict(b=6, h=4, title='Similar shapes: same shape, different size'))
        if mid == '4-4': return ('righttri', dict(title='Right-angled triangle', vals=dict(opp='opposite', adj='adjacent', hyp='hypotenuse')))
        if mid == '5-1': return ('bars', dict(labels=['10-19', '20-29', '30-39', '40-49'], values=[4, 9, 7, 3], title='Grouped frequency'))
        if mid == '5-2': return ('probscale', dict(mark=.5, lab='P = 1/2', title='Probability scale'))
    else:
        if mid == '1-1': j = _jumps(q) or _jumps(ans); return ('numberline', j) if j else ('numberline', dict(lo=-8, hi=8, points=[(-3, M + '3'), (4, '4')]))
        if mid == '1-2': return ('fractionbar', dict(num=3, den=4, title='Fractions: equal parts'))
        if mid == '1-3': return ('numberline', dict(lo=0, hi=2, points=[(0.5, '0.5'), (1.25, '1.25')], title='Decimals on the number line'))
        if mid == '1-4': return ('rect', dict(w=5, h=5, unit='cm', title='Square: area = side \u00d7 side'))
        if mid == '1-5': return ('ratiobar', dict(parts=[2, 3], labels=['2 parts', '3 parts'], title='Sharing in a ratio'))
        if mid == '2-1': return ('balance', dict(left='3x + 2', right='3x + 2', title='Like terms combine'))
        if mid == '2-2': return ('balance', dict(left='x + 3', right='7', title='Do the same to both sides'))
        if mid == '3-1': return ('circle', dict(r=7, title='Parts of a circle'))
        if mid == '3-2' and t == 1: return ('circle', dict(r=7, title='Area = \u03c0r\u00b2'))
        if mid == '3-2' and t == 2: return ('circle', dict(r=7, title='Semicircle: half of \u03c0r\u00b2'))
        if mid == '3-2' and t == 3: return ('cuboid', dict(l=5, w=5, h=5, title='Cube: 6 equal faces'))
        if mid == '3-2': return ('cylinder', dict(title='Cylinder: 2\u03c0r\u00b2 + 2\u03c0rh'))
        if mid == '3-3': return ('formula', dict(title='Profit and loss', lines=['profit = selling \u2212 buying', 'loss = buying \u2212 selling', '% profit = profit \u00f7 buying \u00d7 100']))
        if mid == '4-2': l = _line(ans) or _line(q); return ('grid', l) if l else ('grid', dict(xr=(-5, 5), yr=(-5, 5), pts=[(2, 3, 'A(2, 3)'), (-3, 1, 'B(' + M + '3, 1)')]))
        if mid == '4-3': return ('rect', dict(w=8, h=5, unit='cm', title='Scale drawing: 1 cm : 5 m'))
        if mid == '4-4' and t in (1, 3, 4): return ('cuboid', dict(l=6, w=4, h=3, title='Cuboid'))
        if mid == '4-4': return ('cylinder', dict(title='Solids: faces, edges, vertices'))
        if mid == '5-1': return ('bars', dict(labels=['Mon', 'Tue', 'Wed', 'Thu'], values=[4, 7, 3, 6], title='Bar graph'))
        if mid == '5-2': return ('probscale', dict(mark=.5, lab='P = 1/2', title='Probability scale'))
    return ('formula', dict(title=name or 'Key idea', lines=['read the question', 'write the working', 'check the answer']))

def topic_spec(grade, mid, t, name=''):
    if grade == 9 and (mid, t) in FORM: return FORM[(mid, t)]
    return spec(grade, mid, t, '', '', name)

def example_spec(grade, mid, t, q, ans, name=''):
    if grade == 9 and (mid, t) in FORM and mid not in ('1-1',): return FORM[(mid, t)]
    return spec(grade, mid, t, q, ans, name)
