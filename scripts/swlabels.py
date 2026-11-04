"""Swahili names for the picture labels, so Kiswahili modules never show English words (used by apply-pics.py and rv-enrich.py; running this file patches the existing Kiswahili modules)."""
import json, glob, os
SWL = {'A coin': 'Sarafu', 'A dustbin': 'Pipa la taka', 'A sphere': 'Tufe', 'A football': 'Mpira wa miguu', 'Books': 'Vitabu', 'Broom': 'Ufagio', 'Diary': 'Shajara', 'Goat': 'Mbuzi', 'Handshake': 'Kupeana mkono', 'Headphones': 'Vipokea sauti',
       'Kenyan flag': 'Bendera ya Kenya', 'Megaphone': 'Kipaza sauti', 'Scales of justice': 'Mizani ya haki', 'Seedling': 'Mche', 'Stethoscope': 'Stetoskopu', 'Tablet': 'Kishikwambi', 'Traffic light': 'Taa za barabarani'}
TITLES = {'Watch and learn': 'Tazama na ujifunze', 'Notes cards': 'Kadi za maelezo', 'Try it': 'Jaribu mwenyewe', 'Revision notes': 'Maelezo ya marudio', 'Quick questions': 'Maswali mafupi', 'Worked examples': 'Mifano iliyotatuliwa'}
def sw(label): return SWL.get(label, label)
def patch(o):
    n = 0
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in ('label', 'cap') and isinstance(v, str):
                nv = SWL.get(v, v)
                if nv.startswith('Key points: '): nv = 'Mambo muhimu: ' + nv[12:]
                if nv != v: o[k] = nv; n += 1
            elif k == 'title' and isinstance(v, str) and v in TITLES: o[k] = TITLES[v]; n += 1
            elif k == 'intro' and isinstance(v, str) and v.startswith('Let us check what you learned'):
                import re as _r; o[k] = 'Tuangalie ulichojifunza katika mada hii. Jaribu maswali %s yanayofuata.' % _r.search(r'\d+', v).group(0); n += 1
            elif k == 'intro' and v.startswith('Answer all the questions'): o[k] = 'Jibu maswali yote. Utaona matokeo yako mwishoni.'; n += 1
            elif k == 't' and isinstance(v, str) and v in SWL: o[k] = SWL[v]; n += 1
            elif k in ('say', 'full') and isinstance(v, str) and v.startswith('Tazama picha'):
                nv = v
                for a, b in SWL.items(): nv = nv.replace(a, b)
                if nv != v: o[k] = nv; n += 1
            else: n += patch(v)
    elif isinstance(o, list):
        for v in o: n += patch(v)
    return n
if __name__ == '__main__':
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content')
    tot = 0
    for g in ('grade7', 'grade8', 'grade9'):
        for f in glob.glob(os.path.join(R, g, 'kiswahili', '*-*.json')):
            m = json.load(open(f, encoding='utf-8')); c = patch(m)
            if c: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); tot += c
    print(tot, 'English labels changed to Kiswahili')
