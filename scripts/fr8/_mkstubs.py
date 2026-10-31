"""Rewrites the module stubs fr<G>_<s>_<t>.py from _themes.py.  Usage: python scripts/fr7/_mkstubs.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); G = os.path.basename(HERE)[2:]
sys.path.insert(0, HERE)
from _themes import THEMES
from _gen import SKILL
for si, sk in ((1, 'ls'), (2, 'rd'), (3, 'wr')):
    for ti, th in enumerate(THEMES):
        t = '%s: %s' % (th['short'], SKILL[sk][0]); i = '%d-%d' % (si, ti + 1)
        open(os.path.join(HERE, 'fr%s_%d_%d.py' % (G, si, ti + 1)), 'w', encoding='utf-8').write('"""French Grade %s: %d.%d %s"""\nfrom _gen import *\n\nID, TITLE = "%s", "%s"\nMOD, OUT = module_for("%s", %d, ID, TITLE)\n\n\ndef module():\n    return MOD\n' % (G, si, ti + 1, t, i, t, sk, ti))
