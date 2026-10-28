"""All worked examples for Grade 8 maths, merged: WORKED[(module id, topic number)]"""
WORKED = {}
for _m in ('worked8_1', 'worked8_2', 'worked8_3', 'worked8_4', 'worked8_5'):
    try: WORKED.update(__import__(_m).WORKED)
    except ImportError: pass
