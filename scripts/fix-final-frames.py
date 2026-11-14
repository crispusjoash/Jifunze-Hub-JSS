"""The finished picture of a drawing is used on the card, the worked example and the revision notes, so it must not keep the ruler or set square lying over the letters.
mathdraw.frames leaves the instrument out of the last frame.  This redraws the picture sets of boards already built.
Idempotent (it redraws from the lesson data).  Usage: python scripts/fix-final-frames.py [--dry]"""
import json, glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..'); CUT = os.path.join(R, 'art', 'web', 'cut'); sys.path.insert(0, HERE)
from mathdraw import frames, clean_end
dry = '--dry' in sys.argv; n = 0; L = []
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', 'mathematics', '*.json'))):
    if os.path.basename(f) == 'curriculum-map.json': continue
    m = json.load(open(f, encoding='utf-8'))
    for t in m.get('topics', []):
        pages = [p for it in t.get('items', []) for p in it.get('pages', [])]      # the boards and the cards are in different lesson items
        work = {int(g.group(1)): p['work'].get('diagram') for p in pages for g in [re.match(r'Worked example (\d+)', p.get('title', ''))] if g and isinstance(p.get('work'), dict)}
        cards = {p['title']: p for p in pages if p.get('type') == 'npad' and not p.get('work')}
        for bd in pages:
            if bd.get('type') != 'board' or not bd.get('beats') or not clean_end(bd): continue
            c = cards.get(bd.get('title')); pre = None
            d = None; g = re.match(r'Drawing example (\d+): ', bd.get('title', ''))
            if g: d = work.get(int(g.group(1)))
            elif c and c.get('steps') and c['steps'][-1].get('pic'): d = c['steps'][-1]['pic']
            if isinstance(d, str) and re.search(r'_\d+$', d): pre = re.sub(r'_\d+$', '', d)
            if not pre or not os.path.exists(os.path.join(CUT, '%s_%d.png' % (pre, len(bd['beats']) - 1))): print('  no picture set for', os.path.basename(f), bd.get('title')); continue
            L.append(pre); n += 1
            if not dry: frames(bd, pre, CUT)
print('%s %d picture sets' % ('would redraw' if dry else 'redrew', n)); print(sorted({re.sub(r'_t\d+_\d+$', '', x) for x in L})[:40])
