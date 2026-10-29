"""Extra Grade 8 IRE content from the rationalised Grade 8 IRE lesson notes (Downloads/RATIONALISED-GRADE-8-IRE-NOTES.pdf), merged into the module specs.
The notes were used as a checklist; the wording is our own and a few points in them were corrected (see the headers of ire_x*.py).
EXTRA[(module id, topic number)] gives extra beats, revision sections, quiz questions and practice items; GLOSS[module id] gives extra glossary terms."""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
EXTRA, GLOSS = {}, {}
for _n in range(1, 9):
    try: _m = __import__('ire_x%d' % _n)
    except ImportError: continue
    EXTRA.update(_m.EXTRA)
    for _k, _v in _m.GLOSS.items(): GLOSS.setdefault(_k, []).extend(_v)

def extend(ID, T):
    T = copy.deepcopy(T)
    for (mid, n), ex in EXTRA.items():
        if mid != ID or n - 1 >= len(T): continue
        t = T[n - 1]
        t['beats'] = list(t['beats']) + list(ex.get('beats', []))
        if ex.get('revs'): t['revs'] = list(t.get('revs') or [t['rev']]) + list(ex['revs'])
        t['worked'] = list(t.get('worked') or []) + list(ex.get('worked', []))
        t['quiz'] = list(t['quiz']) + list(ex.get('quiz', []))
        t['prac'] = list(t['prac']) + list(ex.get('prac', []))
    return T
