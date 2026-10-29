"""Shared helper for the extra-concept modules (more_ss8.py, more_cre8.py ...).  make(dir, prefix) loads <prefix>1.py, <prefix>2.py ... from that folder;
each defines EXTRA[(module id, topic number)] (beats, revs, worked, quiz, prac to add to that topic) and GLOSS[module id] (extra glossary terms).
Returns (EXTRA, GLOSS, extend) where extend(ID, T) merges the extras into a module's topic list."""
import copy, os, sys, importlib

def make(folder, prefix, nmax=12):
    sys.path.insert(0, folder)
    EXTRA, GLOSS = {}, {}
    for n in range(1, nmax + 1):
        try: m = importlib.import_module('%s%d' % (prefix, n))
        except ImportError: continue
        EXTRA.update(getattr(m, 'EXTRA', {}))
        for k, v in getattr(m, 'GLOSS', {}).items(): GLOSS.setdefault(k, []).extend(v)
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
    return EXTRA, GLOSS, extend
