"""usage: python scripts/wire_ext.py m_3_4 "x_3_4" "[('Speed, velocity and acceleration', 4), ...]"
Wires extra-topic files (scripts/maths/x_*.py, see mathmod.combine) into a module builder and gives the module its topic groups (the nested mind map)."""
import sys, re
name, exts, groups = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
p = 'scripts/maths/%s.py' % name; s = open(p, encoding='utf-8').read()
if 'combine(' in s: sys.exit('already wired')
a = '    return assemble(ID, TITLE, KIQ, OUT,'; assert a in s
k = s.index(a); end = s.index('\n', k) if '\n' in s[k:] else len(s); line = s[k:end]
assert line.rstrip().endswith('])'), 'unexpected end of assemble call'
new = '    import %s\n    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, [%s])\n' % (', '.join(exts), ', '.join(exts))
line = line.replace('assemble(ID, TITLE, KIQ, OUT,', 'assemble(ID, TITLE, KIQ, O2,').rstrip()[:-1] + ', groups=%s)' % groups
s = s[:k] + new + line + s[end:]
open(p, 'w', encoding='utf-8').write(s); print('wired', name)
