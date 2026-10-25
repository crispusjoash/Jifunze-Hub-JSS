"""Static audit of Grade 9 modules against the KICD text: outcomes, key inquiry questions, assessment coverage, notes coverage, structure."""
import json, os, re, glob
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(R, 'content', 'grade9', 'pre-technical')
txt = open(os.path.join(R, 'references', 'g9-pts.txt'), encoding='utf-8', errors='ignore').read()
cm = json.load(open(os.path.join(D, 'curriculum-map.json'), encoding='utf-8'))
norm = lambda s: re.sub(r'[^a-z ]', '', re.sub(r'\s+', ' ', s.lower())).strip()
words = lambda s: set(w for w in norm(s).split() if len(w) > 3)
# KICD outcome blocks: text between "By the end of the sub" and "The learner is guided" (repeated per sub-strand, in curriculum order)
blocks = re.findall(r'By the end of the sub[\s-]*strand,?\s*the learner\s*should\s*be able\s*to:(.*?)The learner is\s*guided', txt, re.S)
def split_out(b):
    b = re.sub(r'\s+', ' ', b); parts = re.split(r'(?:(?<=\s)|^)[a-h]\) ', b); return [p.strip(' ,.;') for p in parts if p.strip()]
kicd = [split_out(b) for b in blocks]
kiqs = re.findall(r'Suggested Key\s*Inquiry\s*Question\(s\)(.*?)(?:Core Competencies|\Z)', txt, re.S)
mods = [(s['id'], x) for st in cm['strands'] for s in [st] for x in st['subStrands']]
print('KICD outcome blocks found:', len(kicd), '| modules:', len(mods))
tot = 0
for k, (_, x) in enumerate(mods):
    m = json.load(open(os.path.join(D, x['file']), encoding='utf-8')); issues = []
    sc = lambda blk: sum(max([len(words(o['text']) & words(t)) / max(1, len(words(t))) for o in m['outcomes']] or [0]) for t in blk) / max(1, len(blk))
    ko = max(kicd, key=sc) if kicd else []
    ko_i = kicd.index(ko)
    if len(ko) != len(m['outcomes']): issues.append(f'outcome count {len(m["outcomes"])} vs KICD {len(ko)}')
    for kt in ko:
        b = words(kt); ov = max(len(words(o['text']) & b) / max(1, len(b)) for o in m['outcomes'])
        if ov < .7: issues.append(f'KICD outcome not matched ({ov:.0%}): "{kt}"')
    qs = m['assessment']['questions']
    for o in m['outcomes']:
        n = sum(1 for q in qs if q.get('outcome') == o['id'])
        if n < 4: issues.append(f'assessment covers outcome {o["id"]} with only {n} questions')
    tp = {t['id']: t for t in m['topics']}
    if len(m['topics']) != len(m['outcomes']): issues.append('topics != outcomes')
    for t in m['topics']:
        items = t['items']; qz = [i for i in items if i['type'] == 'quiz']; ls = [i for i in items if i['type'] == 'lesson']
        if not qz: issues.append(f'topic {t["id"]} has no quiz')
        elif sum(len(q['questions']) for q in qz) < 5: issues.append(f'topic {t["id"]} quiz has fewer than 5 questions')
        if not ls: issues.append(f'topic {t["id"]} has no lesson')
        for q in (qq for z in qz for qq in z['questions']):
            if q.get('type') in (None, 'mcq') and not any(o['correct'] for o in q['options']): issues.append('mcq without correct option')
            if q.get('type') == 'image' and sum(1 for o in q['options'] if o.get('correct')) != 1: issues.append('image q needs one correct')
    # key inquiry question must be answered in the notes
    notes_txt = norm(' '.join(json.dumps(p) for t in m['topics'] for i in t['items'] if i['type'] == 'lesson' for p in i['pages']))
    for kq in m.get('kiq', []):
        kw = words(kq)
        if not any(norm(kq)[:40] in notes_txt for _ in [0]) and len(kw & set(notes_txt.split())) < len(kw) - 1: issues.append(f'KIQ words not found in notes: {kq}')
        if kq.lower().strip('? ') not in ' '.join(json.dumps(p).lower() for t in m['topics'] for i in t['items'] if i['type'] == 'lesson' for p in i['pages']) and 'Key inquiry' not in ' '.join(json.dumps(p) for t in m['topics'] for i in t['items'] if i['type'] == 'lesson' for p in i['pages']): issues.append(f'no dedicated KIQ notes page for: {kq}')
    if not m['glossary'] or not m['game']['rounds']: issues.append('missing glossary or game')
    print(f'\n{x["id"]} {x["title"]}: outcomes {len(m["outcomes"])}, assessment {len(qs)}, kiq {len(m.get("kiq", []))}', '-> OK' if not issues else '')
    for s in issues: print('   !', s); tot += 1
print('\nIssues:', tot)
