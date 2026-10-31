import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ar78'))
from gen import cfg_map
GRADE = 8; DIR = 'arabic'; AREA = 'Arabic'; SOURCE = 'KICD Arabic Grade 8 curriculum design (2024). Outcomes are paraphrased; explanations are in English with Arabic words and phrases in Arabic script.'
MAP = cfg_map(8)
