"""Builds a language/religious subject from scripts/<key>/*.py.   Usage: python scripts/build-lang.py sw|en|cre|ire|hre"""
import json, os, sys, importlib, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); key = sys.argv[1]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, key))
cfg = importlib.import_module('cfg_' + key)
GR = getattr(cfg, 'GRADE', 9); OUT = os.path.join(HERE, '..', 'content', 'grade%d' % GR, cfg.DIR); os.makedirs(OUT, exist_ok=True)
built = {}
for f in sorted(glob.glob(os.path.join(HERE, key, key + '_*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3]); mod = m.module(); name = '%s-%s.json' % (m.ID, re.sub(r'[^a-z0-9]+', '-', m.TITLE.lower()).strip('-'))
    json.dump(mod, open(os.path.join(OUT, name), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); built[m.ID.replace('-', '.')] = (name, [o[1] for o in m.OUT if o[0] != '+']); print('wrote', name)
strands = [{'id': sid, 'title': st, 'subStrands': [dict({'id': i, 'title': t, 'lessons': n, 'outcomes': built.get(i, ('', []))[1], 'status': 'drafted' if i in built else 'planned'}, **({'file': built[i][0]} if i in built else {})) for i, t, n in subs]} for sid, st, subs in cfg.MAP]
json.dump({'source': cfg.SOURCE, 'grade': GR, 'learningArea': cfg.AREA, 'totalSuggestedLessons': sum(n for _, _, s in cfg.MAP for _, _, n in s), 'strands': strands}, open(os.path.join(OUT, 'curriculum-map.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('map written')
