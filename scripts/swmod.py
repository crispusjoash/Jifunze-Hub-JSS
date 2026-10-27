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
        RV[k] = [_rev(t['rev'])]
        EX[k] = [t['ex']]
        o = OUT[min(i, len(OUT) - 1)][1]
        QZ[k] = [mcq(o, q[1], q[2], q[3]) if q[0] == 'm' else tf(o, q[1], q[2]) for q in t['quiz']]
    return assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EX, QZ, game, hero=hero)
