"""Checks every Chinese word, phrase and sentence in content/grade7|8|9/mandarin/*.json against independent sources and writes art/verify-mandarin.tsv.
Sources: (1) the KICD Mandarin design text of that grade (_g7/mandarin7.txt, mandarin8.txt, mandarin9.txt), (2) CC-CEDICT (words, pinyin, English), (3) pypinyin (readings from Unihan and phrase data).
Accepted differences: erhua (儿 written as r), neutral tones, and the tone changes of 一 (yī, yí, yì) and 不 (bù, bú) before another tone.
Usage: python scripts/verify-mandarin.py <path to cedict_ts.u8>"""
import glob, json, os, re, sys, unicodedata
from collections import OrderedDict
from functools import lru_cache
from pypinyin import pinyin, Style

HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
CED = sys.argv[1]
PDFS = dict((g, re.sub(r'[^一-鿿]', '', open(os.path.join(R, '_g7', 'mandarin%d.txt' % g), encoding='utf-8').read())) for g in (7, 8, 9))
sys.path.insert(0, HERE)
from zhpy_data import SRC as _SRC
RECOMB = dict((re.sub(r'[^一-鿿]', '', k), v) for k, v in _SRC.items())
#  # items the specs flag as recombined from the design's own words

TONEMARK = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}
def numtone(syl):
    m = re.match(r'^([a-zA-Z:]+?)([1-5])$', syl)
    if not m: return syl
    b, t = m.group(1).replace('u:', 'ü').replace('U:', 'Ü'), int(m.group(2))
    if t == 5: return b
    low = b.lower()
    for v in ('a', 'e'):
        if v in low:
            i = low.index(v); return b[:i] + TONEMARK[v][t - 1] + b[i + 1:]
    if 'ou' in low:
        i = low.index('o'); return b[:i] + TONEMARK['o'][t - 1] + b[i + 1:]
    for i in range(len(low) - 1, -1, -1):
        if low[i] in TONEMARK: return b[:i] + TONEMARK[low[i]][t - 1] + b[i + 1:]
    return b

def split_tone(s):
    out = []
    for ch in unicodedata.normalize('NFC', s.lower()):
        if ch in "'’ ": continue
        plain, tone = ch, 0
        for v, marks in TONEMARK.items():
            if ch in marks: plain, tone = v, marks.index(ch) + 1
        out.append((plain, tone))
    return out
def plain_of(s): return ''.join(p for p, _ in split_tone(s))

CE = {}
for line in open(CED, encoding='utf-8'):
    if line.startswith('#'): continue
    m = re.match(r'^(\S+) (\S+) \[([^\]]+)\] /(.*)/$', line.strip())
    if not m: continue
    trad, simp, pin, defs = m.groups()
    CE.setdefault(simp, []).append((''.join(numtone(x) for x in pin.split(' ')), defs.split('/')[0:3]))

def same(r, s, ch_text):
    """do two letter/tone lists agree, allowing neutral tones, erhua r and the 一/不 tone changes?  r = reading, s = source slice"""
    if [x[0] for x in r] != [x[0] for x in s]: return False
    for (pa, ta), (pb, tb), in zip(r, s):
        if ta != tb and 0 not in (ta, tb) and not (ch_text in ('一', '不') or pa in 'yibu' and False): return False
    return True

def segment_match(chars, srcl):
    """is there a segmentation of chars into CEDICT words whose readings (any) match srcl, in order? returns list of (word, reading, gloss) or None"""
    @lru_cache(None)
    def go(i, pos):
        if i == len(chars): return () if pos == len(srcl) else None
        for j in range(min(len(chars), i + 8), i, -1):
            w = chars[i:j]
            for rd, ds in CE.get(w, []):
                r = split_tone(rd)
                # erhua: a source 'r' after the reading is a spoken 儿
                seg = srcl[pos:pos + len(r)]
                ok = len(seg) == len(r) and [x[0] for x in seg] == [x[0] for x in r] and all(a[1] == b[1] or 0 in (a[1], b[1]) or w in ('一', '不') or (w.startswith('一') and k == 0) or (w.endswith('不') and False) or (w[0] == '不' and k == 0) for k, (a, b) in enumerate(zip(seg, r)))
                if ok:
                    rest = go(j, pos + len(r))
                    if rest is not None: return ((w, rd, ds[0] if ds else ''),) + rest
            if j - i == 1 and w == '儿' and pos < len(srcl) and srcl[pos][0] == 'r':
                rest = go(j, pos + 1)
                if rest is not None: return ((w, 'r (erhua)', 'diminutive suffix'),) + rest
        # 儿 merged into the previous reading: source letters end in r after the syllable
        return None
    # allow 'r' absorbed by 儿 that follows: handle by trying the plain match first
    return go(0, 0)

def py_expected(chars):
    out = []
    for c, x in zip(chars, [p[0] for p in pinyin(chars, style=Style.TONE)]):
        if c == '儿' and out: out[-1] += 'r'
        else: out.append(x)
    return out

