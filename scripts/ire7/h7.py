"""Small helpers for the Grade 7 IRE module specs (same shapes as the Grade 8 specs)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *


def tp(name, b1, b2, prac, rev, ex, quiz):
    """b1/b2 = (text, heading, [4 short lines]); rev = (title, [points]) shown as a bullet list."""
    return dict(name=name, beats=[b1, b2], prac=prac, rev=("ul", rev[0], rev[1], True), ex=ex, quiz=quiz)


def mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME):
    assert len(OUT) == len(T), ID
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='baraka')
