"""Adds real-photo explore pages and animated demonstrations to the Grade 9 modules (idempotent: replaces items whose id starts with 'ph_').
Run after build-s4.py / build-s5.py (which rebuild modules 4.x and 5.x from scratch). Photos are credited on the page and in art/licence-log.json."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def px(bg, title, key, parts, credit): return {'type': 'explore', 'bg': bg, 'title': title, 'img': {'kind': 'pic', 'key': key}, 'parts': [{'label': l, 'text': t, 'x': x, 'y': y} for l, t, x, y in parts], 'credit': credit}
def act(bg, title, action, steps): return {'type': 'action', 'bg': bg, 'title': title, 'action': action, 'steps': steps}
def L(i, title, *pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': list(pages)}
# module file -> list of (topic id, insert after item id or None for before the quiz, lesson)
E = {
 '1-1-raised-platforms.json': [
  ('t1', None, L('ph_1', 'Real raised platforms',
    px('site', 'A step ladder', 'p-stepladder', [('Top step', 'Never stand on the top step. It is unstable and there is nothing to hold.', .5, .12), ('Steps', 'Rungs must be clean, dry and not damaged. Face the steps when climbing.', .5, .5), ('Legs', 'Open the ladder fully and make sure all four legs rest firmly on level ground.', .5, .9)], 'Photo: Wikimedia Commons, CC BY 3.0 (see licence log)'),
    px('site', 'A workshop stool', 'p-stool', [('Seat', 'A stool can be a raised platform for a short job, but only if it is stable.', .5, .3), ('Legs', 'Splayed legs give a wide base, which stops the stool from tipping.', .5, .78)], 'Photo: Wikimedia Commons, public domain'))),
  ('t3', 't3b', L('ph_2', 'Watch: setting up a ladder', act('site', 'Setting up a ladder', 'ladder', ['A ladder that is too steep can tip backwards, so do not stand it almost upright.', 'Move the foot of the ladder out: one metre for every four metres of height.', 'Climb slowly, facing the ladder, with a helper holding it at the base.', 'Keep three points of contact: two feet and one hand. Never overreach.']))),
 ],
 '1-2-hazardous-substances.json': [
  ('t1', None, L('ph_1', 'A hazardous substance at home', px('store-room', 'A car battery', 'p-battery', [('Warning labels', 'Symbols on the top warn about acid, explosion and electric shock. Read them before you touch the battery.', .55, .1), ('Terminals', 'The metal terminals can cause burns or sparks if they are touched with a tool.', .15, .4), ('Case', 'The battery holds strong acid. A cracked case can leak and burn skin and clothes.', .5, .75)], 'Photo: Wikimedia Commons, public domain'))),
 ],
 '1-3-self-exploration.json': [
  ('t1', None, L('ph_1', 'A talent being nurtured', px('school', 'A learner at the blackboard', 'p-student', [('A talent for numbers', 'This learner works out angles on the board. Interest and ability show a talent.', .3, .3), ('Practice', 'Talents grow with practice, so he works the problem out step by step in front of the class.', .5, .5), ('Confidence', 'Encouragement from teachers and classmates builds confidence and helps talents grow.', .8, .45)], 'Photo: Wings to Fly, Mpeketoni High School, public domain (Wikimedia Commons)'))),
 ],
 '3-1-wood.json': [
  ('t1', None, L('ph_1', 'Real wood',
    px('timber-yard', 'Wood grain', 'p-grain', [('Knot', 'A knot is where a branch once grew. It is hard and can weaken a plank.', .35, .3), ('Grain', 'The lines of the grain show how the fibres run. Cut along the grain for strength.', .8, .4), ('Weathering', 'Wood left outdoors turns grey and cracks, so it needs a finish to protect it.', .7, .85)], 'Photo: Wikimedia Commons, CC0'),
    px('timber-yard', 'Sawn timber', 'p-planks', [('Stack of timber', 'Sawn timber is stacked with gaps for air so it can dry evenly.', .7, .65), ('Waste skip', 'Off-cuts and waste wood go in a skip to be reused or disposed of safely.', .18, .6)], 'Photo: Wikimedia Commons, CC BY 3.0'))),
  ('t2', None, L('ph_2', 'From tree to timber', px('timber-yard', 'A log on a cart', 'p-log', [('Log', 'Trees are felled and cut into logs, which are taken to the sawmill.', .45, .4), ('Cart wheels', 'Logs are heavy, so they are moved with carts, trucks or machines.', .35, .85), ('Worker', 'Timber work is dangerous, so people need training and protective gear.', .82, .78)], 'Photo: Wikimedia Commons, public domain'))),
 ],
 '3-2-waste-materials.json': [
  ('t1', None, L('ph_1', 'Waste in the locality', px('waste-compound', 'Waste dumped near homes', 'p-trash', [('Waste heap', 'Mixed waste dumped on open ground. It attracts flies and rats.', .45, .8), ('Houses nearby', 'People live right beside the waste, which risks disease and fire.', .3, .45)], 'Photo: Wikimedia Commons, CC BY 2.0'))),
  ('t3', None, L('ph_2', 'Sorting and composting',
    px('recycling-yard', 'Sorting bins', 'p-bins', [('Cans bin', 'Drink cans go in their own bin so they can be recycled.', .2, .65), ('Bottles bin', 'Glass and plastic bottles are collected separately.', .5, .65), ('Paper bin', 'Clean paper is kept dry and sent for recycling.', .8, .65)], 'Photo: Wikimedia Commons, CC BY 2.5'),
    px('recycling-yard', 'A compost pile', 'p-compost', [('Plant waste', 'Grass, leaves and kitchen peelings rot down into compost.', .5, .5)], 'Photo: Wikimedia Commons, CC0'),
    px('recycling-yard', 'Compost bins', 'p-compost4', [('Compost bins', 'Bins with air holes keep the heap warm and let air in.', .45, .55), ('Finished compost', 'Dark crumbly compost feeds the soil and the crops.', .8, .65)], 'Photo: Wikimedia Commons, CC0'))),
 ],
 '4-1-holding-tools.json': [
  ('t1', None, L('ph_1', 'Real holding tools',
    px('workshop', 'Pliers', 'p-pliers', [('Jaws', 'The gripping ends of the pliers. They hold, bend and cut wire.', .22, .28), ('Handles with grips', 'The coloured grips protect your hands.', .21, .78), ('Another pair', 'Pliers come in different shapes. Cutting pliers have sharp blades.', .52, .7), ('Small pliers', 'Smaller pliers do fine work such as bending thin wire.', .78, .62)], 'Photo: Wikimedia Commons, public domain'),
    px('workshop', 'A G-clamp', 'p-clamp', [('Frame', 'The strong G-shaped body.', .1, .55), ('Screw', 'Turns to move the pad towards the work.', .5, .14), ('Handle', 'Turn the handle by hand to tighten the clamp.', .88, .15), ('Fixed jaw', 'The work rests against this flat jaw.', .5, .78)], 'Photo: Wikimedia Commons, CC BY 2.0'),
    px('workshop', 'A bench vice', 'p-vice', [('Jaws', 'Hold the work firmly while you saw, file or drill.', .45, .38), ('Handle and screw', 'Turn to open or close the jaws.', .85, .55), ('Bench', 'The vice is bolted to a strong bench.', .55, .85)], 'Photo: Wikimedia Commons, CC BY 2.0'),
    px('workshop', 'Tongs', 'p-tongs', [('Long arms', 'Keep your hands away from the heat.', .5, .4), ('Gripping ends', 'The flat ends hold the item firmly.', .9, .3)], 'Photo: Wikimedia Commons, public domain'),
    px('workshop', 'A bulldog clip', 'p-clip', [('Lever', 'Squeeze the lever to open the jaws.', .35, .28), ('Jaws', 'Spring pressure holds papers or cloth together.', .78, .72)], 'Photo: Wikimedia Commons, CC0'))),
 ],
 '4-3-project.json': [
  ('t2', None, L('ph_1', 'A real shoe rack', px('school', 'A shoe rack in use', 'p-shoerack', [('Shelves', 'Each pair has its own space, so shoes are tidy and easy to find.', .5, .35), ('Space for each pair', 'The rack is made of simple wooden boards and nails.', .8, .4), ('On the floor', 'Shoes left on the floor show why a rack is needed.', .1, .9)], 'Photo: Wikimedia Commons, CC BY 2.0'))),
 ],
 '5-3-business-plan.json': [
  ('t2', None, L('ph_1', 'A market to study', px('career-fair', 'A market in Kenya', 'p-market', [('Customers\' space', 'Study who comes to the market and what they buy. This is market analysis.', .3, .45), ('Goods for sale', 'The products on show are the entrepreneur\'s products and services.', .4, .65), ('Competitors', 'Other stalls sell similar goods. They are competitors.', .75, .5)], 'Photo: Wikimedia Commons, CC BY 2.0'))),
 ],
}
for fn, adds in E.items():
    path = os.path.join(D, fn); m = json.load(open(path, encoding='utf-8'))
    for t in m['topics']:
        t['items'] = [i for i in t['items'] if not str(i['id']).startswith('ph_')]
    for tid, after, les in adds:
        t = next(x for x in m['topics'] if x['id'] == tid); k = len(t['items']) - 1 if after is None else next(n for n, i in enumerate(t['items']) if i['id'] == after) + 1
        t['items'].insert(k, les)
    json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(fn, 'enriched')
