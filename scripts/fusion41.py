"""Fusion-style pages for module 4.1 Holding Tools (hub, simulation, guide story, Tool Rush style game). Idempotent (ids start with fx_)."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-1-holding-tools.json')
def L(i, title, page): return {'id': i, 'type': 'lesson', 'title': title, 'pages': [page]}
def o(i, lab, img=None): return {'id': i, 'img': img or i, 'label': lab}
HUB = {'type': 'hub', 'title': 'Holding tools in the workshop', 'centre': {'img': 'toolbox', 'label': 'Holding tools'}, 'spokes': [
  {'label': 'Pliers', 'img': 'pliers', 'text': 'Pliers grip, bend, twist and cut wire. Insulated grips protect your hands.', 'kids': [{'img': 'pliers', 'label': 'combination pliers'}]},
  {'label': 'Clamps', 'img': 'clamp', 'text': 'Clamps press pieces together or hold work still while glue dries.', 'kids': [{'img': 'clamp', 'label': 'G-clamp'}, {'img': 'clip', 'label': 'bulldog clip'}]},
  {'label': 'Vices', 'img': 'vice', 'text': 'A vice is bolted to a bench and holds work firmly while you saw, file or drill.', 'kids': [{'img': 'vice', 'label': 'bench vice'}]},
  {'label': 'Tongs', 'img': 'tongs', 'text': 'Tongs pick up hot or small items and keep your hands away from the heat.', 'kids': [{'img': 'tongs', 'label': 'kitchen tongs'}]}]}
STORY = {'type': 'story', 'title': 'Zuri helps in the workshop', 'guide': 'g_girl', 'side': 'left', 'gh': 380, 'badge': 98, 'beats': [
  {'say': '<b>Hi, I am Zuri!</b> Today I am using <b>holding tools</b> in the workshop.', 'pics': [{'img': 'toolbox', 'label': 'toolbox'}]},
  {'say': 'To move hot charcoal safely I use <b>tongs</b>, never my hands.', 'pics': [{'img': 'tongs', 'label': 'tongs'}]},
  {'say': 'To keep glued wood tight while it dries I use a <b>G-clamp</b>.', 'pics': [{'img': 'clamp', 'label': 'G-clamp'}, {'img': 'planks', 'label': 'glued wood'}]},
  {'say': 'To hold a plank still while I saw it, I fix it in a <b>vice</b>.', 'pics': [{'img': 'vice', 'label': 'bench vice'}]},
  {'say': 'And to bend or cut wire I grip it with <b>pliers</b>. I wear goggles!', 'pics': [{'img': 'pliers', 'label': 'pliers'}, {'img': 'goggles', 'label': 'goggles'}]},
  {'say': 'Clean, dry and store your tools. <b>Care for them and they will last.</b>', 'pics': [{'img': 'oilcan', 'label': 'oil lightly'}]}],
  'bullets': ['Holding tools <b>grip, clamp or support</b> the work', 'Choose by the <b>task, size and material</b>', 'Put <b>scrap wood</b> under a clamp pad; never hammer a vice', 'Clean, dry, oil lightly and <b>store</b> tools in a toolbox']}
SIM = {'type': 'sim', 'title': 'Pick the right holding tool', 'window': 'Workbench', 'steps': [
  {'q': 'You must <b>lift a piece of hot charcoal</b>. Which tool?', 'choices': [{'img': 'tongs', 'label': 'tongs', 'ok': True}, {'img': 'clip', 'label': 'bulldog clip', 'msg': 'A clip is too weak and could melt.'}, {'img': 'vice', 'label': 'bench vice'}], 'explain': 'Yes! Tongs keep your hand away from the heat.'},
  {'q': 'You glued two pieces of wood. Which tool <b>holds them together</b> while the glue dries?', 'choices': [{'img': 'pliers', 'label': 'pliers'}, {'img': 'clamp', 'label': 'G-clamp', 'ok': True}, {'img': 'tongs', 'label': 'tongs'}], 'explain': 'Correct! A clamp presses the joint tight. Put scrap wood under the pad.'},
  {'q': 'You must <b>hold a plank steady</b> while you saw it. Which tool?', 'choices': [{'img': 'vice', 'label': 'bench vice', 'ok': True}, {'img': 'clip', 'label': 'bulldog clip'}, {'img': 'tongs', 'label': 'tongs'}], 'explain': 'Right! A vice bolted to the bench holds the work firmly.'},
  {'q': 'You must <b>bend a piece of wire</b>. Which tool?', 'choices': [{'img': 'clamp', 'label': 'G-clamp'}, {'img': 'pliers', 'label': 'pliers', 'ok': True}, {'img': 'clip', 'label': 'bulldog clip'}], 'explain': 'Well done! Pliers grip and bend wire. Use insulated pliers for electrical work.'}]}
GAME = {'type': 'fgame', 'title': 'Hold it right', 'guide': 'g_boy', 'gh': 340, 'time': 9, 'demoSay': 'hot charcoal must be lifted. Which tool is safe?',
  'demo': {'job': 'Lift hot charcoal', 'img': 'toolbox', 'ok': 'tongs', 'opts': [o('tongs', 'tongs'), o('clip', 'bulldog clip'), o('vice', 'bench vice')]},
  'rounds': [
    {'job': 'Lift hot charcoal from the stove', 'img': 'toolbox', 'ok': 'tongs', 'opts': [o('clip', 'bulldog clip'), o('tongs', 'tongs'), o('clamp', 'G-clamp')]},
    {'job': 'Hold glued wood tight until it dries', 'img': 'planks', 'ok': 'clamp', 'opts': [o('clamp', 'G-clamp'), o('tongs', 'tongs'), o('pliers', 'pliers')]},
    {'job': 'Keep loose papers together', 'img': 'plank', 'ok': 'clip', 'opts': [o('vice', 'bench vice'), o('clip', 'bulldog clip'), o('tongs', 'tongs')]},
    {'job': 'Hold a plank still while sawing', 'img': 'planks', 'ok': 'vice', 'opts': [o('pliers', 'pliers'), o('clip', 'bulldog clip'), o('vice', 'bench vice')]},
    {'job': 'Bend a piece of wire', 'img': 'nail', 'ok': 'pliers', 'opts': [o('pliers', 'pliers'), o('clamp', 'G-clamp'), o('tongs', 'tongs')]},
    {'job': 'Cut a short length of wire', 'img': 'nail', 'ok': 'pliers', 'opts': [o('vice', 'bench vice'), o('clip', 'bulldog clip'), o('pliers', 'cutting pliers')]},
    {'job': 'Hold a metal bar steady while you file it', 'img': 'bolt', 'ok': 'vice', 'opts': [o('vice', 'bench vice'), o('tongs', 'tongs'), o('clip', 'bulldog clip')]},
    {'job': 'Pick up a hot pot lid', 'img': 'toolbox', 'ok': 'tongs', 'opts': [o('clamp', 'G-clamp'), o('pliers', 'pliers'), o('tongs', 'tongs')]}]}
m = json.load(open(F, encoding='utf-8'))
for t in m['topics']: t['items'] = [i for i in t['items'] if not str(i['id']).startswith('fx_')]
def put(tid, idx, les): next(x for x in m['topics'] if x['id'] == tid)['items'].insert(idx, les)
put('t1', 1, L('fx_hub', 'Explore the holding tools', HUB)); put('t2', 1, L('fx_sim', 'Pick the right tool', SIM)); put('t3', 1, L('fx_story', 'Zuri helps in the workshop', STORY)); m['game']['fusion'] = GAME
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('4.1 fusion pages added')
