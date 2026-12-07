"""Converts a Grade 9 module to the notes presentation kit (engine26) and the short module map:
   every topic becomes  Notes | Practice | (Revision notes) | Quick questions.
 - notes pages        -> npad (notepad + acting picture): one or two sentences per screen, pictures lit by what the sentence mentions
 - cards pages        -> explorer (guided cluster) when every card has a picture, else reveal
 - explore pages      -> explorer (numbered points on the picture) for photo/cut-out/icon/character pictures; drawn diagrams stay as they are
 - match, sort, order, scenario, hotspot ... -> Practice
Idempotent: a topic that already has a lesson with id 'nt' is left alone. The unconverted module is saved once in content/grade9/_prekit/.
Usage: python scripts/kitmod.py [file ...]   (default: every module except 4.1, which has hand-written kit pages in kit41.py)"""
import json, os, re, sys, glob, shutil
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = os.path.join(ROOT, 'content', 'grade9', 'pre-technical'); WEB = os.path.join(ROOT, 'art', 'web')
AW, AH = 640, 452
A = open(os.path.join(ROOT, 'app', 'assets.js'), encoding='utf-8').read()
def table(name):
    m = re.search(r'const %s = \{(.*?)\};' % name, A, re.S); return dict(re.findall(r"'?([\w-]+)'?:\s*'([^']+)'", m.group(1)))
ICONS, PICS, CHARS = table('icons'), table('pics'), table('chars')
CUTMAP = {'hammer': 'hammer', 'mallet': 't_rubber', 'screwdriver': 'screwdriver', 'spanner': 'spanner', 'punch': 'punch', 'pliers': 'pliers', 'gClamp': 'clamp', 'tongs': 'tongs', 'clip': 'clip', 'benchVice': 'vice', 'toolbox': 'toolbox',
  'log': 'log', 'planks': 'planks', 'woodChair': 'chair', 'compostHeap': 'compost', 'recycleBin': 'bins', 'plasticBottle': 'plastic-bottle', 'tinCan': 'tin-can', 'glassBottle': 'glass-bottle', 'woodScraps': 'plank', 'eWaste': 'e-waste', 'rubble': 'rubble', 'foodWaste': 'food-waste', 'paperWaste': 'paper-waste'}
_asp = {}
def path_of(ref):
    """picture reference ('name' cut-out, 'icon:k', 'pic:k', 'char:k') -> file on disk, or None"""
    m = re.match(r'^(icon|pic|char):(.+)$', ref)
    if not m: f = os.path.join(WEB, 'cut', ref + '.png')
    elif m.group(1) == 'icon': f = os.path.join(WEB, 'icons', ICONS[m.group(2)]) if m.group(2) in ICONS else (os.path.join(WEB, PICS[m.group(2)]) if m.group(2) in PICS else None)
    elif m.group(1) == 'pic': f = os.path.join(WEB, PICS[m.group(2)]) if m.group(2) in PICS else (os.path.join(WEB, 'icons', ICONS[m.group(2)]) if m.group(2) in ICONS else None)
    else: f = os.path.join(WEB, CHARS[m.group(2).split(':')[0]]) if m.group(2).split(':')[0] in CHARS else None
    return f if f and os.path.exists(f) else None
def aspect(ref):
    if ref not in _asp:
        f = path_of(ref); _asp[ref] = None
        if f:
            try:
                w, h = Image.open(f).size; _asp[ref] = h / w   # the browser draws the whole file, margins included
            except Exception: _asp[ref] = 1.0   # svg pictograms are square
    return _asp[ref]
def card_ref(c):
    k = c.get('icon')
    if not k: return None
    if k in CUTMAP and path_of(CUTMAP[k]): return CUTMAP[k]
    for r in ('icon:' + k, 'pic:' + k):
        if path_of(r): return r
    return None
