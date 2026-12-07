"""Merge review-agent findings into docs/JSS-IMAGE-AUDIT.csv and print counts. Run after docs/audit-sheets/findings/*.csv exist."""
import json, csv, glob, os, collections, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(R, 'docs', 'audit-sheets')
def load(p): return json.load(open(os.path.join(S, p), encoding='utf-8'))
nm, mt = load('pairs-nonmaths.json'), load('pairs-maths-sample.json'); mall = load('pairs-maths.json')
find = {}
for f in glob.glob(os.path.join(S, 'findings', '*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        find[(os.path.basename(f).split('-')[0], int(r['n']))] = r
rows = []; cnt = collections.Counter(); sev = collections.Counter()
def emit(P, kind, reviewed):
    for i, p in enumerate(P, 1):
        fr = find.get((kind, i))
        if p['file'].endswith('.svg'): fr = None
        v = fr['verdict'] if fr else ('ok-svg-not-rendered' if p['file'].endswith('.svg') else 'ok' if reviewed else 'not-reviewed')
        rows.append(dict(grade=p['grade'], subject=p['subject'], module=p['module'], topic=p['topic'], card=p['section'] + ': ' + p['card'], picture_id=p['ref'], file=p['file'],
            caption=re.sub(r'\s+', ' ', p['caption'])[:160], verdict=v, severity=fr['severity'] if fr else '', reason=fr['reason'] if fr else '', suggested_fix=fr['suggested_fix'] if fr else '', uses_in_module=p['uses'], review=kind if reviewed else 'sheet-sample-only'))
        cnt[(p['grade'], p['subject'], v)] += 1
for kind, P in (('nonmaths', nm), ('maths', mt)): emit(P, kind, True)
reviewed_ids = {(r['grade'], r['module'], r['picture_id']) for r in rows}
rest = [p for p in mall if (p['grade'], p['module'], p['ref']) not in reviewed_ids]
for p in rest:
    rows.append(dict(grade=p['grade'], subject=p['subject'], module=p['module'], topic=p['topic'], card=p['section'] + ': ' + p['card'], picture_id=p['ref'], file=p['file'], caption=re.sub(r'\s+', ' ', p['caption'])[:160], verdict='not-reviewed', severity='', reason='maths generated figure outside the 1-in-6 sample', suggested_fix='', uses_in_module=p['uses'], review='not individually viewed'))
    cnt[(p['grade'], p['subject'], 'not-reviewed')] += 1
with open(os.path.join(R, 'docs', 'JSS-IMAGE-AUDIT.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
tot = collections.Counter(r['verdict'] for r in rows); print(len(rows), dict(tot))
json.dump({f'{g}|{s}|{v}': n for (g, s, v), n in cnt.items()}, open(os.path.join(S, '_counts.json'), 'w'), indent=0)
