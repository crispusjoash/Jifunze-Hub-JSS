"""Attaches the black-and-white line drawings (art/web/cut/ld_<key>.png, made by scripts/linedraw.js) to the non-maths subjects, Grade 8 and Grade 9:
  * a notes card that talks about the thing (distinctive phrases in art/pic-plan-linedraw.json 'rx') shows the labelled drawing in its picture panel;
  * the revision notes of a topic get a 'Draw it' figure (the how-to-draw steps, then the finished labelled drawing) straight after the paragraph that describes the thing.
A drawing is never put on a card or paragraph that does not mention its subject.  Kiswahili modules only use the Swahili versions (ld_<key>_sw).
Run after apply-pics-cards.py (finish-all.sh does):  python scripts/apply-linedraw.py"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..')
PLAN = json.load(open(os.path.join(R, 'art', 'pic-plan-linedraw.json'), encoding='utf-8'))['drawings']
CUT = set(os.listdir(os.path.join(R, 'art', 'web', 'cut')))
RX = {k: (re.compile(r'\b(?:' + v['rx'] + r')\b', re.I), re.compile(r'\b(?:' + v['rx_sw'] + r')\b', re.I) if v.get('rx_sw') else None) for k, v in PLAN.items()}
def sw(d): return d == 'kiswahili'
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or ''))
def best(text, d, head=''):
    """drawings whose subject the text is about: the heading names it, or at least two distinct cue words appear (one passing mention is not enough)"""
    out = []
    for k, (rx, rxs) in RX.items():
        v = PLAN[k]
        if sw(d):
            if not (v.get('sw') and rxs): continue
            pat = rxs
        else: pat = rx
        n = len(set(m.group(0).lower() for m in pat.finditer(text))); nh = len(set(m.group(0).lower() for m in pat.finditer(head)))
        if nh or n >= 2: out.append((n + 3 * nh, k))
    return [k for _, k in sorted(out, key=lambda x: (-x[0], x[1]))]
def name(k, d, s=None):
    suf = '_sw' if sw(d) else ''
    return 'ld_%s%s%s.png' % (k, '_s%d' % s if s else '', suf)
def title(k, d): return (PLAN[k].get('sw_title') or PLAN[k]['title']) if sw(d) else PLAN[k]['title']
def fig_blocks(k, d):
    n = PLAN[k]['steps']; step = 'Hatua' if sw(d) else 'Step'; fin = 'Mchoro kamili wenye majina' if sw(d) else 'The finished drawing with labels'
    imgs = [('ld_%s_s%d%s' % (k, i, '_sw' if sw(d) else ''), '%s %d' % (step, i)) for i in range(1, n + 1)] + [('ld_%s%s' % (k, '_sw' if sw(d) else ''), fin)]
    head = ('Chora: ' if sw(d) else 'Draw it: ') + title(k, d)
    blocks = []
    for j in range(0, len(imgs), 2):
        blocks.append({'k': 'fig', 'auto': 1, 'ld': 1, 'big': True, 'cap': head if j == 0 else head + (' (endelea)' if sw(d) else ' (continued)'), 'imgs': [{'img': a, 'cap': b} for a, b in imgs[j:j + 2]]})
    return blocks

IS, AG, PT, SS, CAS, CA = 'integrated-science', 'agriculture-nutrition', 'pre-technical', 'social-studies', 'creative-arts-sports', 'creative-arts'
CRE, IRE, HRE = 'christian-religious-education', 'islamic-religious-education', 'hindu-religious-education'
# Explicit topic mapping: drawing key -> [(grade, subject dir, module id, [topic numbers])].  These topics get the drawing on their notes cards, a 'Draw it' board in the video lesson
# and a 'Draw it' figure in the revision notes (besides whatever the keyword matching finds).
MAP = {
 'states_matter': [(8, IS, '1-2', [1])], 'heating_cooling_curve': [(8, IS, '1-2', [2])], 'thermometer': [(8, IS, '1-2', [2])], 'bunsen': [(8, IS, '1-2', [2, 3])],
 'atom': [(8, IS, '1-1', [1]), (9, IS, '1-1', [1, 3])], 'plant_cell': [(8, IS, '2-1', [1, 2])], 'animal_cell': [(8, IS, '2-1', [1, 2])], 'microscope': [(8, IS, '2-1', [3])],
 'beaker': [(8, IS, '2-2', [2])], 'female_repro': [(8, IS, '2-3', [1, 3])], 'male_repro': [(8, IS, '2-3', [3, 4])], 'electric_cell_circuit': [(8, IS, '3-1', [2, 3])], 'spring_balance': [(8, IS, '3-2', [1])],
 'leaf_section': [(9, IS, '2-1', [1, 2])], 'photosynthesis': [(9, IS, '2-1', [3, 6])], 'tooth': [(9, IS, '2-2', [2, 3])], 'digestive': [(9, IS, '2-2', [4, 6])],
 'balanced_diet': [(9, IS, '2-2', [7]), (8, AG, '2-6', [1, 2])], 'flower': [(9, IS, '2-3', [1, 2, 3])], 'seed_bean': [(9, IS, '2-3', [4, 5])], 'food_chain_bw': [(9, IS, '2-4', [2])],
 'wave': [(9, IS, '3-2', [2, 3])], 'sound_wave_ear': [(9, IS, '3-2', [1, 5])], 'ear': [(9, IS, '3-2', [5])], 'distillation': [(9, IS, '1-3', [3])], 'test_tube_rack': [(9, IS, '1-3', [2])],
 'reflection_mirror': [(9, IS, '3-1', [1])], 'eye': [(9, CA, '2-6', [1])], 'heart': [(8, CAS, '1-2', [3]), (8, CAS, '2-2', [3]), (9, CA, '2-3', [3, 4])], 'lungs': [(8, CAS, '1-2', [3]), (9, CA, '2-3', [3, 4])],
 'circulation': [(8, CAS, '1-2', [3])], 'skeleton': [(8, CAS, '2-8', [1, 2])], 'joints': [(8, CAS, '1-2', [3])],
 'earth_layers': [(9, SS, '4-2', [1, 2])], 'volcano': [(9, SS, '4-2', [1, 3])], 'rift_valley': [(9, SS, '4-2', [3, 4, 7])], 'river_profile': [(9, SS, '4-3', [1])],
 'contour_map': [(8, SS, '4-1', [1, 3]), (9, SS, '4-1', [1, 3])], 'kenya_map': [(8, SS, '3-4', [3]), (9, SS, '3-4', [2])], 'africa_map': [(8, SS, '3-3', [1, 2]), (8, SS, '4-3', [2]), (8, SS, '4-4', [1, 2]), (9, SS, '4-5', [1])],
 'compass_rose': [(8, SS, '4-1', [1])], 'water_cycle_bw': [(8, SS, '4-2', [1])], 'soil_layers': [(8, AG, '1-1', [1])], 'terrace': [(8, AG, '1-1', [1, 2])], 'jembe': [(8, AG, '1-1', [2])], 'wheelbarrow': [(9, PT, '4-3', [3])],
 'water_tank': [(8, AG, '1-2', [1, 3])], 'drip_irrigation': [(8, AG, '1-2', [1])], 'kitchen_garden': [(8, AG, '2-1', [2, 3])], 'seedbed': [(8, AG, '2-1', [2])], 'crop_rotation': [(8, AG, '2-3', [2])],
 'poultry_house': [(8, AG, '2-2', [2])], 'bird_hen': [(8, AG, '2-2', [1, 2])], 'fish': [(8, AG, '2-4', [1, 2])], 'fish_pond': [(9, AG, '1-3', [1, 4])], 'goat_cow': [(9, AG, '1-3', [1])], 'zero_grazing': [(9, AG, '1-3', [1])],
 'beehive': [(9, AG, '1-3', [4])], 'compost_heap': [(9, AG, '2-1', [1, 4])], 'granary': [(9, AG, '2-2', [1, 2, 5])], 'grafting': [(9, AG, '4-1', [1, 2])],
 'hammer': [(9, PT, '4-2', [1, 3])], 'screwdriver_spanner': [(9, PT, '4-2', [1, 2, 3]), (9, PT, '4-1', [1])], 'saw': [(8, PT, '4-1', [1, 2])], 'try_square': [(8, PT, '4-1', [1]), (9, PT, '3-1', [2])],
 'wood_joints': [(9, PT, '3-1', [2, 3])], 'oblique_cube': [(9, PT, '2-1', [1, 2, 3])], 'electric_plug': [(8, IS, '3-1', [3])],
 'netball_court': [(8, CAS, '2-4', [1, 2, 3, 4])], 'volleyball_court': [(8, CAS, '2-6', [1, 3, 4])], 'athletics_track': [(8, CAS, '2-2', [3])], 'swimming_pool': [(8, CAS, '2-8', [1, 2, 3, 4])],
 'football_pitch': [(8, CAS, '2-4', [5])], 'basketball_court': [(9, CA, '2-9', [1, 2])], 'piano_keys': [(8, CAS, '1-2', [4]), (8, CAS, '2-3', [2])], 'staff': [(8, CAS, '1-2', [4]), (8, CAS, '2-1', [2]), (8, CAS, '2-3', [2, 3]), (9, CA, '1-2', [3, 5])],
 'recorder': [(8, CAS, '2-5', [1, 3, 4]), (9, CA, '2-7', [1, 2])], 'drum': [(8, CAS, '2-1', [1])], 'stage_plan': [(8, CAS, '2-7', [1, 3]), (9, CA, '2-8', [1, 3])], 'dance_formations': [(8, CAS, '2-9', [2, 4]), (8, CAS, '1-2', [5])],
 'figure_proportions': [(8, CAS, '2-6', [2]), (8, CAS, '1-2', [1])], 'human_body': [(8, CAS, '2-6', [2])], 'one_point_perspective': [(9, CA, '2-1', [4])],
 'cross': [(8, CRE, '1-2', [2])], 'church': [(8, CRE, '5-1', [3]), (8, CRE, '5-2', [2]), (9, CRE, '4-1', [1])], 'quran_stand': [(8, IRE, '1-1', [1, 3]), (8, IRE, '1-2', [1, 3])],
 'mosque': [(9, IRE, '7-3', [1])], 'mandir': [(8, HRE, '4-1', [3])], 'diya': [(8, HRE, '4-1', [1]), (8, HRE, '4-2', [2])], 'tasbih': [(8, IRE, '4-1', [3])],
 'family_tree': [(8, SS, '3-5', [1])], 'life_cycle_frog_butterfly': [(9, IS, '2-4', [1])], 'frog': [(9, IS, '2-4', [1])], 'insect': [(9, IS, '2-4', [1])],
}
EXPL = {}
for _k, _lst in MAP.items():
    for _g, _d, _m, _ts in _lst:
        for _t in _ts: EXPL.setdefault(('grade%d' % _g, _d, _m, _t), []).append(_k)

total = {'cards': 0, 'figs': 0, 'boards': 0, 'mapped_topics': 0}
def board_page(k, d):
    """a video page 'Draw it': one beat per drawing step, then the finished labelled drawing"""
    n = PLAN[k]['steps']; ttl = ('Chora: ' if sw(d) else 'Draw it: ') + title(k, d); suf = '_sw' if sw(d) else ''
    def beat(say, img):
        return {'say': say, 'ops': [{'o': 'w', 't': ttl, 'x': 60, 'y': 74, 's': 44, 'c': 'yellow'}, {'o': 'ln', 'a': [58, 94], 'b': [920, 98], 'c': 'yellow', 'width': 4},
                {'o': 'im', 'src': img, 'x': 210, 'y': 106, 'w': 860, 'h': 430}], 'clear': True, 'photo': True}
    beats = []
    for j in range(1, n + 1):
        say = ('%s. Hatua %d ya %d. Nakili sehemu hii kwenye daftari lako kwa penseli.' % (ttl, j, n)) if sw(d) else ('%s. Step %d of %d. Copy this part into your exercise book with a pencil.' % (ttl, j, n))
        beats.append(beat(say, 'ld_%s_s%d%s' % (k, j, suf)))
    beats.append(beat(('Sasa weka majina yote. Huu ndio mchoro kamili wenye majina.' if sw(d) else 'Now add the labels. This is the finished drawing with all its labels.'), 'ld_%s%s' % (k, suf)))
    return {'type': 'board', 'ld': 1, 'title': ttl, 'beats': beats}
def has_ld(p, k, d): return any(x.get('img') == 'ld_%s%s' % (k, '_sw' if sw(d) else '') for x in p.get('pics', []))
def pic(k, d): return [{'img': 'ld_%s%s' % (k, '_sw' if sw(d) else ''), 'label': ('Chora: ' if sw(d) else 'Draw it: ') + title(k, d), 'x': 50, 'y': 40, 'w': 540}]
for g in ('grade8', 'grade9'):
    for d in sorted(os.listdir(os.path.join(R, 'content', g))):
        if d in ('mathematics', '_prekit') or not os.path.isdir(os.path.join(R, 'content', g, d)): continue
        for f in glob.glob(os.path.join(R, 'content', g, d, '*-*.json')):
            m = json.load(open(f, encoding='utf-8'))
            if 'topics' not in m: continue
            mid = re.match(r'(\d+-\d+)-', os.path.basename(f)).group(1); ch = False
            for ti, t in enumerate(m['topics'], 1):
                nc = next((i for i in t['items'] if i['id'] == 'nc'), None); rv = next((i for i in t['items'] if i['id'] == 'rv'), None); nt = next((i for i in t['items'] if i['id'] == 'nt'), None)
                exp = [k for k in EXPL.get((g, d, mid, ti), []) if name(k, d) in CUT and (not sw(d) or PLAN[k].get('sw'))]
                if exp: total['mapped_topics'] += 1
                if nt:
                    before = len(nt['pages']); nt['pages'] = [p for p in nt['pages'] if not p.get('ld')]
                    if len(nt['pages']) != before: ch = True
                    if exp:
                        at = next((j + 1 for j, p in enumerate(nt['pages']) if p.get('type') == 'board'), len(nt['pages']))
                        for k in exp[:3]: nt['pages'].insert(at, board_page(k, d)); at += 1; total['boards'] += 1; ch = True
                if nc:
                    for p in nc['pages']:
                        if p.get('type') != 'npad' or p.get('work'): continue
                        if any(str(x.get('img', '')).startswith('ld_') for x in p.get('pics', [])):
                            p['pics'] = [x for x in p['pics'] if not str(x.get('img', '')).startswith('ld_')]; ch = True
                        ks = best(plain(' '.join(s_['t'] for s_ in p['steps'])), d, plain(p.get('title', '')))
                        ks = [k for k in ks if name(k, d) in CUT][:1]
                        if not ks: continue
                        p['pics'] = pic(ks[0], d); p['photo'] = True; p.pop('poses', None); total['cards'] += 1; ch = True
                    cards = [p for p in nc['pages'] if p.get('type') == 'npad' and not p.get('work')]
                    for k in exp:       # every mapped drawing is on at least one card of the topic: the card that talks about it most, else the first free card
                        if any(has_ld(p, k, d) for p in cards): continue
                        free = [p for p in cards if not any(str(x.get('img', '')).startswith('ld_') for x in p.get('pics', []))]
                        if not free: continue
                        pat = RX[k][1] if sw(d) else RX[k][0]
                        free.sort(key=lambda p: -len(set(x.group(0).lower() for x in pat.finditer(plain(' '.join(s_['t'] for s_ in p['steps'])) + ' ' + plain(p.get('title', ''))))))
                        p = free[0]; p['pics'] = pic(k, d); p['photo'] = True; p.pop('poses', None); total['cards'] += 1; ch = True
                if rv:
                    for pg in rv['pages']:
                        if pg.get('type') != 'revnotes': continue
                        used = set(); done = 0
                        for sec in pg['sections']:
                            sec['b'] = [b for b in sec['b'] if not b.get('ld')]
                        for sec in pg['sections']:
                            i = 0
                            while i < len(sec['b']) and done < 3:
                                b = sec['b'][i]; i += 1
                                if b.get('k') not in ('p', 'ul', 'ol'): continue
                                txt = plain(b.get('p') or ' '.join(b.get('items', [])))
                                for k in best(txt, d, plain(sec.get('h', ''))):
                                    if k in used or name(k, d) not in CUT: continue
                                    fb = fig_blocks(k, d); sec['b'][i:i] = fb; i += len(fb); used.add(k); done += 1; total['figs'] += 1; ch = True; break
                        for k in exp:   # mapped drawings no paragraph named: after the paragraph that mentions it most
                            if k in used: continue
                            pat = RX[k][1] if sw(d) else RX[k][0]; bestp = None; bn = -1
                            for sec in pg['sections']:
                                for j, b in enumerate(sec['b']):
                                    if b.get('k') != 'p': continue
                                    n_ = len(set(x.group(0).lower() for x in pat.finditer(plain(b.get('p')))))
                                    if n_ > bn: bn = n_; bestp = (sec, j)
                            if bestp:
                                sec, j = bestp; sec['b'][j + 1:j + 1] = fig_blocks(k, d); used.add(k); total['figs'] += 1; ch = True
            if ch: json.dump(m, open(f, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(total, 'cards with a drawing, Draw-it boards, revision-note drawings and mapped topics')
unused = [k for k in PLAN if not any(k in v for v in EXPL.values())]
print('drawings with no mapped topic (no matching topic in this curriculum build unless the keywords matched):', ', '.join(unused))
