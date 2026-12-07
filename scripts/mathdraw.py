"""Step-by-step drawing toolkit for the maths board (compass and ruler constructions, axes and graphs, nets).
A drawing is a list of steps (say, [ops]); seq() turns it into a board where every step is one beat and the ink of earlier steps stays on the board.
Board is 1280 x 640; keep all ink above y = 488 (the explanation strip starts at y = 498).
Run  python scripts/mathdraw.py  to render every drawing board to scratchpad PNGs for checking."""
import sys, os, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathboard import *

def D(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
def pol(c, r, a): return (c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a)))      # a = paper angle (anticlockwise from the right)
def ang(c, p): return math.degrees(math.atan2(-(p[1] - c[1]), p[0] - c[0]))
def mid(a, b): return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
def arc(c, r, a0, a1, col=OR): return ANG(c[0], c[1], r, a0, a1, col)
def thru(c, r, p, span=20, col=OR):
    """a short compass arc centred c that passes through p"""
    a = ang(c, p); return arc(c, r, a - span, a + span, col)
def cc(c1, r1, c2, r2):
    """the two points where circles meet, upper one first"""
    d = D(c1, c2); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(r1 * r1 - a * a, 0)); ux, uy = (c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d
    mx, my = c1[0] + a * ux, c1[1] + a * uy
    return sorted([(mx + h * uy, my - h * ux), (mx - h * uy, my + h * ux)], key=lambda p: p[1])
def dot(p, col=Y, r=7): return DT(p[0], p[1], col, r)
def lab(t, p, dx=0, dy=0, col=WH, s=40): return W(t, p[0] + dx, p[1] + dy, s=s, c=col, k='center')
def named(t, p, dx=0, dy=0, col=Y, s=40): return [dot(p, col), lab(t, p, dx, dy, col, s)]
def seg(a, b, col=WH, w=None): return LN(a, b, col, width=w)
def ext(a, b, k=1.0):
    """the point on line a-b a fraction k past b"""
    return (b[0] + (b[0] - a[0]) * k, b[1] + (b[1] - a[1]) * k)
def tick(p, a, col=PK, l=11):
    """a short cross-mark through p on a line of paper angle a (marks equal lengths)"""
    q = pol(p, l, a + 90); r = pol(p, l, a - 90); return LN(q, r, col, width=4)
def pencil(c, r, a=35, col=GY):
    """the pair of compasses set to radius r with its needle on c (shown in this step only), and a dashed radius that stays on the board"""
    import instruments
    return [DASH(c, pol(c, r, a), col, n=12)] + instruments.compasses(c, r, a, names=False)
def foot(p, a, b):
    """foot of the perpendicular from p to line a-b"""
    ax, ay = a; bx, by = b; t = ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2); return (ax + t * (bx - ax), ay + t * (by - ay))
def line_x(p1, p2, p3, p4):
    """intersection of line p1-p2 with line p3-p4"""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4; d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d; return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

def flat(x):
    out = []
    for o in x:
        if isinstance(o, list): out.extend(flat(o))
        elif o: out.append(o)
    return out

def _auto_ruler(say, ops):
    """a step that says 'join ... with the ruler' / 'draw a line ... ruler' shows a ruler (no numbers) lying along the line it draws"""
    import re
    if not re.search(r'ruler|straight edge', say, re.I) or not re.search(r'join|draw|place|extend', say, re.I): return []
    lines = [o for o in flat(ops) if o.get('o') == 'ln' and o.get('c') in (OR, GR, PK, WH, Y) and not o.get('ctrl')]
    if not lines: return []
    o = max(lines, key=lambda q: D(q['a'], q['b']))
    L = D(o['a'], o['b'])
    if L < 80: return []
    import instruments
    cm = max(2, int(L / 40)); return instruments.ruler(tuple(o['a']), tuple(o['b']), cm, L / cm, side=1, width=34, label=False)

def seq(title, steps, hd=None):
    """steps: [(say, [ops])]. Ink accumulates from step to step; the first step wipes the board."""
    beats = []
    for i, st in enumerate(steps):
        say, ops = st[0], st[1]; tools = st[2] if len(st) > 2 else []        # a third item: instruments (ruler, protractor, compasses...) drawn only during this step
        if not tools: tools = _auto_ruler(say, ops)
        assert len(say) <= 245, (title, i, len(say))
        beats.append(B(say, head(hd or title) if i == 0 else None, flat(ops), flat(tools), clear=(i == 0)))
    return board(title, beats)

