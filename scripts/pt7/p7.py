"""Small helper so each Grade 7 Pre-Technical Studies module stays compact."""

def tp(name, s1, h1, p1, s2, h2, p2, prac, rt, rp, exq, exa, quiz, tb=None):
    rev = ("tb", rt, tb[0], tb[1]) if tb else ("ul", rt, rp, False)
    return dict(name=name, beats=[(s1, h1, p1), (s2, h2, p2)], prac=prac, rev=rev, ex=(exq, exa), quiz=quiz)

HEAD = """import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swmod import *
from p7 import tp
"""
