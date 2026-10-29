"""Small helpers shared by the Grade 7 CRE modules."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *


def tp(name, b1, b2, prac, revt, revi, ex, quiz):
    """One topic: two note beats (text, heading, four short lines), practice, a bullet review, a past-paper style question and a quiz."""
    return dict(name=name, beats=[b1, b2], prac=prac, rev=("ul", revt, revi, True), ex=ex, quiz=quiz)


def mod(ID, TITLE, KIQ, OUT, GLOSS, T, GAME):
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME, hero='zuri')
