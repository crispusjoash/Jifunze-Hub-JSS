"""Builds content/grade9/integrated-science/: curriculum-map.json and one module json per scripts/sci/s_*.py.   Usage: python scripts/build-sci.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'sci'))
OUT = os.path.join(HERE, '..', 'content', 'grade9', 'integrated-science'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Mixtures, Elements and Compounds', [('1.1', 'Structure of the Atom', 14), ('1.2', 'Metals and Alloys', 16), ('1.3', 'Water Hardness', 14)]),
       ('2', 'Living Things and Their Environment', [('2.1', 'Nutrition in Plants', 18), ('2.2', 'Nutrition in Animals', 16), ('2.3', 'Reproduction in Plants', 20), ('2.4', 'The Interdependence of Life', 18)]),
       ('3', 'Force and Energy', [('3.1', 'Curved Mirrors', 18), ('3.2', 'Waves', 16)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'sci', 's_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT if o[0] != '+']); print('wrote', name)
strands = [{'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]} for sid, st, subs in MAP]
json.dump({'source': 'KICD Integrated Science Grade 9 curriculum design. Outcomes are paraphrased.', 'grade': 9, 'learningArea': 'Integrated Science', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
