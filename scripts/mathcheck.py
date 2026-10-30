"""Layout check for the maths board lessons: every drawing and label must sit inside the board (x 20..1262, y 40..492, above the written
explanation) and each explanation must fit the three lines it is written on.  Usage: python scripts/mathcheck.py [module json ...]"""
import glob, json, os, re, sys
MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', os.environ.get('CHECK_DIR', 'mathematics'))   # CHECK_DIR=pre-technical checks the Pre-Technical boards
def tw(t, s):
    t = re.sub(r'\\f\{([^|]*)\|([^}]*)\}', lambda m: m.group(1) if len(m.group(1)) > len(m.group(2)) else m.group(2), t)
    t = re.sub(r'[\^_]\{?([^}\s]*)\}?', lambda m: m.group(1), t)
    return (len(t) + sum(1 for ch in t if '⺀' <= ch <= '鿿' or '＀' <= ch <= '￯')) * s * 0.47   # Chinese characters are about twice as wide as Latin letters
def check(path):
    m = json.load(open(path, encoding='utf-8')); bad = []; nb = 0
    for t in m['topics']:
        for it in t['items']:
            if it['type'] != 'lesson': continue
            for p in it['pages']:
                if p.get('type') != 'board': continue
                for bi, b in enumerate(p['beats']):
                    nb += 1; where = '%s | %s | beat %d' % (t['id'], p['title'], bi + 1); plain = re.sub(r'<[^>]+>', '', b['say'])
                    if len(plain) > 245: bad.append((where, 'explanation has %d characters (max 245)' % len(plain)))
                    for o in b['ops']:
                        k = o['o']
                        if k == 'w':
                            s = o.get('s', 40); wd = tw(o['t'], s); x = o['x']; left = x - wd / 2 if o.get('k') == 'center' else x - wd if o.get('k') == 'right' else x
                            if left < 14 or left + wd > 1268: bad.append((where, 'text off the board: %r (x %d..%d)' % (o['t'][:30], left, left + wd)))
                            if o['y'] > 492 or o['y'] < 30: bad.append((where, 'text out of the drawing area: %r at y=%d' % (o['t'][:30], o['y'])))
                        elif k == 'nl':
                            if o['x'] + o['w'] > 1270 or o['y'] > 440: bad.append((where, 'number line too low/wide'))
                        elif k == 'ax':
                            if o['y'] + o['h'] > 462 or o['x'] + o['w'] > 1250: bad.append((where, 'axes too low/wide (bottom %d)' % (o['y'] + o['h'])))
                        elif k == 'mat':
                            sz = o.get('s', 40); tw_, th_ = len(o['rows'][0]) * sz * 1.6, len(o['rows']) * sz * 1.25; left = o['x'] - tw_ / 2 if o.get('k') == 'center' else o['x']
                            if left - 24 < 8 or left + tw_ + 24 > 1272 or o['y'] + th_ / 2 > 492 or o['y'] - th_ / 2 < 100: bad.append((where, 'matrix off the drawing area (x %d..%d, y %d..%d)' % (left, left + tw_, o['y'] - th_ / 2, o['y'] + th_ / 2)))
                        elif k == 'bar':
                            if o['y'] + o['h'] > 462: bad.append((where, 'bar chart too low'))
                        elif k == 'bx':
                            if o['y'] + o['h'] > 492 or o['x'] + o['w'] > 1268 or o['x'] < 8: bad.append((where, 'box off the board'))
                        elif k in ('ln', 'ar'):
                            for q in (o['a'], o['b']):
                                if q[1] > 495 or q[0] < 0 or q[0] > 1280: bad.append((where, 'line end off the drawing area %r' % (q,)))
                        elif k == 'pg':
                            for q in o['pts']:
                                if q[1] > 495 or q[0] < 0 or q[0] > 1280: bad.append((where, 'polygon point off the drawing area %r' % (q,)))
                        elif k in ('ov', 'ci'):
                            ry = o.get('ry', o.get('r', 0))
                            if o['y'] + ry > 495 or o['x'] - o.get('rx', o.get('r', 0)) < 0 or o['x'] + o.get('rx', o.get('r', 0)) > 1280: bad.append((where, 'oval/circle off the drawing area'))
    return nb, bad
if __name__ == '__main__':
    files = [os.path.join(MD, os.path.basename(a)) for a in sys.argv[1:]] or sorted(glob.glob(os.path.join(MD, '[0-9]-*.json')))
    total = 0
    for f in files:
        nb, bad = check(f); total += len(bad); print(os.path.basename(f), nb, 'beats,', len(bad), 'problems')
        for w, msg in bad[:40]: print('   ', w, '->', msg)
    sys.exit(1 if total else 0)
