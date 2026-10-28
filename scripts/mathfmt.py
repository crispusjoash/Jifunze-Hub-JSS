"""Python mirror of app/engine30.js for text that is baked into pictures (mathdraw.py frames) or generated pages:
to_text(s) turns the board marker notation into readable Unicode: x^2 -> x², \f{3|4} -> 3/4 (drawn small), -> and <= to real arrows and signs, real minus."""
import re
M = '\u2212'
_SUP = {'0': '\u2070', '1': '\u00b9', '2': '\u00b2', '3': '\u00b3', '4': '\u2074', '5': '\u2075', '6': '\u2076', '7': '\u2077', '8': '\u2078', '9': '\u2079', '-': '\u207b', M: '\u207b', '+': '\u207a'}
_SUB = {c: chr(0x2080 + int(c)) for c in '0123456789'}

def to_text(t, subscripts=False):
    t = str(t).replace('\x0c{', '\f{')
    t = t.replace('<=>', '\u21cc').replace('-->', '\u2192').replace('->', '\u2192').replace('<=', '\u2264').replace('>=', '\u2265').replace('!=', '\u2260')
    t = re.sub(r'\f\{([^|}]*)\|([^}]*)\}', r'\1/\2', t)
    t = re.sub(r'(?<=[A-Za-z0-9)])\^\{?([\u2212+-]?\d+)\}?', lambda m: ''.join(_SUP.get(c, c) for c in m.group(1)), t)
    t = re.sub(r'(?<=[A-Za-z0-9)])_\{?(\d+)\}?', lambda m: ''.join(_SUB.get(c, c) for c in m.group(1)) if subscripts else m.group(1), t)
    t = re.sub(r'(^|[\s(=,])-(?=\d)', lambda m: m.group(1) + M, t)
    return t
