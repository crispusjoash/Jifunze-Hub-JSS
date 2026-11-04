"""Repairs question data that the checks found (not mathematics, whose quizzes come from their own builders):
  * a multiple-choice question that offers the same wrong answer twice gets another wrong answer from the same lesson;
  * a question repeated word for word inside one quiz is removed the second time.
Idempotent.  Usage: python scripts/fix-question-data.py"""
import json, glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(t or ''))).strip()
def latin(t): return not re.search(r'[؀-ۿ一-鿿]', t)
n_opt = n_q = 0
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    parts = f.replace(os.sep, '/').split('/')
    if parts[-2] in ('mathematics', '_prekit') or parts[-1] == 'curriculum-map.json': continue
    m = json.load(open(f, encoding='utf-8')); ch = False
    quizzes = [it for t in m.get('topics', []) for it in t.get('items', []) if it.get('type') == 'quiz']
    if m.get('assessment'): quizzes.append(m['assessment'])
    pool = []
    for it in quizzes:
        for q in it.get('questions', []):
            for o in q.get('options') or []:
                if isinstance(o.get('text'), str) and o['text'] not in pool: pool.append(o['text'])
    for it in quizzes:
        seen = set(); keep = []
        for q in it.get('questions', []):
            key = plain(q.get('q') or q.get('text')).lower()
            if key and key != 'fill the gaps' and q.get('type') != 'fill' and key in seen: n_q += 1; ch = True; continue
            seen.add(key); keep.append(q)
            have = [o.get('text') for o in q.get('options') or [] if isinstance(o.get('text'), str)]
            if len(set(have)) == len(have): continue
            used = set()
            for o in q['options']:
                t = o.get('text')
                if t in used and not o.get('correct'):
                    new = next((x for x in pool if x not in have and latin(x) == latin(t) and abs(len(x) - len(t)) < 25), None)
                    if new: o['text'] = new; have.append(new); n_opt += 1; ch = True
                used.add(o.get('text'))
        it['questions'] = keep
    if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('replaced %d repeated options, removed %d repeated questions' % (n_opt, n_q))
