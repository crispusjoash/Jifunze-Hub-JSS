"""Scan JSS lesson text for debug/placeholder strings, broken markup, duplicated sentences. Output docs/JSS-TEXT-SCAN.csv"""
import json, glob, os, re, csv, collections
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PAT = {
 'undefined/NaN/null': re.compile(r'(?<![\w.])(undefined|NaN|null|\[object Object\]|None)(?![\w])'),
 'placeholder': re.compile(r'\b(TODO|TBD|FIXME|lorem ipsum|placeholder|XXX|insert here|coming soon|to be added)\b', re.I),
 'template-leak': re.compile(r'\{\{|\}\}|\$\{|%s\b|\f\{|\n\b'),
 'html-broken': re.compile(r'<(?!/?(b|i|u|em|strong|br|p|sup|sub|span|ul|ol|li|div|table|tr|td|th|thead|tbody|h\d|a|img|code|small|mark|svg|g|path|rect|circle|line|text|polygon|polyline|ellipse|defs|tspan|use|title)\b)[a-z]+[^>]*>', re.I),
 'double-space-punct': re.compile(r'[a-z] {2,}[.,;]'),
 'repeated-word': re.compile(r'\b([A-Za-z]{3,})\s+\1\b'),
 'mojibake': re.compile(r'Ã.|â€|Â |ï¿½|�'),
 'control': re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f]'),
 'dev-text': re.compile(r'\b(console\.log|debug|lorem|asdf|test test|sample text|dummy)\b', re.I),
}
rows = []; n = 0
def walk(o, ctx, path):
    global n
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, ctx, path + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, ctx, path + f'[{i}]')
    elif isinstance(o, str) and len(o) > 2:
        n += 1
        last = path.rsplit('.', 1)[-1]
        if last in ('o', 'k', 'type', 'img', 'src', 'id', 'diagram', 'font', 'color', 'c', 'fill', 'stroke', 'draw', 'shape', 'pose', 'icon'): return
        for name, rx in PAT.items():
            m = rx.search(o)
            if m:
                if name == 'repeated-word' and m.group(1).lower() in ('had', 'that', 'bye', 'very', 'ha', 'yes', 'no', 'so', 'din', 'wawa', 'la', 'mama', 'papa', 'dada'): continue
                rows.append([ctx[0], ctx[1], ctx[2], name, path[-60:], o[max(0, m.start() - 40):m.end() + 40].replace('\n', ' ')])
        # duplicated sentences within one string
        ss = [s.strip().lower() for s in re.split(r'(?<=[.!?])\s+', re.sub(r'<[^>]+>', ' ', o)) if len(s.strip()) > 40]
        d = [s for s, c in collections.Counter(ss).items() if c > 1]
        if d: rows.append([ctx[0], ctx[1], ctx[2], 'dup-sentence', path[-60:], d[0][:120]])
for f in sorted(glob.glob(os.path.join(R, 'content', 'grade*', '*', '*.json'))):
    walk(json.load(open(f, encoding='utf-8')), (f.split(os.sep)[-3], f.split(os.sep)[-2], os.path.basename(f)), '')
with open(os.path.join(R, 'docs', 'JSS-TEXT-SCAN.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.writer(fh); w.writerow(['grade', 'subject', 'file', 'check', 'path', 'excerpt']); w.writerows(rows)
print(n, 'strings;', len(rows), 'hits'); print(collections.Counter(r[3] for r in rows))
