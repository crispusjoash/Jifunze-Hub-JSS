"""Revision notes for module 4.1 Holding Tools (KICD Grade 9 Pre-Technical Studies, strand 4). Same format as notes42.py. Idempotent."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-1-holding-tools.json')
N = {
 't1': {'title': 'Identifying holding tools', 'outcome': 'Identify holding tools used in day-to-day life (KICD outcome a). Key inquiry question: <i>How are holding tools used in day-to-day life?</i>', 'sections': [
   {'t': 'def', 'h': 'Definition', 'p': 'A <b>holding tool</b> is a tool that <b>grips, clamps or supports</b> an object while it is worked on or moved. It keeps the work still and safe, and leaves both hands free. Holding tools do not drive or strike; that is the job of <b>driving tools</b> (hammer, screwdriver, spanner).'},
   {'t': 'table', 'h': 'Common holding tools', 'cols': ['Tool', 'What it does', 'Everyday examples'], 'rows': [
     ['<b>Pliers</b>', 'Grip, bend, twist and cut wire', 'Electrical work, jewellery, fencing wire'],
     ['<b>G-clamp</b>', 'Presses pieces together or fixes work to a bench', 'Holding glued wood while the glue dries'],
     ['<b>Bench vice</b>', 'Fixed to a bench; holds work firmly', 'Sawing, filing or drilling a plank or metal bar'],
     ['<b>Tongs</b>', 'Pick up hot or small items', 'Lifting charcoal, pots or food; blacksmiths'],
     ['<b>Clip</b> (bulldog clip, clothes peg)', 'Holds paper, cloth or cables together', 'Papers in an office, washing on the line']]},
   {'t': 'list', 'h': 'Parts of a pair of pliers', 'items': ['<b>Jaws</b> grip the work; <b>teeth</b> stop it slipping.', '<b>Cutting edge</b> near the pivot cuts wire.', '<b>Pivot</b> joins the two halves.', '<b>Handles</b> give the grip force; <b>insulated grips</b> protect from electric shock.']},
   {'t': 'tip', 'h': 'Exam tip', 'p': 'Holding tools <b>grip or support</b>; driving tools <b>strike or turn</b>. Name the tool and say what it holds.'}],
  'exam': [
   {'q': 'Define the term <i>holding tool</i>. (2 marks)', 'a': 'A holding tool is a tool used to grip, clamp or support an object while it is worked on or moved.'},
   {'q': 'Name four holding tools and state one use of each. (4 marks)', 'a': 'Pliers: grip and bend wire. G-clamp: holds glued wood together. Bench vice: holds work while sawing or filing. Tongs: lift hot items.'},
   {'q': 'State two functions of the teeth in the jaws of pliers. (2 marks)', 'a': 'They give a firm grip and stop the work from slipping.'}]},
 't2': {'title': 'Selecting holding tools for a task', 'outcome': 'Select holding tools for performing given tasks (KICD outcome b).', 'sections': [
   {'t': 'steps', 'h': 'How to select the right holding tool', 'items': ['<b>Identify the task</b>: what must be held, and for how long?', '<b>Think about size and shape</b> of the work.', '<b>Think about the material</b>: wood, metal, paper, food.', '<b>Think about heat and safety</b>: hot items need tongs.', '<b>Check the condition</b> and fit: choose a tool in good condition that fits your hand.']},
   {'t': 'table', 'h': 'Task and the tool for it', 'cols': ['Task', 'Tool', 'Reason'], 'rows': [
     ['Lift hot charcoal', 'Tongs', 'Keeps hands away from the heat'],
     ['Bend or cut wire', 'Pliers', 'Jaws grip; cutting edge cuts'],
     ['Hold glued wood while the glue dries', 'G-clamp', 'Presses the joint tight'],
     ['Hold a plank steady while sawing', 'Bench vice', 'Holds the work firmly on the bench'],
     ['Keep loose papers together', 'Bulldog clip', 'Spring grip holds papers']]},
   {'t': 'tip', 'h': 'Exam tip', 'p': 'Give the <b>tool</b> and the <b>reason</b>: "Tongs, because they keep the hand away from the heat."'}],
  'exam': [
   {'q': 'State four factors to consider when selecting a holding tool. (4 marks)', 'a': 'The task; the size and shape of the work; the material; heat and safety; the condition of the tool.'},
   {'q': 'Select a suitable holding tool for each task: (a) lifting hot charcoal, (b) holding a plank while sawing, (c) pressing glued wood. (3 marks)', 'a': '(a) Tongs. (b) Bench vice. (c) G-clamp.'}]},
 't3': {'title': 'Using holding tools safely', 'outcome': 'Use holding tools to perform given tasks (KICD outcome c).', 'sections': [
   {'t': 'steps', 'h': 'Using a G-clamp', 'items': ['Place a scrap of wood between the clamp pad and your work so that it is not dented.', 'Position the work between the jaws.', 'Turn the handle to bring the pad down onto the scrap wood.', '<b>Tighten gradually</b> by hand until the work is held firmly.', 'Check that the work does not move, then begin.']},
   {'t': 'steps', 'h': 'Using pliers', 'items': ['Open the jaws a little wider than the work.', 'Grip firmly and bend slowly.', 'To cut wire, hold the loose end so that it does not fly off, and wear goggles.', 'Use <b>insulated</b> pliers for electrical work, with the power off.']},
   {'t': 'list', 'h': 'Using a vice, tongs and clips', 'items': ['Fix a vice to a strong bench and <b>never hammer on its jaws</b>.', 'Hold tongs near the end of the arms, face and body away from hot items.', 'Put hot items on a heat-proof surface.', 'Check that a clip grips before you let go.']},
   {'t': 'tip', 'h': 'Safety to remember', 'p': 'Do not use pliers as a hammer. Wear goggles and gloves where needed. Release a clamp or vice slowly.'}],
  'exam': [
   {'q': 'Describe how to use a G-clamp to hold two glued pieces of wood. (5 marks)', 'a': 'Place scrap wood between the pad and the work; position the work between the jaws; turn the handle to bring the pad down; tighten gradually by hand; check that the work does not move.'},
   {'q': 'Why should scrap wood be placed between a clamp pad and the work? (1 mark)', 'a': 'To stop the pad from denting or damaging the work.'},
   {'q': 'State three safety precautions when using holding tools. (3 marks)', 'a': 'Wear goggles when cutting wire; use insulated pliers for electrical work; never hammer on the jaws of a vice; hold tongs near the end; put hot items on a heat-proof surface.'}]},
 't4': {'title': 'Caring for holding tools', 'outcome': 'Care for holding tools used in day-to-day life (KICD outcome d).', 'sections': [
   {'t': 'list', 'h': 'How to care for holding tools', 'items': ['<b>Clean</b> them after use: wipe off dust, glue and dirt.', '<b>Dry</b> them well, because damp causes rust.', '<b>Oil</b> the pivot, screw and moving parts lightly.', '<b>Check</b> for cracks, loose joints and damaged grips, and report them.', '<b>Never misuse</b> a tool: no hammering with pliers, no prying with a clamp.', '<b>Store</b> in a toolbox or on a rack in a dry place.']},
   {'t': 'table', 'h': 'Problems and what to do', 'cols': ['Problem', 'Cause', 'Action'], 'rows': [
     ['Stiff or rusty pivot', 'Left damp, not oiled', 'Clean, dry and oil lightly'],
     ['Loose joint', 'Misuse or wear', 'Report it and repair or replace'],
     ['Damaged grip', 'Wear and heat', 'Replace the grip']]},
   {'t': 'tip', 'h': 'Why it matters', 'p': 'A tidy tool store saves time, prevents accidents and makes tools last longer.'}],
  'exam': [
   {'q': 'State four ways of caring for holding tools. (4 marks)', 'a': 'Clean after use; dry thoroughly; oil moving parts lightly; store in a dry toolbox or rack; check for damage and report it.'},
   {'q': 'Explain why pliers should be oiled at the pivot. (2 marks)', 'a': 'Oil prevents rust and keeps the joint moving smoothly, so the pliers work easily and last longer.'}]},
 't5': {'title': 'Importance of holding tools', 'outcome': 'Appreciate the importance of holding tools in day-to-day life (KICD outcome e). Key inquiry question: <i>How are holding tools used in day-to-day life?</i>', 'sections': [
   {'t': 'list', 'h': 'Why holding tools are important', 'items': ['They <b>keep work steady</b>, so we cut, drill and join accurately.', 'They <b>protect our hands</b> from heat, sharp edges and splinters.', 'They <b>free both hands</b> to work.', 'They are used at <b>home, on the farm and in workshops</b>.', 'They help us <b>work faster and make better items</b>.']},
   {'t': 'text', 'h': 'Answer to the key inquiry question', 'p': 'Holding tools are used to <b>grip, bend and cut wire</b> (pliers), <b>pick up hot items</b> safely (tongs), <b>hold work together or still</b> (clamps and vices) and <b>keep things together</b> (clips and pegs), in homes, farms, workshops and offices.'}],
  'exam': [
   {'q': 'Explain three reasons why holding tools are important. (6 marks)', 'a': 'They hold work steady so it can be cut or joined accurately; they protect the hands from heat and sharp edges; they leave both hands free to work.'},
   {'q': 'State two places where holding tools are used. (2 marks)', 'a': 'At home (kitchen, repairs) and in a workshop; also on the farm and in offices.'}]},
}
m = json.load(open(F, encoding='utf-8'))
for t in m['topics']:
    t['items'] = [i for i in t['items'] if i['id'] != 'rv']; d = N[t['id']]
    t['items'].insert(1, {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes: ' + d['title'], 'pages': [{'type': 'revnotes', 'title': d['title'], 'outcome': d['outcome'], 'sections': d['sections'], 'exam': d['exam']}]})
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('revision notes added to 4.1')
