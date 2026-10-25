"""Adds Fusion-style pages (hub explorer, guide-character story, workbench simulation) to module 4.2 Driving Tools. Idempotent (ids start with fx_)."""
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical', '4-2-driving-tools.json')
def L(i, title, page): return {'id': i, 'type': 'lesson', 'title': title, 'pages': [page]}
HUB = {'type': 'hub', 'title': 'Driving tools in the workshop', 'centre': {'img': 'toolbox', 'label': 'Driving tools'}, 'spokes': [
  {'label': 'Hammers', 'img': 'hammer', 'text': 'Hammers drive nails and strike objects. The claw pulls nails out.', 'kids': [{'img': 'hammer', 'label': 'claw hammer'}, {'img': 't_ball', 'label': 'ball-pein hammer'}, {'img': 't_rubber', 'label': 'rubber mallet'}]},
  {'label': 'Screwdrivers', 'img': 'screwdriver', 'text': 'Screwdrivers turn screws. The tip must match the screw head.', 'kids': [{'img': 'screwdriver', 'label': 'flat blade'}, {'img': 't_cross', 'label': 'cross-head'}]},
  {'label': 'Spanners', 'img': 'spanner', 'text': 'Spanners turn nuts and bolts. Choose one that fits snugly.', 'kids': [{'img': 'spanner', 'label': 'open-end'}, {'img': 't_ring', 'label': 'ring'}, {'img': 't_adj', 'label': 'adjustable'}]},
  {'label': 'Punches', 'img': 'punch', 'text': 'Punches mark metal before drilling, or sink nail heads below the surface.', 'kids': [{'img': 'punch', 'label': 'centre punch'}, {'img': 't_npunch', 'label': 'nail punch'}]}]}
STORY = {'type': 'story', 'title': 'Baraka mends the stool', 'guide': 'g_teacher', 'side': 'left', 'gh': 380, 'badge': 98, 'beats': [
  {'say': '<b>Hello!</b> Baraka\'s stool has a loose seat. Let us help him mend it.', 'pics': [{'img': 'chair', 'label': 'the stool'}]},
  {'say': 'First, pick the right <b>fastener</b>: a nail, a screw or a bolt?', 'pics': [{'img': 'nail', 'label': 'nail'}, {'img': 'screw', 'label': 'screw'}, {'img': 'bolt', 'label': 'bolt'}]},
  {'say': 'A <b>nail</b> is quick to drive into wood with a <b>hammer</b>.', 'pics': [{'img': 'hammer', 'label': 'hammer'}]},
  {'say': 'Hold the handle <b>near the end</b> and start with <b>light taps</b>.', 'pics': [{'img': 'planks', 'label': 'planks'}]},
  {'say': 'Strike <b>squarely</b> with the face. A slanting blow bends the nail!', 'pics': [{'img': 'goggles', 'label': 'wear goggles'}]},
  {'say': 'Well done! The stool is firm again. <b>The right tool makes the job easy.</b>', 'pics': [{'img': 'toolbox', 'label': 'tidy up'}]}],
  'bullets': ['Choose the right <b>fastener</b> for the job', 'Drive nails with a <b>hammer</b>, held near the end of the handle', 'Start with <b>light taps</b>, then strike <b>squarely</b>', 'Wear <b>goggles</b> and put tools back in the toolbox']}
