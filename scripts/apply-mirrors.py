"""Curved mirrors (Grade 9 Integrated Science 3.1): shows the students how the mirrors and their IMAGES look.
  * ray diagrams with the object and the image for every position of the object in front of a concave mirror, and for a convex mirror (scripts/mirrors.py);
  * photographs of the mirrors in real life (Wikimedia Commons, art/web/sources/mirror-photos/, credits in art/mirror-photos.json);
  * the worked-example cards show the ray diagram drawn for THEIR numbers (object distance and focal length read from the question), the video lesson gets
    'Seeing the images' boards, the notes get cards and the revision notes get picture pages.
Everything this script adds is marked 'mir': 1 and removed again on the next run.   Run after apply-linedraw.py (finish-all.sh does):  python scripts/apply-mirrors.py"""
import json, os, re, sys, glob
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..'); sys.path.insert(0, HERE)
import mirrors
CUT = os.path.join(R, 'art', 'web', 'cut'); SRC = os.path.join(R, 'art', 'web', 'sources', 'mirror-photos')
F = os.path.join(R, 'content', 'grade9', 'integrated-science', '3-1-curved-mirrors.json')
PHOTOS = {  # key -> (source file, caption)
    'mir_ph_cosmetic': ('Magnifying_cosmetic_mirror.jpg', 'A make-up mirror is concave: your face looks bigger'),
    'mir_ph_wing': ('Car_wing_mirror_reflection.JPG', 'A car side mirror is convex: it shows a wide view'),
    'mir_ph_traffic': ('DFC_4509_A_convex_traffic_mirror_reflecting_a_quiet_neighborhood_street_under_a_clear_blue_sky.jpg', 'A convex mirror at a corner shows both roads'),
    'mir_ph_dental': ('Dental_Mirror_01.jpg', "A dentist's mirror is concave: it magnifies the tooth"),
    'mir_ph_torch': ('Torch_head.jpg', 'A torch reflector is concave: it makes a parallel beam'),
    'mir_ph_solar': ('Parabolic_Solar_Cooker.jpg', 'A solar cooker is a concave reflector: sunlight meets at one point')}
def photo(key):
    path = os.path.join(CUT, key + '.png')
    if not os.path.exists(path):
        im = Image.open(os.path.join(SRC, PHOTOS[key][0])).convert('RGB')
        if key == 'mir_ph_cosmetic': im = im.crop((0, 0, im.width, int(im.height * 0.62)))
        im.thumbnail((900, 900)); im.save(path, optimize=True)
    return key
def pair(key, keys):
    """several photographs side by side in one picture (for the notes card panel)"""
    path = os.path.join(CUT, key + '.png')
    if not os.path.exists(path):
        ims = [Image.open(os.path.join(CUT, photo(k) + '.png')).convert('RGB') for k in keys]; h = 420
        ims = [i.resize((int(i.width * h / i.height), h)) for i in ims]; w = sum(i.width for i in ims) + 12 * (len(ims) - 1)
        sh = Image.new('RGB', (w, h), 'white'); x = 0
        for i in ims: sh.paste(i, (x, 0)); x += i.width + 12
        sh.save(path, optimize=True)
    return key

CASES = [('concave', 3.0, 'Concave mirror: object beyond C', 'The object is far from the mirror, beyond the centre of curvature C. Ray 1 goes from the top of the object parallel to the axis and reflects through F. Ray 2 goes through F and reflects parallel to the axis. They meet between F and C.', 'The image is real (it can be caught on a screen), inverted (upside down) and smaller than the object. It lies between F and C.'),
         ('concave', 2.0, 'Concave mirror: object at C', 'The object stands exactly at C. Ray 1 goes parallel to the axis and reflects through F. Ray 2 goes through F and reflects parallel to the axis.', 'The rays meet at C. The image is real, inverted and the SAME size as the object, at C.'),
         ('concave', 1.5, 'Concave mirror: object between C and F', 'The object is closer, between C and F. Ray 1 goes parallel to the axis and reflects through F. Ray 2 goes through F and reflects parallel to the axis. They meet far away, beyond C.', 'The image is real, inverted and LARGER than the object, beyond C. A projector works like this: the slide is between C and F.'),
         ('concave', 1.0, 'Concave mirror: object at F', 'The object is at the focus F. After reflection every ray from one point of the object leaves the mirror parallel to the others.', 'The reflected rays are parallel, so no finite image can be formed on a screen; the image is at infinity. A torch bulb is put at F to make a parallel beam.'),
         ('concave', 0.5, 'Concave mirror: object between F and P', 'The object is very close, between F and the mirror P. The reflected rays spread out and never meet in front of the mirror. We extend them backwards (dotted lines) behind the mirror.', 'They seem to come from a point behind the mirror: the image is virtual, upright and LARGER. Shaving and make-up mirrors work like this.'),
         ('convex', 2.0, 'Convex mirror: object in front', 'Ray 1 goes parallel to the axis and reflects as if it came from F behind the mirror. Ray 2 goes towards F and reflects parallel to the axis. The reflected rays spread out.', 'Extend them backwards (dotted lines): they seem to meet behind the mirror. The image is virtual, upright and SMALLER, between P and F, for any position of the object.')]
