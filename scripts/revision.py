"""Revision notes, version 2: every topic's sheet is a list of QUESTION headings that answer the KICD outcomes and the key inquiry
question, each with full notes, tables and diagrams.  The content is authored in scripts/rv/*.py (one file per strand) using the helpers below;
pictures and labelled diagrams are looked up from the topic's own Notes pages so they stay in step with what the learner has seen.
Usage: python scripts/revision.py [module json ...]   (default: every Grade 9 module).  Run after kitmod.py (rebuild-g9.sh does)."""
import json, os, sys, glob, re, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitmod import path_of, rv_exam, D, aspect

# ---- authoring helpers -------------------------------------------------------------------------------
def Q(h, *blocks, kiq=False): return {'t': 'q', 'h': h, 'kiq': kiq, 'b': list(blocks)}
def P(s): return {'k': 'p', 'p': s}
def UL(*items): return {'k': 'ul', 'items': list(items)}
def OL(*items): return {'k': 'ol', 'items': list(items)}
def TB(cols, *rows): return {'k': 'table', 'cols': list(cols), 'rows': [list(r) for r in rows]}
def BOX(s, h='Remember'): return {'k': 'box', 'p': s, 'h': h}
def FIG(cap, *imgs): return {'k': 'fig', 'cap': cap, 'imgs': [{'img': i[0], 'cap': i[1], **({'d': i[2]} if len(i) > 2 else {})} for i in imgs]}
def LAB(title, cap=None, w=None): return {'k': 'lab', 'from': title, 'cap': cap, 'w': w}      # numbered parts on the picture of a Notes 'explorer' page
def GAL(title, cap=None, only=None): return {'k': 'gal', 'from': title, 'cap': cap, 'only': only}  # the pictures of a Notes cluster page, with captions and one line each
def DIA(kind, cap=None, **kw): return {'k': 'dia', 'cap': cap, 'd': {'type': kind, **kw}}

def resolve(b, nt):
    """turn LAB / GAL requests into concrete blocks using the topic's Notes pages"""
    if b['k'] not in ('lab', 'gal'): return b
    pg = next((p for p in nt['pages'] if p.get('title') == b['from'] and p['type'] == 'explorer'), None)
    if not pg: print('  !! no explorer page called', repr(b['from'])); return None
    if b['k'] == 'lab':
        if not pg.get('points') or not pg.get('img'): print('  !! page has no labelled picture:', b['from']); return None
        pic = pg['pic']; a = aspect(pg['img']) or 1; ph = pic['w'] * a
        labels = [{'x': q['x'], 'y': q['y'], 't': q['label'], 'd': q['text']} for q in pg['points']]
        return {'k': 'lab', 'img': pg['img'], 'cap': b['cap'] or pg['title'], 'w': b['w'] or int(min(340, max(220, pic['w'] * 0.62))), 'labels': labels}
    items = pg.get('items')
    if not items: print('  !! page has no pictures:', b['from']); return None
    imgs = [{'img': q['img'], 'cap': q['label'], 'd': re.sub(r'<[^>]+>', '', q['text']).split('. ')[0].rstrip('.') + '.'} for q in items if not b['only'] or q['label'] in b['only']]
    return {'k': 'fig', 'cap': b['cap'], 'imgs': imgs}

def load_data():
    data = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'rv', 'rv_*.py'))):
        mod = importlib.import_module('rv.' + os.path.basename(f)[:-3]); data.update(mod.build({n: globals()[n] for n in ('Q', 'P', 'UL', 'OL', 'TB', 'BOX', 'FIG', 'LAB', 'GAL', 'DIA')}))
    return data

def build(path, data):
    m = json.load(open(path, encoding='utf-8'))
    if 'topics' not in m: return
    key = os.path.basename(path)[:3]; n = 0
    for i, t in enumerate(m['topics']):
        secs = data.get((key, t['id']))
        if not secs: continue
        nt = next((it for it in t['items'] if it['id'] == 'nt'), None); quiz = next((it for it in t['items'] if it['type'] == 'quiz'), None)
        if not nt: continue
        out = []
        for s in secs:
            blocks = [resolve(b, nt) for b in s['b']]
            blocks = [b for b in blocks if b]
            out.append({**s, 'b': blocks})
        oc = m['outcomes'][i] if i < len(m.get('outcomes', [])) else None
        page = {'type': 'revnotes', 'auto': True, 'v': 2, 'title': t['title'], 'outcome': '%s%s' % (oc['text'] if oc else t['title'], ' (KICD outcome %s)' % oc['id'] if oc else ''), 'sections': out, 'exam': rv_exam(quiz)}
        t['items'] = [it for it in t['items'] if it['id'] != 'rv']
        at = next((j for j, it in enumerate(t['items']) if it['id'] == 'pr'), 0) + 1
        t['items'].insert(at, {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes', 'pages': [page]}); n += 1
    if n: json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(os.path.basename(path), 'revision sheets written:', n)

if __name__ == '__main__':
    data = load_data()
    files = [os.path.join(D, os.path.basename(f)) for f in sys.argv[1:]] or sorted(glob.glob(os.path.join(D, '*.json')))
    for f in files: build(f, data)
