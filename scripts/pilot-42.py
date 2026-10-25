"""Pilot: module 4.2 Driving Tools notes pages as sparse visual stories (engine14 beats), modelled on Fusion's timeline slides:
one short headline, then round-framed cut-out pictures arriving one by one with a few words under each. The full notes appear as a card at the end.
Coordinates: stage ~1014 x 507; keep content inside y 20-440.  Idempotent."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-2-driving-tools.json')
def T(t, x, y, w=None, s=26, st='plain', c='purple', a='pop', d=0, r=0, out=False): return {'k': 'text', 't': t, 'x': x, 'y': y, 'w': w, 's': s, 'st': st, 'c': c, 'a': a, 'd': d, 'r': r, 'out': out}
def I(img, x, y, w, a='pop', d=0, r=0, label='', out=False, h=None, frame=None): return {'k': 'img', 'img': img, 'x': x, 'y': y, 'w': w, 'h': h, 'a': a, 'd': d, 'r': r, 'label': label, 'out': out, 'frame': frame}
def cap(t, y=26, c='purple', st='big', s=34, w=940, x=40, a='left'): return T(t, x, y, w, s, st, c, a)
def row(items, y, d=150, x0=40, x1=974, anim=('pop', 'drop', 'zoom', 'spin', 'up')):
    n = len(items); return [[I(img, round(x0 + (x1 - x0) * (i + .5) / n), y, d, anim[i % len(anim)], 0, 0, lab, False, None, 'circle')] for i, (img, lab) in enumerate(items)]
P = {
 'What are driving tools?': [[cap('Tools that <b>strike</b>, <b>turn</b> or <b>drive</b>')]] + row([('hammer', 'strike'), ('screwdriver', 'turn'), ('spanner', 'drive')], 195, 150) + [[cap('…things into place', 44, 'coral', 'tag', 28, None, 690, 'right')]] +
   row([('nail', 'nails'), ('screw', 'screws'), ('bolt', 'bolts'), ('punch', 'mark or sink')], 385, 104),
 'Common driving tools': [[cap('Five tools to know')]] + row([('hammer', 'hammer'), ('mallet', 'mallet'), ('screwdriver', 'screwdriver'), ('spanner', 'spanner'), ('punch', 'punch')], 240, 150),
 'Choosing the right driving tool': [[cap('Pick the right tool')]] + row([('nail', 'the fastener'), ('spanner', 'the size'), ('planks', 'the material'), ('hammer', 'the force')], 225, 160) + [[cap('…in good condition', 405, 'green', 'tag', 26, None, 320, 'wipe')]],
 'Tasks and the tools for them': [[cap('Job → tool')]] + row([('nail', 'drive a nail'), ('planks', 'fit a joint'), ('screw', 'turn a screw'), ('bolt', 'tighten a nut')], 175, 120) + row([('hammer', 'claw hammer'), ('mallet', 'mallet'), ('screwdriver', 'screwdriver'), ('spanner', 'spanner')], 365, 120),
 'Using a hammer safely': [[cap('Hammer safely')]] + row([('hammer', 'hold near the end'), ('nail', 'light taps first'), ('goggles', 'wear goggles')], 225, 185) + [[cap('Strike squarely, never at a slant', 405, 'coral', 'band', 26, None, 300, 'left')]],
 'Using a screwdriver and spanner': [[cap('Screwdriver and spanner')]] + row([('screwdriver', 'right type and size'), ('screw', 'turn clockwise'), ('clamp', 'hold the work'), ('spanner', 'snug fit, pull')], 235, 160),
 'Using a mallet and punches': [[cap('Mallet and punches')]] + row([('mallet', 'taps wood joints'), ('punch', 'marks metal'), ('nail', 'sinks nail heads'), ('goggles', 'wear goggles')], 235, 160),
 'Caring for driving tools': [[cap('Look after your tools')]] + row([('hammer', 'check the handle'), ('oilcan', 'oil lightly'), ('screwdriver', 'keep tips clean'), ('toolbox', 'store dry')], 235, 160),
 'Storing driving tools safely': [[cap('Store them safely')]] + row([('toolbox', 'toolbox or rack'), ('house', 'keep dry'), ('hammer', 'heavy tools low')], 225, 185) + [[cap('Never leave tools on the floor', 405, 'coral', 'band', 26, None, 330, 'left')]],
 'Why driving tools are important': [[cap('Why they matter')]] + row([('chair', 'build'), ('house', 'repair'), ('hammer', 'more force'), ('gear', 'trades')], 235, 160),
 'Key inquiry question: How are driving tools used in day-to-day life?': [[cap('How are driving tools used?', 24, 'blue')]] + row([('hammer', 'drive nails'), ('screwdriver', 'turn screws'), ('spanner', 'tighten nuts'), ('mallet', 'strike safely')], 185, 135) + row([('house', 'homes'), ('toolbox', 'workshops'), ('gear', 'garages'), ('chair', 'build and mend')], 368, 118),
}
m = json.load(open(F, encoding='utf-8')); n = 0
for t in m['topics']:
    for it in t['items']:
        if it['type'] != 'lesson': continue
        for p in it['pages']:
            if p.get('type') == 'notes' and p['title'] in P:
                p['beats'] = P[p['title']]; p.pop('scene', None); n += 1
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(n, 'visual stories in 4.2')
