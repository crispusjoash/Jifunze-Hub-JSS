"""The common solids (Grade 8 Mathematics 4.4): clear pictures of a cube, cuboid, triangular prism, square pyramid, cylinder, cone and sphere with their faces, edges and vertices
(art/web/cut/x_d_solid_<name>.png), and step-by-step drawing boards of each solid for the video lesson.
    pic(name) -> picture key;  board(name) -> drawing board;  FEV[name] = (faces, edges, vertices)"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'maths')); sys.path.insert(0, HERE)
from carddia import Cv, INK, BL, OR, GR, PK, PU, GY
CUT = os.path.join(HERE, '..', 'art', 'web', 'cut')
LIGHT, MID, DARK = (232, 241, 255), (205, 222, 250), (178, 203, 244)
NAMES = ['cube', 'cuboid', 'prism', 'pyramid', 'cylinder', 'cone', 'sphere']
TITLE = {'cube': 'A cube', 'cuboid': 'A cuboid', 'prism': 'A triangular prism', 'pyramid': 'A square pyramid', 'cylinder': 'A cylinder', 'cone': 'A cone', 'sphere': 'A sphere'}
FEV = {'cube': (6, 12, 8), 'cuboid': (6, 12, 8), 'prism': (5, 9, 6), 'pyramid': (5, 8, 5), 'cylinder': (3, 2, 0), 'cone': (2, 1, 1), 'sphere': (1, 0, 0)}
KIND = {'cube': 'all 6 faces are equal squares', 'cuboid': '6 rectangular faces (opposite faces equal)', 'prism': '2 triangles and 3 rectangles', 'pyramid': 'a square base and 4 triangles meeting at the apex',
        'cylinder': '2 flat circles and 1 curved surface', 'cone': '1 flat circle and 1 curved surface that ends at the apex', 'sphere': 'one curved surface, no edges or corners'}
LIKE = {'cube': 'a dice, a sugar cube', 'cuboid': 'a book, a brick, a cereal box', 'prism': 'a tent, a roof, a chocolate bar', 'pyramid': 'the pyramids of Egypt, a roof', 'cylinder': 'a tin, a water tank, a drum', 'cone': 'a party hat, a funnel, an ice-cream cone', 'sphere': 'a football, an orange, a marble'}

def poly(c, pts, fill, w=6): c.d.polygon([tuple(p) for p in pts], fill=fill); c.poly(pts, BL, w) if hasattr(c, 'poly') else None
def solid(c, pts, fill): c.d.polygon([tuple(p) for p in pts], fill=fill); [c.line(pts[i], pts[(i + 1) % len(pts)], BL, 7) for i in range(len(pts))]
def hid(c, a, b): c.dash(a, b, (110, 130, 170), 4, 16)
def verts(c, ps): [c.dot(p, PK, 9) for p in ps]

def draw(name):
    import textwrap
    c = Cv(); c.title(TITLE[name]); F, E, V = FEV[name]
    if name in ('cube', 'cuboid'):
        w, h, d = (170, 170, 100) if name == 'cube' else (250, 150, 120); x0, y0 = 150, 300; dx, dy = d, -d * 0.75
        A, B, C_, D_ = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)
        o = lambda p: (p[0] + dx, p[1] + dy); A2, B2, C2, D2 = o(A), o(B), o(C_), o(D_)
        solid(c, [A, B, B2, A2], LIGHT); solid(c, [B, C_, C2, B2], DARK); solid(c, [A, B, C_, D_], MID)
        hid(c, D_, D2); hid(c, D2, A2); hid(c, D2, C2); verts(c, [A, B, C_, D_, A2, B2, C2]); c.dot(D2, (140, 150, 190), 9)
        c.text((x0 + w / 2, y0 + h + 44), 'length' if name == 'cuboid' else 'edge', 28, OR); c.text((x0 - 50, y0 + h / 2), 'height' if name == 'cuboid' else 'edge', 28, OR, 'rm'); c.text((B[0] + dx / 2 + 46, B[1] + dy / 2 + 4), 'width' if name == 'cuboid' else 'edge', 28, OR, 'lm')
        c.text((x0 + w / 2, y0 + h / 2), 'face', 32, GR); c.text((A[0] - 14, A[1] - 34), 'vertex', 28, PK, 'rm')
    elif name == 'prism':
        w, h, d = 240, 180, 150; x0, y0 = 150, 420; dx, dy = d, -d * 0.55
        A, B, Cp = (x0, y0), (x0 + w, y0), (x0 + w / 2, y0 - h); o = lambda p: (p[0] + dx, p[1] + dy); A2, B2, C2 = o(A), o(B), o(Cp)
        solid(c, [A, Cp, C2, A2], LIGHT); solid(c, [B, Cp, C2, B2], DARK); solid(c, [A, B, Cp], MID)
        hid(c, A2, B2); verts(c, [A, B, Cp, B2, C2, A2])
        c.text((x0 + w / 2, y0 + 44), 'base of the triangle', 28, OR); c.text((x0 + w / 2, y0 - h / 3), 'triangle', 28, GR); c.text((Cp[0] + dx / 2 + 70, Cp[1] + dy / 2 + 110), 'rectangle', 28, GR)
    elif name == 'pyramid':
        w, dx, dy = 280, 130, -80; x0, y0 = 130, 450; A, B = (x0, y0), (x0 + w, y0); B2, A2 = (B[0] + dx, B[1] + dy), (A[0] + dx, A[1] + dy)
        apex = (x0 + (w + dx) / 2, 150)
        solid(c, [B, B2, apex], DARK); solid(c, [A, B, apex], LIGHT)
        hid(c, A, A2); hid(c, A2, B2); hid(c, A2, apex); verts(c, [A, B, B2, apex]); c.dot(A2, (140, 150, 190), 9)
        c.text((apex[0] - 36, apex[1] - 6), 'apex', 30, PK, 'rm'); c.text((x0 + w / 2, y0 + 44), 'square base', 30, OR); c.text((x0 + w / 2 - 20, 360), 'triangle', 28, GR)
    elif name == 'cylinder':
        cx, rx, ry, top, hh = 360, 140, 44, 170, 260
        c.d.rectangle([cx - rx, top, cx + rx, top + hh], fill=MID)
        c.d.ellipse([cx - rx, top + hh - ry, cx + rx, top + hh + ry], fill=MID); c.d.rectangle([cx - rx + 4, top, cx + rx - 4, top + hh], fill=MID)
        c.d.ellipse([cx - rx, top - ry, cx + rx, top + ry], fill=LIGHT)
        c.line((cx - rx, top), (cx - rx, top + hh), BL, 7); c.line((cx + rx, top), (cx + rx, top + hh), BL, 7)
        c.arc([cx - rx, top - ry, cx + rx, top + ry], 0, 360, BL, 7); c.arc([cx - rx, top + hh - ry, cx + rx, top + hh + ry], 0, 180, BL, 7); hid(c, (cx - rx + 4, top + hh), (cx + rx - 4, top + hh))
        c.line((cx, top), (cx + rx, top), OR, 5); c.text((cx + rx / 2, top - 18), 'r', 32, OR)
        c.text((cx + rx + 18, top + hh / 2), 'height', 28, OR, 'lm'); c.text((cx, top - ry - 26), 'flat circle', 28, GR); c.text((cx, top + hh / 2 + 10), 'curved surface', 28, GR)
    elif name == 'cone':
        cx, rx, ry, base, apx = 330, 150, 46, 450, 130
        c.d.polygon([(cx - rx, base), (cx, apx), (cx + rx, base)], fill=MID); c.d.ellipse([cx - rx, base - ry, cx + rx, base + ry], fill=LIGHT)
        c.line((cx - rx, base), (cx, apx), BL, 7); c.line((cx + rx, base), (cx, apx), BL, 7); c.arc([cx - rx, base - ry, cx + rx, base + ry], 0, 360, BL, 7)
        c.dash((cx, apx), (cx, base), OR, 4, 14); c.dash((cx, base), (cx + rx, base), OR, 4, 14); verts(c, [(cx, apx)])
        c.text((cx + 22, (apx + base) / 2), 'h', 32, OR, 'lm'); c.text((cx + rx / 2, base + 30), 'r', 32, OR); c.text((cx + rx * 0.55, (apx + base) / 2 - 40), 'slant', 26, PK, 'lm')
        c.text((cx - 36, apx - 6), 'apex', 30, PK, 'rm'); c.text((cx, base + ry + 34), 'flat circle', 28, GR); c.text((cx - rx * 0.55 - 20, (apx + base) / 2 + 20), 'curved', 28, GR, 'rm')
    else:
        cx, cy, r = 340, 310, 165
        c.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LIGHT); c.d.ellipse([cx - r + 40, cy - r + 30, cx - r + 120, cy - r + 100], fill=(246, 250, 255))
        c.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, BL, 8); c.arc([cx - r, cy - 46, cx + r, cy + 46], 0, 180, BL, 5); c.arc([cx - r, cy - 46, cx + r, cy + 46], 180, 360, (110, 130, 170), 4)
        c.dot((cx, cy), PK, 9); c.line((cx, cy), (cx + r, cy), OR, 6); c.text((cx + r / 2, cy - 24), 'r', 32, OR); c.text((cx, cy + r + 40), 'one curved surface', 28, GR)
    x = 640
    faces = {'sphere': '1 (curved)', 'cylinder': '3 (2 flat, 1 curved)', 'cone': '2 (1 flat, 1 curved)'}.get(name, str(F))
    c.text((x, 150), 'Faces: ' + faces, 28, GR, 'lm'); c.text((x, 205), 'Edges: %d' % E, 30, OR, 'lm'); c.text((x, 260), 'Vertices: %d' % V, 30, PK, 'lm')
    if name in ('cube', 'cuboid', 'prism', 'pyramid'): c.text((x, 330), 'F + V − E', 28, PU, 'lm'); c.text((x, 370), '= %d + %d − %d = %d' % (F, V, E, F + V - E), 28, PU, 'lm')
    y = 430
    for line in textwrap.wrap(KIND[name][0].upper() + KIND[name][1:] + '.', 26): c.text((x, y), line, 24, INK, 'lm'); y += 32
    y += 14
    for line in textwrap.wrap('Like: ' + LIKE[name], 28): c.text((x, y), line, 24, (90, 90, 90), 'lm'); y += 32
    return c.im

def pic(name):
    path = os.path.join(CUT, 'x_d_solid_%s.png' % name)
    if not os.path.exists(path): draw(name).save(path, optimize=True)
    return 'x_d_solid_' + name

if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for n in NAMES: draw(n).save(os.path.join(out, 'solid_%s.png' % n))
    print('ok')

# ------------------------------------------------------------------ nets (flat patterns that fold into the solid)
NETTEXT = {'cube': ('Net of a cube', '6 equal squares in a cross: 11 different nets fold into a cube.'), 'cuboid': ('Net of a cuboid', '6 rectangles: 3 pairs of equal faces.'), 'prism': ('Net of a triangular prism', '2 triangles and 3 rectangles.'),
           'pyramid': ('Net of a square pyramid', '1 square and 4 triangles.'), 'cylinder': ('Net of a cylinder', '1 rectangle (the curved side) and 2 circles. Rectangle length = 2\u03c0r.'), 'cone': ('Net of a cone', '1 circle and 1 sector (the curved side).')}
def net(name):
    c = Cv(); c.title(NETTEXT[name][0]); u = 80 if name == 'cube' else 100; X0, Y0 = (330, 100) if name == 'cube' else (130, 150)
    def sq(cx, cy, w=u, h=u, fill=LIGHT):
        c.d.polygon([(X0 + cx * u, Y0 + cy * u), (X0 + cx * u + w, Y0 + cy * u), (X0 + cx * u + w, Y0 + cy * u + h), (X0 + cx * u, Y0 + cy * u + h)], fill=fill)
        c.poly([(X0 + cx * u, Y0 + cy * u), (X0 + cx * u + w, Y0 + cy * u), (X0 + cx * u + w, Y0 + cy * u + h), (X0 + cx * u, Y0 + cy * u + h)], BL, 6)
    if name == 'cube':
        for col, row in ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)): sq(col, row, fill=[LIGHT, MID][(col + row) % 2])
        c.text((X0 + 1.5 * u, Y0 + 4 * u + 40), 'each square is one face', 28, GR)
    elif name == 'cuboid':
        a, b = 1.6 * u, 1.0 * u
        for (cx, cy, w, h) in ((1, 0, a, b), (0, 1, b, 1.2 * u), (1, 1, a, 1.2 * u), (1 + a / u, 1, b, 1.2 * u), (1 + (a + b) / u, 1, a, 1.2 * u), (1, 1 + 1.2, a, b)): sq(cx, cy, w, h, MID if (cx + cy) % 2 else LIGHT)
    elif name == 'prism':
        tw, th, L = 1.4 * u, 1.2 * u, 1.8 * u
        sq(1.4, 1.2, tw, L, MID); sq(0, 1.2, 1.4 * u, L, LIGHT); sq(2.8, 1.2, 1.4 * u, L, MID) if False else None
        for (cx, cy, w, h, f) in ((0, 1.2, 1.4 * u, L, LIGHT), (1.4, 1.2, 1.4 * u, L, MID), (2.8, 1.2, 1.4 * u, L, LIGHT)): sq(cx, cy, w, h, f)
        tri = lambda pts: (c.d.polygon(pts, fill=MID), c.poly(pts, BL, 6))
        # The three rectangles have equal widths: the end triangles therefore
        # need three equal sides, rather than a shorter sloping side.
        altitude = tw * math.sqrt(3) / 2
        tri([(X0 + 1.4 * u, Y0 + 1.2 * u), (X0 + 2.8 * u, Y0 + 1.2 * u), (X0 + 2.1 * u, Y0 + 1.2 * u - altitude)]); tri([(X0 + 1.4 * u, Y0 + 1.2 * u + L), (X0 + 2.8 * u, Y0 + 1.2 * u + L), (X0 + 2.1 * u, Y0 + 1.2 * u + L + altitude)])
    elif name == 'pyramid':
        sq(1, 1); 
        for pts in (((X0 + 1 * u, Y0 + 1 * u), (X0 + 2 * u, Y0 + 1 * u), (X0 + 1.5 * u, Y0 - 0.1 * u)), ((X0 + 1 * u, Y0 + 2 * u), (X0 + 2 * u, Y0 + 2 * u), (X0 + 1.5 * u, Y0 + 3.1 * u)), ((X0 + 1 * u, Y0 + 1 * u), (X0 + 1 * u, Y0 + 2 * u), (X0 - 0.1 * u, Y0 + 1.5 * u)), ((X0 + 2 * u, Y0 + 1 * u), (X0 + 2 * u, Y0 + 2 * u), (X0 + 3.1 * u, Y0 + 1.5 * u))):
            c.d.polygon(pts, fill=MID); c.poly(list(pts), BL, 6)
    elif name == 'cylinder':
        r = 55; L = 2 * math.pi * r; cx = 330
        c.d.rectangle([cx - L / 2, 255, cx + L / 2, 385], fill=MID, outline=BL, width=6); c.d.ellipse([cx - r, 255 - 2 * r, cx + r, 255], fill=LIGHT, outline=BL, width=6); c.d.ellipse([cx - r, 385, cx + r, 385 + 2 * r], fill=LIGHT, outline=BL, width=6)
        c.text((cx, 320), 'length = 2πr', 28, OR); c.text((cx - L / 2 - 14, 320), 'h', 30, OR, 'rm'); c.text((cx + r + 60, 200), 'circle (top)', 26, GR, 'lm'); c.text((cx + r + 60, 440), 'circle (bottom)', 26, GR, 'lm')
    else:
        r = 70; s_ = 210; ang = r / float(s_) * 360; cx, cy = 400, 120
        c.d.pieslice([cx - s_, cy - s_, cx + s_, cy + s_], 90 - ang / 2, 90 + ang / 2, fill=MID, outline=BL, width=6); c.d.ellipse([cx - r, cy + s_, cx + r, cy + s_ + 2 * r], fill=LIGHT, outline=BL, width=6)
        c.text((cx + 150, cy + 130), 'sector: the curved side', 26, GR, 'lm'); c.text((cx + r + 30, cy + s_ + r), 'circle: the base', 26, GR, 'lm')
    import textwrap
    lines = textwrap.wrap(NETTEXT[name][1], 66)
    footer_y = 604 if len(lines) == 1 else 570
    for i, line in enumerate(lines): c.text((500, footer_y + i * 34), line, 28, GR)
    return c.im
def net_pic(name):
    path = os.path.join(CUT, 'x_d_net_%s.png' % name)
    if not os.path.exists(path): net(name).save(path, optimize=True)
    return 'x_d_net_' + name

def gallery(key, names, force=False):
    """several solids side by side in one picture (the pictures of a question that names several solids)"""
    from PIL import Image
    path = os.path.join(CUT, key + '.png')
    if force or not os.path.exists(path):
        from PIL import ImageDraw
        from carddia import F
        # Exclude the original full-width title completely, then give each
        # cropped shape its own heading inside its gallery cell.
        ims = [draw(n).convert('RGB').crop((0, 80, 640, 600)) for n in names]; cols = 3 if len(ims) > 3 else len(ims); rows = (len(ims) + cols - 1) // cols
        w, h = ims[0].size; sc = 0.8; tw, th = int(w * sc), int(h * sc); heading = 54; sh = Image.new('RGB', (cols * tw, rows * (th + heading)), 'white'); pen = ImageDraw.Draw(sh)
        for i, im in enumerate(ims):
            x,y=(i % cols)*tw,(i//cols)*(th+heading)
            pen.text((x+tw/2,y+28), TITLE[names[i]], font=F(25), fill=INK, anchor='mm')
            sh.paste(im.resize((tw, th)), (x, y+heading))
        sh.save(path, optimize=True)
    return key