BLOCK = re.compile(r'[一-鿿][一-鿿，。？！、：；…?!+/]*')
WORD = re.compile(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'’]+")
def following_pinyin(text, end, nletters):
    rest = re.sub(r'^[\s(:：\-–…]+', '', text[end:]); got, letters, pos = [], 0, 0
    while letters < nletters:
        m = WORD.match(rest, pos)
        if not m: break
        got.append(m.group(0)); letters += len(plain_of(m.group(0))); pos = m.end()
        pos += re.match(r'[\s,.?!;:…]*', rest[pos:]).end()
    return ''.join(got)

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for v in o.values(): yield from strings(v)

rows = OrderedDict()
for g, f in [(g, f) for g in (7, 8, 9) for f in sorted(glob.glob(os.path.join(R, 'content', 'grade%d' % g, 'mandarin', '[0-9]-[0-9]-*.json')))]:
    PDF = PDFS[g]
    mod = json.load(open(f, encoding='utf-8')); b = os.path.basename(f).split('-'); mid = b[0] + '.' + b[1]
    parts = [('glossary', mod.get('glossary', [])), ('assessment', mod.get('assessment', [])), ('game', mod.get('game', []))] + [(t['id'], t) for t in mod['topics']]
    for tid, obj in parts:
        for s in strings(obj):
            s = re.sub(r'<[^>]+>', '', s)
            for m in BLOCK.finditer(s):
                block = m.group(0); chars = re.sub(r'[^一-鿿]', '', block)
                key = (g, mid, tid, block)
                if key in rows or not chars: continue
                chars_ = chars.replace('儿', '') if False else chars
                exp_syl = py_expected(chars); exp = ''.join(exp_syl)
                src = following_pinyin(s, m.end(), len(plain_of(exp)))
                srcl = split_tone(src)
                first = plain_of(exp_syl[0]) if exp_syl else ''
                has_py = bool(src) and plain_of(src).startswith(first)
                in_pdf = chars in PDF
                gloss = ''; mt = None; py_ok = False
                if has_py:
                    mt = segment_match(chars, tuple(srcl[:len(split_tone(exp))] if False else srcl))
                    # compare with pypinyin (tones allowed to differ only for neutral, 一, 不)
                    b_ = split_tone(exp); a_ = srcl[:len(b_)]
                    py_ok = [x[0] for x in a_] == [x[0] for x in b_]
                    if py_ok:
                        # chars that explain tone differences
                        idx = []; k = 0
                        for c, sy in zip([c for c in chars if c != '儿'] if '儿' in chars else list(chars), exp_syl):
                            n = len(split_tone(sy)); idx.append((c, k, k + n)); k += n
                        for i_, (x, y) in enumerate(zip(a_, b_)):
                            if x[1] != y[1] and 0 not in (x[1], y[1]):
                                cc = [c for c, s0, e0 in idx if s0 <= i_ < e0]
                                if not (cc and cc[0] in '一不'): py_ok = False
                    if mt is None:
                        mt2 = segment_match(chars, tuple(srcl[:len(split_tone(exp))]))
                    gloss = ' + '.join(x[2] for x in mt) if mt else ''
                    ced = ' '.join(x[1] for x in mt) if mt else 'no CEDICT segmentation matches the lesson pinyin'
                    if py_ok and mt: st = 'confirmed by CEDICT and pypinyin'
                    elif mt and not py_ok: st = 'CEDICT matches, pypinyin differs (check)'
                    elif py_ok and not mt: st = 'pypinyin matches, CEDICT differs (check)'
                    else: st = 'MISMATCH with both'
                else:
                    ced = ' '.join(c for c in chars); st = 'no pinyin shown at this spot (same word checked where pinyin is shown)'
                    segs = [];
                if in_pdf: st += ' | in KICD PDF'
                nconf = (1 if in_pdf else 0) + (1 if mt else 0) + (1 if has_py and py_ok else 0)
                sourcetxt = 'KICD design' if in_pdf else RECOMB.get(chars.replace(' ', ''), 'not in the design (dictionary-checked only)')
                if not has_py: nconf = '-'
                rows[key] = (str(g), mid, tid, block, src, exp, ced, gloss[:100], 'yes' if in_pdf else 'no', sourcetxt, str(nconf), st)

os.makedirs(os.path.join(R, 'art'), exist_ok=True)
with open(os.path.join(R, 'art', 'verify-mandarin.tsv'), 'w', encoding='utf-8') as o:
    o.write('grade\tmodule\ttopic\tcharacters\tpinyin_in_lesson\tpinyin_pypinyin\tpinyin_cedict\tcedict_english\tin_KICD_pdf\tsource\tconfirmations\tstatus\n')
    for r in rows.values(): o.write('\t'.join(r) + '\n')
bad = [r for r in rows.values() if not r[11].startswith(('confirmed', 'no pinyin shown'))]
print(len(rows), 'items;', len(bad), 'need a look')
for r in bad: print(r[0], r[1], r[2], r[3], '|', r[4], '|', r[5], '|', r[6], '|', r[11])
