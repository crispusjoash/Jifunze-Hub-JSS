"""Collapse each topic's consecutive notes/cards lessons into one 'Notes and examples' lesson so the mind-map stays readable.
Key-question lessons and all activities stay separate. Idempotent."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
for f in ('1-1-raised-platforms.json', '1-2-hazardous-substances.json', '1-3-self-exploration.json'):
    p = os.path.join(D, f); m = json.load(open(p, encoding='utf-8'))
    for t in m['topics']:
        isnote = lambda i: i['type'] == 'lesson' and not i['title'].startswith('Key question') and all(pg['type'] in ('notes', 'cards') for pg in i['pages'])
        merged = None; out = []
        for i in t['items']:
            if isnote(i):
                if merged is None: merged = {'id': i['id'], 'type': 'lesson', 'title': 'Notes and examples', 'pages': []}; out.append(merged)
                merged['pages'] += i['pages']
            else: out.append(i)
        t['items'] = out
    json.dump(m, open(p, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f, [(t['title'][:34], len(t['items'])) for t in m['topics']], 'links:', sum(len(t['items']) for t in m['topics']) + 2)
