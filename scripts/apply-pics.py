"""Puts the transparent pictures from art/pic-plan.json into the Mathematics, Creative Arts and Integrated Science modules, only on the topics listed there:
  * the topic's Notes cards (npad) get the pictures beside the card, as in Pre-Technical;
  * the topic's Watch and learn board gets a first beat that shows the pictures on the board.
Run after build-math.py / build-arts.py / build-sci.py (they rebuild the json without pictures).  Idempotent.   Usage: python scripts/apply-pics.py        (Grade 9, art/pic-plan.json)
       python scripts/apply-pics.py 8      (Grade 8 non-maths subjects, art/pic-plan-g8.json: every topic gets a picture; Kiswahili uses label_sw)"""
import json, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mathboard import W, B, IM, LN, head, Y, GY
import blendpic
R = os.path.join(HERE, '..'); PLAN = json.load(open(os.path.join(R, 'art', 'pic-plan.json'), encoding='utf-8'))
if sys.argv[1:] == ['7']: os.environ['PICS_GRADE'] = '7'; __import__('runpy').run_path(os.path.join(HERE, 'apply-pics-g8.py'), run_name='__main__'); sys.exit(0)
GRADE = 'grade8' if sys.argv[1:] == ['8'] else 'grade9'
if GRADE == 'grade8': __import__('runpy').run_path(os.path.join(HERE, 'apply-pics-g8.py'), run_name='__main__'); sys.exit(0)
if GRADE == 'grade8':
    G8 = json.load(open(os.path.join(R, 'art', 'pic-plan-g8.json'), encoding='utf-8')); PLAN['pics'].update(G8['pics']); PLAN['place'] = G8['place']
DIRS = {'math': 'mathematics', 'arts': 'creative-arts', 'sci': 'integrated-science', 'agri': 'agriculture-nutrition', 'ss': 'social-studies', 'sw': 'kiswahili', 'en': 'english', 'cre': 'christian-religious-education', 'hre': 'hindu-religious-education', 'ire': 'islamic-religious-education', 'pt': 'pre-technical'}
HAVE = lambda k: os.path.exists(os.path.join(R, 'art', 'web', 'cut', 'x_%s.png' % k))
LAY = {1: [(110, 30, 420)], 2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)], 4: [(30, 26, 260), (350, 14, 260), (30, 247, 260), (350, 240, 260)]}

def thead(t, c=Y):
    """the picture beat's title: shrinks (and is cut if needed) so long topic titles stay on the board"""
    t = t if len(t) <= 78 else t[:77].rsplit(' ', 1)[0] + '...'
    s = max(26, min(54, int(1170 / (0.47 * max(1, len(t)))))); return [W(t, 60, 74, s=s, c=c), LN((58, 94), (58 + int(0.47 * s * len(t)), 98), c, width=4)]
def card_pics(keys, sub=None): return [{'img': 'x_' + k, 'label': _L(k, sub), 'x': x, 'y': y, 'w': w} for k, (x, y, w) in zip(keys, LAY[len(keys)])]
def _L(k, sub):
    e = PLAN['pics'][k]
    if sub == 'sw': return e.get('label_sw') or __import__('swlabels').sw(e['label'])
    return e['label']
def board_beat(title, keys, sub=''):
    n = len(keys); w = min(560, (1240 - (n - 1) * 20) // n); ops = thead(title)
    for i, k in enumerate(keys):
        x = 20 + i * (w + 20) + (1240 - n * w - (n - 1) * 20) // 2; ops += [IM('x_' + k, x, 140, w, 290), W(_L(k, sub), x + w / 2, 470, s=34, c=Y, k='center')]
    labels = [_L(k, sub) for k in keys]
    say = ('Look at the picture: %s. It shows something from real life that connects to this topic.' % labels[0]) if n == 1 else 'Look at these pictures: %s. They show real examples that connect to this topic.' % ', '.join(labels)
    if sub == 'sw': say = ('Tazama picha: %s. Inaonyesha kitu halisi kinachohusiana na mada hii.' % labels[0]) if n == 1 else 'Tazama picha hizi: %s. Zinaonyesha mifano halisi inayohusiana na mada hii.' % ', '.join(labels)
    b = B(say, *ops, clear=True); b['photo'] = True; return b

total = 0
for sub, mods in PLAN['place'].items():
    d = os.path.join(R, 'content', GRADE, DIRS[sub])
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
            if nt and nt['pages'] and nt['pages'][0]['type'] == 'board':
                bd = nt['pages'][0]; had = len(bd['beats']); bd['beats'] = blendpic.strip(bd['beats'])
                tgt = next((b for b in bd['beats'] if not b.get('photo') and any(o.get('o') == 'w' for o in b['ops'])), None)
                if tgt and blendpic.blend(tgt, [(k, _L(k, sub)) for k in keys]): total += 1
                changed = changed or had != len(bd['beats']) or bool(tgt)
        if changed: json.dump(m, open(fs[0], 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('patched', os.path.basename(fs[0]))
print(total, 'pages changed')