class Ax:
    """a Cartesian plane drawn with ink.  ox, oy = pixel of the origin; ux, uy = pixels per unit"""
    def __init__(self, ox, oy, ux, uy, xmin, xmax, ymin, ymax, xs=1, ys=1, ls=26):
        self.ox, self.oy, self.ux, self.uy, self.xmin, self.xmax, self.ymin, self.ymax, self.xs, self.ys, self.ls = ox, oy, ux, uy, xmin, xmax, ymin, ymax, xs, ys, ls
    def p(self, x, y): return (self.ox + x * self.ux, self.oy - y * self.uy)
    def xaxis(self): return [AR(self.p(self.xmin, 0), (self.p(self.xmax, 0)[0] + 24, self.oy), WH), W('x', self.p(self.xmax, 0)[0] + 44, self.oy + 8, s=34, c=WH)]
    def yaxis(self): return [AR(self.p(0, self.ymin), (self.ox, self.p(0, self.ymax)[1] - 24), WH), W('y', self.ox + 22, self.p(0, self.ymax)[1] - 30, s=34, c=WH)]
    def xticks(self):
        o = []
        for x in range(self.xmin, self.xmax + 1, self.xs):
            if x: o += [LN((self.p(x, 0)[0], self.oy - 6), (self.p(x, 0)[0], self.oy + 6), WH), W(n(x), self.p(x, 0)[0], self.oy + 12 + self.ls, s=self.ls, c=GY, k='center')]
        return o
    def yticks(self):
        o = []
        for y in range(self.ymin, self.ymax + 1, self.ys):
            if y: o += [LN((self.ox - 6, self.p(0, y)[1]), (self.ox + 6, self.p(0, y)[1]), WH), W(n(y), self.ox - 28, self.p(0, y)[1] + 9, s=self.ls, c=GY, k='center')]
        return o
    def origin(self): return [W('O', self.ox - 22, self.oy + 30, s=28, c=GY, k='center')]
    def grid(self):
        o = []
        for x in range(self.xmin, self.xmax + 1, self.xs):
            if x: o.append(LN((self.p(x, self.ymin)[0], self.p(x, self.ymin)[1]), (self.p(x, self.ymax)[0], self.p(x, self.ymax)[1]), GY, width=1))
        for y in range(self.ymin, self.ymax + 1, self.ys):
            if y: o.append(LN(self.p(self.xmin, y), self.p(self.xmax, y), GY, width=1))
        return o
    def guide(self, x, y, col=GY):
        """dashed lines from the axes to the point (x, y)"""
        return DASH(self.p(x, 0), self.p(x, y), col, n=8) + DASH(self.p(0, y), self.p(x, y), col, n=8)
    def pt(self, x, y, name, dx=18, dy=-18, col=Y): return [dot(self.p(x, y), col, 8), lab(name, self.p(x, y), dx, dy, col, 34)]

# ---- keeping a figure on the board: shift all of its ink so that it sits inside the drawing area
def _bounds(o):
    k = o['o']
    if k in ('ln', 'ar'): return [tuple(o['a']), tuple(o['b'])]
    if k == 'ci': return [(o['x'] - o['r'], o['y'] - o['r']), (o['x'] + o['r'], o['y'] + o['r'])]
    if k == 'arc':
        rx = o.get('rx') or o.get('r'); ry = o.get('ry') or o.get('r'); return [(o['x'] + rx * math.cos(o['a0'] + (o['a1'] - o['a0']) * t / 20), o['y'] + ry * math.sin(o['a0'] + (o['a1'] - o['a0']) * t / 20)) for t in range(21)]
    if k == 'dt': return [(o['x'], o['y'])]
    if k == 'w':
        sz = o.get('s', 42); w = len(o['t']) * sz * 0.5; x = o['x'] - (w / 2 if o.get('k') == 'center' else 0); return [(x, o['y'] - sz * 0.8), (x + w, o['y'] + sz * 0.2)]
    if k == 'pg': return [tuple(p) for p in o['pts']]
    if k in ('bx',): return [(o['x'], o['y']), (o['x'] + o['w'], o['y'] + o['h'])]
    if k == 'ov': return [(o['x'] - o['rx'], o['y'] - o['ry']), (o['x'] + o['rx'], o['y'] + o['ry'])]
    return []

