"""Finds step-by-step frame pictures (art/web/cut/<prefix>_<n>.png, made by mathdraw.frames) whose ink touches the picture's edge, i.e. the crop cut through
text or lines, and renders them again from the board that is stored in the lesson JSON (the board page whose beats say what the figure's step captions say).
Usage: python scripts/fix-clipped-frames.py [--dry]      --dry only lists the clipped sets"""
import json, glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); R = os.path.join(HERE, '..')
from PIL import Image
from mathdraw import frames
CUT = os.path.join(R, 'art', 'web', 'cut')
def clipped(f):
    im = Image.open(os.path.join(CUT, f)).convert('L'); w, h = im.size; px = im.load()
    ink = lambda xs, ys: sum(1 for x in xs for y in ys if px[x, y] < 120)
    return max(ink(range(w), [0, 1]), ink(range(w), [h - 1, h - 2]), ink([0, 1], range(h)), ink([w - 1, w - 2], range(h))) > 6
def walk(o, out):
    if isinstance(o, dict):
        if o.get('k') == 'fig': out.append(o)
        for v in o.values(): walk(v, out)
    elif isinstance(o, list):
        for v in o: walk(v, out)
def boards(o, out):
    if isinstance(o, dict):
        if isinstance(o.get('beats'), list) and o['beats'] and all(isinstance(b, dict) and 'ops' in b for b in o['beats']): out.append(o)
        for v in o.values(): boards(v, out)
    elif isinstance(o, list):
        for v in o: boards(v, out)
dry = '--dry' in sys.argv; fixed = skipped = 0
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    m = json.load(open(f, encoding='utf-8')); figs = []; walk(m, figs)
    sets = {}
    for b in figs:
        for q in b.get('imgs', []):
            mm = re.match(r'^(.+)_(\d+)$', q.get('img') or '')
            if mm and q.get('d') and os.path.exists(os.path.join(CUT, q['img'] + '.png')): sets.setdefault(mm.group(1), {})[int(mm.group(2))] = q['d']
    if not sets: continue
    bds = []; boards(m, bds)
    for pre, says in sets.items():
        n = max(says) + 1
        if not any(clipped('%s_%d.png' % (pre, i)) for i in says): continue
        bd = next((b for b in bds if len(b['beats']) == n and all(b['beats'][i].get('say') == s for i, s in says.items())), None)
        rel = os.path.relpath(f, R).replace(os.sep, '/')
        if not bd: print('  no board found:', rel, pre); skipped += 1; continue
        if dry: print('  clipped:', rel, pre); fixed += 1; continue
        frames(bd, pre, CUT); fixed += 1
        still = [i for i in says if clipped('%s_%d.png' % (pre, i))]
        print('  redrawn:', rel, pre, ('STILL TOUCHES EDGE: frames %s' % still) if still else 'ok')
print('%s %d sets, %d without a matching board' % ('clipped' if dry else 'redrawn', fixed, skipped))
