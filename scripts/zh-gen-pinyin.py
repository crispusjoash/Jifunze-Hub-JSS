"""Writes scripts/zhpy_data.py (pinyin for every Chinese word, phrase and sentence used in the Grade 7 and 8 Mandarin specs).
Pinyin comes from CC-CEDICT (word readings, neutral tones) checked against pypinyin (context readings); any disagreement is printed and
must be settled by hand in OVERRIDE below, nothing is guessed.   Usage: python scripts/zh-gen-pinyin.py <path to cedict_ts.u8>"""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pypinyin import pinyin, Style
import zhlib

TONEMARK = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}
def mark(b, t):
    b = b.replace('u:', 'ü')
    if t in (0, 5): return b
    low = b.lower()
    for v in ('a', 'e'):
        if v in low:
            i = low.index(v); return b[:i] + TONEMARK[v][t - 1] + b[i + 1:]
    if 'ou' in low:
        i = low.index('o'); return b[:i] + TONEMARK['o'][t - 1] + b[i + 1:]
    for i in range(len(low) - 1, -1, -1):
        if low[i] in TONEMARK: return b[:i] + TONEMARK[low[i]][t - 1] + b[i + 1:]
    return b

def syl(s):                                   # 'ni3' -> ('ni', 3); 'er5' -> ('er', 5)
    m = re.match(r'^([a-zA-Zü:]+?)([1-5])?$', s); b = m.group(1).replace('u:', 'ü').replace('v', 'ü'); return b, int(m.group(2) or 5)

CE = {}
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#'): continue
    m = re.match(r'^(\S+) (\S+) \[([^\]]+)\] /(.*)/$', line.strip())
    if m and all(re.match(r'^[a-zA-Zü:]+[1-5]?$', x) for x in m.group(3).split(' ')): CE.setdefault(m.group(2), []).append([syl(x) for x in m.group(3).split(' ')])

# readings settled by hand after the check below (word -> list of (letters, tone)).  Empty unless a disagreement was reviewed.
OVERRIDE = {}
NAMES = {'大卫', '玛丽', '安娜', '肯尼亚', '中国', '内罗毕', '英语', '法语', '德语', '汉语'}     # proper names keep their capital letter
# whole-string readings settled by hand against CEDICT (word as an adjective/noun that pypinyin reads differently)
PYFIX = {'长': 'cháng', '头发很长': 'tóufa hěn cháng', '头发不长': 'tóufa bù cháng', '地方': 'dìfang', '买饭的地方叫……': 'mǎi fàn de dìfang jiào ……', '看病的地方叫……': 'kànbìng de dìfang jiào ……',
         '高': 'gāo',
         '不好意思': 'bù hǎo yìsi', '我和家人住在内罗毕。': 'wǒ hé jiārén zhù zài Nèiluóbì.', '我姓王，叫丽丽。': 'wǒ xìng Wáng, jiào Lìlì.',
         '六点一刻': 'liù diǎn yí kè', '差一刻五点': 'chà yí kè wǔ diǎn', '我有一个叔叔': 'wǒ yǒu yí gè shūshu', '上个星期': 'shàng gè xīngqī',
         '每个星期': 'měi gè xīngqī', '每个月': 'měi gè yuè', '我有两个姑姑': 'wǒ yǒu liǎng gè gūgu', '你们好!': 'nǐmen hǎo!'}

def py_syllables(run):
    out = []
    for p in pinyin(run, style=Style.TONE3, neutral_tone_with_five=True):
        out.append(syl(p[0]))
    return out

def segment(run):
    segs, i = [], 0
    while i < len(run):
        for j in range(min(len(run), i + 3), i, -1):
            if run[i:j] in CE or j - i == 1:
                w = run[i:j]
                if len(w) == 3 and w[-1] in '店节月': segs += [w[:2], w[2]]
                else: segs.append(w)
                i = j; break
    return segs

