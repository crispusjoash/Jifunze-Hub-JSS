"""Compact topic helper for Grade 7 French modules."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *


def _b(b):
    assert len(b[0]) <= 245, ('say too long', len(b[0]), b[0][:40])
    return (b[0], b[1], b[2].split('|'))


def tp(name, b1, b2, match, act, rev, ex, quiz):
    """b = (text, heading, 'a|b|c|d'); match = (title, [(l, r)]); act = (title, goal, 'a|b|c|d');
    rev = (question, 'p1|p2|p3'); ex = (question, answer); quiz = (mcq, mcq, tf)."""
    m1, m2, t = quiz
    return dict(name=name, beats=[_b(b1), _b(b2)],
                prac=[("match", match[0], match[1]), ("act", act[0], act[1], act[2].split('|'))],
                rev=("ul", rev[0], rev[1].split('|'), True),
                ex=ex,
                quiz=[("m", m1[0], m1[1], m1[2].split('|')), ("m", m2[0], m2[1], m2[2].split('|')), ("t", t[0], t[1])])
