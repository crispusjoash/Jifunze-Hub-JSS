"""Builds content/grade9/mathematics/: curriculum-map.json and one module json per scripts/maths/m_*.py.
Usage: python scripts/build-math.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
OUT = os.path.join(HERE, '..', 'content', 'grade9', 'mathematics'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Numbers', [('1.1', 'Integers', 5), ('1.2', 'Cubes and Cube Roots', 5), ('1.3', 'Indices and Logarithms', 6), ('1.4', 'Compound Proportions and Rates of Work', 12)]),
       ('2', 'Algebra', [('2.1', 'Matrices', 8), ('2.2', 'Equations of a Straight Line', 15), ('2.3', 'Linear Inequalities', 6)]),
       ('3', 'Measurements', [('3.1', 'Area', 8), ('3.2', 'Volume of Solids', 8), ('3.3', 'Mass, Volume, Weight and Density', 8), ('3.4', 'Time, Distance and Speed', 10), ('3.5', 'Money', 7), ('3.6', 'Approximations and Errors', 5)]),
       ('4', 'Geometry', [('4.1', 'Coordinates and Graphs', 6), ('4.2', 'Scale Drawing', 14), ('4.3', 'Similarity and Enlargement', 10), ('4.4', 'Trigonometry', 8)]),
       ('5', 'Data Handling and Probability', [('5.1', 'Data Interpretation (Grouped Data)', 8), ('5.2', 'Probability', 6)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'maths', 'm_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT]); print('wrote', name)
strands = []
for sid, st, subs in MAP:
    strands.append({'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]})
json.dump({'source': 'KICD Mathematics Grade 9 curriculum design (2024). Outcomes are paraphrased.', 'grade': 9, 'learningArea': 'Mathematics', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