def _shift(o, dx, dy):
    k = o['o']
    if k in ('ln', 'ar'):
        o['a'] = [o['a'][0] + dx, o['a'][1] + dy]; o['b'] = [o['b'][0] + dx, o['b'][1] + dy]
        if o.get('ctrl'): o['ctrl'] = [o['ctrl'][0] + dx, o['ctrl'][1] + dy]
    elif k == 'pg': o['pts'] = [[p[0] + dx, p[1] + dy] for p in o['pts']]
    elif 'x' in o: o['x'] += dx; o['y'] += dy

def _scale(o, f, cx, cy):
    """scale one op about the point (cx, cy) by f (text sizes shrink too, but never below 20)"""
    k = o['o']; P = lambda p: [cx + (p[0] - cx) * f, cy + (p[1] - cy) * f]
    if k in ('ln', 'ar'):
        o['a'] = P(o['a']); o['b'] = P(o['b'])
        if o.get('ctrl'): o['ctrl'] = P(o['ctrl'])
    elif k == 'pg': o['pts'] = [P(p) for p in o['pts']]
    else:
        if 'x' in o: q = P((o['x'], o['y'])); o['x'], o['y'] = q
        for key in ('r', 'rx', 'ry', 'w', 'h'):
            if key in o and k != 'w': o[key] = o[key] * f
        if k == 'w': o['s'] = max(20, o.get('s', 42) * f)
        if k == 'dt': o['r'] = max(4, o.get('r', 8) * f)

def autofit(bd, y0=112, y1=482, x0=30, x1=1250):
    """shift the whole drawing (all beats together) so that its ink lies inside the drawing area; a drawing that is too big is first scaled down to fit.
    The ink must fit y0..y1 / x0..x1; instruments (tmp ops: ruler, protractor, compasses) may overhang a little but must stay on the board (y 100..494, x 10..1270)."""
    is_title = lambda o: _bounds(o) and max(p[1] for p in _bounds(o)) < 104 and o['o'] in ('w', 'ln')
    ops = [o for b in bd['beats'] for o in b['ops'] if not is_title(o)]
    def box(sel):
        pts = [p for o in ops if sel(o) for p in _bounds(o)]
        return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)) if pts else None
    for attempt in range(12):
        P = box(lambda o: not o.get('tmp')); T = box(lambda o: True) or P
        if P is None: return bd
        ylo, yhi = max(y0 - P[2], 100 - T[2]), min(y1 - P[3], 494 - T[3]); xlo, xhi = max(x0 - P[0], 10 - T[0]), min(x1 - P[1], 1270 - T[1])
        if ylo <= yhi and xlo <= xhi: break
        f = 0.94; cx, cy = (P[0] + P[1]) / 2, (P[2] + P[3]) / 2
        for o in ops: _scale(o, f, cx, cy)
    else:
        assert False, ('figure too big', bd['title'])
    dy = min(max(0, ylo), yhi); dx = min(max(0, xlo), xhi)
    if dx or dy:
        for o in ops: _shift(o, dx, dy)
    return bd

