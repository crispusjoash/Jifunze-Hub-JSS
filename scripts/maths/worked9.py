"""All worked examples for Grade 9 maths, merged: WORKED[(module id, topic number)]"""
WORKED = {}
for _m in ('worked9_1', 'worked9_2', 'worked9_3', 'worked9_4', 'worked9_5', 'worked9_6'):
    try: WORKED.update(__import__(_m).WORKED)
    except ImportError: pass
# scenario (real-life) problems are kept in scen9_*.py and appended after the direct examples, light to tricky
for _m in ('scen9_1', 'scen9_2', 'scen9_3', 'scen9_4', 'scen9_5', 'scen9_6'):
    try:
        for _k, _v in __import__(_m).WORKED.items(): WORKED[_k] = WORKED.get(_k, []) + list(_v)
    except ImportError: pass
