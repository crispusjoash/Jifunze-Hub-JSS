"""Strengthen modules 1.1-1.3 against the KICD outcomes:
 - every specific learning outcome gets full notes (the knowledge a learner needs),
 - each KICD key inquiry question is answered explicitly in the notes of the last topic,
 - each topic quiz and the module assessment test every part of the outcomes (assessment questions are tagged by outcome).
Idempotent (new lesson ids are skipped if present; added questions carry a marker)."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def load(f): return json.load(open(os.path.join(D, f), encoding='utf-8'))
def save(f, m): json.dump(m, open(os.path.join(D, f), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

def mcq(topic, q, right, wrongs, **kw):
    d = {'topic': topic, 'q': q, 'options': [{'text': t, 'correct': True} for t in ([right] if isinstance(right, str) else right)] + [{'text': t, 'correct': False} for t in wrongs], '_new': 1}; d.update(kw); return d
def tf(topic, q, ans, **kw): d = {'topic': topic, 'type': 'tf', 'q': q, 'answer': ans, '_new': 1}; d.update(kw); return d
def fill(topic, text, answers, bank, **kw): d = {'topic': topic, 'type': 'fill', 'q': 'Fill the gaps', 'text': text, 'answers': answers, 'bank': bank, '_new': 1}; d.update(kw); return d
def img(topic, q, opts, **kw): d = {'topic': topic, 'type': 'image', 'q': q, 'options': opts, '_new': 1}; d.update(kw); return d
def notes(bg, char, title, bullets, pose='point'): return {'type': 'notes', 'bg': bg, 'char': char, 'pose': pose, 'title': title, 'bullets': bullets}
def lesson(i, title, pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': pages}

def add_lessons(topic, lessons):
    have = {i['id'] for i in topic['items']}; qi = next(k for k, i in enumerate(topic['items']) if i['type'] == 'quiz')
    for l in lessons:
        if l['id'] not in have: topic['items'].insert(qi, l); qi += 1
def add_questions(topic, qs):
    quiz = next(i for i in topic['items'] if i['type'] == 'quiz')
    if not any(q.get('_new') for q in quiz['questions']): quiz['questions'] += qs
    quiz['intro'] = f"Let us check what you learned in this topic. Try the {len(quiz['questions'])} questions that follow."
def add_assessment(m, qs):
    A = m['assessment']['questions']
    if not any(q.get('_new') for q in A): A += qs

# ======================================================= 1.1 Safety on Raised Platforms
m = load('1-1-raised-platforms.json'); T = m['topics']; bgw, am = 'workshop', 'amani'
t1, t2, t3, t4 = [t['title'] for t in T]
add_lessons(T[0], [lesson('t1x', 'Uses of raised platforms', [notes(bgw, am, 'Raised platforms and what we use them for', [
    '<b>Ladders</b> reach high walls, roofs and tall shelves', '<b>Step ladders</b> stand on their own for ceilings, shelves and light fittings', '<b>Trestles</b> hold a plank or board to make a work or walking platform',
    '<b>Stands</b> lift you or your equipment to a comfortable working height', '<b>Mobile raised platforms</b> have wheels so they can be moved along a building', '<b>Work benches</b> hold the job at a comfortable height for making and repairing', '<b>Ramps</b> are slopes for moving people or loads to a higher level'])])])
add_questions(T[0], [
    img(t1, 'Which picture shows a work bench?', [{'label': 'A', 'icon': 'ramp'}, {'label': 'B', 'icon': 'workbench', 'correct': True}, {'label': 'C', 'icon': 'standStool'}]),
    mcq(t1, 'Which of these are raised platforms used in everyday life?', ['A step ladder', 'A work bench', 'A mobile platform'], ['A floor mat']),
    tf(t1, 'A ramp is a raised platform used to move people or loads to a higher level.', True),
    fill(t1, 'A {1} ladder stands on its own, and a {2} platform has wheels.', ['step', 'mobile'], ['mobile', 'step', 'wooden', 'tiny'])])
add_lessons(T[1], [lesson('t2x', 'Risks in detail', [notes(bgw, am, 'Risks of working on raised platforms', [
    '<b>Falls from height</b> can cause broken bones, head injuries and even death', 'A ladder can <b>slip, tip or slide</b> on wet, soft or uneven ground', 'A weak, damaged or <b>overloaded</b> platform can collapse',
    '<b>Falling tools and materials</b> can hurt people working or walking below', 'Metal ladders near <b>power lines</b> can cause electric shock', 'Strong <b>wind, rain and poor lighting</b> make a fall more likely', 'Tiredness, hurry and <b>careless behaviour</b> cause many accidents'])])])
add_questions(T[1], [
    mcq(t2, 'Which of these can cause a fall from a raised platform?', ['Wet, slippery rungs', 'Overloading the platform', 'Working in strong wind'], ['Wearing the correct protective equipment']),
    tf(t2, 'Overloading a platform can make it collapse.', True),
    tf(t2, 'Using a metal ladder near power lines is safe.', False),
    fill(t2, 'The main risk of working at height is a {1}, and dropped tools can hurt people {2}.', ['fall', 'below'], ['below', 'fall', 'above', 'nap'])])
add_lessons(T[2], [
    lesson('t3x', 'Safety on other platforms', [notes(bgw, am, 'Staying safe on each platform', [
        '<b>Step ladders:</b> open fully, lock the braces and never stand on the top step', '<b>Trestles:</b> set on level ground, lock the braces and do not overload the plank', '<b>Mobile platforms:</b> lock the wheels when working and never move it with anyone on it',
        '<b>Work benches:</b> keep them tidy, secure the job and do not stand on them', '<b>Ramps:</b> check for a non-slip surface and a safe slope, and keep the way clear', '<b>Stands:</b> use only a stable stand and never stack things to make a step'])]),
    lesson('t3y', 'Protective equipment', [notes(bgw, am, 'Personal protective equipment (PPE) for working at height', [
        'A <b>safety helmet</b> protects the head from falls and falling objects', '<b>Closed, non-slip shoes</b> grip the rungs and protect the feet', '<b>Gloves</b> improve grip and protect the hands', 'A <b>safety harness</b> is used for work high above the ground',
        'Keep tools in a <b>belt or bag</b> so your hands are free', 'Tie back long hair and avoid loose clothes that can catch'])]),
    lesson('t3z', 'Match the platform to its rule', [{'type': 'match', 'bg': bgw, 'char': am, 'prompt': 'Match each platform to its safety rule', 'pairs': [
        ['Trestle', 'Set on level ground and lock the braces'], ['Mobile platform', 'Lock the wheels; never move it with someone on it'], ['Ramp', 'Check the surface is non-slip and the slope is safe'], ['Step ladder', 'Open it fully and never stand on the top step'], ['Work bench', 'Keep it tidy and secure the job']]}]),
    lesson('t3s', 'Role-play: what would you do?', [{'type': 'scenario', 'bg': bgw, 'char': am, 'title': 'Practise safety', 'story': 'A classmate asks you to hold a ladder while he climbs to fix a notice. The floor is wet and the ladder is leaning at a steep angle. What should you do?', 'choices': [
        {'text': 'Hold the ladder and let him climb anyway', 'ok': False, 'feedback': 'No. A wet floor and a steep ladder are hazards. Holding it does not make it safe.'},
        {'text': 'Dry the floor, set the ladder at a safe angle, then hold it and watch out for him', 'ok': True, 'feedback': 'Correct! Remove the hazards first, then work safely with a helper.'},
        {'text': 'Walk away and say nothing', 'ok': False, 'feedback': 'Not helpful. Warn your classmate and help make the work safe.'}]}])])
add_questions(T[2], [
    mcq(t3, 'What must you do before working on a mobile raised platform?', 'Lock the wheels', ['Remove the guard rails', 'Add extra weight to the platform']),
    mcq(t3, 'Which PPE protects your head when working at height?', 'A safety helmet', ['A scarf', 'Sunglasses']),
    tf(t3, 'Closed, non-slip shoes should be worn when working on a ladder.', True),
    fill(t3, 'Keep {1} points of contact and carry tools in a {2}.', ['three', 'belt'], ['belt', 'three', 'pocket full', 'fist'])])
add_lessons(T[3], [lesson('t4x', 'Key question: why safety matters', [notes(bgw, am, 'Key inquiry question: What is the importance of observing safety when working on raised platforms?', [
    'It <b>prevents falls, injuries and deaths</b>', 'It <b>protects other people</b> from falling tools and materials', 'It <b>prevents damage</b> to tools, buildings and property, and saves time and money', 'It builds <b>responsibility</b> and good work habits',
    'It helps you and others work <b>confidently</b>', 'Many workplaces and laws <b>require</b> safe working practices'])])])
add_questions(T[3], [
    mcq(t4, 'What is the importance of observing safety when working on raised platforms?', ['It prevents falls and injuries', 'It protects people below from falling objects', 'It prevents damage to property'], ['It only makes the job slower']),
    tf(t4, 'Observing safety shows responsibility for yourself and others.', True),
    fill(t4, 'Observing safety {1} accidents and can save {2}.', ['prevents', 'lives'], ['prevents', 'lives', 'causes', 'time'])])
add_assessment(m, [
    mcq(t1, 'Which of these are raised platforms?', ['Ladder', 'Trestle', 'Ramp'], ['Notebook'], outcome='a'),
    img(t1, 'Which picture shows a trestle?', [{'label': 'A', 'icon': 'trestle', 'correct': True}, {'label': 'B', 'icon': 'ramp'}, {'label': 'C', 'icon': 'workbench'}], outcome='a'),
    mcq(t2, 'Which are risks of working on raised platforms?', ['Falling', 'Falling tools', 'Electric shock near power lines'], ['Getting a nice view'], outcome='b'),
    tf(t2, 'An overloaded platform may collapse.', True, outcome='b'),
    mcq(t3, 'Which is a safe way to use a ladder?', 'Keep three points of contact', ['Stand on the top step', 'Lean far to the side'], outcome='c'),
    tf(t3, 'A mobile platform should be moved only when nobody is on it.', True, outcome='c'),
    mcq(t4, 'Why is observing safety on raised platforms important?', ['It prevents injuries', 'It protects others'], ['It does not matter'], outcome='d'),
    tf(t4, 'Safe working shows responsibility.', True, outcome='d')])
save('1-1-raised-platforms.json', m)

# ======================================================= 1.2 Handling Hazardous Substances
m = load('1-2-hazardous-substances.json'); T = m['topics']; bgs = 'store-room'
h1, h2, h3, h4, h5 = [t['title'] for t in T]
add_lessons(T[0], [lesson('t1x', 'Where we find them', [notes(bgs, am, 'Hazardous substances in our environment', [
    '<b>At home:</b> bleach, drain cleaners, paraffin and cooking gas', '<b>At school:</b> laboratory chemicals and fuel for burners', '<b>On the farm:</b> pesticides, weed killers, rat poison and fuel',
    '<b>In workshops and garages:</b> petrol, battery acid, paint thinners and used oil', '<b>In waste:</b> old batteries, empty chemical containers and used oil', 'A substance is hazardous when it can <b>harm people, animals or the environment</b>'])])])
add_questions(T[0], [
    mcq(h1, 'Where can hazardous substances be found?', ['At home', 'In a school laboratory', 'On a farm', 'In a garage or workshop'], ['Nowhere in the environment']),
    tf(h1, 'Old batteries and empty chemical containers can be hazardous waste.', True),
    tf(h1, 'Only factories use hazardous substances.', False)])
add_lessons(T[1], [lesson('t2x', 'The three main groups', [notes(bgs, am, 'Poisonous, flammable and corrosive substances', [
    '<b>Poisonous</b> substances can make you ill or kill you if swallowed, breathed in or absorbed through the skin, for example pesticides and rat poison', '<b>Flammable</b> substances catch fire easily, for example petrol, paraffin, cooking gas and methylated spirit',
    '<b>Corrosive</b> substances burn skin and eyes and eat away materials such as metal, for example battery acid, caustic soda and strong bleach', 'A substance can belong to <b>more than one group</b>', 'Group them by the <b>main hazard</b> shown on the label'])])])
add_questions(T[1], [
    img(h2, 'Which symbol means CORROSIVE?', [{'label': 'A', 'icon': 'ghs-acid', 'correct': True}, {'label': 'B', 'icon': 'ghs-skull'}, {'label': 'C', 'icon': 'ghs-flame'}]),
    mcq(h2, 'Which of these are flammable?', ['Petrol', 'Paraffin', 'Cooking gas'], ['Water']),
    tf(h2, 'A substance can be dangerous in more than one way.', True)])
add_lessons(T[2], [
    lesson('t3x', 'Reading the conditions for use', [notes(bgs, am, 'Reading and interpreting a label', [
        'The <b>name and contents</b> tell you what the substance is', 'The <b>hazard symbol</b> shows the kind of danger', 'A <b>signal word</b> such as Danger or Warning shows how serious it is', 'The <b>precautions</b> tell you what PPE to wear and what to avoid',
        '<b>First aid</b> and <b>emergency</b> advice tell you what to do after an accident', '<b>Storage, disposal and expiry date</b> tell you how to keep and get rid of it', 'Manuals and safety sheets give <b>more detail</b> for workplaces'])]),
    lesson('t3y', 'Key question 1: why labelled?', [notes(bgs, am, 'Key inquiry question: Why are hazardous substances labelled?', [
        'To <b>warn</b> people of the hazard', 'To tell users <b>how to use</b> the substance safely and what to wear', 'To give <b>first-aid and emergency</b> instructions', 'To explain <b>how to store and dispose</b> of it', 'To <b>identify the contents</b> so nobody uses or mixes it by mistake', 'Because safety rules and laws <b>require</b> it'])])])
add_questions(T[2], [
    mcq(h3, 'Why are hazardous substances labelled?', ['To warn people of the hazard', 'To show how to use them safely', 'To give first-aid instructions'], ['To make the bottle look nice']),
    tf(h3, 'A label tells you how to store and dispose of a substance.', True),
    fill(h3, 'A {1} word such as Danger or Warning shows how serious the {2} is.', ['signal', 'hazard'], ['signal', 'hazard', 'secret', 'colour']),
    tf(h3, 'You only need to read the label if you are not in a hurry.', False)])
add_lessons(T[3], [
    lesson('t4x', 'Storage and disposal', [notes(bgs, am, 'Storing and disposing of hazardous substances', [
        'Keep substances in their <b>original labelled containers</b>, never in drink bottles', 'Store them in a <b>cool, airy place</b> away from heat, flames and sunlight', 'Keep them <b>out of reach of children</b> and animals',
        'Store <b>different groups apart</b>, for example flammables away from acids', '<b>Never pour</b> hazardous waste down drains or on the ground', 'Take waste to a <b>proper disposal point</b> and follow the label'])]),
    lesson('t4y', 'First aid and emergencies', [notes(bgs, am, 'What to do after an accident', [
        '<b>In the eyes:</b> rinse with plenty of clean running water for several minutes and get help', '<b>On the skin:</b> remove contaminated clothing and rinse well with water', '<b>Swallowed:</b> do not make the person vomit unless the label says so; get medical help quickly',
        '<b>Breathed in:</b> move to fresh air', '<b>Fire:</b> raise the alarm, leave the area and call for help', '<b>Always</b> tell an adult and show them the label'])]),
    lesson('t4z', 'Key question 2: how handled?', [notes(bgs, am, 'Key inquiry question: How are hazardous substances handled?', [
        '<b>Read the label</b> and instructions first', 'Wear the right <b>PPE</b>: gloves, goggles, mask, apron and closed shoes', 'Work in a <b>well-ventilated</b> place away from flames', '<b>Never mix</b> chemicals or taste, smell or play with them',
        'Use the <b>original container</b>; label anything you pour out', '<b>Store</b> safely, <b>dispose</b> correctly and <b>wash your hands</b> afterwards', 'Know the <b>first-aid</b> steps and tell an adult if there is an accident'])]),
    lesson('t4s', 'Practise safe handling', [{'type': 'scenario', 'bg': bgs, 'char': am, 'title': 'Unlabelled bottle', 'story': 'While tidying the school store you find an unlabelled bottle of clear liquid. What should you do?', 'choices': [
        {'text': 'Smell it to find out what it is', 'ok': False, 'feedback': 'Never smell or taste an unknown substance. Fumes can harm you.'},
        {'text': 'Do not touch it; tell the teacher so it can be handled and disposed of safely', 'ok': True, 'feedback': 'Correct! Treat unknown substances as hazardous and ask for help.'},
        {'text': 'Pour it down the drain', 'ok': False, 'feedback': 'No. Pouring unknown chemicals away can harm people and the environment.'}]}])])
add_questions(T[3], [
    mcq(h4, 'What should you do first if bleach splashes into your eyes?', 'Rinse with plenty of clean water and get help', ['Rub your eyes', 'Wait and see']),
    tf(h4, 'Different chemicals can be mixed safely to make a stronger cleaner.', False),
    mcq(h4, 'Where should flammable substances be stored?', 'In a cool, airy place away from flames', ['Next to the cooking stove', 'In direct sun']),
    mcq(h4, 'How are hazardous substances handled safely?', ['Read the label first', 'Wear the correct PPE', 'Keep them in original containers'], ['Taste a little to check it'])])
add_lessons(T[4], [lesson('t5x', 'Looking after people and the environment', [notes(bgs, am, 'Why careful handling matters', [
    'Accidents can cause <b>burns, fires, poisoning and death</b>', 'Substances left in the wrong place can <b>harm children and animals</b>', 'Wrong disposal can <b>pollute soil, water and air</b>', 'Safe habits show <b>responsibility and care for others</b>', 'Following the rules <b>protects you, your community and the environment</b>'])])])
add_questions(T[4], [
    mcq(h5, 'Why is careful handling of hazardous substances important?', ['It prevents burns, fires and poisoning', 'It protects the environment'], ['It is not important']),
    fill(h5, 'Wrong disposal can {1} soil and water, so we must dispose of waste {2}.', ['pollute', 'properly'], ['pollute', 'properly', 'clean', 'carelessly'])])
add_assessment(m, [
    mcq(h1, 'Which of these are hazardous substances?', ['Petrol', 'Pesticide', 'Battery acid'], ['Clean water'], outcome='a'),
    tf(h1, 'Hazardous substances can be found on farms and in homes.', True, outcome='a'),
    mcq(h2, 'Which group does petrol belong to?', 'Flammable', ['Edible', 'Harmless'], outcome='b'),
    img(h2, 'Which symbol means FLAMMABLE?', [{'label': 'A', 'icon': 'ghs-skull'}, {'label': 'B', 'icon': 'ghs-acid'}, {'label': 'C', 'icon': 'ghs-flame', 'correct': True}], outcome='b'),
    mcq(h3, 'Why are hazardous substances labelled?', ['To warn of the hazard', 'To give first-aid advice', 'To tell how to store and dispose of them'], ['To decorate the container'], outcome='c'),
    fill(h3, 'The label gives the hazard {1} and the {2} you must take.', ['symbol', 'precautions'], ['precautions', 'symbol', 'price', 'colour'], outcome='c'),
    mcq(h4, 'How are hazardous substances handled safely?', ['Read the label', 'Wear PPE', 'Never mix chemicals'], ['Store them in drink bottles'], outcome='d'),
    tf(h4, 'After an eye splash you should rinse with plenty of clean water.', True, outcome='d'),
    tf(h5, 'Correct disposal protects the environment.', True, outcome='e'),
    mcq(h5, 'Why does safe handling matter?', ['It protects people', 'It protects animals and the environment'], ['It does not matter'], outcome='e')])
save('1-2-hazardous-substances.json', m)

# ======================================================= 1.3 Self-Exploration and Career Development
m = load('1-3-self-exploration.json'); T = m['topics']; bgc = 'school'
c1, c2, c3, c4 = [t['title'] for t in T]
add_lessons(T[0], [
    lesson('t1x', 'Showing your talents', [notes(bgc, am, 'Displaying talents and abilities', [
        '<b>Clubs and societies</b> such as drama, music, science, debating and sports', '<b>School talent shows</b>, concerts, matches and exhibitions', '<b>Competitions</b> at school, county and national level',
        '<b>Community events</b> and school open days', 'Displaying your talent gives you <b>feedback and confidence</b>', 'Working with others builds <b>cooperation</b> and shows respect for different talents'])]),
    lesson('t1y', 'Key question 1: nurturing talents', [notes(bgc, am, 'Key inquiry question: How are talents and abilities nurtured?', [
        '<b>Practise</b> regularly and set small goals', '<b>Join clubs and societies</b> and take part in school activities', '<b>Learn from mentors</b>, teachers and resource persons', 'Welcome <b>feedback</b> and learn from mistakes',
        '<b>Display</b> your talents at shows and competitions', 'Keep up your <b>studies, health and rest</b>', 'Be <b>patient and positive</b>: talents grow over time'])])])
add_questions(T[0], [
    mcq(c1, 'How are talents and abilities nurtured?', ['By practising regularly', 'By joining clubs and societies', 'By learning from mentors and accepting feedback'], ['By hiding them from everyone']),
    mcq(c1, 'Which school activities help you display your talents?', ['A talent show', 'A drama or music club', 'A sports competition'], ['Staying away from every activity']),
    tf(c1, 'Looking after your health and studies also helps your talent grow.', True)])
add_lessons(T[1], [
    lesson('t2x', 'Careers linked to talents', [notes(bgc, am, 'Talents and the careers they can lead to', [
        '<b>Music:</b> musician, sound engineer, music teacher', '<b>Sport:</b> athlete, coach, physiotherapist', '<b>Art and design:</b> graphic designer, architect, animator', '<b>Technology:</b> software developer, ICT technician, robotics engineer',
        '<b>Farming:</b> farmer, agricultural officer, veterinary doctor', '<b>Speaking:</b> presenter, lawyer, teacher', '<b>Caring for people:</b> nurse, doctor, counsellor', '<b>Building and making:</b> carpenter, engineer, mechanic'])]),
    lesson('t2y', 'Learn from a resource person', [notes(bgc, am, 'Talking to a resource person', [
        'A resource person is someone who <b>works in a career</b> you are curious about', 'Ask: <b>what education and skills</b> does the job need?', 'Ask: <b>what does a normal working day</b> look like?', 'Ask: <b>what challenges</b> and rewards does the job have?', 'Ask: <b>how did you start</b> and what advice do you have?', 'Thank them and <b>write down</b> what you learn'])])])
add_questions(T[1], [
    mcq(c2, 'Which careers can a talent for technology lead to?', ['Software developer', 'ICT technician'], ['Marathon runner only']),
    tf(c2, 'A resource person can tell you about the skills a career needs.', True),
    fill(c2, 'A talent for farming can lead to a career as an agricultural {1}, and a talent for sport to a {2}.', ['officer', 'coach'], ['coach', 'officer', 'singer', 'pilot'])])
add_lessons(T[2], [lesson('t3x', 'Ethical and unethical practices', [notes(bgc, am, 'Using talents and abilities ethically', [
    '<b>Ethical:</b> honest, fair and respectful, for example performing your own song and crediting others', '<b>Unethical:</b> dishonest or unfair, for example copying work, cheating in a competition or using skills to trick people',
    'Give <b>credit</b> to people whose ideas or work you use', 'Use your talent to <b>help others</b>, not to harm them', 'Be <b>honest</b> and accept the result of a fair competition', 'Ethical practice builds <b>integrity, trust and a good reputation</b>'])])])
add_questions(T[2], [
    mcq(c3, 'Which are unethical uses of a talent or ability?', ['Cheating in a competition', 'Copying someone else\'s work and claiming it', 'Using skills to trick people'], ['Practising honestly']),
    mcq(c3, 'Which are ethical uses of a talent or ability?', ['Giving credit to other people', 'Using your skill to help your class'], ['Hiding errors by blaming others']),
    tf(c3, 'Integrity means being honest even when no one is watching.', True)])
add_lessons(T[3], [
    lesson('t4x', 'Key question 2: self-exploration', [notes(bgc, am, 'Key inquiry question: Why is self-exploration necessary for career development?', [
        'It helps you <b>know your talents, interests and values</b>', 'It helps you <b>match yourself to careers</b> that suit you', 'It helps you make <b>informed choices</b> about subjects and training', 'It helps you <b>avoid choosing a career</b> that does not suit you',
        'It builds <b>confidence</b> and a sense of purpose', 'It leads to <b>satisfaction and success</b> in work'])]),
    lesson('t4y', 'Present your career choice', [notes(bgc, am, 'Making a presentation on your career of choice', [
        '<b>Who I am:</b> my talents, abilities and interests', '<b>The career:</b> what people in this career do', '<b>Why it fits me:</b> how my talents match what the job needs', '<b>What I need:</b> subjects, training and skills',
        '<b>My first steps:</b> clubs, practice and people to learn from', 'Speak <b>clearly and honestly</b> and welcome questions'])])])
add_questions(T[3], [
    mcq(c4, 'Why is self-exploration necessary for career development?', ['It helps you know your talents and interests', 'It helps you make informed career choices', 'It helps you avoid a career that does not suit you'], ['It is a waste of time']),
    mcq(c4, 'What should a presentation on your career choice include?', ['Your talents and interests', 'Why the career fits you', 'The training you will need'], ['Only the salary']),
    tf(c4, 'Choosing a career only for pay, without considering your talents, is a good plan.', False)])
add_assessment(m, [
    mcq(c1, 'How can a talent be nurtured?', ['Practise regularly', 'Join a club', 'Learn from a mentor'], ['Ignore all feedback'], outcome='a'),
    tf(c1, 'Talent shows and competitions help you display your talents.', True, outcome='a'),
    mcq(c2, 'Which career can a talent for art lead to?', 'Graphic designer', ['Veterinary doctor', 'Pilot'], outcome='b'),
    tf(c2, 'A resource person can help you learn about a career.', True, outcome='b'),
    mcq(c3, 'Which is unethical?', 'Copying someone\'s work and claiming it', ['Giving credit', 'Playing fairly'], outcome='c'),
    tf(c3, 'Using your skills to trick others is ethical.', False, outcome='c'),
    mcq(c4, 'Why is self-exploration necessary for career development?', ['It helps you know your talents', 'It helps you make informed choices'], ['It is not needed'], outcome='d'),
    tf(c4, 'A career choice should consider your talents, interests and training needs.', True, outcome='d')])
save('1-3-self-exploration.json', m)

for f in ('1-1-raised-platforms.json', '1-2-hazardous-substances.json', '1-3-self-exploration.json'):
    mm = load(f); print(f); [print('   %-60s notes pages %d | quiz %d' % (t['title'][:60], sum(1 for i in t['items'] if i['type'] == 'lesson' for p in i['pages'] if p['type'] == 'notes'), next(len(i['questions']) for i in t['items'] if i['type'] == 'quiz'))) for t in mm['topics']]
    print('   assessment', len(mm['assessment']['questions']), {o['id']: sum(1 for x in mm['assessment']['questions'] if x.get('outcome') == o['id']) for o in mm['outcomes']})
