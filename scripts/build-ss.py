"""Builds content/grade9/social-studies/: curriculum-map.json and one module json per scripts/agri/ss_*.py.   Usage: python scripts/build-agri.py"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'ss'))
OUT = os.path.join(HERE, '..', 'content', 'grade9', 'social-studies'); os.makedirs(OUT, exist_ok=True)
MAP = [('1', 'Social Studies and Career Development', [('1.1', 'Pathway Choices', 4), ('1.2', 'Pre-career Support Systems', 4)]),
       ('2', 'Community Service-Learning', [('2.1', 'Community Service-Learning Project', 8)]),
       ('3', 'People and Relationships', [('3.1', 'Socio-Economic Practices of Early Humans', 6), ('3.2', 'Indigenous Knowledge Systems in African Societies', 8), ('3.3', 'Poverty Reduction', 6), ('3.4', 'Population Structure', 8), ('3.5', 'Peaceful Conflict Resolution', 8), ('3.6', 'Healthy Relationships', 4)]),
       ('4', 'Natural and Historic Built Environments', [('4.1', 'Topographical Maps', 8), ('4.2', 'Internal Land Forming Processes', 8), ('4.3', 'Multipurpose River Projects in Africa', 8), ('4.4', 'Management and Conservation of the Environment', 6), ('4.5', 'World Heritage Sites in Africa', 6)]),
       ('5', 'Political Developments and Governance', [('5.1', 'The Constitution of Kenya', 8), ('5.2', 'Civic Engagement in Governance', 6), ('5.3', "Kenya's Bill of Rights", 8), ('5.4', 'Cultural Globalisation', 6)])]
built = {}
for f in sorted(glob.glob(os.path.join(HERE, 'ss', 'ss_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT if o[0] != '+']); print('wrote', name)
strands = [{'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]} for sid, st, subs in MAP]
json.dump({'source': 'KICD Social Studies Grade 9 curriculum design. Outcomes are paraphrased.', 'grade': 9, 'learningArea': 'Social Studies', 'totalSuggestedLessons': sum(n for _, _, s in MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