# ================================================================ rendering for checking (a rough picture of what the board will show)
def render(bd, path_prefix):
    from PIL import Image, ImageDraw, ImageFont
    f = lambda s: ImageFont.truetype('C:/Windows/Fonts/arial.ttf', int(s))
    cols = {'yellow': (250, 225, 80), 'blue': (110, 170, 255), 'orange': (255, 160, 60), 'pink': (255, 130, 190), 'green': (110, 220, 130), 'red': (255, 90, 90), 'purple': (190, 140, 255), 'white': (245, 245, 245), 'grey': (150, 150, 150)}
    ops_all = []
    for i, b in enumerate(bd['beats']):
        if b.get('clear'): ops_all = []
        ops_all = ops_all + [o for o in b['ops'] if not o.get('tmp')]; shown = ops_all + [o for o in b['ops'] if o.get('tmp')]
        im = Image.new('RGB', (1280, 640), (30, 50, 40)); dr = ImageDraw.Draw(im); dr.line([(0, 498), (1280, 498)], fill=(90, 90, 90), width=1)
        for o in shown:
            c = cols.get(o.get('c'), (240, 240, 240)); k = o['o']; w = int(o.get('width') or 3)
            if k == 'ln' or k == 'ar': dr.line([tuple(o['a']), tuple(o['b'])], fill=c, width=w)
            elif k == 'ci' and False: pass
            elif k == 'ci': dr.ellipse([o['x'] - o['r'], o['y'] - o['r'], o['x'] + o['r'], o['y'] + o['r']], outline=c, width=w)
            elif k == 'arc':
                rx = o.get('rx') or o.get('r'); ry = o.get('ry') or o.get('r'); pts = [(o['x'] + rx * math.cos(o['a0'] + (o['a1'] - o['a0']) * t / 30), o['y'] + ry * math.sin(o['a0'] + (o['a1'] - o['a0']) * t / 30)) for t in range(31)]; dr.line(pts, fill=c, width=w)
            elif k == 'ov': dr.ellipse([o['x'] - o['rx'], o['y'] - o['ry'], o['x'] + o['rx'], o['y'] + o['ry']], outline=c, width=w)
            elif k == 'dt': dr.ellipse([o['x'] - o['r'], o['y'] - o['r'], o['x'] + o['r'], o['y'] + o['r']], fill=c)
            elif k == 'pg':
                pts = [tuple(p) for p in o['pts']]
                if o.get('fill'): dr.polygon(pts, fill=(60, 80, 100))
                dr.line(pts + ([pts[0]] if o.get('close', True) else []), fill=c, width=w)
            elif k == 'bx': dr.rectangle([o['x'], o['y'], o['x'] + o['w'], o['y'] + o['h']], outline=c, width=w)
            elif k == 'w':
                t = __import__('mathfmt').to_text(o['t']); s = o.get('s', 42); fnt = f(s * 0.8); tw = __import__('mathfmt').text_width(dr, t, fnt)
                x = o['x'] - (tw / 2 if o.get('k') == 'center' else 0); __import__('mathfmt').draw_text(dr, (x, o['y'] - s * 0.75), t, fnt, c)
        dr.text((20, 505), b['say'][:120], fill=(255, 255, 255), font=f(20))
        im.save('%s_%02d.png' % (path_prefix, i))
    return len(bd['beats'])


# ================================================================ pictures of every step for the revision notes
def _save(im, path):
    import time, tempfile
    # A browser, previewer or scanner can hold an existing PNG open on Windows.
    # Encode beside it first: failed replacement must not truncate a good asset.
    descriptor, temporary = tempfile.mkstemp(prefix='.jss-frame-', suffix='.png', dir=os.path.dirname(path))
    os.close(descriptor)
    try:
        im.save(temporary,format='PNG',optimize=True)
        for attempt in range(20):
            try: os.replace(temporary,path); return
            except OSError:
                if attempt==19: raise
                time.sleep(.5)
    finally:
        if os.path.exists(temporary):os.unlink(temporary)

def clean_end(bd):
    """the finished picture leaves out an instrument still shown in use (toolsreg pictures pass a box and keep theirs)"""
    return any(o.get('tmp') for o in bd['beats'][-1].get('ops', []))

