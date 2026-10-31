"""Arabic Grade 7: 3.5 Guided Writing: Imaginative Composition on Fun and Enjoyment (generated from scripts/ar78/mods7.py)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar78'))
from _h import *
from gen import make

ID, TITLE, KIQ, OUT, GLOSS, T, GAME = make(7, '3-5')

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
