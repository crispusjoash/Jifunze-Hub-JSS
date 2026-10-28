"""Puts the transparent pictures from art/pic-plan.json into the Mathematics, Creative Arts and Integrated Science modules, only on the topics listed there:
  * the topic's Notes cards (npad) get the pictures beside the card, as in Pre-Technical;
  * the topic's Watch and learn board gets a first beat that shows the pictures on the board.
Run after build-math.py / build-arts.py / build-sci.py (they rebuild the json without pictures).  Idempotent.   Usage: python scripts/apply-pics.py"""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathboard import W, B, IM, head, Y, GY
R = os.path.join(HERE, '..'); PLAN = json.load(open(os.path.join(R, 'art', 'pic-plan.json'), encoding='utf-8'))
DIRS = {'math': 'mathematics', 'arts': 'creative-arts', 'sci': 'integrated-science', 'agri': 'agriculture-nutrition', 'ss': 'social-studies', 'sw': 'kiswahili', 'en': 'english', 'cre': 'christian-religious-education', 'hre': 'hindu-religious-education', 'ire': 'islamic-religious-education'}
HAVE = lambda k: os.path.exists(os.path.join(R, 'art', 'web', 'cut', 'x_%s.png' % k))
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}

def card_pics(keys, sub=None): return [{'img': 'x_' + k, 'label': (__import__('swlabels').sw(PLAN['pics'][k]['label']) if sub == 'sw' else PLAN['pics'][k]['label']), 'x': x, 'y': y, 'w': w} for k, (x, y, w) in zip(keys, LAY[len(keys)])]
def _L(label, sub): return __import__('swlabels').sw(label) if sub == 'sw' else label
def board_beat(title, keys, sub=''):
    n = len(keys); w = min(560, (1240 - (n - 1) * 20) // n); ops = [head(title)]
    for i, k in enumerate(keys):
        x = 20 + i * (w + 20) + (1240 - n * w - (n - 1) * 20) // 2; ops += [IM('x_' + k, x, 140, w, 290), W(_L(PLAN['pics'][k]['label'], sub), x + w / 2, 470, s=34, c=Y, k='center')]
    labels = [_L(PLAN['pics'][k]['label'], sub) for k in keys]
    say = ('Look at the picture: %s. It shows something from real life that connects to this topic.' % labels[0]) if n == 1 else 'Look at these pictures: %s. They show real examples that connect to this topic.' % ', '.join(labels)
    if sub == 'sw': say = ('Tazama picha: %s. Inaonyesha kitu halisi kinachohusiana na mada hii.' % labels[0]) if n == 1 else 'Tazama picha hizi: %s. Zinaonyesha mifano halisi inayohusiana na mada hii.' % ', '.join(labels)
    b = B(say, *ops, clear=True); b['photo'] = True; return b

total = 0
for sub, mods in PLAN['place'].items():
    d = os.path.join(R, 'content', 'grade9', DIRS[sub])
    for mid, topics in mods.items():
        fs = glob.glob(os.path.join(d, mid + '-*.json'))
        if not fs: continue
        m = json.load(open(fs[0], encoding='utf-8')); changed = False
        for tid, keys in topics.items():
            keys = [k for k in keys if HAVE(k)]; t = next((x for x in m['topics'] if x['id'] == tid), None)
            if not keys or not t: continue
            nc = next((i for i in t['items'] if i['id'] == 'nc'), None); nt = next((i for i in t['items'] if i['id'] == 'nt'), None)
            for p in (nc['pages'] if nc else []):
                if p['type'] == 'npad' and not p.get('photo'): p['pics'] = card_pics(keys, sub); p.pop('poses', None); p['photo'] = True; changed = True; total += 1
            if nt and nt['pages'] and nt['pages'][0]['type'] == 'board' and not nt['pages'][0]['beats'][0].get('photo'):
                nt['pages'][0]['beats'].insert(0, board_beat(nt['pages'][0]['title'], keys, sub)); changed = True; total += 1
        if changed: json.dump(m, open(fs[0], 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('patched', os.path.basename(fs[0]))
print(total, 'pages changed')
