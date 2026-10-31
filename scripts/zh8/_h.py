"""Grade 8 Mandarin: shared builder is scripts/zhlib.py, the specs are in zh8data.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import zhlib
from zh8data import MODS
BY = dict((m['id'], m) for m in MODS)
