"""All worked examples for Grade 8 maths, merged: WORKED[(module id, topic number)]"""
WORKED = {}
for _m in ('worked8_1', 'worked8_2', 'worked8_3', 'worked8_4', 'worked8_5'):
    try: WORKED.update(__import__(_m).WORKED)
    except ImportError: pass
# scenario (real-life) problems are kept in scen8_*.py and appended after the direct examples, light to tricky
for _m in ('scen8_1', 'scen8_2', 'scen8_3', 'scen8_4', 'scen8_5', 'scen8_6'):
    try:
        for _k, _v in __import__(_m).WORKED.items(): WORKED[_k] = WORKED.get(_k, []) + list(_v)
    except ImportError: pass
