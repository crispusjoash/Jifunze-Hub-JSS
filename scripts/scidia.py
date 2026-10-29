"""Labelled science diagrams for the picture panel of the Notes cards (Integrated Science and other subjects): mirrors, lenses, reflection, refraction, circuits,
water cycle, food chain, plant and animal cells, ...  Written to art/web/cut/x_d_<name>.png and listed in art/pic-plan-diagrams.json (label, label_sw, keywords)
that apply-pics-cards.py reads.   Usage: python scripts/scidia.py"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'maths'))
from carddia import Cv, INK, BL, OR, GR, PK, PU, GY, W, H
CUT = os.path.join(HERE, '..', 'art', 'web', 'cut')
RED = (200, 30, 30)
OUT = {}

def save(name, cv, label, kw, label_sw=None):
    cv.im.save(os.path.join(CUT, 'x_d_%s.png' % name)); OUT['d_' + name] = {'label': label, 'kw': kw, **({'label_sw': label_sw} if label_sw else {})}

def ray(c, pts, col=OR, arrow=True):
    for a, b in zip(pts, pts[1:]): c.line(a, b, col, 6)
    if arrow and len(pts) > 1:
        a, b = pts[-2], pts[-1]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); d = math.atan2(b[1] - a[1], b[0] - a[0]); s = 18
        c.d.polygon([(m[0] + s * math.cos(d), m[1] + s * math.sin(d)), (m[0] - s * math.cos(d - .5), m[1] - s * math.sin(d - .5)), (m[0] - s * math.cos(d + .5), m[1] - s * math.sin(d + .5))], fill=col)

def mirror_convex():
    """a convex mirror in the same style as the concave one: parallel rays reflect and spread out, as if they came from F behind the mirror"""
    c = Cv(); c.title('Convex mirror'); y0 = 340; R = 330; px = 560; cx = px + R; fx = px + R / 2
    c.line((60, y0), (940, y0), GY, 4); c.text((120, y0 + 30), 'principal axis', 26, (110, 110, 110))
    c.arc([cx - R, y0 - R, cx + R, y0 + R], 148, 212, INK, 12)
    for k in range(-26, 27, 4):
        a = math.radians(k + 180); x1 = cx + R * math.cos(a); y1 = y0 + R * math.sin(a); c.line((x1, y1), (x1 + 22, y1 + 4 * (1 if k >= 0 else -1) * 0.3), (150, 150, 150), 3)
    for dy in (-130, -70, 70, 130):
        yy = y0 + dy; hx = cx - math.sqrt(R * R - dy * dy)
        ray(c, [(110, yy), (hx, yy)])
        d = math.hypot(hx - fx, yy - y0); ux, uy = (hx - fx) / d, (yy - y0) / d
        c.dash((hx, yy), (fx, y0), (150, 150, 150), 4, 16)             # the reflected rays look as if they come from F
        ray(c, [(hx, yy), (hx + ux * 160, yy + uy * 160)], BL)
    for p_, t in ((px, 'P'), (fx, 'F'), (cx, 'C')):
        c.dot((p_, y0), INK, 8); c.text((p_ + (36 if t == 'P' else 0), y0 + (-30 if t == 'P' else 40)), t, 40, INK)
    c.text((500, 600), 'rays seem to come from F behind the mirror', 30, GR)
    c.text((150, 110), 'incident ray', 28, OR); c.text((330, 175), 'reflected ray', 28, BL)
    return c

def mirror(concave):
    if not concave: return mirror_convex()
    c = Cv(); c.title('Concave mirror' if concave else 'Convex mirror'); y0 = 340; R = 460 if concave else 330; px = 800 if concave else 640
    cx = px - R if concave else px + R; fx = px - R / 2 if concave else px + R / 2
    c.line((60, y0), (940, y0), GY, 4); c.text((120, y0 + 30), 'principal axis', 26, (110, 110, 110))
    c.arc([cx - R, y0 - R, cx + R, y0 + R], -32 if concave else 148, 32 if concave else 212, INK, 12)
    for k in range(-26, 27, 4):
        a = math.radians(k + (0 if concave else 180)); x1 = cx + R * math.cos(a); y1 = y0 + R * math.sin(a); c.line((x1, y1), (x1 + (22 if concave else -22) * 1, y1 + 4 * (1 if k >= 0 else -1) * 0.3), (150, 150, 150), 3)
    for dy in (-130, -70, 70, 130):
        yy = y0 + dy; hx = cx + math.sqrt(R * R - dy * dy) * (1 if concave else -1)
        if concave:
            ray(c, [(110, yy), (hx, yy)]); ex, ey = fx + (fx - hx) * 0.35, y0 + (y0 - yy) * 0.35 * (fx - hx) / (fx - hx); k = (y0 - yy) / (fx - hx); ray(c, [(hx, yy), (fx - 150, yy + k * (fx - 150 - hx))], BL)
        else:
            ray(c, [(110, yy), (hx, yy)]); k = (yy - y0) / (hx - fx); far = hx - 260; ray(c, [(hx, yy), (far, yy + k * (far - hx))], BL)
            c.dash((hx, yy), (fx, y0), (150, 150, 150), 4, 16)
    for p, t, dx in ((px, 'P', 0), (fx, 'F', 0), (cx, 'C', 0)):
        c.dot((p, y0), INK, 8); c.text((p + (36 if t == 'P' else 0), y0 + (-30 if t == 'P' else 40)), t, 40, INK)
    c.text((500, 600), ('rays parallel to the axis meet at F after reflection' if concave else 'rays seem to come from F behind the mirror'), 30, GR)
    c.text((150, 110), 'incident ray', 28, OR); c.text((330, 190), 'reflected ray', 28, BL)
    return c

def lens(convex):
    c = Cv(); c.title('Convex (converging) lens' if convex else 'Concave (diverging) lens'); y0 = 340; x0 = 500; f = 250
    c.line((60, y0), (940, y0), GY, 4)
    n = 24; ts = [(-190 + 380 * i / n) for i in range(n + 1)]
    if convex:
        right = [(x0 + 48 * (1 - (t / 190) ** 2), y0 + t) for t in ts]; left = [(x0 - 48 * (1 - (t / 190) ** 2), y0 + t) for t in ts]
    else:
        right = [(x0 + 18 + 42 * (t / 190) ** 2, y0 + t) for t in ts]; left = [(x0 - 18 - 42 * (t / 190) ** 2, y0 + t) for t in ts]
    c.poly(right + left[::-1], INK, 9, fill=(225, 240, 252))
    for dy in (-120, -60, 60, 120):
        yy = y0 + dy
        if convex: ray(c, [(110, yy), (x0, yy)]); k = (y0 - yy) / f; ray(c, [(x0, yy), (x0 + f + 110, yy + k * (f + 110))], BL)
        else:
            ray(c, [(110, yy), (x0, yy)]); k = (yy - y0) / f; ray(c, [(x0, yy), (x0 + 300, yy + k * 300)], BL); c.dash((x0, yy), (x0 - f, y0), (150, 150, 150), 4, 16)
    for p in (x0 - f, x0 + f):
        c.dot((p, y0), INK, 8); c.text((p, y0 + 38), 'F', 38, INK)
    c.text((x0, y0 + 215), 'optical centre', 26, (110, 110, 110))
    c.text((500, 600), ('parallel rays meet at the focus F' if convex else 'parallel rays spread out as if from F'), 30, GR)
    return c

def reflection():
    c = Cv(); c.title('Reflection at a plane mirror'); mx, my = 500, 480
    c.line((150, my), (850, my), INK, 12)
    for x in range(160, 850, 30): c.line((x, my + 6), (x - 16, my + 30), (130, 130, 130), 3)
    c.dash((mx, my), (mx, 130), INK, 4, 20); c.text((mx + 60, 130), 'normal', 28, INK)
    ray(c, [(210, 190), (mx, my)], OR); ray(c, [(mx, my), (790, 190)], BL)
    c.arc([mx - 120, my - 120, mx + 120, my + 120], 233, 270, PK, 6); c.arc([mx - 120, my - 120, mx + 120, my + 120], 270, 307, PK, 6)
    c.text((mx - 55, my - 150), 'i', 40, PK); c.text((mx + 55, my - 150), 'r', 40, PK)
    c.text((230, 150), 'incident ray', 30, OR); c.text((780, 150), 'reflected ray', 30, BL); c.text((mx, 580), 'angle of incidence i = angle of reflection r', 32, GR)
    return c

def refraction():
    c = Cv(); c.title('Refraction in glass'); c.d.rectangle([150, 300, 850, 480], fill=(215, 235, 250), outline=INK, width=8); c.text((780, 440), 'glass', 32, BL)
    c.text((200, 345), 'air', 30, (110, 110, 110)); mx = 470
    c.dash((mx, 120), (mx, 560), INK, 4, 24); c.text((mx + 55, 140), 'normal', 28, INK)
    ray(c, [(250, 130), (mx, 300)], OR); ray(c, [(mx, 300), (mx + 105, 480)], BL); ray(c, [(mx + 105, 480), (mx + 260, 560)], OR)
    c.text((300, 190), 'incident ray', 28, OR); c.text((mx + 150, 410), 'refracted', 28, BL); c.text((500, 600), 'light bends towards the normal when it enters glass', 30, GR)
    return c

def bulb(c, x, y, r=34):
    c.ring((x, y), INK, r, 6); c.line((x - r * .7, y - r * .7), (x + r * .7, y + r * .7), INK, 5); c.line((x - r * .7, y + r * .7), (x + r * .7, y - r * .7), INK, 5)
def cell(c, x, y):
    c.line((x - 12, y - 45), (x - 12, y + 45), INK, 8); c.line((x + 14, y - 26), (x + 14, y + 26), INK, 12); c.text((x - 40, y - 62), '+', 30, RED); c.text((x + 38, y - 50), '−', 30, BL)
def switch(c, x, y, open_=True):
    c.dot((x - 40, y), INK, 7); c.dot((x + 40, y), INK, 7); c.line((x - 40, y), (x + 30, y - 35) if open_ else (x + 40, y), INK, 6)

def series():
    c = Cv(); c.title('Series circuit: one path'); L, R, T, B = 150, 850, 190, 490
    for a, b in (((L, T), (R, T)), ((R, T), (R, B)), ((R, B), (L, B)), ((L, B), (L, T))): c.line(a, b, INK, 6)
    c.d.rectangle([L - 40, 300, L + 40, 390], fill=(255, 255, 255)); cell(c, L, 345); c.d.rectangle([380, T - 40, 440, T + 40], fill=(255, 255, 255)); bulb(c, 410, T)
    c.d.rectangle([R - 40, 300, R + 40, 380], fill=(255, 255, 255)); bulb(c, R, 340); c.d.rectangle([450, B - 40, 570, B + 40], fill=(255, 255, 255)); switch(c, 510, B, False)
    for a, b in (((L + 70, T - 30), (L + 190, T - 30)),): c.arrow(a, b, OR, 6, 22)
    c.text((L + 6, 440), 'cell', 30, BL); c.text((410, T - 70), 'bulb 1', 30, INK); c.text((R + 85, 340), 'bulb 2', 30, INK); c.text((510, B + 55), 'switch', 30, INK)
    c.text((500, 590), 'the same current flows through every part', 30, GR); return c

def parallel():
    c = Cv(); c.title('Parallel circuit: branches'); L, M, R, T, B = 150, 480, 810, 190, 500
    for a, b in (((L, T), (R, T)), ((R, T), (R, B)), ((R, B), (L, B)), ((L, B), (L, T)), ((M, T), (M, B))): c.line(a, b, INK, 6)
    c.d.rectangle([L - 40, 300, L + 40, 390], fill=(255, 255, 255)); cell(c, L, 345)
    for x in (M, R): c.d.rectangle([x - 40, 310, x + 40, 390], fill=(255, 255, 255)); bulb(c, x, 350, 32)
    c.text((M + 95, 350), 'bulb 1', 30, INK); c.text((R + 85, 350), 'bulb 2', 30, INK); c.text((L + 8, 440), 'cell', 30, BL)
    c.dot((M, T), INK, 9); c.dot((M, B), INK, 9); c.text((M - 40, T - 28), 'junction', 24, (110, 110, 110))
    c.text((500, 590), 'each bulb has its own branch; if one goes off, the other stays on', 28, GR); return c

def watercycle():
    c = Cv(); c.title('The water cycle'); c.d.ellipse([60, 80, 180, 200], fill=(255, 205, 40), outline=(230, 150, 0), width=5); c.text((120, 140), 'Sun', 28, INK)
    c.d.rectangle([0, 500, W, H], fill=(120, 185, 235)); c.text((200, 570), 'sea / lake', 34, (20, 60, 120)); c.d.polygon([(560, 500), (760, 250), (960, 500)], fill=(150, 130, 100)); c.d.polygon([(700, 320), (760, 250), (820, 320)], fill=(255, 255, 255))
    for x, y in ((430, 150), (500, 130), (570, 150)): c.d.ellipse([x - 60, y - 40, x + 60, y + 40], fill=(225, 230, 240), outline=(120, 130, 150), width=4)
    c.text((500, 80), 'cloud', 30, INK); c.arrow((260, 480), (330, 260), RED, 7, 24); c.text((190, 380), 'evaporation', 30, RED)
    c.arrow((510, 210), (510, 300), BL, 7, 22); c.arrow((440, 210), (400, 300), BL, 7, 22); c.arrow((570, 210), (610, 300), BL, 7, 22); c.text((330, 330), 'precipitation (rain)', 30, BL)
    c.text((500, 210), 'condensation', 28, PU); c.arrow((820, 360), (880, 495), GR, 7, 24); c.text((880, 430), 'run-off', 30, GR); c.text((690, 540), 'ground water', 28, (60, 40, 20))
    return c

def foodchain():
    c = Cv(); c.title('A food chain'); names = [('grass', 'producer', GR), ('grasshopper', 'primary consumer', OR), ('frog', 'secondary consumer', BL), ('snake', 'tertiary consumer', PK), ('eagle', 'top consumer', PU)]
    for i, (n, role, col) in enumerate(names):
        x = 100 + i * 200; c.d.rounded_rectangle([x - 88, 270, x + 88, 350], 18, fill=(255, 255, 255), outline=col, width=7); c.text((x, 310), n, 25 if len(n) > 7 else 32, col)
        for j, part in enumerate(role.split(' ', 1)): c.text((x, 385 + 28 * j), part, 24, INK)
        if i < 4: c.arrow((x + 92, 310), (x + 112, 310), INK, 6, 16)
    c.text((500, 170), 'the arrows show the flow of energy', 32, INK); c.text((500, 520), 'energy from the sun → producers → consumers', 30, GR); return c

def cellpic(plant):
    c = Cv(); c.title('A plant cell' if plant else 'An animal cell')
    if plant: c.d.rectangle([150, 120, 850, 540], fill=(225, 245, 215), outline=(40, 120, 40), width=12); c.d.rectangle([170, 140, 830, 520], outline=(90, 90, 90), width=4, fill=(240, 252, 235))
    else: c.d.ellipse([140, 110, 860, 550], fill=(250, 235, 225), outline=(150, 70, 40), width=8)
    c.d.ellipse([330, 230, 450, 340], fill=(190, 160, 220), outline=PU, width=6); c.d.ellipse([375, 270, 400, 295], fill=PU)
    if plant:
        c.d.ellipse([520, 200, 770, 470], fill=(205, 230, 250), outline=BL, width=5)
        for x, y in ((250, 180), (250, 420), (460, 440)): c.d.ellipse([x - 38, y - 22, x + 38, y + 22], fill=(60, 170, 70), outline=(20, 100, 30), width=4)
    else:
        for x, y in ((600, 270), (650, 400)): c.d.ellipse([x - 40, y - 24, x + 40, y + 24], fill=(240, 150, 60), outline=(160, 80, 20), width=4)
    L = [('nucleus', (390, 285), (210, 600) if False else (390, 590)), ]
    def lab(t, at, to, col=INK):
        c.line(at, to, col, 4); c.text((to[0], to[1] + (22 if to[1] > at[1] else -22)), t, 28, col)
    lab('nucleus', (390, 290), (330, 600), PU); lab('cytoplasm', (480, 360), (560, 600), INK)
    if plant: lab('cell wall', (160, 330), (82, 330), GR); lab('vacuole', (700, 400), (860, 600), BL); lab('chloroplast', (250, 190), (190, 98), GR); lab('cell membrane', (845, 200), (850, 98), INK)
    else: lab('cell membrane', (170, 400), (125, 600), (150, 70, 40)); lab('mitochondrion', (650, 400), (790, 600), (160, 80, 20))
    return c

DIAG = [('mirror_concave', lambda: mirror(True), 'Concave mirror', 'concave mirror converging reflecting focal principal axis centre of curvature', 'Kioo kinachopinda ndani'),
        ('mirror_convex', lambda: mirror(False), 'Convex mirror', 'convex mirror diverging virtual wider field driving mirror', 'Kioo kinachopinda nje'),
        ('lens_convex', lambda: lens(True), 'Convex lens', 'convex lens converging magnifying focus lenses', None), ('lens_concave', lambda: lens(False), 'Concave lens', 'concave lens diverging spectacles short sight', None),
        ('reflection', reflection, 'Reflection of light', 'reflection reflected incident ray normal plane mirror angle of incidence', None), ('refraction', refraction, 'Refraction of light', 'refraction refracted bends glass water light speed', None),
        ('circuit_series', series, 'Series circuit', 'series circuit current cell bulb switch circuit diagram', None), ('circuit_parallel', parallel, 'Parallel circuit', 'parallel circuit branches current cell bulbs', None),
        ('water_cycle', watercycle, 'Water cycle', 'water cycle evaporation condensation precipitation run-off', None), ('food_chain', foodchain, 'Food chain', 'food chain producer consumer energy flow grass', None),
        ('plant_cell', lambda: cellpic(True), 'Plant cell', 'plant cell cell wall vacuole chloroplast nucleus cytoplasm', None), ('animal_cell', lambda: cellpic(False), 'Animal cell', 'animal cell nucleus cytoplasm cell membrane mitochondria', None)]

if __name__ == '__main__':
    for name, fn, label, kw, sw in DIAG: save(name, fn(), label, kw, sw)
    RX = {'mirror_concave': 'concave mirror|curved mirror|shaving mirror|concave and convex mirror', 'mirror_convex': 'convex mirror|curved mirror|driving mirror|concave and convex mirror', 'lens_convex': 'convex lens|converging lens|\\blenses\\b|magnifying glass', 'lens_concave': 'concave lens|diverging lens', 'reflection': 'laws of reflection|angle of incidence|reflected ray|plane mirror|law of reflection', 'refraction': 'refract', 'circuit_series': 'series circuit|in series|circuit diagram', 'circuit_parallel': 'parallel circuit|in parallel', 'water_cycle': 'water cycle|evaporation|condensation|precipitation', 'food_chain': 'food chain|food web|trophic level', 'plant_cell': 'plant cell|cell wall|chloroplast|vacuole', 'animal_cell': 'animal cell|cell membrane|mitochondri'}
    json.dump({'pics': {k: {'label': v['label'], **({'label_sw': v['label_sw']} if 'label_sw' in v else {})} for k, v in OUT.items()}, 'kw': {}, 'rx': {'d_' + k: v for k, v in RX.items()}}, open(os.path.join(HERE, '..', 'art', 'pic-plan-diagrams.json'), 'w', encoding='utf-8'), indent=1)
    print(len(OUT), 'diagrams written')
