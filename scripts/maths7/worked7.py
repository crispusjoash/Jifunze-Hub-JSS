"""All worked examples for Grade 7 maths, merged: WORKED[(module id, topic number)]"""
WORKED = {}
for _m in ('worked7_1', 'worked7_2', 'worked7_3'):
    try: WORKED.update(__import__(_m).WORKED)
    except ImportError: pass
# real-life (scenario) problems are kept in scen7_*.py and appended after the direct examples, light to tricky
for _m in ('scen7_1', 'scen7_2', 'scen7_3'):
    try:
        for _k, _v in __import__(_m).WORKED.items(): WORKED[_k] = WORKED.get(_k, []) + list(_v)
    except ImportError: pass
