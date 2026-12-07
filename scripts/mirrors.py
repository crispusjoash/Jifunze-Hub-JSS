"""Image formation in curved mirrors (Grade 9 Integrated Science, Curved Mirrors): ray diagrams with the OBJECT and the IMAGE for every position of the object,
drawn for the numbers of each worked example.   mirror_image(kind, u_over_f) -> PIL image;  make(kind, u_over_f) -> picture key (file art/web/cut/x_d_mir_<name>.png)
kind 'concave' | 'convex';  u_over_f = object distance in focal lengths (3 = beyond C, 2 = at C, 1.5 = between C and F, 1 = at F, 0.5 = between F and P).
The pictures follow the style of the concave / convex mirror diagrams of scidia.py (orange incident rays, blue reflected rays, dashed rays behind the mirror)."""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'maths')); sys.path.insert(0, HERE)
from carddia import Cv, INK, BL, OR, GR, PK, PU, GY, W, H
from scidia import ray
CUT = os.path.join(HERE, '..', 'art', 'web', 'cut')
DASHC = (150, 150, 150)

def describe(kind, uf):
    """(where the object is, characteristics of the image)"""
    if kind == 'convex': return ('Object in front of a convex mirror', 'Image: virtual, upright, smaller, behind the mirror')
    if uf > 2.05: return ('Object beyond C', 'Image: real, inverted, smaller, between F and C')
    if abs(uf - 2) <= 0.05: return ('Object at C', 'Image: real, inverted, same size, at C')
    if 1.05 < uf < 2: return ('Object between C and F', 'Image: real, inverted, larger, beyond C')
    if abs(uf - 1) <= 0.05: return ('Object at F', 'Reflected rays are parallel: image at infinity')
    return ('Object between F and P', 'Image: virtual, upright, larger, behind the mirror')

def mirror_image(kind, uf, title=None):
    c = Cv(); concave = kind == 'concave'; where, chars = describe(kind, uf)
    c.title(title or ('Concave mirror' if concave else 'Convex mirror'))
    y0 = 360; f = 125.0 if concave else 120.0; Px = 760 if concave else 620; ho = 80.0
    # Keep a highly magnified virtual image (e.g. u/f = 0.67) inside
    # the drawing, including its arrow and label. All rays use the same scale.
    if concave and 0 < uf < 0.95:
        magnification = 1 / (1 - uf)
        f = min(f, (900 - Px) * (1 - uf) / uf)
        ho = min(ho, (y0 - 180) / magnification)
    u = uf * f; Ox = Px - u; T = (Ox, y0 - ho)
    Fx = Px - f if concave else Px + f; Cx = Px - 2 * f if concave else Px + 2 * f
    c.line((50, y0), (950, y0), GY, 4)
    # the mirror: a shallow arc, with hatching on the back
    Rd = 700.0; span = math.degrees(math.asin(215 / Rd)); cxm = Px - Rd if concave else Px + Rd
    c.arc([cxm - Rd, y0 - Rd, cxm + Rd, y0 + Rd], -span if concave else 180 - span, span if concave else 180 + span, INK, 12)
    for k in range(-215, 216, 24):
        sag = Rd - math.sqrt(Rd * Rd - k * k); x1 = Px - sag if concave else Px + sag
        c.line((x1 + 3, y0 + k), (x1 + 24, y0 + k + 8), (150, 150, 150), 3)
    # object arrow
    c.line((Ox, y0), T, OR, 9); c.d.polygon([(T[0], T[1] - 22), (T[0] - 13, T[1] + 6), (T[0] + 13, T[1] + 6)], fill=OR); c.text((Ox, T[1] - 40), 'object', 28, OR)
    def plane_y(p, q, x):                      # y of the line p-q at x
        return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])
    Fp = (Fx, y0); Cp = (Cx, y0)
    refl = []                                  # (list of points, colour, dashed)
    img = None; virtual = False
    if concave:
        M1 = (Px, T[1]); d1 = (Fx - Px, y0 - T[1]); n1 = math.hypot(*d1); u1 = (d1[0] / n1, d1[1] / n1)
        if abs(uf - 1) > 0.05: y2 = y0 + (T[1] - y0) * (Px - Fx) / (Ox - Fx); M2 = (Px, y2)
        else: M2 = None
        # ray through C
        if abs(Ox - Cx) > 1: t = (Px - Cx) / (Ox - Cx); M3 = (Cx + t * (Ox - Cx), y0 + t * (T[1] - y0))
        else: M3 = None          # object at C: the ray through C is the vertical line of the object itself
        if M3 and abs(M3[1] - y0) > 200: M3 = None       # that ray would miss the mirror
        if uf > 1.05:
            v = uf * f / (uf - 1); img = (Px - v, y0 + ho * v / u)
        elif uf < 0.95:
            v = u * f / (f - u); img = (Px + v, y0 - ho * v / u); virtual = True
        rays = []
        ray(c, [T, M1])
        if M3: ray(c, [T, M3])
        if M2: ray(c, [T, M2])
        Ms = [m for m in (M1, M2, M3) if m]
        # reflected rays
        def reflect_to(M, through, ext):
            dx, dy = through[0] - M[0], through[1] - M[1]; n = math.hypot(dx, dy); return (M[0] + dx / n * ext, M[1] + dy / n * ext)
        if not virtual and img is not None:
            L = 70
            for M in Ms:
                end = reflect_to(M, img, math.hypot(img[0] - M[0], img[1] - M[1]) + L)
                ray(c, [M, end], BL)
        elif virtual:
            for M in Ms:
                dx, dy = (M[0] - img[0], M[1] - img[1]); n = math.hypot(dx, dy); end = (M[0] + dx / n * 230, M[1] + dy / n * 230)   # diverging reflected ray
                ray(c, [M, end], BL); c.dash(M, img, DASHC, 4, 16)
        else:                                  # at F: parallel reflected rays
            dirv = (-f, ho); n = math.hypot(*dirv); ex = (dirv[0] / n * 330, dirv[1] / n * 330)
            ray(c, [M1, (M1[0] + ex[0], M1[1] + ex[1])], BL)
            if M3: ray(c, [M3, (M3[0] + ex[0], M3[1] + ex[1])], BL)
    else:
        M1 = (Px, T[1]); ray(c, [T, M1])
        d = (M1[0] - Fx, M1[1] - y0); n = math.hypot(*d); ray(c, [M1, (M1[0] + d[0] / n * 200, M1[1] + d[1] / n * 200)], BL); c.dash(M1, Fp, DASHC, 4, 16)
        y2 = T[1] + (y0 - T[1]) * (Px - Ox) / (Fx - Ox); M2 = (Px, y2); ray(c, [T, M2]); ray(c, [M2, (M2[0] - 240, y2)], BL)
        # Extend the horizontal REFLECTED ray behind the mirror. A dashed
        # line to F would extend the incident ray and miss the virtual image.
        c.dash(M2, (Fx + 40, y2), DASHC, 4, 16)
        v = u * f / (u + f); img = (Px + v, y0 - ho * v / u); virtual = True
    # points P, F, C
    for p_, t_ in ((Px, 'P'), (Fx, 'F'), (Cx, 'C')):
        c.dot((p_, y0), INK, 8); c.text((p_ + (34 if t_ == 'P' else 0), y0 + (-28 if t_ == 'P' else 38)), t_, 38, INK)
    # the image
    if img is not None:
        ix, iy = img
        if virtual:
            c.dash((ix, y0), (ix, iy), PK, 7, 14)
        else:
            c.line((ix, y0), (ix, iy), PK, 9)
        up = iy < y0; tip = iy
        c.d.polygon([(ix, tip + (-22 if up else 22)), (ix - 13, tip + (6 if up else -6)), (ix + 13, tip + (6 if up else -6))], fill=PK)
        c.text((ix, (tip - 38) if up else (tip + 42)), 'image', 28, PK)
    else:
        c.text((500, 175), 'Image at infinity', 30, PK)
    c.text((500, 604), chars, 28, GR)
    c.text((90, 100), where, 30, PU, 'lm')
    c.text((90, 135), 'Schematic: not to scale', 20, GY, 'lm')
    return c.im

