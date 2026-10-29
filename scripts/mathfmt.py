"""Python mirror of app/engine30.js for text that is baked into pictures (mathdraw.py frames) or generated pages:
to_text(s) turns the board marker notation into readable Unicode: x^2 -> x², \f{3|4} -> 3/4 (drawn small), -> and <= to real arrows and signs, real minus."""
import re
M = '\u2212'
_SUP = {'0': '\u2070', '1': '\u00b9', '2': '\u00b2', '3': '\u00b3', '4': '\u2074', '5': '\u2075', '6': '\u2076', '7': '\u2077', '8': '\u2078', '9': '\u2079', '-': '\u207b', M: '\u207b', '+': '\u207a'}
_SUB = {c: chr(0x2080 + int(c)) for c in '0123456789'}

def to_text(t, subscripts=False):
    t = str(t).replace('\x0c{', '\f{')
    t = t.replace(chr(92) + 'f{', chr(12) + '{')
    t = t.replace('<=>', '\u21cc').replace('-->', '\u2192').replace('->', '\u2192').replace('<=', '\u2264').replace('>=', '\u2265').replace('!=', '\u2260')
    t = re.sub(r'\f\{([^|}]*)\|([^}]*)\}', r'\1/\2', t)
    t = re.sub(r'(?<=[A-Za-z0-9)])\^\{?([\u2212+-]?\d+)\}?', lambda m: ''.join(_SUP.get(c, c) for c in m.group(1)), t)
    t = re.sub(r'(?<=[A-Za-z0-9)])_\{?(\d+)\}?', lambda m: ''.join(_SUB.get(c, c) for c in m.group(1)) if subscripts else m.group(1), t)
    t = re.sub(r'(^|[\s(=,])-(?=\d)', lambda m: m.group(1) + M, t)
    return t


# pictures: the picture fonts (Arial) lack the superscript + and minus, so superscripts are drawn as small raised normal characters
_BACK = {v: k for k, v in _SUP.items() if k not in ('-',)}; _BACK['⁻'] = M; _BACK['ᵐ'] = 'm'; _BACK['ⁿ'] = 'n'
def _runs(t):
    runs = []
    for ch in t:
        up = ch in _BACK; ch = _BACK.get(ch, ch)
        if runs and runs[-1][1] == up: runs[-1][0] += ch
        else: runs.append([ch, up])
    return runs
def text_width(dr, t, fnt):
    small = fnt.font_variant(size=max(8, int(fnt.size * 0.62)))
    return sum(dr.textlength(r, font=(small if up else fnt)) for r, up in _runs(t))
def draw_text(dr, xy, t, fnt, fill):
    """draw t with xy as the top-left corner, superscripts raised and smaller"""
    small = fnt.font_variant(size=max(8, int(fnt.size * 0.62))); x, y = xy
    for r, up in _runs(t):
        f = small if up else fnt
        dr.text((x, y), r, fill=fill, font=f, anchor='la')
        x += dr.textlength(r, font=f)
