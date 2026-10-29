"""hookext.py <folder> <moduleprefix> : makes every <folder>/<folder>_*.py spec use the extra-concept module <moduleprefix> (more_xxx.py) for its topics and glossary.
Usage: python scripts/hookext.py ss8 more_ss8"""
import sys, re, glob, os
folder, mod = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
for p in sorted(glob.glob(os.path.join(here, folder, folder + '_*.py'))):
    s = open(p, encoding='utf-8').read()
    if mod in s: continue
    s = s.replace('from swmod import *', 'from swmod import *\nimport ' + mod, 1)
    s, n = re.subn(r'return build\(ID, TITLE, KIQ, OUT, GLOSS, T, GAME', 'return build(ID, TITLE, KIQ, OUT, GLOSS + %s.GLOSS.get(ID, []), %s.extend(ID, T), GAME' % (mod, mod), s)
    print(os.path.basename(p), n)
    open(p, 'w', encoding='utf-8').write(s)