def make(kind, uf, name=None):
    name = name or ('mir_%s_%s' % ('cav' if kind == 'concave' else 'vex', ('%g' % uf).replace('.', 'p')))
    path = os.path.join(CUT, 'x_d_%s.png' % name)
    if not os.path.exists(path):
        im = mirror_image(kind, uf); im.save(path, optimize=True)
    return 'x_d_' + name


def parabolic(beam=False):
    """a parabolic mirror: parallel rays all meet at the focus F (beam=False); a lamp at F sends out a parallel beam (beam=True)"""
    c = Cv(); c.title('Parabolic mirror' + (': lamp at the focus' if beam else '')); y0 = 330; f = 150.0; Px = 760.0; span = 215
    c.line((50, y0), (950, y0), GY, 4); c.text((130, y0 + 32), 'principal axis', 26, (110, 110, 110))
    pts = [(Px - (y * y) / (4 * f), y0 + y) for y in range(-span, span + 1, 5)]
    c.d.line(pts, fill=INK, width=12, joint='curve')
    for y in range(-span, span + 1, 30):
        x1 = Px - (y * y) / (4 * f); c.line((x1 + 3, y0 + y), (x1 + 24, y0 + y + 8), (150, 150, 150), 3)
    Fx = Px - f
    for dy in (-170, -110, -50, 50, 110, 170):
        hx = Px - (dy * dy) / (4 * f); hy = y0 + dy
        if not beam:
            ray(c, [(110, hy), (hx, hy)]); ray(c, [(hx, hy), (hx + (Fx - hx) * 1.3, hy + (y0 - hy) * 1.3)], BL)
        else:
            ray(c, [(Fx, y0), (hx, hy)], OR); ray(c, [(hx, hy), (110, hy)], BL)
    c.dot((Fx, y0), INK, 9); c.text((Fx, y0 + 40), 'F', 40, INK)
    c.dot((Px, y0), INK, 8); c.text((Px + 36, y0 - 30), 'P', 40, INK)
    if beam: c.d.ellipse([Fx - 13, y0 - 13, Fx + 13, y0 + 13], fill=(255, 215, 0), outline=INK, width=3); c.text((Fx, y0 - 44), 'lamp', 28, OR)
    c.text((500, 604), ('a lamp at F gives a strong parallel beam: torch, car headlamp' if beam else 'ALL rays parallel to the axis meet at the one point F'), 30, GR)
    c.text((150, 92), 'incident ray' if not beam else 'ray from the lamp', 28, OR, 'lm'); c.text((420, 150), 'reflected ray' if not beam else 'parallel beam', 28, BL)
    return c.im

def make_parabolic(beam=False):
    name = 'mir_par_beam' if beam else 'mir_par'; path = os.path.join(CUT, 'x_d_%s.png' % name)
    parabolic(beam).save(path, optimize=True); return 'x_d_' + name

NAMES = [('concave', 3.0), ('concave', 2.0), ('concave', 1.5), ('concave', 1.0), ('concave', 0.5), ('convex', 2.0)]
if __name__ == '__main__':
    out = os.environ.get('RENDER_DIR', '.')
    for kind, uf in NAMES:
        mirror_image(kind, uf).save(os.path.join(out, 'mir_%s_%g.png' % (kind, uf)))
    print('ok')
