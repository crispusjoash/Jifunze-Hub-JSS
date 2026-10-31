"""Builds the Grade 7 and Grade 8 Mandarin modules from compact specs (scripts/zh7/zh7data.py, scripts/zh8/zh8data.py).
Every Chinese word, phrase and sentence is an item 'chinese=English' (or a [[chinese]] / [[chinese|English]] token inside English text);
its pinyin always comes from scripts/zhpy_data.py (made by scripts/zh-gen-pinyin.py from CC-CEDICT and pypinyin), so no pinyin is typed by hand.
Module spec keys: id, title, kiq, out [(letter, text) x2], gloss [terms], topics [2 x topic].
Topic keys: name, skill ('s' speaking, 'r' reading, 'w' writing), items [4..12 'zh=en'], more [extra 'zh=en' used in matching and quizzes],
intro, tip, h1, h2, bul [3 bullets], act (title, goal), game_ok (bool)."""
import os, re, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CJK = re.compile(r'[一-鿿]')
TOKEN = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')

def _mods():
    out = []
    for g in (7, 8):
        d = os.path.join(HERE, 'zh%d' % g)
        if os.path.exists(os.path.join(d, 'zh%ddata.py' % g)):
            sys.path.insert(0, d); out += importlib.import_module('zh%ddata' % g).MODS
    return out

def _split(it):
    zh, en = it.split('=', 1); return zh.strip().lstrip('~!'), en.strip()

def src_flags():
    """zh -> 'recombined' (words and pattern from the design, put together here) or 'composed' (not in the design)"""
    d = {}
    for m in _mods():
        for t in m['topics']:
            for it in t['items'] + t.get('more', []):
                if it[0] in '~!': d[_split(it)[0]] = 'recombined from design' if it[0] == '~' else 'composed'
    return d

def all_zh():
    """every Chinese string a spec uses (for the pinyin generator)"""
    s = set()
    def scan(t):
        if isinstance(t, str):
            for m in TOKEN.finditer(t): s.add(m.group(1))
        elif isinstance(t, (list, tuple)):
            for x in t: scan(x)
        elif isinstance(t, dict):
            for x in t.values(): scan(x)
    for m in _mods():
        for t in m['topics']:
            for it in t['items'] + t.get('more', []): s.add(_split(it)[0])
        scan(m)
    return s

def _py():
    import zhpy_data; return zhpy_data.PY

def units(t): return len(t) + sum(1 for c in t if CJK.search(c))

class Ctx:
    def __init__(self): self.PY = _py()
    def py(self, zh):
        if zh not in self.PY: raise KeyError('no pinyin for ' + zh)
        return self.PY[zh]
    def txt(self, s):
        """English text with [[zh]] / [[zh|en]] tokens expanded to 'zh (pinyin)' / 'zh (pinyin, en)'"""
        def rep(m):
            zh, en = m.group(1), m.group(2)
            return '%s (%s%s)' % (zh, self.py(zh), ', ' + en if en else '')
        out = TOKEN.sub(rep, s)
        pass
        return out

