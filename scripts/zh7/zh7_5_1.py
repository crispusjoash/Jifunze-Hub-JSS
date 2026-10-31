from _h import *

M = BY["5-1"]
ID, TITLE, OUT = M["id"], M["title"], M["out"]

def module():
    return zhlib.module(M)
