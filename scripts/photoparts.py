"""Replaces the hand-drawn 'parts of' diagrams and drawn action demos in modules 4.1 and 4.2 with real-photo cut-out pages (click a part, an arrow is drawn to it). Idempotent; run last."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def cutpage(title, key, parts, hint=None, bg='school'):
    d = {'type': 'explore', 'bg': bg, 'title': title, 'img': {'kind': 'cut', 'key': key}, 'parts': [{'label': l, 'text': t, 'x': x, 'y': y} for l, t, x, y in parts]}
    if hint: d['hint'] = hint
    return d
PL = cutpage('Parts of a pair of pliers', 'pliers', [
  ('Jaws', 'The gripping ends. They hold, bend and twist wire. Rough teeth on the inside stop the work from slipping.', .13, .04),
  ('Cutting edge', 'Sharp blades close to the pivot. They cut wire.', .13, .19), ('Pivot', 'The joint that lets the handles open and close the jaws.', .15, .32),
  ('Handles', 'You squeeze these. Long handles give more grip force.', .07, .6), ('Insulated grips', 'The blue plastic covers protect your hands. Insulated grips also protect you from electric shock.', .12, .87)])
CL = cutpage('Parts of a G-clamp', 'clamp', [
  ('Frame', 'The strong G-shaped body that holds the jaws in line.', .09, .5), ('Screw', 'Turns to move the pad towards the work.', .55, .13),
  ('Handle', 'The bar you turn by hand to tighten or loosen the clamp.', .94, .5), ('Swivel pad', 'The movable jaw. It swivels so that it lies flat on the work.', .33, .27), ('Fixed jaw', 'The flat jaw on the frame. The work rests against it.', .55, .75)])
SD = cutpage('A screwdriver', 't_cross', [
  ('Handle', 'A wide handle gives a good grip and turning force.', .55, .22), ('Shaft', 'The steel rod that carries the turning force to the tip.', .28, .72), ('Tip', 'The end that fits into the screw head. A cross-head tip fits a cross-shaped slot.', .04, .93)])
SP = cutpage('An adjustable spanner', 't_adj', [
  ('Fixed jaw', 'The jaw that does not move. It grips one side of the nut.', .86, .12), ('Movable jaw', 'Slides to fit the nut. Adjust it so that the fit is snug.', .74, .1), ('Adjusting screw', 'The thumb wheel that moves the jaw. Turn it to open or close the jaws.', .62, .22),
  ('Handle', 'The long arm gives turning force. Pull it towards you.', .4, .62), ('Ring end', 'Some spanners have a ring at the end that grips a nut on all sides.', .1, .9)])
REPL = {('4-1-holding-tools.json', 'n2', 't1'): PL, ('4-1-holding-tools.json', 'n2', 't3'): CL, ('4-2-driving-tools.json', 'n3', 't1'): SD, ('4-2-driving-tools.json', 'n2', 't3'): SP}
DROP = {('4-1-holding-tools.json', 'a1'), ('4-2-driving-tools.json', 'a1'), ('4-2-driving-tools.json', 'a2'), ('4-2-driving-tools.json', 'a3')}
for f in ('4-1-holding-tools.json', '4-2-driving-tools.json'):
    path = os.path.join(D, f); m = json.load(open(path, encoding='utf-8'))
    for t in m['topics']:
        keep = []
        for it in t['items']:
            if (f, it['id']) in DROP and it['type'] == 'lesson': continue          # drawn action demos (replaced by puppet demos, see engine23)
            if (f, it['id'], t['id']) in REPL: it['pages'] = [REPL[(f, it['id'], t['id'])]]
            keep.append(it)
        t['items'] = keep
    json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('photo parts pages in place')