def pngkey(kind, uf): return mirrors.make(kind, uf)
def npad(title, pics, texts, mir=True):
    return {'type': 'npad', 'title': title, 'mir': 1, 'pics': pics, 'steps': [{'t': '<p>%s</p>' % t} for t in texts]}
def one(key, label): return [{'img': key, 'label': label, 'x': 80, 'y': 20, 'w': 480}]
def many(keys_labels):
    lay = {2: [(20, 70, 290), (330, 70, 290)], 3: [(20, 20, 290), (330, 20, 290), (175, 240, 290)]}[len(keys_labels)]
    return [{'img': k, 'label': l, 'x': x, 'y': y, 'w': w} for (k, l), (x, y, w) in zip(keys_labels, lay)]
def fit(t, n=240):
    """a video caption must stay under 245 characters: cut at the last full sentence that fits"""
    if len(t) <= n: return t
    cut = t[:n].rsplit('. ', 1)[0]
    return (cut if len(cut) > 60 else t[:n].rsplit(' ', 1)[0]) + '.'
def board(title, items):
    """items [(say, key)] -> a video page: one beat per picture"""
    beats = [{'say': fit(say), 'ops': [{'o': 'w', 't': title, 'x': 60, 'y': 74, 's': 44, 'c': 'yellow'}, {'o': 'ln', 'a': [58, 94], 'b': [920, 98], 'c': 'yellow', 'width': 4},
                                   {'o': 'im', 'src': key, 'x': 190, 'y': 106, 'w': 900, 'h': 400}], 'clear': True, 'photo': True} for say, key in items]
    return {'type': 'board', 'mir': 1, 'title': title, 'beats': beats}
def figs(items, cap):
    return [{'k': 'fig', 'mir': 1, 'big': True, 'cap': cap, 'imgs': [{'img': k, 'cap': c} for k, c in items[j:j + 2]]} for j in range(0, len(items), 2)]

def read_numbers(q):
    """(u, f) for the example when its question gives an object distance and a focal length"""
    t = q.replace('−', '-'); mu = re.search(r'(?:object|face)[^.]*?(?:is )?(?:at )?(\d+(?:\.\d+)?) cm', t) or re.search(r'at (\d+(?:\.\d+)?) cm', t)
    mf = re.search(r'focal length (?:of )?(\d+(?:\.\d+)?) cm|f = (\d+(?:\.\d+)?) cm', t); mv = re.search(r'image is (\d+(?:\.\d+)?) cm', t)
    f = float(mf.group(1) or mf.group(2)) if mf else (None)
    u = float(mu.group(1)) if mu else None
    if u and not f and mv and re.search(r'virtual', t): v = float(mv.group(1)); f = u * v / (v - u) if v > u else None
    if u and not f and mv: v = float(mv.group(1)); f = u * v / (u + v)
    return u, f
def card_picture(t, k, q):
    """the picture beside the working of worked example k of topic t"""
    u, f = read_numbers(q)
    if u and f and re.search(r'concave|shaving|mirror', q, re.I) and not re.search(r'convex', q, re.I): return pngkey('concave', round(u / f, 2))
    if re.search(r'magnification 3', q): return pngkey('concave', 0.67)
    if re.search(r'blind corner', q): return photo('mir_ph_traffic')
    if re.search(r'solar cooker', q): return photo('mir_ph_solar')
    if re.search(r'curves inwards', q): return pair('mir_ph_pair', ['mir_ph_cosmetic', 'mir_ph_wing'])
    if re.search(r'car side mirror', q): return pair('mir_ph_trio', ['mir_ph_wing', 'mir_ph_dental', 'mir_ph_torch'])
    if re.search(r'radius of curvature', q): return 'x_d_mirror_concave'
    return None

