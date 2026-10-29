"""Grade 7 picture plan, shared by the post-processing scripts.  art/pic-plan-g7.json is written by scripts/make-plan-g7.py (it merges art/pic-plan-g7-<subject>.json).
load(pics, kw) adds the Grade 7 pictures and keyword lists to the Grade 8/9 ones WITHOUT changing existing keys, and returns the set of keys that only Grade 7 introduced
(those must not be offered to Grade 8/9 sections, so their output stays as it was)."""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def plan():
    p = os.path.join(R, 'art', 'pic-plan-g7.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {'pics': {}, 'place': {}, 'kw': {}}
def load(pics, kw):
    g = plan(); only = set()
    for k, v in g['pics'].items():
        if k not in pics: pics[k] = v; only.add(k)
    for k, v in g['kw'].items():
        if k not in kw: kw[k] = v; only.add(k)
    return only
