"""Builds content/grade9/agriculture-nutrition/: curriculum-map.json and one module json per scripts/agri/a_*.py.   Usage: python scripts/build-agri.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'agri'))
OUT = os.path.join(HERE, '..', 'content', 'grade9', 'agriculture-nutrition'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Conservation of Resources', [('1.1', 'Conserving Animal Feed: Hay', 12), ('1.2', 'Conserving Leftover Foods', 11), ('1.3', 'Integrated Farming', 12)]),
       ('2', 'Food Production Processes', [('2.1', 'Organic Gardening', 14), ('2.2', 'Storage of Crop Produce', 10), ('2.3', 'Cooking: Using Flour Mixtures', 14)]),
       ('3', 'Hygiene Practices', [('3.1', 'Cleaning Waste Disposal Facilities', 9), ('3.2', 'Disinfecting Clothing and Household Articles', 12)]),
       ('4', 'Production Techniques', [('4.1', 'Grafting in Plants', 13), ('4.2', 'Homemade Sun Dryer', 13)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'agri', 'a_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT if o[0] != '+']); print('wrote', name)
strands = [{'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]} for sid, st, subs in MAP]
json.dump({'source': 'KICD Agriculture and Nutrition Grade 9 curriculum design. Outcomes are paraphrased.', 'grade': 9, 'learningArea': 'Agriculture and Nutrition', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
