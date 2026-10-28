"""Notes cards for worked examples, one card per example (used by add-worked.py for every non-maths subject).
Each card is a notepad that shows ONE example, one step at a time: the question on its own lines (parts (a), (b), (c) on separate lines), then every step as
its own spaced block (the working, then the short reason), then the answer in a highlighted box.  Pictures of the topic go in the picture area beside the notepad."""
import re

LAB = {'en': dict(card='Example %d', q='Question', step='Step %d', ans='Answer'),
       'sw': dict(card='Mfano %d', q='Swali', step='Hatua ya %d', ans='Jibu')}
GAP = 'margin:0 0 16px'
def _plain(t):
    t = re.sub(r'\f\{([^|]*)\|([^}]*)\}', r'\1/\2', t)
    t = re.sub(r'\^\{([^}]*)\}', r'<sup>\1</sup>', t); return re.sub(r'\^(-?\d+)', r'<sup>\1</sup>', t).replace('&nbsp;', ' ')
def _esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') if '<' not in t else t
def _parts(q):
    """the parts (a), (b), (c) of a question go on separate lines"""
    q = _plain(q)
    return re.sub(r'\s+(\([a-e]\)|\([ivx]+\))\s', r'<br>\1 ', q)
def _question(q, L, muted=False):
    st = 'font-size:.9em;color:#555;' if muted else ''
    return '<p style="%s%s"><b>%s</b><br>%s</p>' % (st, GAP, L['q'], _parts(q))
def _step(i, line, why, L):
    s = '<p style="margin:0 0 4px"><b>%s</b></p><p style="margin:0 0 6px;font-size:1.08em">%s</p>' % (L['step'] % (i + 1), _plain(line))
    if why: s += '<p style="%s;color:#555"><i>%s</i></p>' % (GAP, _plain(why))
    else: s += '<p style="margin:0 0 12px"></p>'
    return s
def _done(i, line): return '<p style="margin:0 0 8px;color:#444">%d. %s</p>' % (i + 1, _plain(line))
def _answer(a, L): return '<p style="margin:10px 0 0;padding:10px 14px;background:#e3f4e6;border-radius:10px;border:2px solid #2e9b4f"><b>%s:</b> %s</p>' % (L['ans'], _plain(a))

def worked_cards(exs, pics, lang='en', hero='amani', size=0):
    """exs = [(question, [(line, why) | line], answer)]; pics = picture list for the picture area; returns npad pages"""
    L = LAB[lang]; out = []
    for k, (q, steps, ans) in enumerate(exs):
        st = []
        st.append({'t': _question(q, L)})
        done = []
        for i, s in enumerate(steps):
            line, why = (s, '') if isinstance(s, str) else s
            body = _question(q, L, True)
            if done: body += ''.join(_done(j, l) for j, l in done[-2:])
            body += _step(i, line, why, L)
            st.append({'t': body}); done.append((i, line))
        st.append({'t': _question(q, L, True) + ''.join(_done(j, l) for j, l in done[-3:]) + _answer(ans, L)})
        pg = {'type': 'npad', 'title': L['card'] % (k + 1), 'worked': 1, 'steps': st}
        if pics:
            pg['pics'] = [dict(x) for x in pics]; pg['photo'] = True
        else:
            pg['pics'] = [{'img': 'char:%s:point' % hero, 'label': '', 'x': 231, 'y': 11, 'w': 178}]; pg['poses'] = ['point', 'think', 'wave', 'point']
        out.append(pg)
    return out