plain = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).strip()
def layout(refs):
    """auto layout of n pictures in the 640x452 area -> [{img, x, y, w}] (captions need ~26px)"""
    n = len(refs); cols = 1 if n == 1 else 2 if n in (2, 4) else 3; rows = -(-n // cols); cw, ch = AW / cols, AH / rows; out = []
    for i, r in enumerate(refs):
        a = aspect(r['img']) or 1; w = min(cw - 26, (ch - 40) / a, 420 if n == 1 else 260); h = w * a
        out.append({**r, 'x': round((i % cols) * cw + (cw - w) / 2), 'y': round((i // cols) * ch + (ch - 30 - h) / 2 + 6), 'w': round(w)})
    return out
def words(label): return [w for w in re.findall(r'[a-z]{4,}', label.lower())]
def mentions(label, text):
    t = text.lower(); return any(w.rstrip('s') in t for w in words(label)) or label.lower() in t
def chunk(bullets):
    """bullets -> steps of one or two sentences (a notepad holds about 380 characters)"""
    if len(bullets) <= 3 and sum(len(plain(b)) for b in bullets) < 300: return [bullets]
    out, cur = [], []
    for b in bullets:
        if cur and (len(cur) >= 2 or sum(len(plain(x)) for x in cur) + len(plain(b)) > 330): out.append(cur); cur = []
        cur.append(b)
    if cur: out.append(cur)
    return out
def guide_of(p): return p.get('char') or 'zuri'
def pool_for(topic, mod_cards, page):
    """pictures that can illustrate a notes page: its own slide pictures, else the topic's cards, else explore pictures, else the guide"""
    if page.get('slide') and page['slide'].get('pics'): return [{'img': x['img'], 'label': x.get('label', '')} for x in page['slide']['pics'] if path_of(x['img'])][:6]
    return None

def convert(path):
    name = os.path.basename(path); m = json.load(open(path, encoding='utf-8'))
    if 'topics' not in m: return False
    done = 0
    for t in m['topics']:
        if any(it['id'] == 'nt' for it in t['items']): continue
        lessons = [it for it in t['items'] if it['type'] == 'lesson']; quiz = [it for it in t['items'] if it['type'] != 'lesson']
        rv = [l for l in lessons if l['id'] == 'rv']; lessons = [l for l in lessons if l['id'] != 'rv']
        pages = [(p, l) for l in lessons for p in l['pages']]
        topic_cards = [c for p, _ in pages if p['type'] == 'cards' for c in p['cards']]
        topic_refs = [{'img': r, 'label': c['front']} for c in topic_cards for r in [card_ref(c)] if r]
        explore_pics = [{'img': r, 'label': p['title']} for p, _ in pages if p['type'] == 'explore' and isinstance(p.get('img'), dict) and p['img'].get('kind') in ('pic', 'cut', 'icon') for r in [explore_ref(p)] if r]
        notes_pages, practice_pages = [], []
        for p, l in pages:
            k = p['type']
            if k == 'notes': notes_pages.append(notes_to_npad(p, topic_refs, explore_pics))
            elif k == 'cards': notes_pages += cards_to_kit(p)
            elif k == 'explore': notes_pages.append(explore_to_kit(p))
            elif k in ('drawsteps', 'hub'): notes_pages.append(p)
            else: practice_pages.append(p)
        items = []
        if notes_pages: items.append({'id': 'nt', 'type': 'lesson', 'title': 'Notes', 'pages': notes_pages})
        if practice_pages: items.append({'id': 'pr', 'type': 'lesson', 'title': 'Practice', 'pages': practice_pages})
        items += [dict(r, title='Revision notes') for r in rv] + quiz; t['items'] = items; done += 1
    if done:
        pk = os.path.join(ROOT, 'content', 'grade9', '_prekit'); os.makedirs(pk, exist_ok=True)
        json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(name, 'topics converted:', done, '| branches per topic:', [len(t['items']) for t in m['topics']]); return True

def explore_ref(p):
    I = p['img']; k = I.get('kind'); key = I.get('key')
    if k == 'cut': return key if path_of(key) else None
    if k == 'pic': return 'pic:' + key if path_of('pic:' + key) else None
    if k == 'icon': return 'icon:' + key if path_of('icon:' + key) else None
    if k == 'char': return 'char:' + key + ':wave' if path_of('char:' + key) else None
    return None

def notes_to_npad(p, topic_refs, explore_pics):
    pics = pool_for(None, None, p)
    if pics is None:
        text = ' '.join(plain(b) for b in p['bullets'])
        hit = [r for r in topic_refs if mentions(r['label'], text)]
        pool = (hit + [r for r in topic_refs if r not in hit])[:5] if topic_refs else explore_pics[:3]
        pics = pool if pool else [{'img': 'char:%s:point' % guide_of(p), 'label': ''}]
    pics = layout(pics); steps = []
    for grp in chunk(p['bullets']):
        txt = ' '.join(plain(b) for b in grp); step = {'t': ''.join('<p>%s</p>' % b for b in grp)}
        on = [i for i, q in enumerate(pics) if q['label'] and mentions(q['label'], txt)]
        if on and len(pics) > 1 and len(on) < len(pics): step['on'] = on
        steps.append(step)
    return {'type': 'npad', 'title': p['title'], 'pics': pics, 'steps': steps}

def cards_to_kit(p):
    cards = p['cards']; refs = [card_ref(c) for c in cards]; guide = guide_of(p)
    if all(refs) and 2 <= len(cards) <= 7:
        items = [{'img': r, 'label': c['front'], 'w': 118, 'h': round(aspect(r) or 1, 2), 'text': c['back']} for c, r in zip(cards, refs)]
        return [{'type': 'explorer', 'title': p['title'], 'intro': 'Click on each highlighted picture to find out more.', 'centre': {'img': 'char:%s:wave' % guide, 'w': 150, 'h': round(aspect('char:%s:wave' % guide) or 1.7, 2)}, 'items': items}]
    out = []   # many cards, or cards without pictures: points revealed one at a time, with their picture where there is one
    for i in range(0, len(cards), 5):
        part = cards[i:i + 5]; pts = [{'t': '<b>%s</b>: %s' % (c['front'], c['back']), **({'img': card_ref(c), 'label': c['front']} if card_ref(c) else {})} for c in part]
        if any('img' in q for q in pts) and not all('img' in q for q in pts): pts = [{k: v for k, v in q.items() if k not in ('img', 'label')} for q in pts]
        out.append({'type': 'reveal', 'title': p['title'] + (' (%d of %d)' % (i // 5 + 1, -(-len(cards) // 5)) if len(cards) > 5 else ''), 'guide': guide, 'points': pts})
    return out

def explore_to_kit(p):
    ref = explore_ref(p)
    if not ref or not p.get('parts'): return p   # drawn diagrams (tool / block / vpl) keep their own page
    a = aspect(ref) or 1; w = min(600, 410 / a); pts = [{'x': q['x'], 'y': q['y'], 'label': q['label'], 'text': q['text']} for q in p['parts']]
    return {'type': 'explorer', 'title': p['title'], 'intro': p.get('hint') or 'Click on each highlighted number to find out more.', 'img': ref, 'pic': {'x': round(10 + (620 - w) / 2), 'y': round((AH - w * a) / 2), 'w': round(w)}, 'points': pts}

# ---------------- revision notes: built from the converted Notes pages, plus recall questions from the topic's quick questions
def rv_sections(nt):
    sec, first = [], True
    for p in nt['pages']:
        k = p['type']
        if k == 'npad':
            bullets = [b for st in p['steps'] for b in re.findall(r'<p>(.*?)</p>', st['t'], re.S)]
            if p['title'].lower().startswith('key inquiry question') and k == 'npad': head, _, rest = p['title'].partition(':'); sec.append({'t': 'tip', 'h': head.strip().capitalize() if rest else 'Key inquiry question', 'p': ('<b>%s</b> ' % rest.strip() if rest.strip() else '') + ' '.join(bullets)}); continue
            if first and len(bullets) >= 2: sec.append({'t': 'def', 'h': p['title'], 'p': ' '.join(bullets[:2])}); sec.append({'t': 'list', 'h': 'More key points', 'items': bullets[2:]}) if bullets[2:] else None; first = False; continue
            first = False; sec.append({'t': 'list', 'h': p['title'], 'items': bullets})
        elif k == 'explorer':
            rows = [['<b>%s</b>' % q['label'], q['text']] for q in (p.get('items') or p.get('points') or [])]
            if rows: sec.append({'t': 'table', 'h': p['title'], 'cols': ['Item' if p.get('items') else 'Part', 'What to know'], 'rows': rows})
        elif k == 'reveal': sec.append({'t': 'list', 'h': p['title'], 'items': [q['t'] for q in p['points']]})
    return [x for x in sec if x]
def rv_exam(quiz):
    qs = quiz.get('questions', []) if quiz else []; out, kinds = [], set()
    for q in qs:
        t = q.get('type', 'mcq')
        if t == 'image' or q.get('image') or re.search(r'\b(picture|image|diagram|shown|pictured|photograph|below|above|this (label|substance|drawing|sketch|symbol|sign|item|tool))\b', q.get('q', ''), re.I): continue   # these need the picture, which a text sheet cannot show
        if t in kinds and len(out) < 2: continue
        if t == 'tf': out.append({'q': 'True or false? <i>%s</i> (1 mark)' % q['q'].rstrip('.'), 'a': ('True.' if q['answer'] else 'False.') + (' ' + (q.get('right') if q['answer'] else q.get('wrong') or '') if (q.get('right') if q['answer'] else q.get('wrong')) else '')})
        elif t == 'fill': out.append({'q': 'Complete the sentence: <i>%s</i> (%d marks)' % (re.sub(r'\{\d+\}', '______', q['text']), len(q['answers'])), 'a': re.sub(r'\{(\d+)\}', lambda mm: '<b>%s</b>' % q['answers'][int(mm.group(1)) - 1], q['text'])})
        elif 'options' in q:
            import hashlib
            # A stable order gives reproducible sheets without making every
            # first option (or first three options) the correct answer.
            ordered = [o for _,o in sorted(enumerate(q['options']),key=lambda pair:hashlib.sha256((q.get('q','')+'|'+str(pair[0])+'|'+str(pair[1].get('text')or pair[1].get('label'))).encode('utf-8')).digest())]
            ok = [o.get('text') or o.get('label') for o in ordered if o.get('correct')]
            if not ok or None in ok: continue
            opts = [o.get('text') or o.get('label') for o in ordered]
            out.append({'q': '%s (%d mark%s)<div class="rv-opts">%s</div>' % (q['q'], len(ok), '' if len(ok) == 1 else 's', ' &nbsp;|&nbsp; '.join('<b>%s.</b> %s' % ('ABCDEF'[i], t) for i, t in enumerate(opts))), 'a': '; '.join(ok) + '.'})
        kinds.add(t)
        if len(out) >= 3: break
    return out
def add_revision(path):
    m = json.load(open(path, encoding='utf-8')); n = 0
    if 'topics' not in m: return
    for i, t in enumerate(m['topics']):
        t['items'] = [it for it in t['items'] if not (it['id'] == 'rv' and it['pages'][0].get('auto') and not it['pages'][0].get('v'))]   # rebuild generated sheets; hand-written ones (4.1, 4.2) are kept
        if any(it['id'] == 'rv' for it in t['items']): continue
        nt = next((it for it in t['items'] if it['id'] == 'nt'), None)
        if not nt: continue
        quiz = next((it for it in t['items'] if it['type'] == 'quiz'), None); oc = m['outcomes'][i] if i < len(m.get('outcomes', [])) else None
        kiq = ' Key inquiry %s: %s' % ('question' if len(m.get('kiq', [])) == 1 else 'questions', ' '.join('<i>%s</i>' % q for q in m.get('kiq', []))) if m.get('kiq') else ''
        page = {'type': 'revnotes', 'auto': True, 'title': t['title'], 'outcome': '%s%s.%s' % (oc['text'] if oc else t['title'], ' (KICD outcome %s)' % oc['id'] if oc else '', kiq), 'sections': rv_sections(nt), 'exam': rv_exam(quiz)}
        at = next(j for j, it in enumerate(t['items']) if it['id'] == 'pr') + 1 if any(it['id'] == 'pr' for it in t['items']) else 1
        t['items'].insert(at, {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes', 'pages': [page]}); n += 1
    if n: json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(os.path.basename(path), 'revision sheets added:', n)

def add_activities(path):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from activities import ACT
    m = json.load(open(path, encoding='utf-8')); pre = os.path.basename(path)[:3]; n = 0
    if 'topics' not in m: return
    for t in m['topics']:
        a = ACT.get((pre, t['id']))
        pr = next((it for it in t['items'] if it['id'] == 'pr'), None)
        if not a or (pr and any(p['type'] == 'activity' for p in pr['pages'])): continue
        if not pr: pr = {'id': 'pr', 'type': 'lesson', 'title': 'Practice', 'pages': []}; t['items'].insert(next((j for j, it in enumerate(t['items']) if it['id'] == 'nt'), -1) + 1, pr)
        mats = [x for x in a['materials'] if path_of(x['img'])]
        guide = next((p.get('guide') or p.get('char') for it in t['items'] for p in it.get('pages', []) if p.get('guide') or p.get('char')), 'zuri')
        page = {'type': 'activity', 'title': a['title'], 'intro': a['intro'], 'tasks': a['tasks'], 'materials': mats, 'guide': guide}
        if a.get('safety'): page['safety'] = a['safety']
        pr['pages'].append(page); n += 1
    if n: json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(os.path.basename(path), 'activity zones added:', n)

def fixups(path):
    """tidy-ups applied to already converted pages (idempotent): long 'Key inquiry question: ...' titles move into the notepad text"""
    m = json.load(open(path, encoding='utf-8')); n = 0
    if 'topics' not in m: return
    for t in m['topics']:
        for it in t['items']:
            for p in it.get('pages', []):
                if p.get('type') == 'npad' and len(p['pics']) == 1 and p['pics'][0]['img'].startswith('char:') and 'poses' not in p: p['poses'] = ['point', 'think', 'wave', 'point']; n += 1   # a picture-less page: the guide changes pose on each step
                if p.get('type') == 'npad' and p['title'].lower().startswith('key inquiry question') and ':' in p['title']:
                    head, _, rest = p['title'].partition(':'); p['title'] = head.strip(); p['steps'][0]['t'] = '<p><b>%s</b></p>' % rest.strip() + p['steps'][0]['t']; n += 1
    if n: json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(os.path.basename(path), 'key inquiry titles tidied:', n)

if __name__ == '__main__':
    files = [os.path.join(D, f) if not os.path.isabs(f) else f for f in sys.argv[1:] if not f.startswith('--')] or [f for f in sorted(glob.glob(os.path.join(D, '*.json'))) if os.path.basename(f)[:3] != '4-1']
    pk = os.path.join(ROOT, 'content', 'grade9', '_prekit'); os.makedirs(pk, exist_ok=True)
    redo = '--redo' in sys.argv
    for f in files:
        bak = os.path.join(pk, os.path.basename(f))
        if not os.path.exists(bak): shutil.copy(f, bak)
        elif redo and os.path.basename(f)[:3] not in ('4-1',): shutil.copy(bak, f)   # --redo: convert again from the saved original
        convert(f); fixups(f); add_activities(f); add_revision(f)
