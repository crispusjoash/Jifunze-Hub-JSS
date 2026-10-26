"""Revision notes for module 4.2 Driving Tools (KICD Grade 9 Pre-Technical Studies, strand 4). One notes sheet per outcome/topic, inserted as lesson 'rv' at the start of each topic.
Written as study notes: definitions, tables, steps, exam tips and exam-style questions with model answers. Idempotent."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-2-driving-tools.json')
N = {
 't1': {'title': 'Identifying driving tools', 'outcome': 'Identify driving tools used in day-to-day life (KICD outcome a). Key inquiry question: <i>How are driving tools used in day-to-day life?</i>', 'sections': [
   {'t': 'def', 'h': 'Definition', 'p': 'A <b>driving tool</b> is a hand tool used to <b>strike, turn or drive</b> something into place, for example a nail, a screw, a nut or a bolt. Driving tools do the work; they are different from <b>holding tools</b>, which only grip or support the work (pliers, clamps, vice, tongs).'},
   {'t': 'table', 'h': 'Common driving tools', 'cols': ['Tool', 'What it does', 'Everyday examples'], 'rows': [
     ['<b>Claw hammer</b>', 'Drives nails with its flat face; the curved claw pulls nails out', 'Building a fence, making a stool, repairing a door'],
     ['<b>Ball-pein hammer</b>', 'Strikes metal; the rounded end shapes metal and rivets', 'Metalwork, jua kali workshops'],
     ['<b>Mallet</b> (wooden or rubber)', 'Strikes without damaging the surface', 'Tapping joints together, driving a chisel, fixing car bodywork'],
     ['<b>Screwdriver</b> (flat or cross-head)', 'Turns screws in or out', 'Assembling furniture, repairing a radio or a door hinge'],
     ['<b>Spanner</b> (open-end, ring, adjustable)', 'Turns nuts and bolts', 'Bicycles, motorbikes, machines, matatu repairs'],
     ['<b>Punch</b> (centre punch, nail punch)', 'A centre punch marks metal before drilling; a nail punch sinks nail heads below the surface', 'Metalwork and carpentry']]},
   {'t': 'list', 'h': 'Main parts of the tools', 'items': ['<b>Claw hammer:</b> face (strikes), claw (pulls nails), head (steel), handle (wood, steel or fibreglass).', '<b>Screwdriver:</b> handle (grip), shaft (steel rod), tip (fits the screw head).', '<b>Spanner:</b> jaws or ring (grip the nut), handle (gives turning force).']},
   {'t': 'text', 'h': 'Where are driving tools used?', 'p': 'At <b>home</b> (repairs and furniture), in <b>workshops</b> (carpentry, metalwork), on the <b>farm</b> (fences, machines) and in <b>garages</b> (vehicles and bicycles).'},
   {'t': 'tip', 'h': 'Exam tip', 'p': 'If a question asks you to <i>identify</i> a tool, name it and state its use. Do not confuse driving tools (strike or turn) with holding tools (grip or support).'}],
  'exam': [
   {'q': 'Define the term <i>driving tool</i>. (2 marks)', 'a': 'A driving tool is a hand tool used to strike, turn or drive an object such as a nail, screw, nut or bolt into position.'},
   {'q': 'Name four driving tools and state one use of each. (4 marks)', 'a': 'Claw hammer: drives and pulls out nails. Mallet: strikes without damaging the work. Screwdriver: turns screws. Spanner: tightens or loosens nuts and bolts. (Also: centre punch marks metal.)'},
   {'q': 'State the main parts of a claw hammer. (4 marks)', 'a': 'The face, the claw, the head and the handle.'},
   {'q': 'Differentiate between a claw hammer and a mallet. (2 marks)', 'a': 'A claw hammer has a hard steel head and a claw; it drives and pulls nails. A mallet has a large wooden or rubber head that strikes without denting the surface; it does not drive nails.'}]},
 't2': {'title': 'Selecting driving tools for a task', 'outcome': 'Select driving tools for performing given tasks (KICD outcome b).', 'sections': [
   {'t': 'steps', 'h': 'How to select the right tool', 'items': ['<b>Identify the fastener or job</b>: nail, screw, nut, bolt, or marking.', '<b>Match the size and type</b>: the tip or jaws must fit snugly (a cross-head screw needs a cross-head screwdriver).', '<b>Consider the material</b>: use a mallet on wood or soft metal to avoid dents.', '<b>Consider the force needed</b>: a heavy job needs a longer handle or a heavier tool.', '<b>Check the condition</b>: do not use a tool with a loose head, cracked handle or chipped tip.']},
   {'t': 'table', 'h': 'Task and the tool for it', 'cols': ['Task', 'Tool', 'Reason'], 'rows': [
     ['Drive or pull out nails', 'Claw hammer', 'Face drives nails; claw pulls them out'],
     ['Tap a wooden joint or chisel', 'Mallet', 'Wide soft head does not dent wood'],
     ['Turn a slotted screw', 'Flat-blade screwdriver', 'Tip fits the single slot'],
     ['Turn a cross-head screw', 'Cross-head screwdriver', 'Tip fits the cross-shaped slot'],
     ['Tighten or loosen a nut', 'Spanner of the right size', 'Jaws grip all sides of the nut'],
     ['Mark metal before drilling', 'Centre punch', 'Makes a dent that guides the drill'],
     ['Sink a nail head below the surface', 'Nail punch', 'Pushes the head under the wood surface']]},
   {'t': 'tip', 'h': 'Exam tip', 'p': 'In "select" questions give the <b>tool</b> and the <b>reason</b>. Example: "A mallet, because its soft head will not dent the wood."'}],
  'exam': [
   {'q': 'State four factors to consider when selecting a driving tool. (4 marks)', 'a': 'The type of fastener; the size of the fastener; the material being worked; the force needed; the condition of the tool.'},
   {'q': 'Which tool would you select to (a) tighten a nut, (b) turn a cross-head screw, (c) tap a wooden joint? Give a reason for each. (6 marks)', 'a': '(a) A spanner of the right size, because it grips all sides of the nut. (b) A cross-head screwdriver, because its tip fits the cross slot. (c) A mallet, because its soft head does not damage the wood.'},
   {'q': 'Why should a flat screwdriver not be used on a cross-head screw? (2 marks)', 'a': 'The tip does not fit the slot, so it slips and can damage the screw head, the work or the hand.'}]},
 't3': {'title': 'Using driving tools safely', 'outcome': 'Use driving tools to perform given tasks (KICD outcome c).', 'sections': [
   {'t': 'steps', 'h': 'Driving a nail with a claw hammer', 'items': ['Put on goggles and check that the hammer head is tight on the handle.', 'Hold the nail upright with your fingertips (or with pliers for a small nail).', 'Hold the handle <b>near the end</b> and keep your eye on the nail head.', 'Tap lightly to start the nail.', 'Take your fingers away and strike <b>squarely</b> with the face of the hammer.', 'Stop when the head is flush with the wood; do not strike the wood itself.']},
   {'t': 'steps', 'h': 'Turning a screw', 'items': ['Choose a screwdriver whose tip matches the screw head in type and size.', 'Hold the work in a vice or clamp, not in your hand.', 'Press firmly in line with the screw and turn <b>clockwise</b> to tighten.', 'Lift the screwdriver straight out when the screw is tight.']},
   {'t': 'steps', 'h': 'Tightening a nut with a spanner', 'items': ['Choose a spanner that fits the nut snugly.', 'Slide it on so that it grips all sides.', '<b>Pull</b> the handle towards you to turn the nut clockwise.', 'Remove the spanner when the nut is tight.']},
   {'t': 'table', 'h': 'Common mistakes', 'cols': ['Mistake', 'Result', 'Correct action'], 'rows': [
     ['Slanting blow with a hammer', 'Bent nail, bruised fingers', 'Strike squarely with the face'],
     ['Using a screwdriver as a chisel or lever', 'Bent or broken tip, injury', 'Use a chisel or lever for those jobs'],
     ['Spanner too large for the nut', 'Slips and rounds the nut', 'Use a snug-fitting spanner'],
     ['Slipping a pipe over the handle for extra force', 'Broken spanner, injury', 'Use a longer spanner instead'],
     ['Hammering without goggles', 'Eye injury from flying chips', 'Always wear goggles']]},
   {'t': 'tip', 'h': 'Safety to remember', 'p': 'Goggles on, head tight, handle undamaged, work held firmly, workspace tidy. Replace a <b>mushroomed</b> punch or chisel head, because chips can fly off.'}],
  'exam': [
   {'q': 'State five safety precautions when using a hammer. (5 marks)', 'a': 'Wear goggles; check the head is tight; check the handle is not cracked; hold the handle near the end; strike squarely; keep fingers clear; do not use a hammer with a mushroomed head.'},
   {'q': 'Describe how to drive a nail into a piece of wood. (5 marks)', 'a': 'Hold the nail upright, tap lightly to start it, remove your fingers, then strike firmly and squarely with the hammer face until the head is flush with the wood.'},
   {'q': 'Explain why a screwdriver should not be used as a chisel. (2 marks)', 'a': 'Its tip is not designed to cut or take hammer blows; it will bend or chip and may cause injury.'}]},
 't4': {'title': 'Caring for driving tools', 'outcome': 'Care for driving tools used in day-to-day life (KICD outcome d).', 'sections': [
   {'t': 'list', 'h': 'How to care for driving tools', 'items': ['<b>Before use:</b> check the handle for cracks and that the head is tight.', '<b>During use:</b> use the tool only for its purpose (no prying with a screwdriver).', '<b>After use:</b> wipe off dirt and wood chips, and dry the tool to stop <b>rust</b>.', '<b>Oil</b> metal parts lightly; keep wooden handles dry.', '<b>Store</b> tools in a toolbox or on a rack, heads and tips protected, in a dry place.', 'Keep screwdriver tips <b>square and clean</b>.']},
   {'t': 'table', 'h': 'Signs of damage and what to do', 'cols': ['Sign', 'Danger', 'Action'], 'rows': [
     ['Loose hammer head', 'Head can fly off', 'Do not use; repair or replace'],
     ['Cracked handle', 'Handle can break', 'Replace the handle'],
     ['Mushroomed head (spread and chipped)', 'Chips can fly into eyes', 'Replace or grind the head'],
     ['Chipped screwdriver tip', 'Slips and damages screws', 'Reshape or replace the tool'],
     ['Rust', 'Weakens the tool, seizes moving parts', 'Clean, dry, and oil lightly']]},
   {'t': 'tip', 'h': 'Why store tools carefully?', 'p': 'Tools left on the floor can cause people to trip or step on them; tools left damp rust; tools mixed together get damaged. A tidy tool store saves time and prevents accidents.'}],
  'exam': [
   {'q': 'State four ways of caring for driving tools. (4 marks)', 'a': 'Wipe and dry them after use; oil metal parts lightly; store them in a dry toolbox or on a rack; check handles and heads before use; replace damaged parts.'},
   {'q': 'Why should a hammer with a mushroomed head be replaced? (2 marks)', 'a': 'Pieces can break off and fly into the eyes or body, causing injury.'},
   {'q': 'Explain why tools should be dried before they are stored. (2 marks)', 'a': 'Moisture causes metal parts to rust, which weakens the tool and makes it unsafe.'}]},
 't5': {'title': 'Importance of driving tools', 'outcome': 'Acknowledge the importance of driving tools in day-to-day life (KICD outcome e). Key inquiry question: <i>How are driving tools used in day-to-day life?</i>', 'sections': [
   {'t': 'list', 'h': 'Why driving tools are important', 'items': ['They let us <b>build and repair</b> things, such as furniture, fences, houses and machines.', 'They <b>save effort</b>: a hammer or spanner gives much more force than the hand alone.', 'They make <b>strong, neat joints</b> with nails, screws, nuts and bolts.', 'They are used in many <b>trades</b>: carpentry, mechanics, building and farming.', 'They help us <b>solve problems</b> and earn a living, for example a carpenter or a bicycle repairer.']},
   {'t': 'table', 'h': 'Who uses them?', 'cols': ['Person', 'Driving tools they use', 'Why'], 'rows': [
     ['Carpenter', 'Claw hammer, mallet, screwdriver', 'Join and assemble wooden items'],
     ['Mechanic', 'Spanners, screwdrivers, mallet', 'Repair vehicles and machines'],
     ['Farmer', 'Hammer, spanner', 'Mend fences and repair farm equipment'],
     ['Builder', 'Hammers, punches', 'Fix timber, roofing and frames'],
     ['Household', 'Hammer, screwdriver', 'Small repairs, hanging pictures, fixing hinges']]},
   {'t': 'text', 'h': 'Answer to the key inquiry question', 'p': 'Driving tools are used in day-to-day life to <b>drive and pull out nails</b> (hammers), <b>turn screws</b> (screwdrivers), <b>tighten and loosen nuts and bolts</b> (spanners) and <b>strike without damage</b> (mallets), and to <b>mark or sink</b> (punches). They are used in homes, workshops, farms and garages to build, mend and maintain things.'}],
  'exam': [
   {'q': 'Explain four reasons why driving tools are important in day-to-day life. (8 marks)', 'a': 'They help us build and repair items; they save effort by giving extra force; they make strong joints; they are used in trades that provide jobs; they help us solve problems at home and in the community.'},
   {'q': 'State two trades that use driving tools and one tool each uses. (4 marks)', 'a': 'Carpentry: claw hammer. Motor mechanics: spanner. (Also: building: hammer; farming: spanner.)'}]},
}
m = json.load(open(F, encoding='utf-8'))
for t in m['topics']:
    t['items'] = [i for i in t['items'] if i['id'] != 'rv']
    d = N[t['id']]; page = {'type': 'revnotes', 'title': d['title'], 'outcome': d['outcome'], 'sections': d['sections'], 'exam': d['exam']}
    t['items'].insert(1, {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes: ' + d['title'], 'pages': [page]})
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('revision notes added to 4.2:', len(N), 'topics')
