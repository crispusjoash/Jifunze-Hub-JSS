"""Grade 7 Mathematics: extra concepts merged into the module specs (checked against the KICD Grade 7 design; wording and worked answers are our own).
EXTRA[(module, topic number)] holds extra beats, revision sections, worked examples, practice and quiz items;
GLOSS[module] holds extra glossary terms; extend(ID, T) merges them into the topic list of a module spec and adds the worked examples of worked7.py."""
import copy

M = '−'
EXTRA = {}
GLOSS = {}
for _m in ('more7_1', 'more7_2', 'more7_3'):
    try:
        _x = __import__(_m); EXTRA.update(_x.EXTRA)
        for _k, _v in _x.GLOSS.items(): GLOSS[_k] = GLOSS.get(_k, []) + list(_v)
    except ImportError: pass

def extend(ID, T):
    """T with the extra boards, revision sections, practice and quiz items added to the matching topics, and the worked examples of every topic"""
    T = copy.deepcopy(T)
    try:
        import worked7
        WK = worked7.WORKED
    except ImportError: WK = {}
    for (mid, n), ex in EXTRA.items():
        if mid != ID or n - 1 >= len(T): continue
        t = T[n - 1]
        t['beats'] = list(t['beats']) + list(ex.get('beats', []))
        if ex.get('revs'): t['revs'] = list(t.get('revs') or [t['rev']]) + list(ex['revs'])
        t['quiz'] = list(t['quiz']) + list(ex.get('quiz', []))
        t['prac'] = list(t['prac']) + list(ex.get('prac', []))
        if ex.get('worked'): t['worked'] = list(t.get('worked') or []) + list(ex['worked'])
    for i, t in enumerate(T):
        extra = WK.get((ID, i + 1), [])
        have = list(t.get('worked') or [])
        seen = set(q for q, s, a in have)
        t['worked'] = have + [e for e in extra if e[0] not in seen]
        if not t['worked']: t.pop('worked')
    return T
