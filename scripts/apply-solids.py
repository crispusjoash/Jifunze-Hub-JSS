"""Common solids (Grade 8 Mathematics 4.4): shows the solids themselves.  Adds, marked 'sol': 1 (removed again on the next run):
  * notes cards with a clear picture of a cube, cuboid, triangular prism, square pyramid, cylinder, cone and sphere (faces, edges, vertices, real objects),
  * notes cards with the nets of the solids,
  * video boards that DRAW each solid step by step (ruler, hidden edges dashed) and boards that show the finished pictures,
  * revision-note pictures.
Run after apply-mirrors.py (finish-all.sh does):  python scripts/apply-solids.py"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..'); sys.path.insert(0, HERE)
import solids
from mathdraw import *
import instruments as I
F = os.path.join(R, 'content', 'grade8', 'mathematics', '4-4-common-solids.json')

def arc_e(cx, cy, rx, ry, a0, a1, col=WH): return {'o': 'arc', 'x': cx, 'y': cy, 'r': rx, 'rx': rx, 'ry': ry, 'a0': a0, 'a1': a1, 'c': col}
def facts(x, fev, y=220): return [W('%s' % fev[0], x, y, s=34, c=GR, k='center'), W('%s' % fev[1], x, y + 50, s=34, c=OR, k='center'), W('%s' % fev[2], x, y + 100, s=34, c=PK, k='center')]

def b_cube(cuboid=False):
    w, h, d = (230, 150, 120) if cuboid else (170, 170, 100); x0, y0 = 420, 190; dx, dy = d, -d * 0.7
    A, B, C, D_ = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h); o = lambda p: (p[0] + dx, p[1] + dy); A2, B2, C2, D2 = o(A), o(B), o(C), o(D_)
    nm = 'cuboid' if cuboid else 'cube'
    n = max(2, int(w / 40))
    return autofit(seq('Drawing a %s' % nm, [
        ('Step 1. Draw the front face with a ruler and a set square: a %s. Mark its four corners.' % ('rectangle' if cuboid else 'square'), [seg(A, B), seg(B, C), seg(C, D_), seg(D_, A), [dot(p) for p in (A, B, C, D_)]], I.ruler(D_, C, n, w / n, 1, 30, label=False)),
        ('Step 2. From three corners draw a short slanting line going up and to the right, all the same length and parallel.', [seg(A, A2, GY), seg(B, B2, GY), seg(C, C2, GY)]),
        ('Step 3. Join the ends of the slanting lines: the top edge and the right edge of the back face.', [seg(A2, B2), seg(B2, C2), [dot(p) for p in (A2, B2, C2)]]),
        ('Step 4. The edges you cannot see from the front are hidden. Draw them as dashed lines: from the front corner D to the hidden corner, and the two edges that meet there.', [DASH(D_, D2, GY, n=10), DASH(D2, A2, GY, n=10), DASH(D2, C2, GY, n=10), dot(D2, GY)]),
        ('The %s is finished. Count: 6 faces, 12 edges and 8 vertices (corners). F + V − E = 6 + 8 − 12 = 2.' % nm, [facts(1010, ('6 faces', '12 edges', '8 vertices'))])]))

def b_pyramid():
    w, dx, dy = 280, 130, -80; x0, y0 = 330, 440; A, B = (x0, y0), (x0 + w, y0); B2, A2 = (B[0] + dx, B[1] + dy), (A[0] + dx, A[1] + dy); apex = (x0 + (w + dx) / 2, 170)
    n = max(2, int(w / 40))
    return autofit(seq('Drawing a square pyramid', [
        ('Step 1. Draw the base. A square seen from the side looks like a slanted shape: draw the front edge AB with a ruler.', [seg(A, B), named('A', A, -4, 38), named('B', B, 4, 38)], I.ruler(A, B, n, w / n, 1, 30, label=False)),
        ('Step 2. Draw the right edge BC going up and to the right, and the back edge CD parallel to AB. The hidden edges are dashed.', [seg(B, B2), named('C', B2, 22, -8), DASH(B2, A2, GY, n=12), DASH(A2, A, GY, n=10), named('D', A2, -4, -14, GY)]),
        ('Step 3. Find the middle of the base, where the diagonals cross, and mark the apex above it. The apex is the top vertex.', [named('apex', apex, 0, -22)]),
        ('Step 4. Join the apex to A, B and C with solid lines, and to D with a dashed line (it is behind).', [seg(apex, A), seg(apex, B), seg(apex, B2), DASH(apex, A2, GY, n=12)]),
        ('The square pyramid is finished. It has 5 faces (1 square base and 4 triangles), 8 edges and 5 vertices. F + V − E = 5 + 5 − 8 = 2.', [facts(1030, ('5 faces', '8 edges', '5 vertices'))])]))

def b_prism():
    w, h, d = 230, 170, 150; x0, y0 = 330, 430; dx, dy = d, -d * 0.55; A, B, C = (x0, y0), (x0 + w, y0), (x0 + w / 2, y0 - h); o = lambda p: (p[0] + dx, p[1] + dy); A2, B2, C2 = o(A), o(B), o(C)
    n = max(2, int(w / 40))
    return autofit(seq('Drawing a triangular prism', [
        ('Step 1. Draw the front face, a triangle ABC, using a ruler.', [seg(A, B), seg(B, C), seg(C, A), named('A', A, -4, 38), named('B', B, 4, 38), named('C', C, 0, -18)], I.ruler(A, B, n, w / n, 1, 30, label=False)),
        ('Step 2. From each corner draw a slanting line going up and to the right, all the same length and parallel.', [seg(A, A2, GY), seg(B, B2, GY), seg(C, C2, GY)]),
        ('Step 3. Join the ends to make the back triangle. The edge A′B′ is hidden, so draw it dashed.', [seg(B2, C2), seg(C2, A2), DASH(A2, B2, GY, n=10), [dot(p) for p in (A2, B2, C2)]]),
        ('The triangular prism is finished. It has 5 faces (2 triangles and 3 rectangles), 9 edges and 6 vertices. F + V − E = 5 + 6 − 9 = 2.', [facts(1030, ('5 faces', '9 edges', '6 vertices'))])]))

def b_cylinder():
    cx, rx, ry, top, hh = 640, 130, 42, 150, 250; n = max(2, int(hh / 40))
    return autofit(seq('Drawing a cylinder', [
        ('Step 1. Draw the top face: a circle seen from a slant looks like an ellipse. Draw the whole ellipse.', [arc_e(cx, top, rx, ry, 0, 2 * math.pi), dot((cx, top), PK, 5)]),
        ('Step 2. Draw two vertical lines down from the left and right ends of the ellipse. They show the height of the cylinder.', [seg((cx - rx, top), (cx - rx, top + hh)), seg((cx + rx, top), (cx + rx, top + hh)), W('height', cx + rx + 60, top + hh / 2, s=30, c=OR, k='center')], I.ruler((cx - rx - 40, top), (cx - rx - 40, top + hh), n, hh / n, -1, 30, label=False)),
        ('Step 3. Draw the bottom face. Only the front half of the bottom ellipse can be seen: draw it solid.', [arc_e(cx, top + hh, rx, ry, 0, math.pi)]),
        ('Step 4. Draw the hidden back half of the bottom ellipse as a dashed curve.', [arc_e(cx, top + hh, rx, ry, math.pi, 2 * math.pi, GY)]),
        ('The cylinder is finished. It has 3 faces (2 flat circles and 1 curved surface), 2 curved edges and no vertices.', [facts(1010, ('3 faces', '2 edges', '0 vertices'), 230)])]))

def b_cone():
    cx, rx, ry, base, apx = 640, 150, 46, 430, 140
    return autofit(seq('Drawing a cone', [
        ('Step 1. Draw the base: a circle seen from a slant looks like an ellipse. Draw the front half solid.', [arc_e(cx, base, rx, ry, 0, math.pi)]),
        ('Step 2. Draw the hidden back half of the base as a dashed curve.', [arc_e(cx, base, rx, ry, math.pi, 2 * math.pi, GY)]),
        ('Step 3. Mark the apex (the top point) straight above the centre of the base.', [named('apex', (cx, apx), 0, -22), DASH((cx, apx), (cx, base), GY, n=12), W('height', cx + 56, (apx + base) / 2, s=28, c=OR, k='center')]),
        ('Step 4. Join the apex to the left and right ends of the base with a ruler. These lines show the slant height.', [seg((cx, apx), (cx - rx, base)), seg((cx, apx), (cx + rx, base))], I.ruler((cx, apx), (cx + rx, base), 4, D((cx, apx), (cx + rx, base)) / 4, -1, 30, label=False)),
        ('The cone is finished. It has 2 faces (1 flat circle and 1 curved surface), 1 curved edge and 1 vertex (the apex).', [facts(1010, ('2 faces', '1 edge', '1 vertex'), 230)])]))

def b_sphere():
    cx, cy, r = 640, 300, 160
    return autofit(seq('Drawing a sphere', [
        ('Step 1. Draw a circle with the compasses. This is the outline of the sphere, which looks the same from every side.', [dot((cx, cy), PK, 6), CI(cx, cy, r, BL)], I.compasses((cx, cy), r, 35, names=False)),
        ('Step 2. To make it look round, draw the equator: the front half as a solid curve and the back half dashed.', [arc_e(cx, cy, r, 46, 0, math.pi), arc_e(cx, cy, r, 46, math.pi, 2 * math.pi, GY)]),
        ('Step 3. Draw the radius from the centre to the surface. Every radius of a sphere has the same length.', [seg((cx, cy), (cx + r, cy), OR), W('r', cx + r / 2, cy - 18, s=34, c=OR, k='center')]),
        ('The sphere is finished. It has only one curved surface: no flat faces, no edges and no vertices.', [facts(1010, ('1 curved surface', '0 edges', '0 vertices'), 230)])]))

BUILD = {'cube': lambda: b_cube(False), 'cuboid': lambda: b_cube(True), 'prism': b_prism, 'pyramid': b_pyramid, 'cylinder': b_cylinder, 'cone': b_cone, 'sphere': b_sphere}
def faces_word(n): return {'sphere': '1 curved', 'cylinder': '3 (2 flat, 1 curved)', 'cone': '2 (1 flat, 1 curved)'}.get(n, str(solids.FEV[n][0]))
def npad(title, key, texts): return {'type': 'npad', 'title': title, 'sol': 1, 'pics': [{'img': key, 'label': title, 'x': 40, 'y': 10, 'w': 560}], 'steps': [{'t': '<p>%s</p>' % t} for t in texts]}
def pages_board(title, items):
    beats = [{'say': say[:240], 'ops': [{'o': 'w', 't': title, 'x': 60, 'y': 74, 's': 44, 'c': 'yellow'}, {'o': 'ln', 'a': [58, 94], 'b': [920, 98], 'c': 'yellow', 'width': 4}, {'o': 'im', 'src': key, 'x': 190, 'y': 106, 'w': 900, 'h': 400}], 'clear': True, 'photo': True} for say, key in items]
    return {'type': 'board', 'sol': 1, 'title': title, 'beats': beats}
def figs(items, cap): return [{'k': 'fig', 'sol': 1, 'big': True, 'cap': cap, 'imgs': [{'img': k, 'cap': c} for k, c in items[j:j + 2]]} for j in range(0, len(items), 2)]

def main():
    d = json.load(open(F, encoding='utf-8')); T = {t['id']: t for t in d['topics']}
    for t in d['topics']:
        for it in t['items']:
            if it.get('pages'): it['pages'] = [p for p in it['pages'] if not p.get('sol')]
            for p in it.get('pages', []):
                if p.get('type') == 'revnotes': p['sections'] = [s for s in p['sections'] if not s.get('sol')]
    def item(t, iid): return next(i for i in T[t]['items'] if i['id'] == iid)
    names = solids.NAMES; pk = {n: solids.pic(n) for n in names}
    # t1: name the solids
    nc = item('t1', 'nc')
    cards = [npad(solids.TITLE[n], pk[n], ['%s: %s.' % (solids.TITLE[n].replace('A ', 'The ', 1), solids.KIND[n]), 'Faces %s, edges %d, vertices %d. You see this shape in %s.' % (faces_word(n), solids.FEV[n][1], solids.FEV[n][2], solids.LIKE[n])]) for n in names]
    nc['pages'] = nc['pages'][:1] + cards + nc['pages'][1:]
    item('t1', 'nt')['pages'] += [pages_board('Meet the common solids', [('%s. %s. Faces %s, edges %d, vertices %d. Like %s.' % (solids.TITLE[n], solids.KIND[n][0].upper() + solids.KIND[n][1:], faces_word(n), solids.FEV[n][1], solids.FEV[n][2], solids.LIKE[n]), pk[n]) for n in names])] + [dict(BUILD[n](), sol=1) for n in names]
    item('t1', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'The common solids', 'kiq': False, 'sol': 1, 'b': figs([(pk[n], solids.TITLE[n]) for n in names], 'Cube, cuboid, prism, pyramid, cylinder, cone and sphere')})
    # t2: faces, edges, vertices of the solids
    poly = ('cube', 'cuboid', 'prism', 'pyramid')
    ins = [npad('Counting faces, edges and vertices: ' + solids.TITLE[n][2:], pk[n], ['Faces F = %d, edges E = %d, vertices V = %d.' % solids.FEV[n], 'Test the rule: F + V − E = %d + %d − %d = %d. It always gives 2 for solids with flat faces.' % (solids.FEV[n][0], solids.FEV[n][2], solids.FEV[n][1], solids.FEV[n][0] + solids.FEV[n][2] - solids.FEV[n][1])]) for n in poly]
    nc = item('t2', 'nc'); nc['pages'] = nc['pages'][:1] + ins + nc['pages'][1:]
    item('t2', 'nt')['pages'].append(dict(pages_board('Faces, edges and vertices', [('%s: %s faces, %d edges, %d vertices.%s' % (solids.TITLE[n], faces_word(n), solids.FEV[n][1], solids.FEV[n][2], (' F + V − E = %d.' % (solids.FEV[n][0] + solids.FEV[n][2] - solids.FEV[n][1])) if n in poly else ''), pk[n]) for n in names]), sol=1))
    item('t2', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Faces, edges and vertices', 'kiq': False, 'sol': 1, 'b': [{'k': 'table', 'sol': 1, 'cols': ['Solid', 'Faces', 'Edges', 'Vertices'], 'rows': [[solids.TITLE[n][2:].capitalize(), faces_word(n), str(solids.FEV[n][1]), str(solids.FEV[n][2])] for n in names]}] + figs([(pk[n], solids.TITLE[n]) for n in ('cube', 'pyramid', 'prism', 'cylinder')], 'Counting')})
    # t3: nets
    nets = [n for n in names if n != 'sphere']; nk = {n: solids.net_pic(n) for n in nets}
    nc = item('t3', 'nc'); nc['pages'] = nc['pages'][:1] + [npad(solids.NETTEXT[n][0], nk[n], [solids.NETTEXT[n][1], 'Cut along the edges, fold along the lines and glue the flaps to make the solid.']) for n in nets] + nc['pages'][1:]
    item('t3', 'nt')['pages'].append(dict(pages_board('Nets of the solids', [('%s. %s' % (solids.NETTEXT[n][0], solids.NETTEXT[n][1]), nk[n]) for n in nets]), sol=1))
    item('t3', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'Nets of the solids', 'kiq': False, 'sol': 1, 'b': figs([(nk[n], solids.NETTEXT[n][0]) for n in nets], 'Flat patterns that fold into solids')})
    # t4 (models) and t5 (volume and capacity): the solid pictures again
    item('t4', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'The solids and their nets', 'kiq': False, 'sol': 1, 'b': figs([(pk['cube'], 'Cube'), (nk['cube'], 'Net of a cube'), (pk['cylinder'], 'Cylinder'), (nk['cylinder'], 'Net of a cylinder')], 'Making models')})
    item('t5', 'rv')['pages'][0]['sections'].append({'t': 'q', 'h': 'The solids', 'kiq': False, 'sol': 1, 'b': figs([(pk['cuboid'], 'Cuboid'), (pk['cylinder'], 'Cylinder')], 'Volume of a cuboid and a cylinder')})
    # the picture beside the working of each worked example: the solid (or its net) that the question is about
    import re as _re
    for tid in T:
        for p in item(tid, 'nc')['pages']:
            if not p.get('work'): continue
            q = _re.sub(r'<[^>]+>', ' ', p['steps'][0]['t']).lower()
            which = None
            if _re.search(r'shop sells', q): p['work']['diagram'] = solids.gallery('x_d_solid_gal1', ['cuboid', 'sphere', 'cylinder', 'cone']); continue
            if _re.search(r'only flat faces', q): p['work']['diagram'] = solids.gallery('x_d_solid_gal2', ['cuboid', 'prism', 'cone', 'sphere', 'pyramid']); continue
            for n, rx in (('cone', r'cone|funnel|party hat'), ('sphere', r'football|sphere|\bball\b|orange'), ('pyramid', r'pyramid'), ('prism', r'triangular prism|tent'), ('cylinder', r'cylind|tin\b|tank|drum'), ('cube', r'cube|dice'), ('cuboid', r'cuboid|brick|box|crate|book')):
                if _re.search(rx, q): which = n; break
            if which:
                p['work']['diagram'] = solids.net_pic(which) if (_re.search(r'net|flaps|model|sector', q) and which != 'sphere') else solids.pic(which)
    json.dump(d, open(F, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('common solids pictures added')
if __name__ == '__main__': main()
