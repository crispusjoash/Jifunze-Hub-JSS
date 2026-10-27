"""Builds content/grade9/creative-arts/: curriculum-map.json and one module json per scripts/arts/c_*.py.   Usage: python scripts/build-arts.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'arts'))
OUT = os.path.join(HERE, '..', 'content', 'grade9', 'creative-arts'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Foundations of Creative Arts and Sports', [('1.1', 'Careers in Creative Arts and Sports', 4), ('1.2', 'Components of Creative Arts and Sports', 8)]),
       ('2', 'Creating and Performing in Creative Arts and Sports', [('2.1', 'Drawing and Painting', 8), ('2.2', 'Rhythm', 10), ('2.3', 'Athletics and Mosaic', 12), ('2.4', 'Melody', 10), ('2.5', 'Rugby', 10), ('2.6', 'Photography', 8),
        ('2.7', 'Descant Recorder', 10), ('2.8', 'Play', 12), ('2.9', 'Basketball and Logo Design', 12), ('2.10', 'Indigenous Kenyan Crafts', 10), ('2.11', 'Swimming (optional)', 10), ('2.12', 'Kenyan Indigenous Games (optional)', 10)]),
       ('3', 'Appreciation in Creative Arts and Sports', [('3.1', 'Analysis of Creative Arts and Sports', 8)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'arts', 'c_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT if o[0] != '+']); print('wrote', name)
strands = [{'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]} for sid, st, subs in MAP]
json.dump({'source': 'KICD Creative Arts and Sports Grade 9 curriculum design. Outcomes are paraphrased.', 'grade': 9, 'learningArea': 'Creative Arts and Sports', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
