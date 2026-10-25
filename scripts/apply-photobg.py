"""Gives every lesson page of the Grade 9 modules a real-photo background (from art/photo-map.json) chosen by topic, cycling through
the topic's photos so that neighbouring pages look different. Idempotent: the original cartoon scene is kept in 'bg0'.
Run after build-s4.py, build-s5.py and enrich-g9.py."""
import json, os, glob, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(R, 'content', 'grade9', 'pre-technical')
M = json.load(open(os.path.join(R, 'art', 'photo-map.json'), encoding='utf-8')); have = {k for k in M if os.path.exists(os.path.join(R, 'art', 'web', 'photos', f'bg-{k}.jpg'))}
KEEP = {'hotspot', 'scene', 'title'}   # pages that use their own picture
n = 0
for f in sorted(glob.glob(os.path.join(D, '[0-9]-*.json'))):
    m = json.load(open(f, encoding='utf-8')); code = 'm' + re.match(r'(\d)-(\d)', os.path.basename(f)).group(1) + re.match(r'(\d)-(\d)', os.path.basename(f)).group(2)
    for t in m['topics']:
        keys = [k for k in (f'{code}{t["id"]}_{i}' for i in range(4)) if k in have]
        if not keys: continue
        c = 0
        for it in t['items']:
            if it['type'] != 'lesson': continue
            for p in it['pages']:
                if p.get('type') in KEEP: continue
                if 'bg0' not in p: p['bg0'] = p.get('bg')
                p['bg'] = 'ph-' + keys[c % len(keys)]; c += 1; n += 1
    json.dump(m, open(f, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print(n, 'pages now use photo backgrounds')
