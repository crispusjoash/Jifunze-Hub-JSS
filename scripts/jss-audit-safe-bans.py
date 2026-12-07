"""Add 'ban' overrides to art/pic-review.json for severity-3 wrong/irrelevant/culture-risk findings of the 2026-11-23 image audit.
Not applied to lessons: run scripts/apply-pic-review.py (finish-all.sh) to apply. Idempotent. Writes docs/audit-sheets/safe-fixes-log.csv"""
import json, csv, glob, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'docs', 'audit-sheets')
P = json.load(open(os.path.join(S, 'pairs-nonmaths.json'), encoding='utf-8'))
rev = json.load(open(os.path.join(R, 'art', 'pic-review.json'), encoding='utf-8'))
log = []
for f in sorted(glob.glob(os.path.join(S, 'findings', 'nonmaths-*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        if r['severity'] != '3' or r['verdict'] not in ('wrong', 'irrelevant', 'culture-risk'): continue
        p = P[int(r['n']) - 1]; g, folder, file, t, ref = p['id'].split('|')
        if not re.match(r'^(x_|ld_)', ref) or ref == 'x_bread': continue
        mod = '-'.join(file.split('-')[:2]); key = f'g{g}:{folder}:{mod}:{t}'
        ent = rev['topics'].setdefault(key, {'ban': [], 'swap': {}})
        if ref in ent.get('ban', []) or ref in ent.get('swap', {}): continue
        ent.setdefault('ban', []).append(ref); ent['why'] = (ent.get('why', '') + ' | ' if ent.get('why') else '') + 'audit 2026-11-23: ' + r['reason'][:90]
        log.append([key, ref, p['card'], r['verdict'], r['reason']])
json.dump(rev, open(os.path.join(R, 'art', 'pic-review.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
lp = os.path.join(S, 'safe-fixes-log.csv'); new = not os.path.exists(lp)
with open(lp, 'a', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh)
    if new: w.writerow(['topic_key', 'picture_banned', 'card', 'verdict', 'reason'])
    w.writerows(log)
print(len(log), 'bans added')
