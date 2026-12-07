"""Re-measures the systemic faults listed in jss-missing-content-audit.md against the current content.

Usage: python scripts/check-jss-audit-fixes.py      (exit code 1 if any count is above zero)
Counts: A2 flattened revision tables, A3 French/German topic/title mismatches, A4 Arabic letter-only boards,
A5 Kiswahili control-character numbers, A6 truncated guided-practice answers, L1 trailing zeros in the cube table,
and the specific audit promises (a card that says 'here are ...' / 'the table gives ...' must carry a table or figure).
"""
import glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AR = re.compile('[؀-ۿ]')


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(s))).strip().lower()


def pages(t):
    return [p for it in t['items'] for p in it.get('pages', []) or []]


def main():
    counts = {k: [] for k in ('A2', 'A3', 'A4', 'A5', 'A6', 'L1', 'promise')}
    files = [f for f in sorted(glob.glob(str(ROOT / 'content/grade[789]/*/[0-9]*-[0-9]*.json'))) if '_prekit' not in f]
    for f in files:
        raw = open(f, encoding='utf-8').read()
        d = json.loads(raw)
        rel = Path(f).relative_to(ROOT).as_posix()
        if '\\u0001' in raw or '\\u0002' in raw:
            counts['A5'].append(rel)
        lang = re.search('/(french|german)/', rel)
        for t in d['topics']:
            tables = []
            for p in pages(t):
                if p['type'] != 'board':
                    continue
                for b in p['beats']:
                    if not isinstance(b, dict):
                        continue
                    ops = b.get('ops', [])
                    ws = [str(o.get('t', '')) for o in ops if o.get('o') == 'w']
                    nl = sum(1 for o in ops if o.get('o') in ('ln', 'bx'))
                    if nl >= 6 and len(ws) >= 9 and 'worked' not in (p.get('title') or ''):
                        tables.append((norm(ws[0]), [norm(w) for w in ws[1:]]))
                    if AR.search(b.get('say', '')) and '/arabic/' in rel:
                        short = [w for w in ws[1:] if len(w.strip()) <= 2]
                        if len(short) >= 3 and len(short) >= 0.6 * max(1, len(ws) - 1):
                            counts['A4'].append(rel)
                    if b.get('say', '').startswith('Use these points in your own response'):
                        if any(w.endswith('...') for w in ws):
                            counts['A6'].append(rel)
            for p in pages(t):
                if p['type'] != 'revnotes':
                    continue
                for s in p['sections']:
                    for b in s.get('b', []):
                        if b.get('k') == 'ul' and b.get('auto'):
                            items = [norm(x) for x in b.get('items', [])]
                            for title, cells in tables:
                                if len(items) >= 4 and all(x in cells or x == title for x in items):
                                    counts['A2'].append((rel, t['id'], title))
                                    break
            if lang:
                titles = {topic['title'] for topic in d['topics']}
                for page in pages(t):
                    title = page.get('title', '')
                    suffix = ': worked examples'
                    base = title[:-len(suffix)] if page.get('type') == 'board' and title.endswith(suffix) else title
                    if (page.get('type') == 'revnotes' or title.endswith(suffix)) and base in titles and base != t['title']:
                        counts['A3'].append((rel, t['id'], title))
                first = [p.get('title') for p in pages(t) if p['type'] == 'board']
                if t['title'] == 'Why writing matters' and first[0] != t['title']:
                    counts['A3'].append((rel, t['id']))
                if t['title'].endswith('main ideas') and first[0] != 'Finding the main idea':
                    counts['A3'].append((rel, t['id']))
                if t['title'] == 'Good pronunciation' and first[0] != 'Pronunciation and Reading Aloud':
                    counts['A3'].append((rel, t['id']))
            for p in pages(t):
                if p['type'] != 'npad':
                    continue
                for s in p['steps']:
                    txt = norm(s.get('t', ''))
                    if re.search(r'\bhere (?:are|is) the (?:first|marks|arrangements)|the table gives|here are some values|here is a shopping list', txt) \
                            and 'wk-q' not in s.get('t', '') and not (s.get('teaching') or s.get('pic') or s.get('table')):
                        counts['promise'].append((rel, t['id'], txt[:60]))
        if rel.endswith('grade9/mathematics/1-2-cubes-and-cube-roots.json'):
            for bad in ('"78.4"', '"84.6"'):
                if bad in raw:
                    counts['L1'].append(bad)
    bad = False
    for k, v in counts.items():
        print(f'{k}: {len(v)}', v[:3] if v else '')
        bad = bad or bool(v)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
