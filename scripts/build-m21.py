"""Builds content/grade9/pre-technical/2-1-oblique-projection.json (KICD Grade 9 PTS, sub-strand 2.1) and links it in the curriculum map."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')

def mcq(t, q, right, wrongs, **kw): d = {'topic': t, 'q': q, 'options': [{'text': x, 'correct': True} for x in ([right] if isinstance(right, str) else right)] + [{'text': x, 'correct': False} for x in wrongs]}; d.update(kw); return d
def tf(t, q, a, **kw): d = {'topic': t, 'type': 'tf', 'q': q, 'answer': a}; d.update(kw); return d
def fill(t, text, ans, bank, **kw): d = {'topic': t, 'type': 'fill', 'q': 'Fill the gaps', 'text': text, 'answers': ans, 'bank': bank}; d.update(kw); return d
def img(t, q, opts, **kw): d = {'topic': t, 'type': 'image', 'q': q, 'options': opts}; d.update(kw); return d
def blk(label, correct=False, **b):
    d = {'label': label, 'block': {'proj': 'cabinet', 'angle': 45, 'w': 70, 'h': 54, 'd': 70, **b}}
    if correct: d['correct'] = True
    return d
def quiz(i, qs): return {'id': i, 'type': 'quiz', 'title': 'Quick questions', 'intro': f'Let us check what you learned in this topic. Try the {len(qs)} questions that follow.', 'questions': qs}
def lesson(i, title, pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': pages}
def notes(title, bullets, char='amani', pose='point'): return {'type': 'notes', 'bg': 'workshop', 'char': char, 'pose': pose, 'title': title, 'bullets': bullets}
def part(label, text, **k): return {'label': label, 'text': text, **k}

T1 = 'Explain the characteristics of oblique drawing in technical fields'
T2 = 'Sketch given drawings in oblique projection'
T3 = 'Draw shaped blocks in oblique projection'
T4 = 'Appreciate the application of oblique projection in drawing'

m = {
 'id': 'g9-pts-2-1', 'title': 'Oblique Projection', 'hero': 'zuri', 'draft': True,
 'kiq': ['How are oblique drawings used in technical fields?'],
 'outcomes': [
  {'id': 'a', 'text': 'Explain the characteristics of oblique drawing in technical fields', 'topic': T1},
  {'id': 'b', 'text': 'Sketch given drawings in oblique projection', 'topic': T2},
  {'id': 'c', 'text': 'Draw shaped blocks in oblique projection', 'topic': T3},
  {'id': 'd', 'text': 'Appreciate the application of oblique projection in drawing', 'topic': T4}],
 'glossary': [
  {'term': 'Oblique projection', 'def': 'A drawing method that shows an object in three dimensions: the front face is true shape and size, and the depth is drawn along slanting lines.'},
  {'term': 'Pictorial drawing', 'def': 'A drawing that shows an object as it looks, with length, height and depth.'},
  {'term': 'Front face', 'def': 'The face of the object drawn true shape and true size in an oblique drawing.'},
  {'term': 'Receding lines', 'def': 'Parallel lines, slanted to the horizontal, that show the depth of the object.'},
  {'term': 'Cavalier projection', 'def': 'Oblique projection in which receding lines are drawn full length (1:1).'},
  {'term': 'Cabinet projection', 'def': 'Oblique projection in which receding lines are drawn half length (1:2).'},
  {'term': 'Construction lines', 'def': 'Thin, light lines used to build up a drawing; they are rubbed out or left faint.'},
  {'term': 'Hidden edge', 'def': 'An edge you cannot see from the viewing side, shown as a dashed line.'}],
 'topics': [
  {'id': 't1', 'title': T1, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('What is oblique projection?', ['A way of drawing an object in <b>three dimensions</b>: length, height and depth', 'The <b>front face</b> is drawn true shape and true size, as you see it from the front', 'The <b>depth</b> is drawn along parallel slanting lines', 'It is a <b>pictorial drawing</b>: it shows the object as it looks, not as several flat views', 'It is <b>quick to draw</b>, even without drawing instruments']),
     notes('Characteristics of oblique drawings', ['The <b>front face</b> keeps its true shape; circles on it stay circles', 'The <b>receding lines</b> are parallel to each other', 'Receding lines are usually drawn at <b>30°, 45° or 60°</b> to the horizontal; 45° is the most common', 'Vertical edges stay <b>vertical</b> and horizontal edges stay <b>horizontal</b> on the front face', 'Edges that are parallel on the object stay <b>parallel</b> in the drawing', 'Circles on the side or top look distorted, so put curved features on the <b>front face</b>']),
     notes('Two types: cavalier and cabinet', ['<b>Cavalier:</b> receding lines are drawn <b>full length</b> (1:1). Easy to measure, but the block looks too deep', '<b>Cabinet:</b> receding lines are drawn <b>half length</b> (1:2). It looks more natural', 'Both types keep the <b>front face true shape</b>', 'Cabinet projection is popular for drawing <b>furniture</b> such as cabinets']),
     notes('Lines used in oblique drawings', ['<b>Thick, dark lines</b> show the visible outlines', '<b>Thin, light lines</b> are construction lines used to build the drawing', '<b>Dashed lines</b> show hidden edges', '<b>Thin lines with arrows</b> show dimensions (measurements)'])]),
   lesson('n2', 'Parts of an oblique drawing', [{'type': 'explore', 'bg': 'workshop', 'title': 'Parts of an oblique drawing', 'img': {'block': {'proj': 'cabinet', 'angle': 45, 'w': 230, 'h': 150, 'd': 180}}, 'parts': [
     part('Front face', 'Drawn true shape and true size, exactly as you see it from the front.', at='front'),
     part('Top face', 'Shown by the receding lines. It looks like a slanted surface.', at='top'),
     part('Side face', 'Also shown by the receding lines, so you can see the depth of the block.', at='side'),
     part('Receding lines', 'Parallel lines that show the depth. They are drawn at an angle to the horizontal.', at='receding'),
     part('Angle of receding lines', 'Usually 30°, 45° or 60° to the horizontal. This drawing uses 45°.', at='angle'),
     part('Back edges', 'Parallel and equal to the edges of the front face.', at='back'),
     part('Hidden edge', 'An edge you cannot see is shown as a dashed line, if it is drawn at all.', at='hidden')]}]),
   lesson('n3', 'Try it: cavalier and cabinet', [{'type': 'oblique', 'bg': 'workshop', 'title': 'Try it: cavalier and cabinet'}]),
   lesson('n4', 'Cavalier or cabinet?', [{'type': 'sort', 'bg': 'workshop', 'char': 'zuri', 'prompt': 'Sort each description into cavalier or cabinet projection', 'bins': [{'id': 'cav', 'label': 'Cavalier'}, {'id': 'cab', 'label': 'Cabinet'}], 'items': [
     {'label': 'Receding lines full length', 'icon': 'ladder', 'bin': 'cav'}, {'label': 'Receding lines half length', 'icon': 'ladder', 'bin': 'cab'}, {'label': 'Depth of 80 mm drawn as 80 mm', 'icon': 'ladder', 'bin': 'cav'},
     {'label': 'Depth of 80 mm drawn as 40 mm', 'icon': 'ladder', 'bin': 'cab'}, {'label': 'Looks too deep and stretched', 'icon': 'ladder', 'bin': 'cav'}, {'label': 'Looks more natural', 'icon': 'ladder', 'bin': 'cab'}]}]),
   lesson('n5', 'Match the terms', [{'type': 'match', 'bg': 'workshop', 'char': 'zuri', 'prompt': 'Match each term to its meaning', 'pairs': [
     ['Front face', 'Drawn true shape and true size'], ['Receding lines', 'Parallel lines that show the depth'], ['Cavalier', 'Depth drawn full size'], ['Cabinet', 'Depth drawn half size'], ['Pictorial drawing', 'Shows an object as it looks in 3D']]}]),
   quiz('t1q', [
     mcq(T1, 'Which are characteristics of an oblique drawing?', ['The front face is drawn true shape and size', 'Receding lines are parallel to each other', 'Receding lines are drawn at an angle to the horizontal'], ['Every face is drawn smaller than it is']),
     img(T1, 'Which drawing is in CAVALIER projection (full depth)?', [blk('A', proj='cabinet'), blk('B', True, proj='cavalier')]),
     tf(T1, 'In cabinet projection the receding lines are drawn half length.', True),
     tf(T1, 'In an oblique drawing, circles on the front face become ovals.', False),
     mcq(T1, 'At which angles are receding lines usually drawn?', '30°, 45° or 60°', ['10° or 80°', 'Always 90°']),
     fill(T1, 'The front face of an oblique drawing is true {1}, and the receding lines show the {2}.', ['shape', 'depth'], ['depth', 'shape', 'colour', 'weight']),
     img(T1, 'Which picture shows a drawing where the front face is true shape and depth is shown with slanting lines?', [{'label': 'A', 'block': {'flat': True}}, blk('B', True, proj='cabinet'), {'label': 'C', 'icon': 'ladder'}])])]},

  {'id': 't2', 'title': T2, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('Sketching without instruments', ['Use a <b>pencil</b> on plain or squared paper; squared paper helps keep lines straight', 'Sketch <b>lightly</b> first and darken the final lines last', 'On squared paper a 45° receding line runs along the <b>diagonal</b> of the squares', '<b>Cavalier:</b> count the same number of diagonal squares as the depth', '<b>Cabinet:</b> count <b>half</b> as many diagonal squares as the depth']),
     notes('Steps for sketching an oblique block', ['<b>1.</b> Sketch the front face true shape and size', '<b>2.</b> From the corners, sketch light receding lines at the same angle', '<b>3.</b> Mark the length: full for cavalier, half for cabinet', '<b>4.</b> Join the marks with lines parallel to the front face edges', '<b>5.</b> Darken the visible edges and add dashed hidden edges if needed'])]),
   lesson('n2', 'Sketch a cabinet block', [{'type': 'drawsteps', 'bg': 'workshop', 'title': 'Sketching a cabinet oblique block', 'shape': 'box', 'proj': 'cabinet', 'angle': 45, 'w': 150, 'h': 110, 'd': 120}]),
   lesson('n3', 'Sketch a cavalier block', [{'type': 'drawsteps', 'bg': 'workshop', 'title': 'Sketching a cavalier oblique block', 'shape': 'box', 'proj': 'cavalier', 'angle': 45, 'w': 130, 'h': 90, 'd': 100}]),
   lesson('n4', 'Put the steps in order', [{'type': 'order', 'bg': 'workshop', 'char': 'zuri', 'prompt': 'Put the steps for sketching an oblique block in the correct order', 'items': ['Sketch the front face true shape and size', 'Sketch light receding lines from the corners', 'Mark the length on each receding line', 'Join the marks to draw the back edges', 'Darken the visible edges']}]),
   lesson('n5', 'Mark the corner', [{'type': 'locate', 'bg': 'workshop', 'title': 'Mark the corner', 'rounds': [
     {'proj': 'cabinet', 'angle': 45, 'w': 140, 'h': 100, 'd': 100}, {'proj': 'cavalier', 'angle': 45, 'w': 120, 'h': 90, 'd': 70}, {'proj': 'cabinet', 'angle': 30, 'w': 150, 'h': 90, 'd': 120}, {'proj': 'cavalier', 'angle': 60, 'w': 110, 'h': 100, 'd': 60}]}]),
   quiz('t2q', [
     tf(T2, 'You can sketch an oblique drawing without drawing instruments.', True),
     mcq(T2, 'On squared paper, a 45° receding line runs along:', 'The diagonal of the squares', ['The vertical lines of the grid', 'The horizontal lines of the grid']),
     fill(T2, 'In {1} projection you sketch the receding lines {2} length.', ['cabinet', 'half'], ['half', 'cabinet', 'full', 'cavalier']),
     mcq(T2, 'What do you sketch FIRST in an oblique drawing?', 'The front face', ['The back edges', 'The dashed lines']),
     tf(T2, 'Construction lines should be drawn dark and thick.', False),
     img(T2, 'Which drawing shows the receding lines at the correct HALF length for cabinet projection (real depth 70)?', [blk('A', proj='cavalier'), blk('B', True, proj='cabinet'), blk('C', proj='cabinet', d=20)]),
     mcq(T2, 'A block has a real depth of 80 mm. In cabinet projection the receding line is:', '40 mm', ['80 mm', '160 mm'])])]},

  {'id': 't3', 'title': T3, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('Instruments for oblique drawing', ['<b>Pencil:</b> a harder pencil for light construction lines, a softer one for the final lines', '<b>Ruler:</b> to measure and draw straight lines', '<b>45° set square:</b> to draw receding lines at 45° and vertical lines', '<b>Protractor:</b> to mark other angles such as 30° and 60°', '<b>Compass:</b> to draw circles and arcs on the front face', '<b>Eraser:</b> to rub out construction lines; look after all instruments']),
     notes('Steps for drawing a shaped block (cabinet)', ['<b>1.</b> Study the block and choose the <b>front face</b> with the most detail', '<b>2.</b> Draw the front face true size with a ruler and set square', '<b>3.</b> Draw light receding lines at 45° from the visible corners', '<b>4.</b> Measure <b>half the depth</b> along each line and mark it', '<b>5.</b> Join the marks to draw the back edges', '<b>6.</b> Darken the visible edges and show hidden edges as dashes'])]),
   lesson('n2', 'Your geometrical set', [{'type': 'explore', 'bg': 'workshop', 'title': 'Your geometrical set', 'img': {'geoset': True}, 'parts': [
     part('Ruler', 'Measures lengths and draws straight lines.', at='ruler'), part('45° set square', 'Draws receding lines at 45° and vertical lines.', at='sq45'),
     part('30°–60° set square', 'Draws lines at 30° and 60° for other oblique angles.', at='sq3060'), part('Protractor', 'Measures and marks angles.', at='protractor'),
     part('Compass', 'Draws circles and arcs on the front face.', at='compass'), part('Pencil', 'Use a harder pencil for light construction lines and a softer one for the final dark lines.', at='pencil'),
     part('Eraser', 'Rubs out construction lines. Take care not to smudge the drawing.', at='eraser')]}]),
   lesson('n3', 'Draw an L-shaped block', [{'type': 'drawsteps', 'bg': 'workshop', 'title': 'Drawing an L-shaped block (cabinet)', 'shape': 'L', 'proj': 'cabinet', 'angle': 45, 'w': 170, 'h': 130, 'd': 120,
     'captions': ['Draw the front face of the L-shaped block true shape and true size, using a ruler and a set square.', 'From each corner of the L that has a face behind it, draw a thin line at 45° with the 45° set square.', 'Measure half the depth (60 mm) along each line and mark it with a short tick.', 'Join the marks with lines parallel to the edges of the front face to draw the back edges of the L.', 'Darken the visible edges firmly and rub out the construction lines.', 'Finished: the L-shaped block in cabinet projection at 45°. The front face keeps its true shape.']}]),
   lesson('n4', 'Draw a block at 30°', [{'type': 'drawsteps', 'bg': 'workshop', 'title': 'A cabinet block at 30°', 'shape': 'box', 'proj': 'cabinet', 'angle': 30, 'w': 160, 'h': 100, 'd': 120}]),
   lesson('n5', 'Choose the instrument', [{'type': 'match', 'bg': 'workshop', 'char': 'zuri', 'prompt': 'Match each instrument to its job', 'pairs': [['Ruler', 'Measures lengths and draws straight lines'], ['45° set square', 'Draws receding lines at 45°'], ['Protractor', 'Measures and marks angles'], ['Compass', 'Draws circles and arcs'], ['Eraser', 'Rubs out construction lines']]}]),
   lesson('n6', 'Mark the corner of the block', [{'type': 'locate', 'bg': 'workshop', 'title': 'Mark the corner', 'rounds': [
     {'proj': 'cabinet', 'angle': 45, 'w': 160, 'h': 110, 'd': 120}, {'proj': 'cabinet', 'angle': 30, 'w': 130, 'h': 100, 'd': 140}, {'proj': 'cabinet', 'angle': 45, 'w': 110, 'h': 80, 'd': 90}, {'proj': 'cabinet', 'angle': 60, 'w': 120, 'h': 90, 'd': 100}]}]),
   lesson('n7', 'Which instrument?', [{'type': 'scenario', 'bg': 'workshop', 'char': 'zuri', 'title': 'Choose the instrument', 'story': 'Njoki has drawn the front face of a block. She now needs to draw the receding lines at exactly 45°. Which instrument should she use?', 'choices': [
     {'text': 'A compass', 'ok': False, 'feedback': 'A compass draws circles and arcs, not straight lines at an angle.'}, {'text': 'A 45° set square', 'ok': True, 'feedback': 'Correct! Slide the 45° set square along the ruler to draw the receding lines.'}, {'text': 'An eraser', 'ok': False, 'feedback': 'An eraser rubs out lines. It cannot draw them.'}]}]),
   quiz('t3q', [
     mcq(T3, 'Which instrument draws receding lines at 45°?', '45° set square', ['Compass', 'Eraser']),
     mcq(T3, 'Which instruments are in a geometrical set used for oblique drawing?', ['Ruler', 'Set square', 'Protractor', 'Compass'], ['Hammer']),
     tf(T3, 'In cabinet projection you measure half the depth along each receding line.', True),
     fill(T3, 'First draw the {1} face true size, then draw light {2} lines at 45°.', ['front', 'receding'], ['receding', 'front', 'hidden', 'curved']),
     mcq(T3, 'A block has a real depth of 120 mm. In cabinet projection each receding line is drawn:', '60 mm long', ['120 mm long', '240 mm long']),
     tf(T3, 'You should look after drawing instruments and keep them clean.', True),
     mcq(T3, 'Which is the correct order for drawing a shaped block?', 'Front face, receding lines, mark half depth, join marks, darken', ['Darken edges, front face, receding lines, join marks', 'Mark half depth, front face, darken, receding lines'])])]},

  {'id': 't4', 'title': T4, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('Where oblique drawings are used', ['<b>Furniture design:</b> cabinets, wardrobes and shelves', '<b>Packaging:</b> boxes and cartons', '<b>Instructions:</b> assembly leaflets for flat-pack items', '<b>Workshops:</b> quick sketches for woodwork and metalwork jobs', '<b>Building and design:</b> quick pictorial sketches of ideas', '<b>Manuals and textbooks:</b> clear diagrams of objects']),
     notes('Why oblique drawings are useful', ['They are <b>quick and easy</b> to draw by hand', 'The <b>front face is true shape</b>, so details on it are accurate and easy to measure', 'They show the object in <b>3D</b>, so non-technical people understand them', 'Limits: they are <b>less realistic</b> than perspective drawings, and circles on the side faces look distorted'])]),
   lesson('n2', 'Oblique drawings around us', [{'type': 'explore', 'bg': 'workshop', 'title': 'Oblique drawings in use', 'hint': 'Click each play button to see where oblique drawings are used.', 'img': {'gallery': True}, 'parts': [
     part('Kitchen cabinet', 'Furniture makers use cabinet projection to show clients how a cabinet will look, with the doors true shape on the front face.', at='g0'),
     part('Wardrobe', 'A quick oblique sketch shows the height, width and depth of a wardrobe before it is built.', at='g1'),
     part('Packing carton', 'Packaging designers draw cartons in oblique projection to show their shape and size.', at='g2'),
     part('Bookshelf', 'Shelves and storage units are easy to draw in oblique projection because the front is true shape.', at='g3')]}]),
   lesson('k1', 'Key question: how are oblique drawings used?', [notes('Key inquiry question: How are oblique drawings used in technical fields?', ['To show <b>furniture, boxes and structures</b> in three dimensions before they are made', 'To make <b>quick pictorial sketches</b> in workshops, without instruments if needed', 'To give <b>clear assembly and packaging instructions</b>', 'To keep the <b>front face true</b>, so measurements and details on it are accurate', 'To communicate an idea so that <b>other people understand</b> the shape and size of an object'])]),
   lesson('n3', 'Which drawing would you use?', [{'type': 'scenario', 'bg': 'workshop', 'char': 'zuri', 'title': 'Choose the drawing', 'story': 'A carpenter wants to show a client a quick picture of a wardrobe that shows its height, width and depth. Which drawing should he sketch?', 'choices': [
     {'text': 'A cabinet oblique sketch', 'ok': True, 'feedback': 'Correct! It is quick, shows three dimensions and keeps the front true shape.'}, {'text': 'A flat list of words', 'ok': False, 'feedback': 'Words alone do not show the shape of the wardrobe.'}, {'text': 'A drawing of only the top', 'ok': False, 'feedback': 'The top alone does not show the height or the front.'}]}]),
   quiz('t4q', [
     mcq(T4, 'How are oblique drawings used in technical fields?', ['To show furniture and boxes in 3D', 'To make quick pictorial sketches', 'To give assembly instructions'], ['To replace all other drawings']),
     mcq(T4, 'Where might you see oblique drawings?', ['Furniture designs', 'Packaging', 'Assembly leaflets'], ['Only in photographs']),
     tf(T4, 'Oblique drawings are quick to draw because the front face is true shape.', True),
     tf(T4, 'Oblique drawings are always more realistic than photographs.', False),
     fill(T4, 'Oblique drawings are useful because they are {1} to draw and show the object in {2} dimensions.', ['quick', 'three'], ['three', 'quick', 'slow', 'two']),
     mcq(T4, 'Which is a limit of oblique drawing?', 'Circles on the side faces look distorted', ['It can only show flat objects', 'It cannot show depth'])])]}],

 'game': {'rounds': [
  {'clue': 'A drawing method showing length, height and depth, with a true-shape front face', 'answer': 'oblique'},
  {'clue': 'Oblique projection with receding lines drawn full length', 'answer': 'cavalier'},
  {'clue': 'Oblique projection with receding lines drawn half length', 'answer': 'cabinet'},
  {'clue': 'Lines that show the depth in an oblique drawing', 'answer': 'receding'},
  {'clue': 'A drawing that shows an object as it looks in three dimensions', 'answer': 'pictorial'}]},

 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': [
  mcq(T1, 'Which are characteristics of an oblique drawing?', ['The front face is true shape and size', 'Receding lines are parallel'], ['All edges are drawn at random angles'], outcome='a'),
  tf(T1, 'Cavalier projection draws the receding lines full length.', True, outcome='a'),
  img(T1, 'Which drawing is in CABINET projection (half depth)?', [blk('A', proj='cavalier'), blk('B', True, proj='cabinet')], outcome='a'),
  mcq(T1, 'The usual angles for receding lines are:', '30°, 45° or 60°', ['5° or 85°', 'Always 0°'], outcome='a'),
  mcq(T2, 'What do you sketch first in an oblique drawing?', 'The front face', ['The back edges', 'The dimension lines'], outcome='b'),
  tf(T2, 'Oblique drawings can be sketched freehand on squared paper.', True, outcome='b'),
  fill(T2, 'In cabinet projection a depth of 60 mm is drawn as {1} mm.', ['30'], ['30', '60', '120', '15'], outcome='b'),
  tf(T2, 'Construction lines are drawn thin and light.', True, outcome='b'),
  mcq(T3, 'Which instrument draws 45° receding lines?', '45° set square', ['Compass', 'Eraser'], outcome='c'),
  mcq(T3, 'A block has a real depth of 100 mm. In cabinet projection each receding line is:', '50 mm', ['100 mm', '200 mm'], outcome='c'),
  fill(T3, 'To draw a shaped block, draw the {1} face first, then the {2} lines.', ['front', 'receding'], ['receding', 'front', 'hidden', 'curved'], outcome='c'),
  tf(T3, 'Visible edges are darkened at the end.', True, outcome='c'),
  mcq(T4, 'Where are oblique drawings used?', ['Furniture design', 'Packaging', 'Assembly instructions'], ['Nowhere in technical work'], outcome='d'),
  tf(T4, 'Oblique drawings help other people understand the shape of an object.', True, outcome='d'),
  mcq(T4, 'Why are oblique drawings quick to draw?', 'The front face is true shape and can be sketched by hand', ['They need a computer', 'They show no depth'], outcome='d'),
  tf(T4, 'Oblique drawings are used only by artists.', False, outcome='d')]}
}
def merge(topic, ids, newid, title):
    its = {i['id']: i for i in topic['items']}; first = topic['items'].index(its[ids[0]])
    pages = [pg for i in ids for pg in its[i]['pages']]
    topic['items'] = [it for it in topic['items'] if it['id'] not in ids]; topic['items'].insert(first, lesson(newid, title, pages))
T = {t['id']: t for t in m['topics']}
merge(T['t1'], ['n4', 'n5'], 'n4', 'Sort and match')
merge(T['t2'], ['n2', 'n3'], 'n2', 'Watch it being drawn'); merge(T['t2'], ['n4', 'n5'], 'n4', 'Put in order and mark the corner')
merge(T['t3'], ['n3', 'n4'], 'n3', 'Watch it being drawn'); merge(T['t3'], ['n5', 'n6', 'n7'], 'n5', 'Instruments and practice')
json.dump(m, open(os.path.join(D, '2-1-oblique-projection.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
mp = os.path.join(D, 'curriculum-map.json'); d = json.load(open(mp, encoding='utf-8'))
for s in d['strands']:
    for x in s['subStrands']:
        if x['id'] == '2.1': x['file'] = '2-1-oblique-projection.json'; x['status'] = 'drafted'
json.dump(d, open(mp, 'w', encoding='utf-8'), indent=2)
print('module 2.1 written:', sum(len(t['items']) for t in m['topics']) + 2, 'map links;', {t['title'][:30]: sum(len(i['questions']) for i in t['items'] if i['type'] == 'quiz') for t in m['topics']}, 'assessment', len(m['assessment']['questions']))
