"""Add Fusion-style 'explore' diagram lessons (play buttons + arrows) to modules 1.1-1.3 and a few matching quiz questions. Idempotent."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def load(f): return json.load(open(os.path.join(D, f), encoding='utf-8'))
def save(f, m): json.dump(m, open(os.path.join(D, f), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
def part(x, y, label, text): return {'x': x, 'y': y, 'label': label, 'text': text}
def explore(i, title, bg, pagetitle, img, parts, hint=None, credit=None):
    pg = {'type': 'explore', 'bg': bg, 'title': pagetitle, 'img': img, 'parts': parts}
    if hint: pg['hint'] = hint
    if credit: pg['credit'] = credit
    return {'id': i, 'type': 'lesson', 'title': title, 'pages': [pg]}
def put(topic, lessons, after=0):
    have = {i['id'] for i in topic['items']}
    for l in lessons:
        if l['id'] not in have: topic['items'].insert(after + 1, l); after += 1
def addq(topic, qs):
    quiz = next(i for i in topic['items'] if i['type'] == 'quiz')
    if not any(q.get('_x') for q in quiz['questions']): quiz['questions'] += qs
    quiz['intro'] = f"Let us check what you learned in this topic. Try the {len(quiz['questions'])} questions that follow."
def mcq(topic, q, right, wrongs): return {'topic': topic, 'q': q, 'options': [{'text': t, 'correct': True} for t in ([right] if isinstance(right, str) else right)] + [{'text': t, 'correct': False} for t in wrongs], '_x': 1}
def tf(topic, q, ans): return {'topic': topic, 'type': 'tf', 'q': q, 'answer': ans, '_x': 1}

# ---------------- 1.1
m = load('1-1-raised-platforms.json'); T = m['topics']
put(T[2], [
    explore('x1', 'Climbing a ladder safely', 'workshop', 'Climbing a ladder safely', {'kind': 'char', 'key': 'ladder-safe'}, [
        part(0.20, 0.07, 'Safety helmet', 'Protects your head from knocks and falling objects.'),
        part(0.62, 0.31, 'Hands on the rails', 'Hold the rails and always keep three points of contact: two hands and one foot, or two feet and one hand.'),
        part(0.28, 0.79, 'Feet on the rungs', 'Wear closed, non-slip shoes. Face the ladder and climb one rung at a time.'),
        part(0.13, 0.44, 'Tool belt', 'Carry tools in a belt or bag so that both hands are free to hold on.'),
        part(0.27, 0.965, 'Ladder feet', 'Stand the ladder on firm, level ground. Non-slip feet stop it sliding.'),
        part(0.58, 0.90, 'Safe angle', 'Put the foot of the ladder about 1 metre out for every 4 metres of height, so it is stable: not too steep and not too flat.')]),
    explore('x2', 'Parts of a mobile raised platform', 'workshop', 'Parts of a mobile raised platform', {'kind': 'icon', 'key': 'mobileTower', 'h': 430}, [
        part(0.50, 0.11, 'Guard rails', 'Stop you from falling off the working platform.'),
        part(0.42, 0.31, 'Platform', 'The working surface. Never overload it and keep it clear of loose tools.'),
        part(0.50, 0.55, 'Diagonal braces', 'Keep the frame rigid so that it does not twist or collapse.'),
        part(0.72, 0.95, 'Wheels', 'Let the platform be moved along a building. Move it only when nobody is on it.'),
        part(0.07, 0.82, 'Wheel locks', 'Lock every wheel (the red levers) before you climb and whenever you work.')])])
addq(T[2], [tf(T[2]['title'], 'The foot of a ladder should be about 1 metre from the wall for every 4 metres of height.', True),
            mcq(T[2]['title'], 'What are the three points of contact when climbing a ladder?', ['Two hands and one foot, or two feet and one hand'], ['Both feet and a knee', 'Two hands and your chin'])])
save('1-1-raised-platforms.json', m)

# ---------------- 1.2
m = load('1-2-hazardous-substances.json'); T = m['topics']
label_html = ('<div class="biglabel"><div class="bl-head">DANGER</div><div class="bl-name">Drain cleaner (caustic soda)</div><div class="bl-sym">{{icon:ghs-acid:62}}{{icon:ghs-exclam:62}}</div>'
              '<div class="bl-h">Causes severe skin burns and eye damage.</div><div class="bl-p">Wear gloves and eye protection. Never mix with other products.</div>'
              '<div class="bl-f">Skin: rinse with plenty of water. Eyes: rinse for several minutes and get medical help.</div><div class="bl-s">Store upright and closed in a cool place, away from children. Dispose of at a collection point.</div>'
              '<div class="bl-sup">Made by Example Chemicals Ltd, Nairobi. Emergency number on the pack.</div></div>')
put(T[2], [explore('x1', 'Parts of a safety label', 'store-room', 'Parts of a safety label', {'html': label_html}, [
    part(0.95, 0.057, 'Signal word', 'DANGER or WARNING shows how serious the hazard is. Danger is the more serious one.'),
    part(0.95, 0.143, 'Product name', 'Tells you exactly what the substance is, so it is not confused with something else.'),
    part(0.95, 0.276, 'Hazard symbols', 'Pictograms show the kind of danger at a glance. Here: corrosive and harmful.'),
    part(0.95, 0.43, 'Hazard statement', 'Says what harm it can do, for example severe skin burns and eye damage.'),
    part(0.95, 0.567, 'Precautions', 'Tell you what to wear and what to avoid, such as gloves, eye protection and never mixing it.'),
    part(0.95, 0.717, 'First aid', 'Says what to do if it gets on your skin or in your eyes.'),
    part(0.95, 0.862, 'Storage and disposal', 'Tells you how to keep it safely and how to throw it away without harming people or the environment.'),
    part(0.95, 0.957, 'Supplier', 'Who made it and how to contact them in an emergency. Check the expiry date too.')],
    hint='Click each play button to see what that part of a label tells you.')])
put(T[3], [
    explore('x1', 'Protective equipment (PPE)', 'store-room', 'Protective equipment (PPE)', {'kind': 'char', 'key': 'baraka-ppe'}, [
        part(0.50, 0.095, 'Safety goggles', 'Protect your eyes from splashes, dust and fumes. Wear them over or instead of glasses.'),
        part(0.50, 0.18, 'Mask', 'Protects your nose and mouth from dust, spray and fumes.'),
        part(0.50, 0.50, 'Apron or overall', 'Protects your skin and clothes from spills and splashes.'),
        part(0.10, 0.50, 'Gloves', 'Protect your hands from burns, cuts and poisons on the skin. Use gloves made for the job.'),
        part(0.72, 0.935, 'Closed safety shoes', 'Protect your feet from spills and from heavy or falling containers. Never wear sandals.')]),
    explore('x2', 'Fire: the extinguisher', 'store-room', 'Parts of a fire extinguisher', {'kind': 'pic', 'key': 'extinguisher-water'}, [
        part(0.66, 0.06, 'Handle and lever', 'Pull out the safety pin, then squeeze the lever to release the water.'),
        part(0.60, 0.17, 'Pressure gauge', 'Check that the needle is in the green zone: it shows the extinguisher is charged.'),
        part(0.28, 0.28, 'Hose', 'Lets you aim from a safe distance. Hold it firmly.'),
        part(0.09, 0.66, 'Nozzle', 'Aim at the base of the fire, not at the flames, and sweep from side to side.'),
        part(0.62, 0.55, 'Cylinder', 'Holds the water. This type is only for fires in wood, paper and cloth.'),
        part(0.62, 0.78, 'Label', 'Always read which fires it can be used on. Never use water on petrol, paraffin or electrical fires; use the type the label names. If the fire is big, raise the alarm and leave.')],
        hint='This is a water extinguisher. Click each play button.', credit='Photo: Bigfootfireman, public domain (Wikimedia Commons)')], after=0)
addq(T[3], [mcq(T[3]['title'], 'Which fires must you NOT put out with water?', ['Petrol or paraffin fires', 'Electrical fires'], ['Paper fires']),
            tf(T[3]['title'], 'When using an extinguisher you should aim at the base of the fire.', True)])
save('1-2-hazardous-substances.json', m)

# ---------------- 1.3
m = load('1-3-self-exploration.json'); T = m['topics']
put(T[0], [explore('x1', 'Know yourself', 'school', 'Know yourself', {'kind': 'char', 'key': 'baraka'}, [
    part(0.52, 0.07, 'Head: interests and ideas', 'What you enjoy learning about and thinking about. Interests point to careers you may enjoy.'),
    part(0.58, 0.30, 'Heart: values', 'What matters to you, such as honesty, respect and care for others. Values guide ethical choices.'),
    part(0.18, 0.51, 'Hands: talents and abilities', 'What you do well and the skills you can build with practice. This is what you nurture.'),
    part(0.50, 0.95, 'Feet: goals', 'The steps you take towards the future you want, such as the subjects and training you will need.')],
    hint='Self-exploration means finding out about yourself. Click each play button.')])
save('1-3-self-exploration.json', m)
for f in ('1-1-raised-platforms.json', '1-2-hazardous-substances.json', '1-3-self-exploration.json'):
    mm = load(f); print(f, sum(len(t['items']) for t in mm['topics']) + 2, 'links;', sum(1 for t in mm['topics'] for i in t['items'] for p in i['pages'] if p['type'] == 'explore') if False else sum(1 for t in mm['topics'] for i in t['items'] if i['type'] == 'lesson' for p in i['pages'] if p['type'] == 'explore'), 'diagram pages')
