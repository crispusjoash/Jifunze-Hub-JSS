"""Extra Grade 8 Social Studies content from the rationalised Grade 8 Social Studies notes (Downloads/RATIONALISED-GRADE-8-SOCIAL-STUDIES-NOTES.pdf); wording is our own."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from extmod import make
EXTRA, GLOSS, extend = make(os.path.dirname(os.path.abspath(__file__)), 'ss_x')
