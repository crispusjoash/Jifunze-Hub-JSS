"""All worked examples for Grade 9 maths, merged: WORKED[(module id, topic number)]"""
WORKED = {}
for _m in ('worked9_1', 'worked9_2', 'worked9_3', 'worked9_4', 'worked9_5', 'worked9_6'):
    try: WORKED.update(__import__(_m).WORKED)
    except ImportError: pass