def main():
    d = json.load(open(F, encoding='utf-8')); T = {t['id']: t for t in d['topics']}
    for t in d['topics']:      # take away what an earlier run added
        for it in t['items']:
            if it.get('pages'): it['pages'] = [p for p in it['pages'] if not p.get('mir')]
            for p in it.get('pages', []):
                if p.get('type') == 'revnotes': p['sections'] = [s for s in p['sections'] if not s.get('mir')]
    def item(t, iid): return next(i for i in T[t]['items'] if i['id'] == iid)
    pk = {c: pngkey(c[0], c[1]) for c in CASES_KEYS()}
    # 1 worked-example cards: the ray diagram or photograph for THEIR question
    for tid in T:
        nc = item(tid, 'nc'); k = 0
        for p in nc['pages']:
            if p.get('work'):
                q = re.sub(r'<[^>]+>', ' ', p['steps'][0]['t']); q = re.sub(r'\s+', ' ', q.replace('Question', ' '))
                key = card_picture(tid, k, q)
                if key: p['work']['diagram'] = key
                k += 1
    # 2 notes cards, 3 video boards, 4 revision-note pictures
    cases = [(c, pk[c]) for c in CASES_KEYS()]
    def ins_after_first(tid, pages):
        nc = item(tid, 'nc'); nc['pages'] = nc['pages'][:1] + pages + nc['pages'][1:]
    ph = {k: photo(k) for k in PHOTOS}
    # t1: types of curved mirrors, with the photographs
    ins_after_first('t1', [npad('Concave and convex mirrors you can see', many([(ph['mir_ph_cosmetic'], 'Concave: make-up mirror'), (ph['mir_ph_wing'], 'Convex: car side mirror'), (ph['mir_ph_traffic'], 'Convex: corner mirror')]),
        ['Look at the pictures. A make-up mirror curves INWARDS like the inside of a spoon: it is a <b>concave</b> mirror and your face looks bigger and upright when you are close.',
         'A car side mirror and a corner mirror curve OUTWARDS like the back of a spoon: they are <b>convex</b> mirrors. They show a small, upright picture of a very wide area.'])])
    item('t1', 'nt')['pages'].append(board('How curved mirrors look', [('A make-up mirror is concave. It curves inwards. When your face is close to it, the image is bigger and upright.', ph['mir_ph_cosmetic']), ('A car side mirror is convex. It curves outwards, so it shows a wide view of the road behind, in a smaller size.', ph['mir_ph_wing']), ('A convex mirror at a corner lets drivers see both roads at once.', ph['mir_ph_traffic'])]))
    item('t1', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Curved mirrors in real life', 'kiq': False, 'mir': 1, 'b': figs([(ph['mir_ph_cosmetic'], PHOTOS['mir_ph_cosmetic'][1]), (ph['mir_ph_wing'], PHOTOS['mir_ph_wing'][1]), (ph['mir_ph_traffic'], PHOTOS['mir_ph_traffic'][1])], 'Concave and convex mirrors')})
    # t2: the six ray diagrams
    ins_after_first('t2', [npad(title, one(key, title), [how, res]) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)])
    item('t2', 'nt')['pages'].append(board('Ray diagrams: where is the image?', [('%s. %s' % (title, res), key) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)]))
    item('t2', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Ray diagrams for every position of the object', 'kiq': False, 'mir': 1, 'b': figs([(key, title) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)], 'Object, rays and image')})
    # t3: what the image is like
    ins_after_first('t3', [npad('Image characteristics: ' + title.split(': ')[1], one(key, title), [res]) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)])
    item('t3', 'nt')['pages'].append(board('How the images look', [('%s. %s' % (title, res), key) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)]))
    item('t3', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'How the images look', 'kiq': False, 'mir': 1, 'b': [{'k': 'table', 'mir': 1, 'cols': ['Object position', 'Image'], 'rows': [[t_.split(': ')[1].capitalize(), r_] for (k_, u_, t_, h_, r_) in CASES]}] + figs([(key, title) for (c, key), (kd, uf, title, how, res) in zip(cases, CASES)], 'Images in curved mirrors')})
    # t4: uses
    ins_after_first('t4', [npad('Mirrors at work', many([(ph['mir_ph_dental'], "Dentist's mirror"), (ph['mir_ph_torch'], 'Torch reflector'), (ph['mir_ph_wing'], 'Car side mirror')]),
        ["A <b>concave</b> mirror makes a bigger upright image of something close (dentist's and shaving mirrors) and a parallel beam from a bulb at F (torch, car headlamp).", 'A <b>convex</b> mirror gives a wide view (car side mirror, shop and corner mirrors).'])])
    item('t4', 'nt')['pages'].append(board('Mirrors at work', [("A dentist's mirror is concave. The tooth is between F and the mirror, so the image is bigger and upright.", ph['mir_ph_dental']), ('A torch has a concave reflector. The bulb is at F, so the reflected light leaves as a strong parallel beam.', ph['mir_ph_torch']), ('A car side mirror is convex, so the driver sees a wide area behind the car.', ph['mir_ph_wing'])]))
    item('t4', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Uses of curved mirrors', 'kiq': False, 'mir': 1, 'b': figs([(ph['mir_ph_dental'], PHOTOS['mir_ph_dental'][1]), (ph['mir_ph_torch'], PHOTOS['mir_ph_torch'][1]), (ph['mir_ph_wing'], PHOTOS['mir_ph_wing'][1])], 'Mirrors at work')})
    par, parb = mirrors.make_parabolic(False), mirrors.make_parabolic(True)
    nc4 = item('t4', 'nc'); nc4['pages'] = nc4['pages'][:2] + [npad('Parabolic mirrors', many([(par, 'Parallel rays meet at F'), (parb, 'Lamp at F: parallel beam')]),
        ['A <b>parabolic</b> mirror has a special curve. ALL rays parallel to the principal axis meet at exactly one point, the focus F. A spherical mirror cannot do this for the rays far from the axis.',
         'It also works the other way round: a lamp placed at F sends a strong parallel beam. This is why car headlamps, torches, satellite dishes and solar cookers use parabolic mirrors.'])] + nc4['pages'][2:]
    item('t4', 'nt')['pages'].append(board('Parabolic mirrors', [('A parabolic mirror brings every ray that is parallel to the axis to the same point F. This is why a solar cooker or a satellite dish is shaped like this.', par), ('Put a lamp at F and the rays leave the mirror parallel: a strong beam for a torch or a car headlamp.', parb)]))
    item('t4', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Parabolic mirrors', 'kiq': False, 'mir': 1, 'b': figs([(par, 'Parallel rays meet at the focus F'), (parb, 'A lamp at F gives a parallel beam')], 'Parabolic mirror')})
    # t5: applications
    ins_after_first('t5', [npad('Mirrors in our lives', many([(ph['mir_ph_solar'], 'Solar cooker'), (par, 'Parabolic mirror'), (ph['mir_ph_traffic'], 'Corner mirror')]), ['A solar cooker is a large concave reflector. Sunlight arrives as parallel rays and meets at F, where the pot is placed.', 'A convex mirror at a blind corner shows drivers both roads.'])])
    item('t5', 'nt')['pages'].append(board('Mirrors in our lives', [('A solar cooker is a big concave mirror. The parallel rays of the Sun meet at the focus F, where the food is heated.', ph['mir_ph_solar']), ('The curve of the cooker is parabolic, so all the sunlight meets at F.', par), ('A convex corner mirror in a car park shows the cars coming from the other side.', ph['mir_ph_traffic'])]))
    item('t5', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Mirrors in our lives', 'kiq': False, 'mir': 1, 'b': figs([(ph['mir_ph_solar'], PHOTOS['mir_ph_solar'][1]), (ph['mir_ph_traffic'], PHOTOS['mir_ph_traffic'][1])], 'Applications of curved mirrors')})
    json.dump(d, open(F, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    json.dump({k: {'file': v[0], 'caption': v[1], 'source': 'Wikimedia Commons: ' + v[0]} for k, v in PHOTOS.items()}, open(os.path.join(R, 'art', 'mirror-photos.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('mirror pictures added to', len(T), 'topics')
def CASES_KEYS(): return [(c[0], c[1]) for c in CASES]
if __name__ == '__main__': main()
