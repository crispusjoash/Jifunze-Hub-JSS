DIR = 'german'; AREA = 'German'; GRADE = 8; SOURCE = 'KICD German Grade 8 curriculum design (2024). Outcomes are paraphrased.'
from _themes import THEMES
from _gen import SKILL
MAP = [(str(si), nm, [('%d.%d' % (si, i + 1), '%s: %s' % (th['short'], SKILL[sk][0]), SKILL[sk][1]) for i, th in enumerate(THEMES)]) for si, nm, sk in ((1, 'Listening and Speaking', 'ls'), (2, 'Reading', 'rd'), (3, 'Writing', 'wr'))]
