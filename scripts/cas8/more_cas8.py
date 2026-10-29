"""Extra Grade 8 Creative Arts and Sports content from the rationalised Grade 8 notes; wording is our own."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extmod import make
EXTRA, GLOSS, extend = make(os.path.dirname(os.path.abspath(__file__)), 'cas_x')
