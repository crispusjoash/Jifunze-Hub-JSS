"""Idempotent leftovers from jss-missing-content-audit.md / DEPLOYMENT-SCAN-2026-11-18.md that the earlier repair scripts missed.

1. L1: the Grade 9 cube table prints 78.4 where every other cell has two decimals -> 78.40.
2. A1 leftover: Grade 8 Maths 1.4 t2 worked example 3 says 'The table gives 2.236' but no table is on the board;
   attach the same kind of 'referenceTeaching' extract that worked example 4 of t1 already uses.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def l1():
    p = ROOT / 'content/grade9/mathematics/1-2-cubes-and-cube-roots.json'
    s = p.read_text(encoding='utf-8')
    n = s.count('"78.4"')
    if n:
        p.write_text(s.replace('"78.4"', '"78.40"'), encoding='utf-8', newline='')
    return n


def sqrt_extract():
    p = ROOT / 'content/grade8/mathematics/1-4-squares-and-square-roots.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    changed = 0
    for t in d['topics']:
        if t['id'] != 't2':
            continue
        for it in t['items']:
            for pg in it.get('pages', []) or []:
                if pg.get('type') != 'board':
                    continue
                for b in pg['beats']:
                    if isinstance(b, dict) and b.get('say', '').startswith('Worked example 3. Use tables to find') \
                            and 'referenceTeaching' not in b:
                        b['referenceTeaching'] = [{
                            'kind': 'table', 'caption': 'Square-roots table extract', 'cols': ['n', '√n'],
                            'rows': [['4', '2.000'], ['5', '2.236'], ['6', '2.449']], 'source': 'question-data'}]
                        changed += 1
    if changed:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='')
    return changed


if __name__ == '__main__':
    print('cube table cells fixed:', l1())
    print('sqrt extract added:', sqrt_extract())