issues = []
def reading(run):
    py = py_syllables(run); res = []; k = 0
    for seg in segment(run):
        n = len(seg); mine = py[k:k + n]; k += n
        cands = OVERRIDE.get(seg) and [OVERRIDE[seg]] or CE.get(seg, [])
        pick = None
        for loose in (False, True):
            for c in cands:
                if pick is None and len(c) == len(mine) and all(a[0].lower() == b[0].lower() for a, b in zip(c, mine)) and all(a[1] == b[1] or (loose and 5 in (a[1], b[1])) for a, b in zip(c, mine)):
                    pick = c
        if pick is None:
            for c in cands:     # letters agree, tones differ: report
                if len(c) == len(mine) and all(a[0].lower() == b[0].lower() for a, b in zip(c, mine)): pick = c; issues.append((run, seg, 'tone differs: CEDICT %s vs pypinyin %s' % (c, mine))); break
        if pick is None:
            if seg.endswith('儿') and cands and cands[0] and cands[0][-1][0] == 'r':   # erhua: nǎr
                pick = cands[0]
            else:
                pick = mine; issues.append((run, seg, 'not in CEDICT or letters differ: %s | CEDICT %s' % (mine, cands)))
        res.append((seg, [((b if seg in NAMES else b.lower()), t) for b, t in pick]))
    return res

def sandhi(parts):
    flat = [(ch, s) for seg, pk in parts for ch, s in zip(seg, pk)] if all(len(seg) == len(pk) for seg, pk in parts) else None
    return parts

def render(zh):
    out, run = [], ''
    toks = re.findall(r'[一-鿿]+|[^一-鿿]', zh)
    words = []                                # list of (display) in order, punctuation attached to the previous word
    full = ''.join(t for t in toks if re.match(r'[一-鿿]', t[0]))
    segs = []
    for t in toks:
        if re.match(r'[一-鿿]', t[0]): segs += [(w, p) for w, p in reading(t)]
        else: segs.append((t, None))
    # tone changes of 不 and 一 written the way textbooks show them
    chars = [(ci, ch) for si, (w, p) in enumerate(segs) if p for ci, ch in enumerate(w)]
    seq = []                                  # (seg index, position in seg, char, (letters,tone))
    for si, (w, p) in enumerate(segs):
        if p:
            for ci, ch in enumerate(w): seq.append([si, ci, ch, list(p[ci])])
    for n, (si, ci, ch, s) in enumerate(seq):
        nxt = seq[n + 1] if n + 1 < len(seq) else None; prv = seq[n - 1] if n else None
        if ch == '不' and nxt and nxt[3][1] == 4 and s[1] == 4 and len(segs[si][0]) == 1: s[1] = 2
        if ch == '一' and nxt and s[1] == 1 and len(segs[si][0]) == 1 and nxt[2] not in '月日号年百' and not (prv and prv[2] in '十二三四五六七八九零第'):
            s[1] = 2 if nxt[3][1] == 4 else 4
    disp = []
    for si, (w, p) in enumerate(segs):
        if p: disp.append(''.join(mark(*[x for x in seq_item[3]]) for seq_item in seq if seq_item[0] == si))
        else: disp.append(w)
    txt = ''
    for d, (w, p) in zip(disp, segs):
        if p is None:
            txt += (' ' if d == '…' and txt and not txt.endswith('…') and not txt.endswith(' ') else '') + {'？': '?', '！': '!', '，': ',', '。': '.', '、': ',', '：': ':', '；': ';', '…': '…'}.get(d, d)
        else: txt += (' ' if txt and not txt.endswith(' ') else '') + d
    txt = re.sub(r'\s+([?!,.:;])', r'\1', txt)
    return txt.strip()

if __name__ == '__main__':
    PY = {}
    for z in zhlib.all_zh(): PY[z] = PYFIX.get(z) or render(z)
    path = os.path.join(HERE, 'zhpy_data.py')
    with open(path, 'w', encoding='utf-8') as o:
        o.write('# generated by scripts/zh-gen-pinyin.py (CC-CEDICT + pypinyin), do not edit\nPY = {\n')
        for k in sorted(PY): o.write('  %r: %r,\n' % (k, PY[k]))
        o.write('}\nSRC = %r\n' % zhlib.src_flags())
    print(len(PY), 'entries;', len(issues), 'to review')
    for i in issues: print(i)