def module(M):
    from swmod import build
    C = Ctx(); allit = []
    for t in M['topics']:
        for it in t['items'] + t.get('more', []): allit.append(_split(it))
    byen = {}
    for zh, en in allit: byen.setdefault(en, set()).add(zh)
    for en, zs in byen.items(): assert len(zs) == 1, 'English %r used for %s' % (en, zs)
    ENS = {}
    for zh, en in allit: ENS.setdefault(zh, en)
    assert all(len(set(e for z, e in allit if z == zh)) == 1 for zh in ENS), 'a word has two English meanings in ' + M['id']
    TT = []
    for ti, t in enumerate(M['topics']):
        items = [_split(x) for x in t['items']]; pool = items + [_split(x) for x in t.get('more', [])]
        sk = t.get('skill', 's'); n = len(items)
        def lines(z, e):
            full = '%s %s%s%s' % (z, C.py(z), ' - ' if C.py(z)[-1] in '.?!' else ': ', e); short = '%s %s' % (z, C.py(z))
            if units(full) <= 50: return [full]
            if units(short) <= 50: return [short]
            return [z, C.py(z)]
        L = [lines(z, e) for z, e in items]; total = sum(len(x) for x in L); nb = max(1, -(-total // 4)); target = -(-total // nb)
        chunks, cur, slots = [], [], 0
        for it, ln in zip(items, L):
            if cur and slots + len(ln) > min(4, max(target, 1)): chunks.append(cur); cur, slots = [], 0
            cur.append((it, ln)); slots += len(ln)
        chunks.append(cur)
        if len(chunks) == 1: chunks.append([])
        lead = {'s': 'Listen, then say each one aloud with the right tones.', 'r': 'Read each one aloud and watch the tone marks.', 'w': 'Write each one slowly and say it as you write.'}[sk]
        beats = []
        for bi, ch in enumerate(chunks):
            if not ch:
                step = {'s': 'listen to the recording|repeat after it|record yourself|fix the weak sounds', 'r': 'read it silently first|read it aloud|read it to a partner|use the feedback', 'w': 'look at the model|write it slowly|check each stroke|read what you wrote'}[sk]
                beats.append((C.txt(t.get('tip', lead)) + ' Practise with %s (%s).' % (items[0][0], C.py(items[0][0]).rstrip('.')), 'Practise it', step.split('|')))
                continue
            head = C.txt(t['intro']) if bi == 0 else C.txt(t.get('tip', lead)) if bi == 1 else lead
            say = head
            for (z, e), ln in ch:
                l = ' %s (%s, %s).' % (z, C.py(z).rstrip('.'), e)
                if len(say) + len(l) + 4 <= 245: say += l
            steps = [x for (z, e), ln in ch for x in ln]; assert len(steps) <= 4, (M['id'], steps)
            beats.append((say, t['h1'] if bi == 0 else t['h2'] if bi == 1 else t.get('h3', t['h2']), steps))
        beats = [(s, h, st) for s, h, st in beats]
        # matching: first four items with distinct English
        mp = []
        for z, e in pool:
            if len(mp) < 4 and e not in [x[1] for x in mp]: mp.append(('%s %s' % (z, C.py(z)), e))
        z0, e0 = items[0]
        sample = [items[i % n] for i in (0, 1, 2)]
        actt, actg = t.get('act', ('Practise with a partner', 'Practise the words from this topic.'))
        a = {'s': ['Say %s %s slowly.' % (z0, C.py(z0)), 'Say it again, a little faster.', 'Swap with a partner and listen.', 'Give feedback on the tones.'],
             'r': ['Read %s %s aloud.' % (z0, C.py(z0)), 'Check each tone mark.', 'Read it to a partner.', 'Listen to the feedback.'],
             'w': ['Write %s %s in your book.' % (z0, C.py(z0)), 'Copy the strokes in the right order.', 'Check each character.', 'Read what you wrote aloud.']}[sk]
        def kind(z):
            e = ENS[z]; return len(z) >= 5 or z[-1] in '。?!' or e[-1] in '.?!' or len(e.split()) >= 4 or (len(z) >= 3 and z[0] in '他她老男眼头大' and any(c in z for c in '很不'))
        def distract(correct, kind_, f):
            seen, same, other = set(), [], []
            for z, e in pool + allit:
                x = f(z, e)
                if e != correct[1] and x != f(*correct) and x not in seen:
                    seen.add(x); (same if kind(z) == kind(correct[0]) else other).append(x)
            return same + other
        def opts(correct, f, salt):
            c = distract(correct, None, f); first = c[:3] if len(c) >= 3 else c
            # rotate so the wrong answers are not always the first three items
            r = salt % max(1, len(c) - 2); first = (c[r:] + c[:r])[:3]
            return first
        za, ea = sample[1]; zb, eb = sample[2]
        m1 = ('What does %s (%s) mean?' % (z0, C.py(z0)), e0, opts((z0, e0), lambda z, e: e, ti))
        m2 = ('Which Chinese means "%s"?' % ea, '%s (%s)' % (za, C.py(za)), opts((za, ea), lambda z, e: '%s (%s)' % (z, C.py(z)), ti + 1))
        wrong = [e for z, e in pool + allit if e != eb][ (ti + 2) % max(1, len(pool + allit) - 1) ]
        tf_ = ('%s (%s) means "%s".' % (zb, C.py(zb), eb if ti % 2 == 0 else wrong), ti % 2 == 0)
        TT.append(dict(name=t['name'], beats=beats,
                       prac=[('match', 'Match the Chinese to the English', mp), ('act', actt, actg, a)],
                       rev=('ul', C.txt(M['kiq'][0]), [C.txt(b) for b in t['bul']], True),
                       ex=('Give the Chinese for "%s", with pinyin. (1 mark)' % e0, '%s (%s).' % (z0, C.py(z0))),
                       quiz=[('m',) + m1, ('m',) + m2, ('t',) + tf_]))
    # glossary and game
    from zhgloss import GL
    gloss = []
    for g in M['gloss']:
        gloss.append(g if isinstance(g, tuple) else (g, C.txt(GL[g])))
    game = []
    for zh, en in allit:
        if re.fullmatch(r'[a-z]+', en) and len(game) < 4 and all(zh not in x['clue'] for x in game): game.append(dict(clue='Chinese %s (%s) in English' % (zh, C.py(zh)), answer=en))
    from zhgloss import GQ
    for g in list(M['gloss']) + ['Pinyin', 'Tone', 'Character', 'Vocabulary']:
        if isinstance(g, str) and g in GQ and len(game) < 4 and GQ[g][1] not in [x['answer'] for x in game]: game.append(dict(clue=GQ[g][0], answer=GQ[g][1]))
    for c, a_ in M.get('game', []):
        if len(game) < 4: game.append(dict(clue=c, answer=a_))
    assert len(game) >= 4, 'need four game rounds in ' + M['id']
    gm = [(g['clue'], g['answer']) for g in game[:4]]
    return build(M['id'], M['title'], [C.txt(x) for x in M['kiq']], M['out'], gloss, TT, gm)
