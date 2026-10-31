import sys, os, importlib, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
g = int(sys.argv[1]); m = importlib.import_module('mods%d' % g)
for x in m.M:
    try: gen.make(g, x['id'])
    except Exception as e: print(x['id'], type(e).__name__, str(e)[:160])
