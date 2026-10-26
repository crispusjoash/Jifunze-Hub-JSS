"""Module 4.1 Holding Tools in the Fusion-style notes kit (engine26): every topic mixes the screen families Fusion uses
(story opener, notepad + acting picture, explorer, show me / try it, reveal, compare, Activity Zone) around the practice pages
that already exist (sort, match, order, scenarios, revision notes, quick questions). Runs last in rebuild-g9.sh. Idempotent."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-1-holding-tools.json')
def L(i, title, *pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': list(pages)}
def pic(img, x, y, w, label=''): return {'img': img, 'x': x, 'y': y, 'w': w, 'label': label}
def story(beats, guide='zuri'): return {'type': 'opener', 'title': "What's happening now?", 'guide': guide, 'beats': [{'say': s, 'pics': [{'img': i, 'label': l} for i, l in p]} for s, p in beats]}
FIVE = [pic('pliers', 20, 20, 170, 'Pliers'), pic('clamp', 220, 30, 300, 'G-clamp'), pic('vice', 420, 170, 210, 'Bench vice'), pic('tongs', 180, 236, 230, 'Tongs'), pic('clip', 40, 262, 128, 'Bulldog clip')]

# ---------------- topic 1: identify
T1 = [
 L('k0', "What's happening now?", story([
   ('<b>Hello, I am Zuri.</b> Our class is making a small shelf in the school workshop.', [('planks', 'timber for the shelf')]),
   ('But the plank keeps moving when I saw it, and the glued pieces slide apart. <b>Which tools could hold them?</b>', [('vice', ''), ('clamp', '')])])),
 L('k1', 'What are holding tools?', {'type': 'npad', 'title': 'What are holding tools?', 'pics': FIVE, 'steps': [
   {'t': '<p><b>Holding tools</b> are tools that <b>grip, clamp or support</b> an object while we work on it or move it.</p><p>Here are five common holding tools.</p>'},
   {'t': '<p>They keep the work <b>still and steady</b>, so that we can saw, drill, file or glue it accurately.</p>', 'on': [1, 2]},
   {'t': '<p>They <b>protect our hands</b> from heat, sharp edges and splinters.</p>', 'on': [3, 0]},
   {'t': '<p>They <b>free both hands</b> for the job, so we work safely.</p>', 'on': [1, 2, 4]},
   {'t': '<p>We use them every day: at <b>home</b>, on the <b>farm</b>, in <b>workshops</b> and in <b>offices</b>.</p>'}]}),
 L('k2', 'Meet the holding tools', {'type': 'explorer', 'title': 'Meet the holding tools', 'intro': 'Click on each highlighted tool to find out what it does.',
   'centre': {'img': 'toolbox', 'w': 220, 'h': 0.72}, 'items': [
   {'img': 'pliers', 'label': 'Pliers', 'w': 120, 'h': 0.97, 'text': 'Two jaws joined at a pivot. Pliers <b>grip, bend, twist and cut</b> wire. Insulated grips protect you from electric shock.'},
   {'img': 'clamp', 'label': 'G-clamp', 'w': 190, 'h': 0.38, 'text': 'A G-shaped frame with a screw. It <b>presses pieces together</b> or holds work still, for example while glue dries.'},
   {'img': 'vice', 'label': 'Bench vice', 'w': 160, 'h': 0.67, 'text': 'Bolted to a bench. Its jaws hold work <b>firmly</b> while you saw, file or drill.'},
   {'img': 'tongs', 'label': 'Tongs', 'w': 190, 'h': 0.43, 'text': 'Two long arms. Tongs <b>pick up hot or small items</b> and keep your hands away from the heat.'},
   {'img': 'clip', 'label': 'Bulldog clip', 'w': 100, 'h': 1.04, 'text': 'A spring clip that <b>holds papers together</b> or keeps light items in place.'}]}),
 L('k3', 'Parts of a pair of pliers', {'type': 'explorer', 'title': 'Parts of a pair of pliers', 'intro': 'Click on each highlighted number to learn the parts of a pair of pliers.',
   'img': 'pliers', 'pic': {'x': 150, 'y': 4, 'w': 452}, 'points': [
   {'x': .13, 'y': .05, 'label': 'Jaws', 'text': 'The gripping ends. They hold, bend and twist wire. Rough teeth inside stop the work from slipping.'},
   {'x': .13, 'y': .19, 'label': 'Cutting edge', 'text': 'Sharp blades close to the pivot. They cut wire.'},
   {'x': .15, 'y': .32, 'label': 'Pivot', 'text': 'The joint that lets the handles open and close the jaws.'},
   {'x': .07, 'y': .6, 'label': 'Handles', 'text': 'You squeeze these. Long handles give more grip force.'},
   {'x': .12, 'y': .87, 'label': 'Insulated grips', 'text': 'Plastic covers that protect your hands. Insulated grips also protect you from electric shock.'}]}),
]
ACT1 = L('az', 'Your Activity Zone', {'type': 'activity', 'title': 'Holding tools around us', 'intro': 'Find out which holding tools are used at your school and at home.',
  'tasks': ['Walk round the school workshop with your teacher and name the holding tools you see.', 'At home, find two holding tools, for example tongs in the kitchen or pliers in the toolbox.',
            'Draw each tool in your exercise book and label its parts.', 'Write one task that each tool is used for.'],
  'materials': [{'img': 'pliers', 'label': 'pliers'}, {'img': 'tongs', 'label': 'tongs'}, {'img': 'clip', 'label': 'clips'}],
  'safety': 'Do not touch sharp or hot tools without permission from your teacher or a parent.'})

# ---------------- topic 2: select
T2 = [
 L('k0', "What's happening now?", story([
   ('Today I am helping my aunt in her kitchen and in her small <b>jua kali</b> workshop.', [('tongs', ''), ('clamp', '')]),
   ('She has hot charcoal to move, glued wood to hold and wire to bend. <b>Each job needs a different holding tool!</b>', [('tongs', ''), ('clamp', ''), ('pliers', '')])], guide='baraka')),
 L('k1', 'Choosing the right holding tool', {'type': 'npad', 'title': 'Choosing the right holding tool', 'pics': FIVE, 'steps': [
   {'t': '<p>Before you pick a holding tool, ask: <b>what is the task?</b> What must be held, and for how long?</p>'},
   {'t': '<p>Think about the <b>size and shape</b> of the work. A vice holds a big plank; pliers hold a thin wire.</p>', 'on': [2, 0]},
   {'t': '<p>Think about the <b>material</b>: wood, metal, paper or food. A clip holds paper; a clamp holds wood.</p>', 'on': [4, 1]},
   {'t': '<p>Think about <b>heat and safety</b>. Hot items need <b>tongs</b>, so your hand stays far from the heat.</p>', 'on': [3]},
   {'t': '<p>Choose a tool in <b>good condition</b> that fits your hand well.</p>', 'on': [0], 'ring': {'i': 0, 'x': .12, 'y': .87, 'r': 24}, 'tag': 'good grips'}]}),
 L('k2', 'Try it: pick the right tool', {'type': 'tryit', 'title': 'Pick the right holding tool', 'pics': [pic('tongs', 0, 40, 200, 'tongs'), pic('clamp', 220, 40, 220, 'G-clamp'), pic('vice', 20, 220, 190, 'bench vice'), pic('pliers', 250, 190, 150, 'pliers'), pic('clip', 440, 200, 120, 'bulldog clip')],
   'steps': [{'q': 'You must <b>lift hot charcoal</b> from a jiko. Which tool?', 'ans': 0, 'why': 'Tongs keep your hand away from the heat.'},
             {'q': 'You glued two pieces of wood. Which tool <b>holds them tight</b> until the glue dries?', 'ans': 1, 'why': 'A G-clamp presses the joint together. Put scrap wood under the pads.'},
             {'q': 'You must <b>hold a plank still</b> while you saw it. Which tool?', 'ans': 2, 'why': 'A vice bolted to the bench holds the work firmly.'},
             {'q': 'You must <b>bend a piece of wire</b>. Which tool?', 'ans': 3, 'why': 'Pliers grip and bend wire.'},
             {'q': 'You must <b>keep loose papers together</b>. Which tool?', 'ans': 4, 'why': 'A bulldog clip holds papers together.'}],
   'done': 'You chose the right holding tool for every job.'}),
]
ACT2 = L('az', 'Your Activity Zone', {'type': 'activity', 'title': 'Match the tool to the job', 'intro': 'Work in a small group.',
  'tasks': ['List five jobs at home or at school where something must be held.', 'For each job, choose the best holding tool and say why.', 'Present your list to the class and listen to the other groups.'],
  'materials': [{'img': 'pliers', 'label': 'pliers'}, {'img': 'clamp', 'label': 'G-clamp'}, {'img': 'tongs', 'label': 'tongs'}],
  'safety': 'Handle real tools only when your teacher allows it.'})

# ---------------- topic 3: use
T3 = [
 L('k0', "What's happening now?", story([
   ('Our shelf is nearly ready. Today we will <b>use</b> holding tools for real.', [('pliers', ''), ('clamp', ''), ('tongs', '')]),
   ('Our teacher says: <b>use each tool the right way</b>, and wear goggles when you cut wire.', [('goggles', 'goggles')])])),
 L('k1', 'Using pliers', {'type': 'npad', 'title': 'Using pliers', 'pics': [pic('pliers', 170, 0, 450, ''), pic('goggles', 0, 300, 160, 'goggles')], 'steps': [
   {'t': '<p>Open the <b>jaws</b> a little wider than the work, then close them on it.</p>', 'on': [0], 'ring': {'i': 0, 'x': .13, 'y': .06, 'r': 30}, 'tag': 'jaws'},
   {'t': '<p>Grip the wire <b>firmly</b> and bend it slowly.</p>', 'on': [0], 'ring': {'i': 0, 'x': .13, 'y': .1, 'r': 34}, 'tag': 'grip firmly'},
   {'t': '<p>Cut wire with the <b>cutting edge</b> near the pivot. Hold the loose end so that it does not fly off.</p>', 'on': [0], 'ring': {'i': 0, 'x': .13, 'y': .2, 'r': 24}, 'tag': 'cutting edge'},
   {'t': '<p>Do <b>not</b> use pliers as a hammer: the pivot can crack.</p>', 'on': [0], 'ring': {'i': 0, 'x': .15, 'y': .32, 'r': 22}, 'tag': 'pivot'},
   {'t': '<p>Use <b>insulated pliers</b> for electrical work, with the power off. Wear <b>goggles</b> when you cut wire.</p>', 'ring': {'i': 0, 'x': .12, 'y': .86, 'r': 30}, 'tag': 'insulated grips'}]}),
 L('k2', 'Show me: using a G-clamp', {'type': 'showme', 'title': 'Using a G-clamp', 'pics': [pic('planks', 20, 210, 320, 'glued pieces'), pic('clamp', 30, 70, 320, 'G-clamp')], 'steps': [
   {'t': 'Put the two glued pieces together on the bench.', 'on': [0], 'at': [.6, .55]},
   {'t': 'Put a <b>scrap of wood</b> between each jaw and your work, so the jaws do not mark it.', 'ring': {'i': 1, 'x': .33, 'y': .27, 'r': 24}, 'tag': 'pad', 'at': [.6, .1]},
   {'t': 'Turn the handle to <b>tighten gradually</b> by hand until it is snug. Too much force can crush the wood.', 'ring': {'i': 1, 'x': .94, 'y': .5, 'r': 26}, 'tag': 'handle', 'at': [.6, .3]},
   {'t': '<b>Check</b> that the work does not move. Leave it until the glue is dry.', 'at': [.6, .55]},
   {'t': 'When the glue is dry, <b>release slowly</b> and take the clamp off.', 'ring': {'i': 1, 'x': .55, 'y': .13, 'r': 24}, 'tag': 'screw', 'at': [.6, .3]}]}),
 L('k3', 'Parts of a G-clamp', {'type': 'explorer', 'title': 'Parts of a G-clamp', 'intro': 'Click on each highlighted number to learn the parts of a G-clamp.',
   'img': 'clamp', 'pic': {'x': 10, 'y': 110, 'w': 620}, 'points': [
   {'x': .09, 'y': .5, 'label': 'Frame', 'text': 'The strong G-shaped body that holds the jaws in line.'},
   {'x': .55, 'y': .13, 'label': 'Screw', 'text': 'Turns to move the pad towards the work.'},
   {'x': .94, 'y': .5, 'label': 'Handle', 'text': 'The bar you turn by hand to tighten or loosen the clamp.'},
   {'x': .33, 'y': .27, 'label': 'Swivel pad', 'text': 'The movable jaw. It swivels so that it lies flat on the work.'},
   {'x': .55, 'y': .75, 'label': 'Fixed jaw', 'text': 'The flat jaw on the frame. The work rests against it.'}]}),
 L('k4', 'Using a vice', {'type': 'npad', 'title': 'Using a bench vice', 'pics': [pic('vice', 150, 20, 440, ''), pic('planks', 0, 316, 140, 'scrap wood')], 'steps': [
   {'t': '<p>Fix the vice <b>securely</b> to a strong bench.</p>', 'on': [0], 'ring': {'i': 0, 'x': .4, 'y': .86, 'r': 30}, 'tag': 'bolted to the bench'},
   {'t': '<p>Open the jaws, put the work in, and turn the <b>handle</b> to close the jaws on it.</p>', 'on': [0], 'ring': {'i': 0, 'x': .93, 'y': .45, 'r': 26}, 'tag': 'handle'},
   {'t': '<p>Protect soft work with <b>scrap wood</b> between the jaws.</p>', 'ring': {'i': 0, 'x': .62, 'y': .12, 'r': 34}, 'tag': 'jaws'},
   {'t': '<p><b>Never</b> hammer on the vice or its handle, and do not over-tighten it.</p>', 'on': [0]}]}),
 L('k5', 'Using tongs and clips', {'type': 'npad', 'title': 'Using tongs and clips', 'pics': [pic('tongs', 20, 30, 380, 'tongs'), pic('clip', 440, 150, 180, 'bulldog clip'), pic('goggles', 70, 270, 190, 'goggles')], 'steps': [
   {'t': '<p>Hold tongs <b>near the end</b> of the arms and grip the item firmly.</p>', 'on': [0], 'ring': {'i': 0, 'x': .93, 'y': .6, 'r': 26}, 'tag': 'hold here'},
   {'t': '<p>Keep your <b>face and body away</b> from hot items. Wear protective gear such as gloves and goggles.</p>', 'on': [0, 2]},
   {'t': '<p>Put hot items down on a <b>heat-proof surface</b>.</p>', 'on': [0]},
   {'t': '<p>Check that a clip <b>grips firmly</b> before you let go.</p>', 'on': [1], 'ring': {'i': 1, 'x': .6, 'y': .88, 'r': 26}, 'tag': 'jaws'}]}),
]
ACT3 = L('az', 'Your Activity Zone', {'type': 'activity', 'title': 'Hold a glued joint with a G-clamp', 'intro': 'Do this in the school workshop with your teacher.',
  'tasks': ['Glue two pieces of scrap wood together.', 'Put scrap wood pads under the jaws and tighten the G-clamp by hand until it is snug.',
            'Check that the joint does not move, and leave it until the glue is dry.', 'Release the clamp slowly, clean it and put it away.'],
  'materials': [{'img': 'clamp', 'label': 'G-clamp'}, {'img': 'planks', 'label': 'scrap wood'}, {'img': 'goggles', 'label': 'goggles'}],
  'safety': 'Work only when your teacher is present. Do not over-tighten the clamp.'})

# ---------------- topic 4: care
T4 = [
 L('k0', "What's happening now?", story([
   ('Look at these pliers from the store: <b>rusty, stiff and dirty!</b>', [('pliers', '')]),
   ('If we care for our tools, they <b>last longer</b> and keep us <b>safe</b>. Let us find out how.', [('oilcan', 'oil'), ('toolbox', 'toolbox')])], guide='baraka')),
 L('k1', 'Caring for holding tools', {'type': 'reveal', 'title': 'Caring for holding tools', 'lead': 'After every job:', 'points': [
   {'t': '<b>Clean</b> tools after use: wipe off dust, glue and dirt.', 'img': 'pliers', 'label': 'clean'},
   {'t': '<b>Dry</b> them well, because damp causes rust.', 'img': 'clamp', 'label': 'dry'},
   {'t': '<b>Oil</b> the pivot, screw and moving parts lightly.', 'img': 'oilcan', 'label': 'oil lightly'},
   {'t': '<b>Check</b> for cracks, loose joints and damaged grips, and report them.', 'img': 'vice', 'label': 'check'},
   {'t': '<b>Never misuse</b> a tool: no hammering with pliers, no prying with a clamp.', 'img': 'hammer', 'label': 'never hammer with pliers'}]}),
 L('k2', 'Storing holding tools', {'type': 'compare', 'title': 'Storing holding tools',
   'a': {'title': 'Safe storage', 'pics': [{'img': 'toolbox', 'label': 'toolbox'}], 'points': ['Keep tools in a <b>toolbox or on a rack</b>, each in its place.', 'Store them in a <b>dry place</b>, away from rain and damp.', 'Hang heavy or sharp tools safely, out of reach of small children.', 'Return borrowed tools <b>clean and on time</b>.']},
   'b': {'title': 'Unsafe storage', 'pics': [{'img': 'pliers', 'label': 'left on the floor'}, {'img': 'clamp', 'label': 'left in the rain'}], 'points': ['Tools left on the floor or bench <b>cause accidents</b>.', 'Damp places make tools <b>rust</b>.', 'Lost tools waste time and money.']},
   'summary': 'A tidy, dry tool store saves time and <b>prevents accidents</b>.'}),
]
ACT4 = L('az', 'Your Activity Zone', {'type': 'activity', 'title': 'Care for a pair of pliers', 'intro': 'Practise the care routine on a real pair of pliers.',
  'tasks': ['Wipe the pliers clean with a dry cloth.', 'Check the jaws, pivot and grips for damage.', 'Put one drop of oil on the pivot, then open and close the jaws a few times.', 'Wipe off extra oil and store the pliers in the toolbox.'],
  'materials': [{'img': 'pliers', 'label': 'pliers'}, {'img': 'oilcan', 'label': 'oil'}, {'img': 'toolbox', 'label': 'toolbox'}],
  'safety': 'Keep oil away from your eyes and wash your hands afterwards.'})

# ---------------- topic 5: importance
T5 = [
 L('k1', 'Why holding tools are important', {'type': 'reveal', 'title': 'Why holding tools are important', 'lead': 'Holding tools:', 'points': [
   {'t': '<b>keep work steady</b>, so we cut, drill and join accurately', 'img': 'vice', 'label': 'steady work'},
   {'t': '<b>protect our hands</b> from heat, sharp edges and splinters', 'img': 'tongs', 'label': 'safe hands'},
   {'t': '<b>free both hands</b> to work', 'img': 'clamp', 'label': 'both hands free'},
   {'t': 'help us at <b>home, on the farm and in workshops</b>', 'img': 'pliers', 'label': 'every day'},
   {'t': 'help us <b>work faster</b> and make <b>better items</b>', 'img': 'chair', 'label': 'better items'}]}),
]
ACT5 = L('az', 'Your Activity Zone', {'type': 'activity', 'title': 'Holding tools in our community', 'intro': 'Find out how people near you use holding tools.',
  'tasks': ['Talk to a fundi, a mechanic or a cook about the holding tools they use.', 'Write three ways those tools make their work safer or easier.', 'Make a small poster called "Holding tools help us" and share it in class.'],
  'materials': [{'img': 'toolbox', 'label': 'tools at work'}, {'img': 'tongs', 'label': 'in the kitchen'}, {'img': 'pliers', 'label': 'in the workshop'}]})

# Each topic shows only four branches on the module map (less clutter, and it suits phones):
#   Notes (the kit pages above, in order) | Practice (try it, the existing practice pages, Your Activity Zone) | Revision notes | Quick questions
PRACTICE = {'t1': ['n3'], 't2': ['n2', 'n3'], 't3': ['n3', 'n4'], 't4': ['n2', 'n3'], 't5': ['n2']}   # existing practice lessons (sort, match, order, scenarios)
NEW = {'t1': (T1, ACT1), 't2': (T2, ACT2), 't3': (T3, ACT3), 't4': (T4, ACT4), 't5': (T5, ACT5)}
pages_of = lambda les: [p for l in les for p in l['pages']]
m = json.load(open(F, encoding='utf-8'))
for t in m['topics']:
    old = {it['id']: it for it in t['items']}; quiz = [it for it in t['items'] if it['type'] == 'quiz']
    if 'pr' in old: practice = [p for p in old['pr']['pages'] if p['type'] not in ('tryit', 'activity')]   # already merged: reuse the practice pages
    else: practice = pages_of([old[i] for i in PRACTICE[t['id']] if i in old])
    kit, act = NEW[t['id']]
    notes = pages_of([l for l in kit if l['pages'][0]['type'] != 'tryit']); tries = pages_of([l for l in kit if l['pages'][0]['type'] == 'tryit'])
    rv = dict(old['rv'], title='Revision notes')
    t['items'] = [L('nt', 'Notes', *notes), L('pr', 'Practice', *(tries + practice + act['pages'])), rv] + quiz
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('4.1 kit pilot:', {t['id']: len(t['items']) for t in m['topics']})
