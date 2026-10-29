"""Notes cards for worked examples (one example per card set: the question, then one step per screen with its working, then the answer) with a relevant diagram in the right panel.
    worked_cards(name, exs, key, guide, grade=9, mid='', tidx=0, lang='en')  -> list of npad pages   (other subjects may call this too: exs = [(question, [(line, why) | line], answer)])
    topic_pic(grade, mid, tidx, name)  -> image key of the diagram for a topic
Cards use the notepad layout of engine26 (kinds.npad); p.wide gives the wider pad, the pictures are laid out by the engine."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'maths'))
import carddia

LBL = {'en': dict(ex='Worked example %d of %d', q='Question', step='Step', ans='Answer', read='Read the question carefully, then follow each step.', study='Let us work through it step by step.', intro='Now let us solve problems'),
       'sw': dict(ex='Mfano %d%.0s', q='Swali', step='Hatua', ans='Jibu', read='Soma swali kwa makini, kisha fuata kila hatua.', study='Tufuate hatua kwa hatua kutatua swali hili.', intro='Sasa tutatue maswali')}

def _plain(t):
    t = re.sub(r'\\f\{([^|]*)\|([^}]*)\}', r'\1/\2', t)
    t = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', t); t = re.sub(r'\^(-?\d+)', r'<sup>\1</sup>', t)
    return t.replace('<', '<').replace('&nbsp;', ' ')

def _esc(t): return t.replace('&', '&amp;').replace('<sup>', '\x00s').replace('</sup>', '\x00e').replace('<', '&lt;').replace('\x00s', '<sup>').replace('\x00e', '</sup>')

def _qparts(q):
    """the question on separate lines: (a), (b), (c) parts and long sentences split at their sentence ends"""
    parts = [p.strip() for p in re.split(r'\s+(?=\([a-e]\)\s)', q) if p.strip()]
    out = []
    for p in parts:
        out += [x.strip() for x in re.split(r'(?<=[.?!])\s+(?=[A-Z])', p) if x.strip()]
    return out or [q]

def qblock(q, lab):
    return '<div class="wk-q"><i>%s</i>%s</div>' % (lab['q'], ''.join('<span>%s</span>' % _esc(_plain(p)) for p in _qparts(q)))

def worked_cards(name, exs, key, guide='amani', grade=9, mid='', tidx=0, lang='en', pic=None):
    """ONE card per example: the left card holds only the question (and a short prompt); the right panel (p.work, see engine26 workPanel) shows the diagram and the whole working at once"""
    lab = LBL[lang]; pages = []; n = len(exs)
    for k, (q, steps, ans) in enumerate(exs):
        import figboard; fk = figboard.FIG.get((grade, mid, tidx, k))
        if fk: img = fk
        else: sp = carddia.example_spec(grade, mid, tidx, q, ans, name, [s if isinstance(s, str) else s[0] for s in steps]); img = carddia.make(sp, grade) if pic is None else (pic or None)
        st = [(s, '') if isinstance(s, str) else (s[0], s[1]) for s in steps]
        work = {'title': lab['ex'] % (k + 1, n), **({'diagram': img} if img else {}), 'alabel': lab['ans'], 'steps': [{'line': _esc(_plain(l)), 'why': _esc(_plain(w))} for l, w in st], 'answer': _esc(_plain(ans))}
        pages.append({'type': 'npad', 'title': lab['ex'] % (k + 1, n), 'wide': True, 'pics': [], 'work': work, 'steps': [{'t': qblock(q, lab) + '<p class="wk-go"><b>%s</b></p>' % lab['study']}]})
    return pages

def topic_pic(grade, mid, tidx, name=''):
    return carddia.make(carddia.topic_spec(grade, mid, tidx, name), grade)
