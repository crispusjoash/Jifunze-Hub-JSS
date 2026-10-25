"""Gives lesson pages bright designed backgrounds (bg 'bright-0'..'bright-7') in place of photographic backdrops. Photos stay only where they teach
(parts-of pages with play buttons). Idempotent; original cartoon scene kept in bg0. Run after build-s4/s5 + enrich-g9."""
import json, os, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical'); KEEP = {'hotspot', 'scene', 'title'}; n = 0; c = 0
for f in sorted(glob.glob(os.path.join(D, '[0-9]-*.json'))):
    m = json.load(open(f, encoding='utf-8'))
    for t in m['topics']:
        for it in t['items']:
            if it['type'] != 'lesson': continue
            for p in it['pages']:
                if p.get('type') in KEEP: continue
                if 'bg0' not in p: p['bg0'] = p.get('bg')
                p['bg'] = f'bright-{(c * 3 + 1) % 8}'; c += 1; n += 1
    json.dump(m, open(f, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print(n, 'pages use bright backgrounds')
