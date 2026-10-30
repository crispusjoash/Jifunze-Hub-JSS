"""Compact topic helper for Grade 7 English modules."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *


import re
_AR = re.compile('[؀-ۿ](?:[؀-ۿ‌ ]*[؀-ۿ])?')


def _fx(o):
    """Arabic runs are wrapped in right-to-left isolates (RLI ... PDI) so that shaping, word order and the
    punctuation marks inside them (؟ ،) stay right-to-left inside left-to-right English text; '...' becomes one character
    so that the sentence splitter of the notes cards does not cut at it."""
    if isinstance(o, str):
        return _AR.sub(lambda m: '⁧' + m.group(0) + '⁩', o.replace('...', '…'))
    if isinstance(o, tuple): return tuple(_fx(x) for x in o)
    if isinstance(o, list): return [_fx(x) for x in o]
    if isinstance(o, dict): return {k: _fx(v) for k, v in o.items()}
    return o


_build = build


def build(ID, TITLE, KIQ, OUT, GLOSS, T, game, hero='amani'):
    return _build(ID, TITLE, _fx(KIQ), _fx(OUT), _fx(GLOSS), _fx(T), _fx(game), hero=hero)


def _b(b):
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
