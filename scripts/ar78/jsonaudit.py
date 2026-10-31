"""Every Arabic token in the built modules must trace to the verified lexicon (see audit.py)."""
import os, re, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import forms, trace
from fetch_check import norm
G = sys.argv[1]; F = forms(); bad = {}
def walk(o, f):
    if isinstance(o, str): yield from [(f, o)]
    elif isinstance(o, list):
        for x in o: yield from walk(x, f)
    elif isinstance(o, dict):
        for x in o.values(): yield from walk(x, f)
n = 0
for f in sorted(glob.glob('content/grade%s/arabic/*.json' % G)):
    d = json.load(open(f, encoding='utf-8'))
    for _, s in walk(d, os.path.basename(f)):
        for run in re.findall('[؀-ۿ]+', s):
            n += 1
            t = norm(re.sub('[،؛؟٪-٭]', '', run))
            if not t or len(t) == 1: continue
            if not trace(t, F): bad.setdefault(t, set()).add(os.path.basename(f)[:5])
for t, fs in sorted(bad.items()): print(t, sorted(fs))
print(n, 'Arabic runs;', len(bad), 'untraced')
