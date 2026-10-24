"""Builds Strand 3 content: 3.1 Wood and 3.2 Handling Waste Materials (KICD Grade 9 Pre-Technical Studies) and links them in the curriculum map."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def mcq(t, q, right, wrongs, **kw): d = {'topic': t, 'q': q, 'options': [{'text': x, 'correct': True} for x in ([right] if isinstance(right, str) else right)] + [{'text': x, 'correct': False} for x in wrongs]}; d.update(kw); return d
def tf(t, q, a, **kw): d = {'topic': t, 'type': 'tf', 'q': q, 'answer': a}; d.update(kw); return d
def fill(t, text, ans, bank, **kw): d = {'topic': t, 'type': 'fill', 'q': 'Fill the gaps', 'text': text, 'answers': ans, 'bank': bank}; d.update(kw); return d
def img(t, q, opts, **kw): d = {'topic': t, 'type': 'image', 'q': q, 'options': opts}; d.update(kw); return d
def quiz(i, qs): return {'id': i, 'type': 'quiz', 'title': 'Quick questions', 'intro': f'Let us check what you learned in this topic. Try the {len(qs)} questions that follow.', 'questions': qs}
def lesson(i, title, pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': pages}
def notes(bg, title, bullets, char='amani', pose='point'): return {'type': 'notes', 'bg': bg, 'char': char, 'pose': pose, 'title': title, 'bullets': bullets}
def part(label, text, **k): return {'label': label, 'text': text, **k}
def item(label, icon, bin): return {'label': label, 'icon': icon, 'bin': bin}
def merge_into(m): return m

def write(fname, m, subid):
    json.dump(m, open(os.path.join(D, fname), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    mp = os.path.join(D, 'curriculum-map.json'); d = json.load(open(mp, encoding='utf-8'))
    for s in d['strands']:
        for x in s['subStrands']:
            if x['id'] == subid: x['file'] = fname; x['status'] = 'drafted'
    json.dump(d, open(mp, 'w', encoding='utf-8'), indent=2)
    print(fname, 'written:', sum(len(t['items']) for t in m['topics']) + 2, 'map links;', 'quiz sizes', [sum(len(i['questions']) for i in t['items'] if i['type'] == 'quiz') for t in m['topics']], 'assessment', len(m['assessment']['questions']), {o['id']: sum(1 for q in m['assessment']['questions'] if q.get('outcome') == o['id']) for o in m['outcomes']})

# ===================================================================== 3.1 WOOD
A1 = 'Classify wood according to physical characteristics'
A2 = 'Describe the preparation of wood for use in the production of items'
A3 = 'Relate types of wood to their uses in the community'
A4 = 'Value the importance of wood in day-to-day life'
BG = 'timber-yard'
w = {
 'id': 'g9-pts-3-1', 'title': 'Wood', 'hero': 'amani', 'draft': True,
 'kiq': ['Why is wood important in day-to-day life?'],
 'outcomes': [{'id': 'a', 'text': A1, 'topic': A1}, {'id': 'b', 'text': A2, 'topic': A2}, {'id': 'c', 'text': A3, 'topic': A3}, {'id': 'd', 'text': A4, 'topic': A4}],
 'glossary': [
  {'term': 'Softwood', 'def': 'Wood from conifer trees (trees with needle-like leaves and cones), such as pine and cypress.'},
  {'term': 'Hardwood', 'def': 'Wood from broad-leaved trees, such as mahogany, mvule and teak.'},
  {'term': 'Conversion', 'def': 'Sawing logs into planks, boards and other sizes of timber.'},
  {'term': 'Seasoning', 'def': 'Drying wood to remove moisture so that it does not warp, crack or rot.'},
  {'term': 'Timber', 'def': 'Wood that has been sawn into planks and boards ready for use.'},
  {'term': 'Moisture content', 'def': 'The amount of water in the wood.'},
  {'term': 'Warping', 'def': 'Bending or twisting of wood as it dries unevenly.'},
  {'term': 'Annual rings', 'def': 'Rings in a log seen from the end; each ring is one year of growth.'}],
 'topics': [
  {'id': 't1', 'title': A1, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(BG, 'Wood and where it comes from', ['Wood comes from the <b>trunks and branches of trees</b>', 'Trees are cut down (<b>felled</b>) and the logs are sawn into <b>timber</b>', 'We group wood into two classes: <b>softwood</b> and <b>hardwood</b>', 'The names tell us the <b>type of tree</b>, not always how hard the wood is']),
     notes(BG, 'Softwood', ['Comes from <b>conifers</b>: trees with needle-like leaves and cones', 'Grows <b>fast</b>, so it is cheaper', 'Usually <b>light</b> in weight and <b>pale</b> in colour, and easy to cut and nail', 'Often contains <b>resin</b> and knots', 'Examples in Kenya: <b>pine, cypress and podo</b>']),
     notes(BG, 'Hardwood', ['Comes from <b>broad-leaved</b> trees', 'Usually grows <b>slowly</b>, so it costs more', 'Usually <b>dense and heavy</b> and often <b>darker</b> in colour; it lasts a long time', 'Harder to cut and nail, but gives a fine finish', 'Examples in Kenya: <b>mahogany, mvule, teak, mukau, meru oak and olive</b>', 'Some hardwoods, such as balsa, are actually <b>soft</b>']),
     {'type': 'cards', 'bg': BG, 'char': 'amani', 'title': 'Examples of wood', 'cards': [
       {'front': 'Pine', 'back': 'Softwood. Light and pale; used for ceilings, crates and cheap furniture.', 'icon': 'planks'}, {'front': 'Cypress', 'back': 'Softwood. Fast-growing and common; used for building timber and fence posts.', 'icon': 'log'},
       {'front': 'Mahogany', 'back': 'Hardwood. Dark and strong; used for fine furniture and doors.', 'icon': 'woodChair'}, {'front': 'Mvule', 'back': 'Hardwood. Heavy and durable; used for door frames and strong building work.', 'icon': 'log'}]}]),
   lesson('n2', 'Sort softwood and hardwood', [
     {'type': 'sort', 'bg': BG, 'char': 'amani', 'prompt': 'Use the checklist: is each description softwood or hardwood?', 'bins': [{'id': 's', 'label': 'Softwood', 'icon': 'planks'}, {'id': 'h', 'label': 'Hardwood', 'icon': 'woodChair'}], 'items': [
       item('Comes from conifers with needles and cones', None, 's'), item('Comes from broad-leaved trees', None, 'h'), item('Grows quickly', None, 's'), item('Grows slowly', None, 'h'), item('Light and easy to cut', None, 's'), item('Dense and heavy', None, 'h'), item('Usually cheaper', None, 's'), item('Usually costs more', None, 'h')]},
     {'type': 'sort', 'bg': BG, 'char': 'amani', 'prompt': 'Sort these Kenyan trees into softwood and hardwood', 'bins': [{'id': 's', 'label': 'Softwood', 'icon': 'planks'}, {'id': 'h', 'label': 'Hardwood', 'icon': 'woodChair'}], 'items': [
       item('Pine', 'planks', 's'), item('Mahogany', 'woodChair', 'h'), item('Cypress', 'log', 's'), item('Mvule', 'log', 'h'), item('Teak', 'woodChair', 'h'), item('Podo', 'planks', 's')]}]),
   quiz('t1q', [
     mcq(A1, 'Which are characteristics of softwood?', ['Grows fast', 'Light and easy to cut', 'Comes from conifers'], ['Always very dense and dark']),
     mcq(A1, 'Which are characteristics of hardwood?', ['Comes from broad-leaved trees', 'Grows slowly', 'Usually dense and heavy'], ['Has needle-like leaves']),
     tf(A1, 'Cypress is a softwood.', True), tf(A1, 'Mahogany is a softwood.', False),
     mcq(A1, 'Which of these is a softwood?', 'Pine', ['Mvule', 'Teak']),
     fill(A1, 'Softwood comes from {1} trees and hardwood comes from {2} trees.', ['conifer', 'broad-leaved'], ['broad-leaved', 'conifer', 'fruit', 'palm']),
     tf(A1, 'Hardwood is always harder than softwood.', False)])]},

  {'id': 't2', 'title': A2, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(BG, 'From tree to timber', ['<b>1. Felling:</b> the tree is cut down safely', '<b>2. Trimming and debarking:</b> branches and bark are removed', '<b>3. Conversion:</b> the log is sawn into planks and boards', '<b>4. Seasoning:</b> the timber is dried', '<b>5. Final preparation:</b> it is cut to size, planed and, where needed, treated against insects and rot']),
     notes(BG, 'Conversion', ['Conversion means <b>sawing logs into timber</b>, such as planks, boards and poles', '<b>Through-and-through (plain) sawing:</b> the log is sawn with parallel cuts from one side to the other; it is quick and gives the most timber', '<b>Quarter sawing:</b> the log is first cut into four quarters, then sawn; it gives more stable boards but wastes more', 'The outer slabs with bark are <b>waste</b> or are used as fuel', 'Sawmills use guards; always keep <b>clear of the saw</b>']),
     notes(BG, 'Seasoning', ['Fresh (green) wood holds a lot of <b>water</b>', '<b>Seasoning</b> dries the wood to about 12 to 15 per cent moisture', 'It stops the wood <b>warping, splitting and shrinking</b> later', 'It protects against <b>fungi, rot and insects</b>, and makes wood lighter and stronger', '<b>Natural (air) seasoning:</b> stack timber in the shade with spacers; cheap but slow (months)', '<b>Artificial (kiln) seasoning:</b> dry timber in a heated chamber; fast (days) and controlled'])]),
   lesson('n2', 'Conversion: cutting a log', [{'type': 'explore', 'bg': BG, 'title': 'A log and how it is converted', 'img': {'logcut': True}, 'parts': [
     part('Bark', 'The rough outer covering. It protects the tree and is removed before use.', at='bark'), part('Sapwood', 'The pale outer wood that carries water in a living tree. It dries faster but is less durable.', at='sap'),
     part('Heartwood', 'The darker, harder centre. It is stronger and lasts longer.', at='heart'), part('Annual rings', 'One ring for each year of growth. Counting them tells you how old the tree is.', at='rings'),
     part('Pith', 'The soft centre of the trunk. It is usually left out of good timber.', at='pith'), part('Saw cuts', 'In plain sawing the log is cut by parallel lines (the red dashed lines) from one side to the other.', at='cuts'),
     part('Sawn planks', 'The result of conversion: planks and boards ready to be seasoned.', at='planks')]}]),
   lesson('n3', 'Seasoning: stacking timber', [{'type': 'explore', 'bg': BG, 'title': 'Air-seasoning stack', 'hint': 'Click each play button to see how timber is stacked to dry well.', 'img': {'stack': True}, 'parts': [
     part('Raised foundation', 'Brick or concrete supports keep the timber off the damp ground so air can pass under it.', at='foundation'), part('Planks in layers', 'The planks are laid level, one layer on another, so they dry evenly and stay straight.', at='planks'),
     part('Stickers (spacers)', 'Thin sticks between every layer, one above the other, let air flow between the planks. They must be the same thickness and in line.', at='stickers'),
     part('Sealed ends', 'The ends are painted or sealed because wood dries fastest from the ends; sealing stops splitting.', at='endcoat'), part('Cover or roof', 'Shades the timber from direct sun and rain, which cause cracking and rot.', at='roof'),
     part('Air flow', 'Air moves through the stack and carries moisture away. Choose a place with good ventilation.', at='air')]},
     {'type': 'explore', 'bg': BG, 'title': 'In the timber yard', 'hint': 'Click each play button to see what happens in a timber yard.', 'img': {'kind': 'scene', 'key': 'timber-yard'}, 'parts': [
       part('Logs', 'Felled trees, trimmed and debarked, wait to be sawn.', x=0.17, y=0.42), part('Sawing bench', 'Logs are sawn into planks and boards here (conversion). Keep clear of the saw.', x=0.42, y=0.47),
       part('Sawdust', 'A waste product of sawing. It can be swept up and reused as fuel or in compost.', x=0.45, y=0.66), part('Stacked timber', 'Planks are stacked in layers with spacers so that they season evenly.', x=0.8, y=0.36), part('Raised foundations', 'Brick supports keep the stack off the damp ground.', x=0.88, y=0.54)]}]),
   lesson('n4', 'Put the stages in order', [{'type': 'order', 'bg': BG, 'char': 'amani', 'prompt': 'Put the stages of preparing wood in the correct order', 'items': ['Fell the tree', 'Remove branches and bark', 'Saw the log into planks (conversion)', 'Dry the timber (seasoning)', 'Cut and plane the timber to size']},
     {'type': 'sort', 'bg': BG, 'char': 'amani', 'prompt': 'Is each statement about air seasoning or kiln seasoning?', 'bins': [{'id': 'air', 'label': 'Air seasoning', 'icon': 'planks'}, {'id': 'kiln', 'label': 'Kiln seasoning', 'icon': 'woodChair'}], 'items': [
       item('Timber is stacked in the shade with spacers', None, 'air'), item('Timber is dried in a heated chamber', None, 'kiln'), item('Cheap but slow (months)', None, 'air'), item('Fast (days) and controlled', None, 'kiln'), item('Depends on the weather', None, 'air'), item('Needs special equipment and fuel', None, 'kiln')]}]),
   lesson('n5', 'What went wrong?', [{'type': 'scenario', 'bg': BG, 'char': 'amani', 'title': 'The twisted door', 'story': 'A carpenter makes a door from freshly sawn timber. Within a few months the door has warped and cracked. What is the most likely reason?', 'choices': [
     {'text': 'The timber had not been seasoned, so it dried unevenly after the door was made', 'ok': True, 'feedback': 'Correct! Unseasoned timber shrinks and twists as it dries.'}, {'text': 'The door was painted too neatly', 'ok': False, 'feedback': 'Painting neatly does not cause warping.'}, {'text': 'The timber was too dry', 'ok': False, 'feedback': 'Properly dried timber is stable. The problem was too much moisture.'}]}]),
   quiz('t2q', [
     mcq(A2, 'What is conversion?', 'Sawing logs into planks and boards', ['Drying planks', 'Painting a door']),
     mcq(A2, 'What is seasoning?', 'Drying wood to remove moisture', ['Cutting down a tree', 'Adding salt to wood']),
     mcq(A2, 'Why is wood seasoned?', ['To stop warping and splitting', 'To protect against rot and insects'], ['To make it heavier']),
     tf(A2, 'Stickers between the layers allow air to flow through the stack.', True),
     tf(A2, 'Timber should be stacked directly on wet ground.', False),
     fill(A2, 'Air seasoning is {1} but cheap, and kiln seasoning is {2} and controlled.', ['slow', 'fast'], ['fast', 'slow', 'wet', 'noisy']),
     mcq(A2, 'Which is the correct order?', 'Felling, conversion, seasoning', ['Seasoning, felling, conversion', 'Conversion, seasoning, felling'])])]},

  {'id': 't3', 'title': A3, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(BG, 'Uses of wood in the community', ['<b>Building:</b> roof trusses, ceilings, door and window frames', '<b>Furniture:</b> chairs, tables, beds, desks and cupboards', '<b>Fencing and posts:</b> poles and fence posts', '<b>Packaging:</b> crates and pallets', '<b>Fuel:</b> firewood and charcoal for cooking', '<b>Paper:</b> pulp from softwood trees', '<b>Crafts and tools:</b> carvings, tool handles and musical instruments']),
     notes(BG, 'Matching wood to its use', ['<b>Softwood</b> is light, cheap and easy to work, so it is used for <b>roof timber, ceilings, crates and light furniture</b>', '<b>Hardwood</b> is strong and durable, so it is used for <b>fine furniture, doors, floors and carvings</b>', 'Choose the wood by the <b>strength, looks, cost and weather</b> the item must stand', 'Outdoor wood should resist <b>rain and termites</b>', 'Many trades use wood: carpenters, builders, carvers and furniture makers'])]),
   lesson('n2', 'Uses of wood', [{'type': 'cards', 'bg': BG, 'char': 'amani', 'title': 'Uses of wood around us', 'cards': [
     {'front': 'Furniture', 'back': 'Chairs, tables and cupboards, made by carpenters.', 'icon': 'woodChair'}, {'front': 'Construction', 'back': 'Roof trusses, ceilings, doors and window frames.', 'icon': 'planks'}, {'front': 'Fuel', 'back': 'Firewood and charcoal used for cooking and heating.', 'icon': 'log'}, {'front': 'Packaging', 'back': 'Crates and pallets for carrying goods.', 'icon': 'planks'}]},
     {'type': 'match', 'bg': BG, 'char': 'amani', 'prompt': 'Match each use to the kind of wood that suits it best', 'pairs': [['Roof timber and ceiling boards', 'Softwood: light and easy to nail'], ['Packing crates and pallets', 'Softwood: cheap and light'], ['Fine furniture and carvings', 'Hardwood: strong with a good finish'], ['Heavy-duty door frames and floors', 'Hardwood: dense and durable'], ['Paper', 'Softwood pulp']]}]),
   lesson('n3', 'Choose the right wood', [{'type': 'scenario', 'bg': BG, 'char': 'amani', 'title': 'The school desk', 'story': 'A school wants long-lasting desks that children will use for many years. Which wood is the better choice?', 'choices': [
     {'text': 'A strong hardwood that is durable', 'ok': True, 'feedback': 'Correct! Hardwood is dense and lasts longer under heavy daily use.'}, {'text': 'Any wood, because all wood lasts the same', 'ok': False, 'feedback': 'Different woods last for different lengths of time.'}, {'text': 'Unseasoned wood because it is cheapest', 'ok': False, 'feedback': 'Unseasoned wood warps and rots, so the desks would not last.'}]},
     {'type': 'scenario', 'bg': BG, 'char': 'amani', 'title': 'The packing crates', 'story': 'A trader needs many cheap, light crates to carry vegetables to market. Which wood suits best?', 'choices': [
     {'text': 'Softwood, because it is light and cheap', 'ok': True, 'feedback': 'Correct! Softwood is cheap and light, ideal for crates.'}, {'text': 'Expensive heavy hardwood', 'ok': False, 'feedback': 'Hardwood would be costly and heavy for simple crates.'}, {'text': 'No wood at all', 'ok': False, 'feedback': 'Wood is a common, practical choice for crates.'}]}]),
   quiz('t3q', [
     mcq(A3, 'Which wood is best for roof timber and ceilings?', 'Softwood', ['No wood at all', 'Plastic']),
     mcq(A3, 'Which uses suit hardwood?', ['Fine furniture', 'Door frames', 'Carvings'], ['Paper pulp']),
     tf(A3, 'Softwood is often used for packing crates.', True),
     mcq(A3, 'Which are uses of wood in the community?', ['Furniture', 'Fuel', 'Building'], ['Making glass']),
     fill(A3, 'Wood is chosen by its {1} and {2}, as well as its cost.', ['strength', 'durability'], ['durability', 'strength', 'smell', 'sound']),
     tf(A3, 'Only carpenters use wood.', False)])]},

  {'id': 't4', 'title': A4, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(BG, 'Why wood is important', ['<b>Shelter:</b> houses, schools, roofs and doors', '<b>Furniture:</b> beds, tables, chairs and desks', '<b>Energy:</b> firewood and charcoal for cooking', '<b>Livelihoods:</b> carpenters, loggers, carvers and timber sellers earn an income', '<b>Everyday items:</b> tool handles, fences, paper and packaging', '<b>The environment:</b> trees give shade, fresh air and homes for animals']),
     notes(BG, 'Using wood wisely', ['<b>Plant trees</b> to replace the ones we use', '<b>Use wood sparingly</b>: measure carefully to avoid waste', '<b>Reuse off-cuts</b> for small projects or fuel', '<b>Buy timber</b> from legal, well-managed sources', '<b>Look after wooden items</b> so they last longer', 'Follow <b>laws and local rules</b> on cutting trees'])]),
   lesson('k1', 'Key question: why is wood important?', [notes(BG, 'Key inquiry question: Why is wood important in day-to-day life?', ['It gives us <b>shelter</b> and <b>furniture</b>', 'It is a main source of <b>fuel</b> for cooking and heating', 'It provides <b>jobs and income</b> in many trades', 'It is used for <b>tools, fences, packaging and paper</b>', 'Trees give <b>shade, fresh air and habitats</b>, so we must use wood wisely and plant more trees'])]),
   lesson('n2', 'What would you do?', [{'type': 'scenario', 'bg': BG, 'char': 'amani', 'title': 'Look after the trees', 'story': 'Your school needs timber for a new classroom, and some people want to cut many trees from the compound. What is the most responsible decision?', 'choices': [
     {'text': 'Buy timber from a legal source and plant new trees to replace what is used', 'ok': True, 'feedback': 'Correct! Using wood from legal sources and replanting protects the environment.'}, {'text': 'Cut every tree in the compound', 'ok': False, 'feedback': 'Losing all the trees would remove shade, fresh air and habitats.'}, {'text': 'Cut trees secretly at night', 'ok': False, 'feedback': 'Illegal cutting is harmful and dishonest.'}]}]),
   quiz('t4q', [
     mcq(A4, 'Why is wood important in day-to-day life?', ['It gives us shelter and furniture', 'It is used as fuel', 'It provides jobs and income'], ['It is never used']),
     tf(A4, 'We should plant trees to replace the wood we use.', True),
     fill(A4, 'We can use wood wisely by {1} off-cuts and planting {2}.', ['reusing', 'trees'], ['trees', 'reusing', 'wasting', 'burning everything']),
     mcq(A4, 'Which shows responsible use of wood?', ['Buying timber from legal sources', 'Measuring carefully to avoid waste'], ['Cutting trees illegally']),
     tf(A4, 'Trees also give us shade and fresh air.', True)])]}],

 'game': {'rounds': [
  {'clue': 'Wood from conifer trees such as pine and cypress', 'answer': 'softwood'}, {'clue': 'Wood from slow-growing broad-leaved trees', 'answer': 'hardwood'},
  {'clue': 'Sawing logs into planks and boards', 'answer': 'conversion'}, {'clue': 'Drying wood to remove moisture', 'answer': 'seasoning'}, {'clue': 'Wood that has been sawn into planks', 'answer': 'timber'}]},

 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': [
  mcq(A1, 'Which is a softwood?', 'Cypress', ['Mahogany', 'Teak'], outcome='a'), tf(A1, 'Hardwood usually grows more slowly than softwood.', True, outcome='a'),
  mcq(A1, 'Which characteristics belong to softwood?', ['Light in weight', 'Grows fast'], ['Always very hard and black'], outcome='a'), fill(A1, 'Softwood comes from {1} and hardwood from {2} trees.', ['conifers', 'broad-leaved'], ['broad-leaved', 'conifers', 'palm', 'fruit'], outcome='a'),
  mcq(A2, 'What is conversion?', 'Sawing logs into planks and boards', ['Drying timber', 'Painting a chair'], outcome='b'), tf(A2, 'Seasoning stops wood warping and rotting.', True, outcome='b'),
  mcq(A2, 'Which is the correct order?', 'Felling, conversion, seasoning', ['Seasoning, conversion, felling', 'Conversion, felling, seasoning'], outcome='b'), mcq(A2, 'Why are stickers placed between layers of timber?', 'To let air flow between the planks', ['To make the stack heavier', 'To keep the planks wet'], outcome='b'),
  mcq(A3, 'Which wood suits roof timber and crates?', 'Softwood', ['No wood', 'Glass'], outcome='c'), mcq(A3, 'Which uses suit hardwood?', ['Fine furniture', 'Door frames'], ['Wrapping paper'], outcome='c'),
  tf(A3, 'Wood is used in building, furniture and fuel.', True, outcome='c'), fill(A3, 'Softwood is {1} and {2}, so it suits crates.', ['light', 'cheap'], ['cheap', 'light', 'heavy', 'costly'], outcome='c'),
  mcq(A4, 'Why is wood important in day-to-day life?', ['It gives us shelter and furniture', 'It is a fuel', 'It gives jobs'], ['It has no use'], outcome='d'), tf(A4, 'We should plant trees to replace those we cut.', True, outcome='d'),
  mcq(A4, 'Which is a way to use wood wisely?', 'Reuse off-cuts', ['Waste it', 'Cut trees illegally'], outcome='d'), tf(A4, 'Trees give shade and homes for animals.', True, outcome='d')]}
}
write('3-1-wood.json', w, '3.1')

# ===================================================================== 3.2 WASTE
B1 = 'Identify waste materials found in the environment'
B2 = 'Describe ways of handling waste materials safely in the environment'
B3 = 'Dispose waste materials using appropriate methods'
B4 = 'Appreciate the need for proper handling of waste materials'
WB = 'recycling-yard'
HOT = os.path.join(D, '..', '..', '..', 'art', 'waste-compound.hotspots.json')
hazards = json.load(open(HOT, encoding='utf-8'))['hazards'] if os.path.exists(HOT) else [{'label': 'Plastic waste', 'nx': .12, 'ny': .75, 'nr': .07}, {'label': 'Glass waste', 'nx': .27, 'ny': .75, 'nr': .06}, {'label': 'Metal waste', 'nx': .42, 'ny': .75, 'nr': .06}, {'label': 'Wood waste', 'nx': .57, 'ny': .75, 'nr': .07}, {'label': 'Electronic waste', 'nx': .72, 'ny': .75, 'nr': .07}, {'label': 'Construction waste', 'nx': .88, 'ny': .75, 'nr': .07}]
x = {
 'id': 'g9-pts-3-2', 'title': 'Handling Waste Materials', 'hero': 'zuri', 'draft': True,
 'kiq': ['How are waste materials handled in the locality?'],
 'outcomes': [{'id': 'a', 'text': B1, 'topic': B1}, {'id': 'b', 'text': B2, 'topic': B2}, {'id': 'c', 'text': B3, 'topic': B3}, {'id': 'd', 'text': B4, 'topic': B4}],
 'glossary': [
  {'term': 'Waste', 'def': 'Anything we throw away because we no longer need or want it.'}, {'term': 'Reduce', 'def': 'To make less waste in the first place, for example by buying only what you need.'},
  {'term': 'Reuse', 'def': 'To use an item again, for the same job or a new one.'}, {'term': 'Recycle', 'def': 'To turn waste into new materials or products.'},
  {'term': 'Compost', 'def': 'To let plant and food waste rot into rich manure for the garden.'}, {'term': 'E-waste', 'def': 'Old or broken electrical and electronic items, such as phones and batteries.'},
  {'term': 'Pollution', 'def': 'Harmful substances in the air, water or soil.'}, {'term': 'Hazardous', 'def': 'Likely to cause harm to people, animals or the environment.'}],
 'topics': [
  {'id': 't1', 'title': B1, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(WB, 'What is waste?', ['Waste is anything we <b>throw away</b> because we no longer need it', 'It comes from <b>homes, schools, markets, farms, workshops and building sites</b>', 'Some waste is <b>harmless</b>; some is <b>hazardous</b> and can hurt people, animals or the environment', 'Waste is sorted by <b>what it is made of</b>'], 'zuri', 'wave'),
     notes(WB, 'Types of waste material', ['<b>Plastic:</b> bottles, bags, containers', '<b>Glass:</b> bottles, jars, broken glass', '<b>Metal:</b> tins, scrap, wire', '<b>Wood waste:</b> off-cuts and sawdust', '<b>Electronic waste (e-waste):</b> old phones, batteries, computers', '<b>Construction waste:</b> bricks, rubble, broken tiles, empty cement bags', '<b>Organic waste:</b> food and plant waste, and <b>paper</b> waste'], 'zuri', 'point'),
     {'type': 'cards', 'bg': WB, 'char': 'zuri', 'title': 'Meet the waste', 'cards': [
       {'front': 'Plastic', 'back': 'Bottles and bags. Plastic takes a very long time to break down.', 'icon': 'plasticBottle'}, {'front': 'Glass', 'back': 'Bottles and jars. Broken glass is sharp and dangerous.', 'icon': 'glassBottle'}, {'front': 'Metal', 'back': 'Tins and scrap. Metal can be sold or recycled.', 'icon': 'tinCan'},
       {'front': 'Wood waste', 'back': 'Off-cuts and sawdust from workshops. Can be reused or used as fuel.', 'icon': 'woodScraps'}, {'front': 'E-waste', 'back': 'Old phones, batteries and computers. They contain harmful substances.', 'icon': 'eWaste'}, {'front': 'Construction waste', 'back': 'Rubble, bricks and cement sacks from building sites.', 'icon': 'rubble'},
       {'front': 'Food waste', 'back': 'Peelings and leftovers. Good for making compost.', 'icon': 'foodWaste'}, {'front': 'Paper', 'back': 'Newspapers and cardboard. Can be recycled if dry and clean.', 'icon': 'paperWaste'}]}]),
   lesson('n2', 'Find the waste in the compound', [{'type': 'hotspot', 'bg': 'waste-compound', 'posY': 1, 'prompt': 'Click on every pile of waste in the school compound.', 'hazards': hazards}]),
   lesson('n3', 'Match the waste', [{'type': 'match', 'bg': WB, 'char': 'zuri', 'prompt': 'Match each item to its type of waste', 'pairs': [['Drink bottle', 'Plastic'], ['Broken jar', 'Glass'], ['Empty tin', 'Metal'], ['Sawdust and off-cuts', 'Wood waste'], ['Old mobile phone', 'E-waste'], ['Broken bricks', 'Construction waste']]}]),
   quiz('t1q', [
     mcq(B1, 'Which are types of waste found in the environment?', ['Plastic', 'Glass', 'Metal', 'Electronic waste'], ['Clean air']),
     img(B1, 'Which picture shows plastic waste?', [{'label': 'A', 'icon': 'plasticBottle', 'correct': True}, {'label': 'B', 'icon': 'glassBottle'}, {'label': 'C', 'icon': 'tinCan'}]),
     tf(B1, 'Old phones and batteries are electronic waste.', True), tf(B1, 'Bricks and rubble are a kind of wood waste.', False),
     mcq(B1, 'Where is sawdust usually produced?', 'In a carpentry workshop', ['In a kitchen', 'In a bank']),
     fill(B1, 'Bricks and broken concrete from building sites are {1} waste, and old phones are {2} waste.', ['construction', 'electronic'], ['electronic', 'construction', 'glass', 'paper'])])]},

  {'id': 't2', 'title': B2, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(WB, 'Dangers of waste', ['<b>Broken glass</b> and sharp metal cut the skin', '<b>E-waste</b> contains harmful metals that poison soil and water', '<b>Burning plastic</b> and e-waste gives off poisonous smoke', '<b>Sawdust and dry waste</b> catch fire easily', '<b>Rubble and dust</b> can hurt eyes and lungs', '<b>Rotting waste</b> attracts flies, rats and diseases'], 'zuri', 'point'),
     notes(WB, 'Handling waste safely', ['<b>Wear protection:</b> gloves, closed shoes and a mask', '<b>Pick up glass and sharp items</b> with a shovel or tongs, never bare hands', '<b>Sort waste</b> at the source into separate containers', '<b>Keep waste covered</b> and away from drains and children', '<b>Never burn</b> plastic, e-waste, tyres or chemicals', '<b>Wash your hands</b> after handling waste', 'Tell an <b>adult</b> about dangerous items'], 'zuri', 'point')]),
   lesson('n2', 'Ways of handling waste', [{'type': 'explore', 'bg': WB, 'title': 'Ways of handling waste', 'hint': 'The best choices are at the top. Click each play button.', 'img': {'layers': [{'label': 'Reduce', 'color': '#2e9e5b'}, {'label': 'Reuse', 'color': '#5f9a2a'}, {'label': 'Recycle', 'color': '#1f77d0'}, {'label': 'Compost', 'color': '#8c5a20'}, {'label': 'Burn', 'color': '#b8470f'}]}, 'parts': [
     part('Reduce', 'Make less waste: buy only what you need, avoid single-use plastic and carry a reusable bag.', at='l0'), part('Reuse', 'Use things again: refill bottles, keep food in glass jars, use wood off-cuts for small projects.', at='l1'),
     part('Recycle', 'Turn waste into new products: paper, glass, metal and some plastics are collected and remade.', at='l2'), part('Compost', 'Let food and plant waste rot into manure for the garden.', at='l3'),
     part('Burn (safely)', 'The last choice, and only for small amounts of dry waste such as paper or wood scraps, in a pit away from buildings, with an adult. Never burn plastic or e-waste.', at='l4')]}]),
   lesson('n3', 'Safe or unsafe?', [{'type': 'sort', 'bg': WB, 'char': 'zuri', 'prompt': 'Is each action safe or unsafe when handling waste?', 'bins': [{'id': 's', 'label': 'Safe', 'icon': 'recycleBin'}, {'id': 'u', 'label': 'Unsafe', 'icon': 'ghs-exclam'}], 'items': [
     item('Wear gloves to pick up waste', None, 's'), item('Use a shovel to move broken glass', None, 's'), item('Wash hands after handling waste', None, 's'), item('Burn old plastic bottles', None, 'u'), item('Pick up broken glass with bare hands', None, 'u'), item('Leave waste uncovered near the drain', None, 'u')]}]),
   lesson('n4', 'What would you do?', [{'type': 'scenario', 'bg': WB, 'char': 'zuri', 'title': 'Broken glass', 'story': 'You find broken glass on the school compound path. What is the safest thing to do?', 'choices': [
     {'text': 'Pick up the pieces with your hands quickly', 'ok': False, 'feedback': 'You could cut yourself badly. Never pick up broken glass with bare hands.'}, {'text': 'Tell a teacher, and use gloves and a shovel or brush to put the glass in a sturdy container', 'ok': True, 'feedback': 'Correct! Protect your hands and tell an adult.'}, {'text': 'Kick it into the grass', 'ok': False, 'feedback': 'Glass in the grass can hurt other people and animals.'}]},
     {'type': 'scenario', 'bg': WB, 'char': 'zuri', 'title': 'The old phone', 'story': 'Your family has an old broken phone and a dead battery. What should you do with them?', 'choices': [
     {'text': 'Burn them with the rubbish', 'ok': False, 'feedback': 'Burning batteries and phones makes poisonous smoke.'}, {'text': 'Keep them safely and take them to an e-waste collection point or a recycler', 'ok': True, 'feedback': 'Correct! E-waste should go to a proper collection point.'}, {'text': 'Throw them in the river', 'ok': False, 'feedback': 'That would poison the water.'}]}]),
   quiz('t2q', [
     mcq(B2, 'Which are safe ways of handling waste?', ['Wear gloves', 'Use a shovel for broken glass', 'Wash your hands afterwards'], ['Burn plastic']),
     tf(B2, 'You should never burn plastic or e-waste.', True), tf(B2, 'Broken glass should be picked up with bare hands.', False),
     mcq(B2, 'Why is e-waste dangerous?', 'It contains harmful substances', ['It is too light', 'It smells of flowers']),
     fill(B2, 'Pick up sharp waste with a {1} and wear {2}.', ['shovel', 'gloves'], ['gloves', 'shovel', 'sandals', 'bare hands']),
     mcq(B2, 'Which waste can catch fire easily?', 'Dry waste such as sawdust', ['Wet soil', 'Stones']),
     tf(B2, 'Sorting waste at the source makes it safer to handle.', True)])]},

  {'id': 't3', 'title': B3, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(WB, 'Reduce, reuse and recycle', ['<b>Reduce:</b> buy less, avoid single-use plastics, carry a reusable bag', '<b>Reuse:</b> refill bottles, store food in jars, make toys and tools from off-cuts and tins', '<b>Recycle:</b> take paper, glass, metal and plastics to collection points or scrap dealers', 'Recycling saves <b>raw materials, energy and money</b> and creates <b>jobs</b>'], 'zuri', 'point'),
     notes(WB, 'Compost and burn', ['<b>Compost:</b> put food and plant waste in a heap or pit with leaves; turn it and keep it damp', 'After some months it becomes <b>manure</b> for school and home gardens', '<b>Burn:</b> the last choice, only for <b>small amounts of dry paper or wood scraps</b>', 'Burn in a <b>pit or incinerator</b> away from buildings, with an <b>adult</b> present and water nearby', 'Follow <b>local rules</b> about open burning', 'Never burn plastic, e-waste, tyres or chemicals'], 'zuri', 'point')]),
   lesson('n2', 'Choose the best method', [{'type': 'sort', 'bg': WB, 'char': 'zuri', 'prompt': 'Which disposal method suits each waste best?', 'bins': [{'id': 'reduce', 'label': 'Reduce', 'icon': 'plasticBottle'}, {'id': 'reuse', 'label': 'Reuse', 'icon': 'glassBottle'}, {'id': 'recycle', 'label': 'Recycle', 'icon': 'recycleBin'}, {'id': 'compost', 'label': 'Compost', 'icon': 'compostHeap'}, {'id': 'burn', 'label': 'Burn', 'icon': 'ghs-flame'}], 'items': [
     item('Single-use plastic bags (use a reusable bag instead)', 'plasticBottle', 'reduce'), item('Glass jars', 'glassBottle', 'reuse'), item('Old newspapers', 'paperWaste', 'recycle'), item('Banana peels', 'foodWaste', 'compost'), item('Small dry wood scraps', 'woodScraps', 'burn'), item('Empty tin cans for scrap dealers', 'tinCan', 'recycle')]},
     {'type': 'match', 'bg': WB, 'char': 'zuri', 'prompt': 'Match each method to an example', 'pairs': [['Reduce', 'Carry a reusable shopping bag'], ['Reuse', 'Refill a water bottle'], ['Recycle', 'Take paper and scrap metal to a collector'], ['Compost', 'Turn vegetable peelings into manure'], ['Burn', 'Safely burn small amounts of dry paper']]}]),
   lesson('n3', 'The recycling corner', [{'type': 'explore', 'bg': WB, 'title': 'Handling waste at school', 'hint': 'Click each play button. Colours differ from place to place, so follow the labels in your own school.', 'img': {'kind': 'scene', 'key': 'recycling-yard'}, 'parts': [
     part('Blue bin: paper', 'Clean, dry paper and cardboard go here to be recycled.', x=0.317, y=0.55), part('Green bin: glass', 'Glass bottles and jars. Reuse them first; recycle the rest. Wrap broken glass safely.', x=0.402, y=0.55),
     part('Yellow bin: plastic', 'Plastic bottles and containers, ready to be reused or taken to a recycler.', x=0.484, y=0.55), part('Brown bin: food waste', 'Food and plant waste, which can be composted.', x=0.565, y=0.55),
     part('Grey bin: other waste', 'Waste that cannot be reused, recycled or composted. It is collected for proper disposal.', x=0.647, y=0.55), part('Compost heap', 'Food scraps and leaves rot here into manure.', x=0.13, y=0.62), part('Vegetable garden', 'Compost feeds the garden, so waste becomes useful again.', x=0.83, y=0.58)]}]),
   lesson('k1', 'Key question: how is waste handled here?', [notes(WB, 'Key inquiry question: How are waste materials handled in the locality?', ['<b>Collection:</b> county or private collectors pick up waste from homes, markets and schools', '<b>Sorting at source:</b> separate bins for plastic, paper, glass, metal and organic waste', '<b>Recycling and reuse:</b> scrap dealers and recyclers buy metal, plastic and paper; people reuse bottles and jars', '<b>Composting:</b> farmers, homes and schools turn plant waste into manure', '<b>Safe burning:</b> only small amounts of dry waste, with care', '<b>Community clean-ups</b> keep drains, rivers and roads free of waste'], 'zuri', 'point')]),
   lesson('n4', 'What would you do?', [{'type': 'scenario', 'bg': WB, 'char': 'zuri', 'title': 'The plastic bottles', 'story': 'Your class has collected 200 empty plastic bottles. What is the best way to handle them?', 'choices': [
     {'text': 'Burn them behind the school', 'ok': False, 'feedback': 'Burning plastic gives off poisonous smoke.'}, {'text': 'Reuse some for planting seedlings and take the rest to a recycler', 'ok': True, 'feedback': 'Correct! Reuse first, then recycle.'}, {'text': 'Throw them in the drain', 'ok': False, 'feedback': 'Bottles in drains block them and cause flooding.'}]}]),
   quiz('t3q', [
     mcq(B3, 'Which are methods of disposing of waste?', ['Reduce', 'Reuse', 'Recycle', 'Compost'], ['Throw it in the river']),
     mcq(B3, 'Which waste is best for composting?', 'Banana peels and leaves', ['Plastic bottles', 'Old batteries']),
     tf(B3, 'Reducing waste means making less waste in the first place.', True), tf(B3, 'Plastic is safe to burn.', False),
     mcq(B3, 'How are waste materials handled in the locality?', ['Collected by county or private collectors', 'Sorted and recycled', 'Composted'], ['Left uncovered near drains']),
     fill(B3, 'Use {1} before you {2} things, and burn only as a last choice.', ['reuse', 'recycle'], ['recycle', 'reuse', 'break', 'hide']),
     img(B3, 'Which picture shows a place for composting?', [{'label': 'A', 'icon': 'compostHeap', 'correct': True}, {'label': 'B', 'icon': 'eWaste'}, {'label': 'C', 'icon': 'rubble'}])])]},

  {'id': 't4', 'title': B4, 'items': [
   lesson('n1', 'Notes and examples', [
     notes(WB, 'Effects of poor waste handling', ['Rotting waste causes <b>diseases</b>, flies and bad smells', 'Waste blocks <b>drains</b> and causes flooding', 'Plastics <b>harm animals</b> that eat them or get caught in them', 'Burning waste and chemicals <b>pollute air, water and soil</b>', 'Piles of dry waste can start <b>fires</b>', 'Littered places look <b>dirty</b> and unwelcoming'], 'zuri', 'point'),
     notes(WB, 'Benefits of proper handling', ['A <b>clean, healthy environment</b> for everyone', '<b>Compost</b> makes crops and school gardens grow better', 'Recycling <b>saves resources</b> and money', 'It creates <b>jobs and income</b> in collection and recycling', 'It protects <b>animals, rivers and soil</b>', 'It shows <b>responsibility and care</b> for the community'], 'zuri', 'point')]),
   lesson('n2', 'Be a waste champion', [{'type': 'scenario', 'bg': WB, 'char': 'zuri', 'title': 'Litter at school', 'story': 'You see a classmate drop a sweet wrapper on the ground. What is the best response?', 'choices': [
     {'text': 'Ignore it, it is only one wrapper', 'ok': False, 'feedback': 'Small pieces of litter add up. Speak up politely.'}, {'text': 'Politely remind your classmate and show them where the bin is', 'ok': True, 'feedback': 'Correct! Kind reminders and good example help everyone care for the school.'}, {'text': 'Shout at your classmate in front of everyone', 'ok': False, 'feedback': 'Shouting is disrespectful. Be kind.'}]}]),
   quiz('t4q', [
     mcq(B4, 'Why is proper handling of waste important?', ['It prevents diseases', 'It keeps drains clear', 'It protects animals and soil'], ['It makes more pollution']),
     tf(B4, 'Compost can help school gardens grow better.', True),
     fill(B4, 'Poor waste handling can cause {1} and {2} in the environment.', ['disease', 'pollution'], ['pollution', 'disease', 'happiness', 'rain']),
     mcq(B4, 'Which shows care for the environment?', ['Putting litter in the bin', 'Reusing a bottle'], ['Burning plastic']),
     tf(B4, 'Recycling can create jobs.', True)])]}],

 'game': {'rounds': [
  {'clue': 'Anything we throw away because we no longer need it', 'answer': 'waste'}, {'clue': 'To make less waste in the first place', 'answer': 'reduce'},
  {'clue': 'Turning waste into new products', 'answer': 'recycle'}, {'clue': 'Food and plant waste rotted into manure', 'answer': 'compost'}, {'clue': 'Old phones and batteries are called this kind of waste', 'answer': 'electronic'}]},

 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': [
  mcq(B1, 'Which are types of waste?', ['Plastic', 'Glass', 'Metal'], ['Sunshine'], outcome='a'), tf(B1, 'Old batteries and phones are electronic waste.', True, outcome='a'),
  img(B1, 'Which picture shows glass waste?', [{'label': 'A', 'icon': 'tinCan'}, {'label': 'B', 'icon': 'glassBottle', 'correct': True}, {'label': 'C', 'icon': 'paperWaste'}], outcome='a'), fill(B1, 'Off-cuts and sawdust are {1} waste, and bricks and rubble are {2} waste.', ['wood', 'construction'], ['construction', 'wood', 'glass', 'metal'], outcome='a'),
  mcq(B2, 'Which is a safe way to handle broken glass?', 'Use gloves and a shovel', ['Use bare hands', 'Kick it away'], outcome='b'), tf(B2, 'You should wash your hands after handling waste.', True, outcome='b'),
  tf(B2, 'It is safe to burn plastic and e-waste.', False, outcome='b'), mcq(B2, 'Which can cause fires?', 'Dry waste such as sawdust', ['Wet soil', 'Stones'], outcome='b'),
  mcq(B3, 'Which are methods of disposing of waste?', ['Reduce', 'Reuse', 'Recycle', 'Compost'], ['Dump it in a river'], outcome='c'), mcq(B3, 'Which waste goes in a compost heap?', 'Food peelings and leaves', ['Batteries', 'Glass'], outcome='c'),
  fill(B3, 'The best choices are to {1}, {2} and recycle; burning is the last choice.', ['reduce', 'reuse'], ['reuse', 'reduce', 'hide', 'bury'], outcome='c'), tf(B3, 'Only small amounts of dry waste may be burnt, and never plastic.', True, outcome='c'),
  mcq(B4, 'Why is proper waste handling important?', ['It prevents disease', 'It protects the environment'], ['It makes more litter'], outcome='d'), tf(B4, 'Recycling can create jobs.', True, outcome='d'),
  mcq(B4, 'How can you help keep the school clean?', 'Put litter in the bin and remind others kindly', ['Throw litter on the ground', 'Ignore it'], outcome='d'), tf(B4, 'Poor waste handling can block drains and cause floods.', True, outcome='d')]}
}
write('3-2-waste-materials.json', x, '3.2')
