"""Arabic Grade 8: 3.8 Guided Writing: An Essay on Weather and Environment (generated from scripts/ar78/mods8.py)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar78'))
from _h import *
from gen import make

ID, TITLE, KIQ, OUT, GLOSS, T, GAME = make(8, '3-8')

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
