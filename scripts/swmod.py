"""Spec-driven module builder for the language subjects (Kiswahili, English, religious studies).
A module is: ID, TITLE, KIQ, OUT, GLOSS, T (topics), game.  Each topic is a dict:
  name   board title (topic name)       beats  [(say, head, [steps])]
  prac   [('sort',prompt,cats,items) | ('match',prompt,pairs) | ('order',prompt,list) | ('scen',title,text,(ok,fb),[(bad,fb)]) | ('act',title,text,[steps])]
  rev    ('ul',q,[bullets],kiq) | ('tb',q,hdr,rows) | ('ol',q,[steps])      ex  (question, answer)
  quiz   [('m',q,ok,[bad..]) | ('t',stmt,bool)]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scimod import *

COLS = [[BL, GR, OR, Y], [GR, BL, PK, Y], [OR, BL, GR, PK], [Y, GR, BL, OR], [PK, BL, GR, Y]]

def _steps(items, ci):
    if isinstance(items, str): items = items.split('|')
    n = len(items); col = COLS[ci % len(COLS)]
    if n <= 3:
        return steps(items, 160, 240, dy=95, s=46, colors=col[:n])
    return steps(items[:4], 160, 225, dy=80, s=44, colors=col)

def _prac(p):
    k = p[0]
    if k == 'sort': return SORT(p[1], p[2], p[3])
    if k == 'match':
        rs = [b for _, b in p[2]]; assert len(set(rs)) == len(rs), 'duplicate MATCH answers: ' + p[1]
        return MATCH(p[1], p[2])
    if k == 'order': return ORDER(p[1], p[2])
    if k == 'scen': return SCEN(p[1], p[2], p[3], p[4])
    return ACT(p[1], p[2], p[3])

def _rev(r):
    k = r[0]
    if k == 'ul': return Q(r[1], UL(*r[2]), kiq=bool(len(r) > 3 and r[3]))
    if k == 'ol': return Q(r[1], OL(*r[2]))
    return Q(r[1], TB(r[2], *r[3]))

def build(ID, TITLE, KIQ, OUT, GLOSS, T, game, hero='amani'):
    NT, PR, RV, EX, QZ = {}, {}, {}, {}, {}
    for i, t in enumerate(T):
        k = 't%d' % (i + 1)
        beats = [B(say, head(h), _steps(st, i + j), clear=True) for j, (say, h, st) in enumerate(t['beats'])]
        NT[k] = [board(t['name'], beats)]
        PR[k] = [_prac(p) for p in t['prac']]
        _extra_boards = t.get('boards') or []
        RV[k] = [_rev(r) for r in (t.get('revs') or [t['rev']])]
        if t.get('worked'):
            from workedboard import worked_board, worked_rev
            NT[k] = NT[k] + [worked_board(t['name'], t['worked'])]; RV[k] = RV[k] + [worked_rev(t['worked'])]
        EX[k] = [t['ex']]
        if _extra_boards:
            import re as _r
            from mathdraw import frames
            from revision import FIG
            cut = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'art', 'web', 'cut')
            for bi, bd in enumerate(_extra_boards):
                NT[k] = NT[k] + [bd]
                imgs = []
                for n_, short, say in frames(bd, 'g8x_%s_%s_t%d_%d' % (ID.replace('-', '_'), TITLE[:4].lower().replace(' ', ''), i + 1, bi), cut):
                    m_ = _r.search(r'Step (\d+)', say); imgs.append((n_, ('Step %s' % m_.group(1)) if m_ else 'Result', say))
                RV[k] = RV[k] + [Q('How it is drawn, step by step: ' + bd['title'], *[dict(FIG('Steps %d–%d' % (j + 1, min(j + 2, len(imgs))), *imgs[j:j + 2]), big=True) for j in range(0, len(imgs), 2)])]
        o = OUT[min(i, len(OUT) - 1)][1]
        QZ[k] = [mcq(o, q[1], q[2], q[3]) if q[0] == 'm' else tf(o, q[1], q[2]) for q in t['quiz']]
    return assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EX, QZ, game, hero=hero)
