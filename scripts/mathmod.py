"""Assembles a Grade 9 Mathematics module (same shape as the Pre-Technical ones) from the pieces a scripts/maths/m_*.py file writes:
   NT  {topic id: [board pages]}           Watch and learn
   PR  {topic id: solve page}              Try it
   RV  {topic id: [revision sections]}     Revision notes   (use Q, P, UL, OL, TB, BOX, DIA from scripts/revision.py)
   EXAM {topic id: [(question, answer)]}   exam-style questions at the end of the revision notes
   QZ  {topic id: [quiz questions]}        Quick questions  (mcq, tf, fill from mathboard.py)
The module assessment takes the first three multiple-choice questions of every topic."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathboard import *
from revision import Q, P, UL, OL, TB, BOX, DIA

import re as _re
WKREG = {}      # id(worked board) -> (examples)   filled by mathspec.worked_board / add_worked, used to build one card set per example
FRAMES = {}     # board title -> [step picture names] for the drawing boards

def cards(pages, gloss, guide='amani', ctx=None):
    """card-style notes (npad, like the Pre-Technical notepads) built from the written explanation of each board: one idea per card, glossary words in bold, a diagram of the topic in the right panel.
    ctx = (grade, module id, topic number, topic name); a worked-example board gets one card set per example (see mathcard.py)"""
    terms = sorted([g[0] for g in gloss], key=len, reverse=True); out = []
    try:
        import mathcard; topic_img = mathcard.topic_pic(*ctx) if ctx else None
    except Exception as e: mathcard = None; topic_img = None
    dimg = next((FRAMES[pg['title']][-1] for pg in pages if pg['title'] in FRAMES), None)   # a topic with drawing boards: its concept cards show the finished drawing
    if dimg: topic_img = dimg
    for pg in pages:
        if mathcard and ctx and id(pg) in WKREG:
            out += mathcard.worked_cards(ctx[3], WKREG[id(pg)], 'wk', guide, ctx[0], ctx[1], ctx[2]); continue
        steps = []
        for b in pg['beats']:
            sents = [x.strip() for x in _re.split(r'(?<=[.?!])\s+', b.get('full', b['say'])) if x.strip()]
            for i in range(0, len(sents), 2):
                t = ' '.join(sents[i:i + 2])
                for term in terms: t = _re.sub(r'(?<![\w>])(%s)(?![\w<])' % _re.escape(term), lambda m: '<b>' + m.group(1) + '</b>', t, count=1, flags=_re.I)
                t = _re.sub(r'^(Example\.?|Step \d+:|Remember:?)', lambda m: '<b>' + m.group(1) + '</b>', t)
                steps.append({'t': '<p>' + t + '</p>'})
        if not steps: continue
        fr = FRAMES.get(pg['title'])
        if fr:   # drawing board: the card shows the step picture that goes with it (the whole drawing is built up frame by frame)
            for j, st in enumerate(steps): st['pic'] = fr[min(len(fr) - 1, j * len(fr) // len(steps))]
            pics = [{'img': fr[-1], 'label': '', 'x': 0, 'y': 0, 'w': 400}, {'img': 'char:%s:point' % guide, 'label': '', 'x': 0, 'y': 0, 'w': 96}]
        elif topic_img: pics = [{'img': topic_img, 'label': '', 'x': 0, 'y': 0, 'w': 400}, {'img': 'char:%s:point' % guide, 'label': '', 'x': 0, 'y': 0, 'w': 96}]
        else: pics = [{'img': 'char:%s:point' % guide, 'label': '', 'x': 231, 'y': 11, 'w': 178}]
        out.append({'type': 'npad', 'title': pg['title'], 'pics': pics, 'steps': steps})
    return out

def example_figs(grade, ID, t, name, wk):
    """for every worked example that has no drawing of its own: the key of the picture its notes card shows (number line, shape, solid, graph ...), so the video board shows it too; None for generic formula cards"""
    import mathcard, figboard
    carddia = mathcard.carddia
    keys = []
    for k, (q, st, a) in enumerate(wk):
        if figboard.drawn(grade, ID, t, k, q, st, a) or (grade, ID) in carddia.PLOT: keys.append(None); continue
        try: sp = carddia.example_spec(grade, ID, t, q, a, name, [x if isinstance(x, str) else x[0] for x in st])
        except Exception: sp = None
        keys.append(carddia.make(sp, grade) if sp and sp[0] not in ('formula', 'table', 'trio', 'matrix', 'worldstrip', 'balance') else None)
    return keys

def drawn_boards(grade, ID, t, wk):
    """one drawing board per worked example that is really a drawing (bearings, elevation ...), made with the instruments (figboard.py); remembers the finished picture for the card"""
    import figboard
    out = []
    for k, (q, st, a) in enumerate(wk):
        bd = figboard.drawn(grade, ID, t, k, q, st, a)
        if bd:
            figboard.register(bd, grade, ID, t, k); out.append(bd)
    return out

def add_worked(ID, OUT, NT, RV):
    """appends the worked-example board (video) and the worked-example revision block of every topic that has examples in worked9.py (direct examples first, then the real-life scenarios)"""
    try:
        import worked9
        from mathspec import worked_board, worked_rev
    except ImportError: return
    for i, (oid, otext) in enumerate(OUT):
        tid = 't%d' % (i + 1); wk = worked9.WORKED.get((ID, i + 1))
        if wk and not any('worked examples' in p.get('title', '') for p in NT[tid]):
            wb = worked_board(otext, wk, plot=(ID in ('2-2', '4-1')), figs=example_figs(9, ID, i + 1, otext, wk)); WKREG[id(wb)] = wk; NT[tid] = list(NT[tid]) + [wb]; RV[tid] = list(RV[tid]) + [worked_rev(wk)]
            NT[tid] = list(NT[tid]) + drawn_boards(9, ID, i + 1, wk)

def assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EXAM, QZ, ROUNDS, hero='amani', groups=None, grade=9):
    add_worked(ID, OUT, NT, RV)
    import toolsreg; toolsreg.add(grade, ID, NT, RV, FRAMES)
    topics = []
    for i, (oid, otext) in enumerate(OUT):
        tid = 't%d' % (i + 1)
        rv = {'type': 'revnotes', 'auto': True, 'v': 2, 'title': otext, 'outcome': otext if oid == '+' else '%s (KICD outcome %s)' % (otext, oid), 'sections': RV[tid], 'exam': [{'q': q, 'a': a} for q, a in EXAM.get(tid, [])]}
        topics.append({'id': tid, 'title': otext, 'outcome': oid, 'items': [
            {'id': 'nt', 'type': 'lesson', 'title': 'Watch and learn', 'pages': NT[tid]}, {'id': 'nc', 'type': 'lesson', 'title': 'Notes cards', 'pages': cards(NT[tid], GLOSS, hero, (grade, ID, i + 1, otext))}, {'id': 'pr', 'type': 'lesson', 'title': 'Try it', 'pages': PR[tid] if isinstance(PR[tid], list) else [PR[tid]]},
            {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes', 'pages': [rv]},
            {'id': tid + 'q', 'type': 'quiz', 'title': 'Quick questions', 'intro': 'Let us check what you learned in this topic. Try the %d questions that follow.' % len(QZ[tid]), 'questions': QZ[tid]}]})
    A = [dict(q) for tid in QZ for q in QZ[tid][:6] if 'options' in q][:0]
    for tid in QZ:
        n = 0
        for q in QZ[tid]:
            if 'options' in q and n < 3: A.append(dict(q)); n += 1
    gr = None
    if groups:
        gr, n = [], 0
        for gi, (gt, cnt) in enumerate(groups): gr.append({'id': 'g%d' % (gi + 1), 'title': gt, 'topics': [t['id'] for t in topics[n:n + cnt]]}); n += cnt
        assert n == len(topics), 'group counts must cover every topic'
    mod = {'id': 'g9-math-' + ID, 'title': TITLE, 'hero': hero, 'draft': True, 'kiq': KIQ, 'outcomes': [{'id': a, 'text': b, 'topic': b} for a, b in OUT if a != '+'], 'glossary': [{'term': a, 'def': b} for a, b in GLOSS], 'topics': topics,
            'game': {'rounds': [{'clue': c, 'answer': a} for c, a in ROUNDS]}, 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': A}}
    if gr: mod['groups'] = gr
    return mod

def combine(OUT, NT, PR, RV, EX, QZ, exts):
    """Adds extra topics to a module. Each ext is a module with AFTER (the base topic id it follows, e.g. 't2'), OUT [('+', title)], notes(), practice(), revision(), quiz()
    keyed e1, e2 ... Returns OUT, NT, PR, RV, EX, QZ renumbered t1..tn in the new order."""
    base = ['t%d' % (i + 1) for i in range(len(OUT))]; seq = []
    for i, k in enumerate(base):
        seq.append((OUT[i], NT[k], PR[k], RV[k], EX.get(k, []), QZ[k]))
        for x in exts:
            if x.AFTER == k:
                n, p, (r, e), q = x.notes(), x.practice(), x.revision(), x.quiz()
                for j, o in enumerate(x.OUT): seq.append((o, n['e%d' % (j + 1)], p['e%d' % (j + 1)], r['e%d' % (j + 1)], e.get('e%d' % (j + 1), []), q['e%d' % (j + 1)]))
    O2, N2, P2, R2, E2, Q2 = [], {}, {}, {}, {}, {}
    for i, (o, n, p, r, e, q) in enumerate(seq):
        k = 't%d' % (i + 1); O2.append(o); N2[k] = n; P2[k] = p; R2[k] = r; E2[k] = e; Q2[k] = q
    return O2, N2, P2, R2, E2, Q2
