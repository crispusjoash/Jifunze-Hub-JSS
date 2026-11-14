"""Which step-by-step drawing boards go with which Grade 7 maths topic: REG[module id][topic number] -> list of board builders (each returns a board)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, '..')
for p_ in (S, os.path.join(S, 'maths8'), os.path.join(S, 'maths')):
    if p_ not in sys.path: sys.path.insert(0, p_)
import draw7, draw8_misc as D8, draw8_41 as C, draw8_41b as Cb, figboard7b as G, figboard5 as F5, figboard6 as F6, figboard
REG = {
 '1-1': {1: [lambda: G.place_board('3475218', 7), lambda: G.place_board('245360718', 5)], 2: [lambda: G.words_board(3405070)]},
 '1-2': {2: [lambda: G.factor_tree(36), lambda: G.factor_tree(120)], 3: [lambda: G.gcd_lcm_board(12, 18), lambda: G.gcd_lcm_board(24, 36)]},
 '1-3': {4: [lambda: F6.reciprocal_board(F6.Fraction(3, 4)) if hasattr(F6, 'Fraction') else None]},
 '1-5': {1: [lambda: F5.squares_board(5), lambda: F5.squares_board(8)], 2: [lambda: F5.squares_board(6, 'root')]},
 '2-3': {3: [lambda: F5.ineq_board('x > 3'), lambda: F5.ineq_board('x ≤ 2')], 4: [lambda: F5.ineq_board('1 < x < 5')]},
 '3-1': {2: [lambda: G.pyth_board(3, 4, 5, check=True), lambda: G.pyth_board(5, 7, 9, check=True)], 3: [lambda: G.pyth_board(6, 8, 10, 'c'), lambda: G.pyth_board(5, 12, 13, 'b')]},
 '3-2': {1: [draw7.unit_ladder], 3: [draw7.perimeter], 4: [D8.circle_parts, D8.pi_roll, D8.semicircle]},
 '3-3': {2: [draw7.para_area, draw7.trap_area], 3: [D8.circle_area]},
 '3-4': {2: [D8.cuboid3d], 4: [D8.cylinder_net]},
 '3-6': {3: [draw7.thermometer]},
 '3-7': {4: [draw7.bill]},
 '4-1': {1: [lambda: G.line_board(65), lambda: G.point_board([90, 120, 100])], 2: [lambda: G.transversal_numbers(65)], 3: [lambda: G.para_board(70)], 4: [lambda: G.polygon_board(6), lambda: G.polygon_board(5, 'regular'), lambda: G.ext_board(40)]},
 '4-2': {1: [lambda: G.protractor_board(70), lambda: G.protractor_board(125)],
         2: [lambda: C.bisect_angle(80), lambda: C.bisect_angle(50), C.angle60_30, C.angle90_45],
         3: [C.angle120, lambda: Cb.angle_by(105), lambda: Cb.angle_by(75), lambda: Cb.angle_by(15), lambda: Cb.angle_by(7.5), lambda: Cb.angle_by(22.5), lambda: Cb.angle_by(37.5), lambda: Cb.angle_by(52.5), lambda: Cb.angle_by(67.5), lambda: Cb.angle_by(82.5), lambda: Cb.angle_by(97.5), lambda: Cb.angle_by(112.5)],
         4: [lambda: C.triangle_sss(6, 4, 5, 45), lambda: C.triangle_sss(5, 5, 5, 50), lambda: C.triangle_sas(6, 4, 60)],
         5: [lambda: G.circle_board(3.5), lambda: G.concentric_board(2, 4), lambda: figboard.hexagon(3)]},
 '5-1': {2: [lambda: G.picto_board([('Monday', 30), ('Tuesday', 45), ('Wednesday', 20)], 10)], 3: [D8.bar_graph], 4: [lambda: G.pie_board([('Food', 12000), ('Rent', 9000), ('Fees', 6000), ('Other', 9000)], 36000)], 5: [D8.line_graph_data]},
}
import drawreg7_more; drawreg7_more.merge(REG)
# a builder that fails (a changed helper) is dropped quietly so that one broken board never stops a build; boards of one module must have different titles
def _build(reg):
    out = {}
    for m, d in reg.items():
        seen = {}; out[m] = {}
        for t, fs in d.items():
            lst = []
            for f in fs:
                try: bd = f()
                except Exception as e: print('drawreg7: dropped a board:', m, t, e); continue
                if not bd: continue
                seen[bd['title']] = seen.get(bd['title'], 0) + 1
                if seen[bd['title']] > 1: f = (lambda f_, s_: (lambda: dict(f_(), title=f_()['title'] + s_)))(f, ' (%d)' % seen[bd['title']])
                lst.append(f)
            out[m][t] = lst
    return out
REG = _build(REG)
