"""Extra Grade 8 Agriculture content from the rationalised Grade 8 Agriculture notes; wording is our own."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extmod import make
EXTRA, GLOSS, extend = make(os.path.dirname(os.path.abspath(__file__)), 'ag_x')
