"""Builds content/grade8/mathematics/: curriculum-map.json and one module json per scripts/maths8/m8_*.py.
Usage: python scripts/build-math8.py"""
import json, os, sys, importlib, glob, re
from integer_story import attach as attach_integer_story
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths8'))
OUT = os.path.join(HERE, '..', 'content', 'grade8', 'mathematics'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Numbers', [('1.1', 'Integers', 6), ('1.2', 'Fractions', 6), ('1.3', 'Decimals', 8), ('1.4', 'Squares and Square Roots', 6), ('1.5', 'Rates, Ratio, Proportions and Percentages', 10)]),
       ('2', 'Algebra', [('2.1', 'Algebraic Expressions', 9), ('2.2', 'Linear Equations', 10)]),
       ('3', 'Measurements', [('3.1', 'Circles', 8), ('3.2', 'Area', 10), ('3.3', 'Money', 8)]),
       ('4', 'Geometry', [('4.1', 'Geometrical Constructions', 12), ('4.2', 'Coordinates and Graphs', 14), ('4.3', 'Scale Drawing', 14), ('4.4', 'Common Solids', 16)]),
       ('5', 'Data Handling and Probability', [('5.1', 'Data Presentation and Interpretation', 10), ('5.2', 'Probability', 7)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'maths8', 'm8_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    if m.ID == '1-1': attach_integer_story(mod)
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o['text'] for o in mod['outcomes']]); print('wrote', name)
strands = []
for sid, st, subs in MAP:
    strands.append({'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]})
json.dump({'source': 'KICD Mathematics Grade 8 curriculum design (2024). Outcomes are paraphrased.', 'grade': 8, 'learningArea': 'Mathematics', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