SIM = {'type': 'sim', 'title': 'Pick the right driving tool', 'window': 'Workbench', 'steps': [
  {'q': 'You must <b>drive a nail</b> into a plank. Which tool do you pick?', 'choices': [{'img': 'hammer', 'label': 'claw hammer', 'ok': True}, {'img': 't_cross', 'label': 'screwdriver'}, {'img': 'spanner', 'label': 'spanner', 'msg': 'A spanner turns nuts. It does not drive nails.'}], 'explain': 'Yes! A hammer drives nails. Hold it near the end of the handle.'},
  {'q': 'You must <b>turn a cross-head screw</b>. Which tool?', 'choices': [{'img': 'hammer', 'label': 'hammer'}, {'img': 't_cross', 'label': 'cross-head screwdriver', 'ok': True}, {'img': 't_adj', 'label': 'adjustable spanner'}], 'explain': 'Correct! The tip must match the screw head, so use a cross-head screwdriver.'},
  {'q': 'You must <b>tighten a nut</b> on a stool leg. Which tool?', 'choices': [{'img': 't_adj', 'label': 'adjustable spanner', 'ok': True}, {'img': 'punch', 'label': 'punch'}, {'img': 'screwdriver', 'label': 'screwdriver'}], 'explain': 'Right! A spanner that fits snugly turns the nut. Pull the handle towards you.'},
  {'q': 'You must <b>tap a wooden joint</b> together without denting it. Which tool?', 'choices': [{'img': 't_ball', 'label': 'steel hammer', 'msg': 'A steel hammer would dent the wood.'}, {'img': 't_rubber', 'label': 'rubber mallet', 'ok': True}, {'img': 'spanner', 'label': 'spanner'}], 'explain': 'Well done! A mallet has a soft, wide head, so it does not damage the wood.'}]}
m = json.load(open(F, encoding='utf-8'))
for t in m['topics']:
    t['items'] = [i for i in t['items'] if not str(i['id']).startswith('fx_')]
def put(tid, after_idx, les):
    t = next(x for x in m['topics'] if x['id'] == tid); t['items'].insert(after_idx, les)
put('t1', 1, L('fx_hub', 'Explore the driving tools', HUB)); put('t2', 1, L('fx_sim', 'Pick the right tool', SIM)); put('t3', 1, L('fx_story', 'Baraka mends the stool', STORY))
json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('fusion pages added')

# ---- Fusion-style module game for 4.2 (demo, then timed rounds with a guide who reacts)
def o(i, lab, img=None): return {'id': i, 'img': img or i, 'label': lab}
GAME = {'type': 'fgame', 'title': 'Tool Rush', 'guide': 'g_teen', 'gh': 340, 'time': 9, 'demoSay': 'a nail must be driven into a plank. Which tool fits?',
  'demo': {'job': 'Drive a nail into a plank', 'img': 'nail', 'ok': 'hammer', 'opts': [o('hammer', 'claw hammer'), o('t_cross', 'screwdriver'), o('t_adj', 'spanner')]},
  'rounds': [
    {'job': 'Drive a nail into a plank', 'img': 'nail', 'ok': 'hammer', 'opts': [o('t_cross', 'screwdriver'), o('hammer', 'claw hammer'), o('t_adj', 'spanner')]},
    {'job': 'Turn a cross-head screw', 'img': 'screw', 'ok': 't_cross', 'opts': [o('hammer', 'claw hammer'), o('punch', 'punch'), o('t_cross', 'cross-head screwdriver')]},
    {'job': 'Tighten a nut on a stool leg', 'img': 'bolt', 'ok': 't_adj', 'opts': [o('t_adj', 'adjustable spanner'), o('screwdriver', 'flat screwdriver'), o('t_rubber', 'rubber mallet')]},
    {'job': 'Tap a wooden joint together without denting it', 'img': 'planks', 'ok': 't_rubber', 'opts': [o('t_ball', 'steel hammer'), o('t_adj', 'spanner'), o('t_rubber', 'rubber mallet')]},
    {'job': 'Mark metal before drilling', 'img': 'gear', 'ok': 'punch', 'opts': [o('hammer', 'claw hammer'), o('punch', 'centre punch'), o('t_ring', 'ring spanner')]},
    {'job': 'Sink a nail head below the wood surface', 'img': 'nail', 'ok': 't_npunch', 'opts': [o('screwdriver', 'screwdriver'), o('t_ring', 'ring spanner'), o('t_npunch', 'nail punch')]},
    {'job': 'Loosen a bolt on a bicycle', 'img': 'bolt', 'ok': 't_ring', 'opts': [o('t_ring', 'ring spanner'), o('hammer', 'claw hammer'), o('t_cross', 'screwdriver')]},
    {'job': 'Pull out a bent nail', 'img': 'nail', 'ok': 'hammer', 'opts': [o('t_adj', 'spanner'), o('punch', 'punch'), o('hammer', 'claw hammer')]}]}
m = json.load(open(F, encoding='utf-8')); m['game']['fusion'] = GAME; json.dump(m, open(F, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print('fusion game added')