def frames(bd, prefix, outdir, maxw=1000, box=None):
    """Renders the board beat by beat on a light background (ink accumulates, as on the board), crops all frames to the same tight box round the drawing,
    saves large PNGs outdir/<prefix>_<n>.png and returns [(name, short caption, longer caption)]"""
    from PIL import Image, ImageDraw, ImageFont
    f = lambda sz: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', int(sz))
    cols = {'yellow': (170, 110, 0), 'blue': (20, 70, 190), 'orange': (215, 95, 0), 'pink': (190, 20, 110), 'green': (10, 125, 45), 'red': (200, 20, 20), 'purple': (110, 40, 180), 'white': (25, 25, 25), 'grey': (110, 110, 110)}
    ops_all = []; per = []
    for b in bd['beats']:
        if b.get('clear'): ops_all = []
        # Remove only the standard board heading, not mathematical labels near the top.
        keep = [o for o in b['ops'] if not (
            (o['o'] == 'w' and o.get('x') == 60 and o.get('y') == 74 and o.get('s') == 54) or
            (o['o'] == 'ln' and o.get('a') == [58, 94] and o.get('b', [0, 0])[1] == 98))]
        ops_all = ops_all + [o for o in keep if not o.get('tmp')]
        per.append(list(ops_all) + [o for o in keep if o.get('tmp')])
    if not box and clean_end(bd): per[-1] = list(ops_all)
    # Use all frames, including detached numerator/denominator labels. A crop
    # based only on the final geometry silently discards earlier text.
    mf = __import__('mathfmt'); dr0 = ImageDraw.Draw(Image.new('RGB', (8, 8)))
    def tb(o):
        if o['o'] != 'w':
            points = _bounds(o)
            pad = max(8, o.get('r', 0) * .4 if o['o'] == 'dt' else 8)
            return [(x + dx, y + dy) for x, y in points for dx, dy in [(-pad, -pad), (pad, pad)]]
        sz = o.get('s',42) if o.get('layoutExact') else max(o.get('s', 42), 30); font = f(sz * .95); text = mf.to_text(o['t'])
        x = o['x'] - (mf.text_width(dr0, text, font) / 2 if o.get('k') == 'center' else 0)
        y = o['y'] - sz * .8; points = []
        small = font.font_variant(size=max(8, int(font.size * .62)))
        for run, up in mf._runs(text):
            runfont = small if up else font
            left, top, right, bottom = dr0.textbbox((x, y), run, font=runfont, anchor='la')
            points.extend([(left, top), (right, bottom)])
            x += dr0.textlength(run, font=runfont)
        return points
    seen = {id(o): o for ops in per for o in ops}
    if box is None:
        pts = [p for o in seen.values() for p in tb(o)] or [(0, 0), (100, 100)]
        box = [math.floor(min(p[0] for p in pts) - 28), math.floor(min(p[1] for p in pts) - 28),
               math.ceil(max(p[0] for p in pts) + 28), math.ceil(max(p[1] for p in pts) + 28)]
    else:
        box = list(box)
        # An explicit viewport may omit remote annotations, but must include
        # the whole of any label it intersects.
        for o in seen.values():
            pts = tb(o)
            if not pts: continue
            x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
            x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
            if x1 >= box[0] and x0 <= box[2] and y1 >= box[1] and y0 <= box[3]:
                box = [min(box[0], math.floor(x0 - 28)), min(box[1], math.floor(y0 - 28)),
                       max(box[2], math.ceil(x1 + 28)), max(box[3], math.ceil(y1 + 28))]
    # Render directly into the crop canvas, so labels beyond the old fixed
    # 1280 x 640 board are preserved rather than clipped before cropping.
    from copy import deepcopy
    origin = box[:2]
    size = (int(box[2] - box[0]), int(box[3] - box[1]))
    out = []
    for i, ops in enumerate(per):
        im = Image.new('RGB', size, (255, 255, 255)); dr = ImageDraw.Draw(im)
        for original in ops:
            o = deepcopy(original); _shift(o, -origin[0], -origin[1])
            c = cols.get(o.get('c'), (25, 25, 25)); k = o['o']; w = max(5, int(round((o.get('width') or 3) * 1.9)))
            if k in ('ln', 'ar'): dr.line([tuple(o['a']), tuple(o['b'])], fill=c, width=w)
            elif k == 'ci': dr.ellipse([o['x'] - o['r'], o['y'] - o['r'], o['x'] + o['r'], o['y'] + o['r']], outline=c, width=w)
            elif k == 'arc':
                rx = o.get('rx') or o.get('r'); ry = o.get('ry') or o.get('r'); dr.line([(o['x'] + rx * math.cos(o['a0'] + (o['a1'] - o['a0']) * t / 30), o['y'] + ry * math.sin(o['a0'] + (o['a1'] - o['a0']) * t / 30)) for t in range(31)], fill=c, width=w)
            elif k == 'ov': dr.ellipse([o['x'] - o['rx'], o['y'] - o['ry'], o['x'] + o['rx'], o['y'] + o['ry']], outline=c, width=w)
            elif k == 'dt': dr.ellipse([o['x'] - o['r'] * 1.4, o['y'] - o['r'] * 1.4, o['x'] + o['r'] * 1.4, o['y'] + o['r'] * 1.4], fill=c)
            elif k == 'pg':
                pp = [tuple(q) for q in o['pts']]; dr.line(pp + ([pp[0]] if o.get('close', True) else []), fill=c, width=w)
            elif k == 'bx': dr.rectangle([o['x'], o['y'], o['x'] + o['w'], o['y'] + o['h']], outline=c, width=w)
            elif k == 'w':
                t = __import__('mathfmt').to_text(o['t']); sz = o.get('s',42) if o.get('layoutExact') else max(o.get('s', 42), 30); fnt = f(sz * 0.95); tw = __import__('mathfmt').text_width(dr, t, fnt)
                __import__('mathfmt').draw_text(dr, (o['x'] - (tw / 2 if o.get('k') == 'center' else 0), o['y'] - sz * 0.8), t, fnt, c)
        sc = min(1.6, maxw / im.width); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        name = '%s_%d' % (prefix, i); _save(im, os.path.join(outdir, name + '.png'))
        say = bd['beats'][i]['say']; short = say.split('. ')[0][:60].rstrip('.') ; out.append((name, short, say))
    return out
