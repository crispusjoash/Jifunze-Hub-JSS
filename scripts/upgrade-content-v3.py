"""One-off: upgrade module 1.1 content to the richer v3 question types and card icons."""
import json, os
p = os.path.join(os.path.dirname(__file__), '..', 'content', 'grade9', 'pre-technical', '1-1-raised-platforms.json')
m = json.load(open(p, encoding='utf8'))
T = {t['id']: t for t in m['topics']}
def item(tid, iid): return next(i for i in T[tid]['items'] if i['id'] == iid)

# card icons
icons = {'Ladder': 'ladder', 'Step ladder': 'stepLadder', 'Trestle': 'trestle', 'Stand': 'standStool', 'Mobile platform': 'mobileTower', 'Work bench': 'workbench', 'Ramp': 'ramp'}
for c in next(pg for pg in item('t1', 't1b')['pages'] if pg['type'] == 'cards')['cards']: c['icon'] = icons[c['front']]

# topic 1 quiz
item('t1', 't1q')['questions'] = [
  {'topic': 'Types of raised platforms', 'type': 'image', 'q': 'Which of these is a trestle?', 'options': [
    {'label': 'Ramp', 'icon': 'ramp'}, {'label': 'Trestle', 'icon': 'trestle', 'correct': True}, {'label': 'Work bench', 'icon': 'workbench'}, {'label': 'Step ladder', 'icon': 'stepLadder'}], 'right': 'Yes! A trestle holds a board at working height.'},
  {'topic': 'Types of raised platforms', 'type': 'tf', 'q': 'A mobile platform has wheels so it can be moved along a wall.', 'answer': True},
  {'topic': 'Types of raised platforms', 'type': 'fill', 'q': 'Fill the gaps', 'text': 'A {1} helps you wheel a trolley up to a higher floor, and a {2} holds a board at working height.', 'answers': ['ramp', 'trestle'], 'bank': ['trestle', 'ramp', 'ladder', 'bench']}]
# topic 2 quiz
item('t2', 't2q')['questions'] = [
  {'topic': 'Risks of working at height', 'q': 'Which of these are risks in the picture?', 'image': {'bg': 'hazard'}, 'options': [
    {'text': 'Falling and getting injured', 'correct': True}, {'text': 'The ladder slipping on wet ground', 'correct': True}, {'text': 'Tools dropping on people below', 'correct': True}, {'text': 'The platform becoming more comfortable', 'correct': False}]},
  {'topic': 'Risks of working at height', 'type': 'tf', 'q': 'A metal ladder near overhead power lines can cause electric shock.', 'answer': True},
  {'topic': 'Risks of working at height', 'type': 'fill', 'q': 'Fill the gaps', 'text': 'A ladder can {1} on wet ground, and falling tools can hurt people {2}.', 'answers': ['slip', 'below'], 'bank': ['below', 'slip', 'above', 'sing']}]
# topic 3 quiz
item('t3', 't3q')['questions'] = [
  {'topic': 'Working safely', 'q': 'Which behaviours are unsafe when using a ladder?', 'options': [
    {'text': 'Standing on the top step to reach further', 'correct': True}, {'text': 'Leaning far to the side instead of moving the ladder', 'correct': True}, {'text': 'Facing the ladder and holding on with both hands', 'correct': False}, {'text': 'Carrying a heavy box in one hand while climbing', 'correct': True}]},
  {'topic': 'Working safely', 'type': 'image', 'q': 'A common rule says to put the ladder foot 1 metre out for every 4 metres up. Which ladder is at a safe angle?', 'options': [
    {'label': 'A', 'angle': 4}, {'label': 'B', 'angle': 14, 'correct': True}, {'label': 'C', 'angle': 38}], 'right': 'Correct! About 1 in 4 is stable: not too steep, not too flat.'},
  {'topic': 'Working safely', 'type': 'tf', 'q': 'It is fine to use a ladder with a loose rung if you climb carefully.', 'answer': False},
  {'topic': 'Working safely', 'type': 'fill', 'q': 'Fill the gaps', 'text': 'Keep {1} points of contact: two hands and a foot, or two feet and a {2}.', 'answers': ['three', 'hand'], 'bank': ['hand', 'three', 'two', 'knee']}]
# topic 4 quiz
item('t4', 't4q')['questions'] = [
  {'topic': 'Why safety matters', 'type': 'tf', 'q': 'Reporting a broken ladder helps protect other people from getting hurt.', 'answer': True},
  {'topic': 'Why safety matters', 'type': 'image', 'q': 'Which shows care for others when working at height?', 'options': [
    {'label': 'Keep the area below clear', 'icon': 'standStool', 'correct': True}, {'label': 'Leave tools on top', 'icon': 'ladder'}, {'label': 'Work as fast as possible', 'icon': 'mobileTower'}]}]
# assessment: mix of types
A = m['assessment']['questions']
A[0] = {'outcome': 'a', 'type': 'image', 'q': 'Which of these is a step ladder?', 'options': [{'label': 'Ramp', 'icon': 'ramp'}, {'label': 'Step ladder', 'icon': 'stepLadder', 'correct': True}, {'label': 'Work bench', 'icon': 'workbench'}]}
A[4] = {'outcome': 'c', 'type': 'tf', 'q': 'You should inspect a ladder for damage before you climb it.', 'answer': True}
A[6] = {'outcome': 'd', 'type': 'fill', 'q': 'Fill the gaps', 'text': 'Keep tools off the top of a ladder because they can {1} and hurt people {2}.', 'answers': ['fall', 'below'], 'bank': ['below', 'fall', 'fly', 'above']}
json.dump(m, open(p, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('upgraded', len(A), 'assessment questions')
