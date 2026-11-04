"""True/False questions were 87% True, so always answering True nearly passed.  This turns some True statements into False ones by negating the main verb, which keeps them correct
("A ramp is used to move loads." -> "A ramp is not used to move loads.", answer False).  Only short, simple statements with one main verb are touched; the religious subjects
and anything with a condition, a list of choices or an absolute word are left as they are.  Aims at about 35% False in each lesson.  Marked '_neg', so it is idempotent.
Usage: python scripts/balance-truefalse.py [--show]"""
import json, glob, os, re, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
SKIP = {'_prekit', 'christian-religious-education', 'islamic-religious-education', 'hindu-religious-education'}
VERB = re.compile(r'\b(is|are|can|should|must|will|was|were)\b')
BAD = re.compile(r"\b(not|no|never|none|nobody|only|always|all|every|each|any|some|most|many|few|or|if|when|while|because|that|which|who|whose|than|unless|until|cannot|both|either|neither|without|must not|same|also|so|but)\b|[,;:\"“”?()=×÷+%<>\d]|n't", re.I)
ALLOWED_START = re.compile(r"^[A-Z][a-z'-]+( [a-z'-]+){0,6} (is|are|can|should|must|will|was|were) ")
def negate(s):
    if BAD.search(s) or len(s) > 100 or not s.endswith('.') or not ALLOWED_START.match(s): return None
    v = VERB.findall(s)
    if len(v) != 1: return None
    return VERB.sub(lambda m: 'cannot' if m.group(1) == 'can' else m.group(1) + ' not', s, count=1)
n = 0; show = []
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    a = f.replace(os.sep, '/').split('/'); folder = a[-2]
    if folder in SKIP or a[-1] == 'curriculum-map.json': continue
    m = json.load(open(f, encoding='utf-8')); ch = False
    qz = [it for t in m.get('topics', []) for it in t.get('items', []) if it.get('type') == 'quiz']
    if m.get('assessment'): qz.append(m['assessment'])
    tf = [q for it in qz for q in it.get('questions', []) if q.get('type') == 'tf']      # most quizzes have one or two, so the balance is per lesson
    need = round(len(tf) * .35) - sum(1 for q in tf if not q.get('answer'))
    cand = sorted((q for q in tf if q.get('answer') and not q.get('right') and not q.get('wrong') and negate(q.get('q', ''))), key=lambda q: zlib.crc32(q['q'].encode()))
    seen = {}
    for q in cand[:max(0, need)]:
        old = q['q']; q['q'] = negate(old); q['answer'] = False; q['_neg'] = 1; n += 1; ch = True; show.append((folder, q['q']))
    for q in tf:      # a statement used in a topic quiz and again in the assessment stays the same in both
        if q.get('_neg'): seen[q['q'].replace(' not ', ' ').replace('cannot', 'can')] = q
    for q in tf:
        if not q.get('_neg') and q.get('answer') and q.get('q') in seen: q['q'] = seen[q['q']]['q']; q['answer'] = False; q['_neg'] = 1; n += 1; ch = True
    if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('true/false: %d true statements turned into false ones' % n)
if '--show' in sys.argv:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for r in show[:: max(1, len(show) // 70)]: print(' ', r[0][:14], '|', r[1])
