"""Readable titles for the language subjects (English, Kiswahili, French, German, Arabic, Mandarin).
The KICD themes and outcomes ("Personal Responsibility", "Identify and use different types of nouns") are replaced by the key topic names ("Nouns").
Data: art/titles/grade<N>-<subject folder>.json
  {"modules": {"1-1": "New module title"},                  module = the file 1-1-*.json and its entry in curriculum-map.json (sub-strand 1.1)
   "strands": {"1": "New strand title"},                    optional; a strand with a single module takes that module's new title
   "topics":  {"1-1/t1": "Nouns", ...}}                     topic ids as in the module file
Run last (after the pictures): python scripts/retitle.py        Idempotent: titles are replaced by id, so running it again changes nothing.
Every other place the old title appears in the module (board titles, "<topic>: worked examples", revision notes) is rewritten with the new one."""
import json, os, glob, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def rewrite(o, old, new):
    """string values equal to the old title, or starting with 'old: ' / 'old - ', get the new title"""
    if isinstance(o, dict): return {k: rewrite(v, old, new) for k, v in o.items()}
    if isinstance(o, list): return [rewrite(v, old, new) for v in o]
    if isinstance(o, str) and old and old != new:
        if o == old: return new
        for sep in (': ', ' - ', ' | '):
            if o.startswith(old + sep): return new + o[len(old):]
    return o

def relabel(o, old, new):
    """'topic' labels (assessment questions, outcomes list: shown as 'topics to look at again') follow the new title; the KICD outcome sentences stay"""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'topic' and v == old: o[k] = new
            else: relabel(v, old, new)
    elif isinstance(o, list):
        for v in o: relabel(v, old, new)

def run():
    changed = {'modules': 0, 'topics': 0, 'strands': 0}
    for tf in sorted(glob.glob(os.path.join(R, 'art', 'titles', 'grade*-*.json'))):
        g, sub = re.match(r'grade(\d)-(.+)\.json', os.path.basename(tf)).groups()
        T = json.load(open(tf, encoding='utf-8')); d = os.path.join(R, 'content', 'grade' + g, sub)
        if not os.path.isdir(d): print('no folder for', tf); continue
        mp = os.path.join(d, 'curriculum-map.json'); cmap = json.load(open(mp, encoding='utf-8')); mapch = False
        for f in sorted(glob.glob(os.path.join(d, '[0-9]*-*.json'))):
            stem = '-'.join(os.path.basename(f).split('-')[:2]); topics = {k.split('/')[1]: v for k, v in T.get('topics', {}).items() if k.split('/')[0] == stem}
            newm = T.get('modules', {}).get(stem)
            if not topics and not newm: continue
            m = json.load(open(f, encoding='utf-8')); ch = False
            for t in m.get('topics', []):
                nt = topics.get(t['id'])
                if nt and nt != t['title']:
                    old = t['title']; t['title'] = nt; ch = True; changed['topics'] += 1
                    t['items'] = rewrite(t['items'], old, nt); relabel(m, old, nt)
            if newm and newm != m['title']:
                old = m['title']; m['title'] = newm; ch = True; changed['modules'] += 1
                sid = stem.replace('-', '.')
                for s in cmap['strands']:
                    for x in s['subStrands']:
                        if x['id'] == sid and x['title'] != newm:
                            x['title'] = newm; mapch = True
                            if len(s['subStrands']) == 1 and s['title'] != newm and str(s['id']) not in T.get('strands', {}): s['title'] = newm; changed['strands'] += 1
            if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        for sid, title in T.get('strands', {}).items():
            for s in cmap['strands']:
                if str(s['id']) == str(sid) and s['title'] != title: s['title'] = title; mapch = True; changed['strands'] += 1
        if mapch: json.dump(cmap, open(mp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('retitled', changed)

if __name__ == '__main__': run()
