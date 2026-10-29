"""Builds content/grade7/mathematics/: curriculum-map.json and one module json per scripts/maths7/m7_*.py.
Usage: python scripts/build-math7.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths7'))
import mathspec; mathspec.GRADE = 7
OUT = os.path.join(HERE, '..', 'content', 'grade7', 'mathematics'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Numbers', [('1.1', 'Whole Numbers', 20), ('1.2', 'Factors', 7), ('1.3', 'Fractions', 9), ('1.4', 'Decimals', 6), ('1.5', 'Squares and Square Roots', 5)]),
       ('2', 'Algebra', [('2.1', 'Algebraic Expressions', 5), ('2.2', 'Linear Equations', 6), ('2.3', 'Linear Inequalities', 8)]),
       ('3', 'Measurements', [('3.1', 'Pythagorean Relationship', 4), ('3.2', 'Length', 6), ('3.3', 'Area', 8), ('3.4', 'Volume and Capacity', 8), ('3.5', 'Time, Distance and Speed', 8), ('3.6', 'Temperature', 6), ('3.7', 'Money', 12)]),
       ('4', 'Geometry', [('4.1', 'Angles', 10), ('4.2', 'Geometrical Constructions', 12)]),
       ('5', 'Data Handling and Probability', [('5.1', 'Data Handling', 10)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'maths7', 'm7_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT]); print('wrote', name)
strands = []
for sid, st, subs in MAP:
    strands.append({'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]})
json.dump({'source': 'KICD Mathematics Grade 7 curriculum design (2024). Outcomes are paraphrased.', 'grade': 7, 'learningArea': 'Mathematics', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
