"""Attaches Fusion 'Welcome'-style slide data (heading + bullets + big picture cluster) to every notes page of modules 4.1 and 4.2.
First picture is the large one; the rest are placed around it. Runs after pilot-42.py / pilot-fusion.py. Idempotent."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def P(*a): return [{'img': i, 'label': l} for i, l in a]
S = {
 # ---- 4.1 Holding tools
 'What are holding tools?': ('to grip, clamp or support', P(('pliers', 'pliers'), ('clamp', 'G-clamp'), ('vice', 'bench vice'), ('tongs', 'tongs'), ('clip', 'clip'))),
 'Common holding tools': ('five tools to know', P(('toolbox', 'in the toolbox'), ('pliers', 'pliers'), ('clamp', 'G-clamp'), ('tongs', 'tongs'), ('vice', 'bench vice'), ('clip', 'clip'))),
 'Choosing the right holding tool': ('match the tool to the job', P(('pliers', 'wire'), ('tongs', 'heat'), ('clamp', 'glued wood'), ('vice', 'sawing'))),
 'Tasks and the tools for them': ('job and tool', P(('tongs', 'hot charcoal'), ('pliers', 'wire'), ('clamp', 'glued wood'), ('vice', 'plank'), ('clip', 'papers'))),
 'Using pliers': ('grip, bend and cut wire', P(('pliers', 'pliers'), ('goggles', 'goggles on'))),
 'Using a G-clamp and a vice': ('hold the work firmly', P(('clamp', 'G-clamp'), ('vice', 'bench vice'), ('planks', 'scrap wood'))),
 'Using tongs and clips': ('hot items and papers', P(('tongs', 'tongs'), ('clip', 'clip'), ('goggles', 'goggles'))),
 'Caring for holding tools': ('keep them in good order', P(('oilcan', 'oil lightly'), ('pliers', 'check grips'), ('clamp', 'clean and dry'))),
 'Storing holding tools safely': ('a place for every tool', P(('toolbox', 'toolbox or rack'), ('pliers', ''), ('clamp', ''))),
 'Why holding tools are important': ('they make work safe and accurate', P(('vice', 'steady work'), ('pliers', 'safe hands'), ('tongs', 'heat'), ('clamp', 'both hands free'))),
 'Key inquiry question: How are holding tools used in day-to-day life?': ('the answer', P(('toolbox', 'holding tools'), ('pliers', 'grip wire'), ('tongs', 'hot items'), ('clamp', 'hold work'), ('clip', 'keep together'))),
 # ---- 4.2 Driving tools
 'What are driving tools?': ('to strike, turn or drive', P(('hammer', 'hammer'), ('screwdriver', 'screwdriver'), ('spanner', 'spanner'), ('nail', 'nails'), ('screw', 'screws'))),
 'Common driving tools': ('five tools to know', P(('hammer', 'claw hammer'), ('t_rubber', 'mallet'), ('screwdriver', 'screwdriver'), ('spanner', 'spanner'), ('punch', 'punch'), ('toolbox', ''))),
 'Choosing the right driving tool': ('match the tool to the job', P(('hammer', 'force'), ('nail', 'fastener'), ('spanner', 'size'), ('planks', 'material'))),
 'Tasks and the tools for them': ('job and tool', P(('hammer', 'drive nails'), ('t_rubber', 'tap a joint'), ('t_cross', 'turn screws'), ('t_adj', 'tighten nuts'), ('punch', 'mark metal'))),
 'Using a hammer safely': ('hammer safely', P(('hammer', 'claw hammer'), ('nail', 'nail'), ('goggles', 'goggles'), ('planks', 'timber'))),
 'Using a screwdriver and spanner': ('turn and tighten', P(('t_cross', 'screwdriver'), ('t_adj', 'spanner'), ('screw', 'screw'), ('bolt', 'nut and bolt'))),
 'Using a mallet and punches': ('tap, mark and sink', P(('t_rubber', 'mallet'), ('punch', 'centre punch'), ('t_npunch', 'nail punch'), ('goggles', 'goggles'))),
 'Caring for driving tools': ('keep them in good order', P(('hammer', 'check the handle'), ('oilcan', 'oil lightly'), ('screwdriver', 'keep tips clean'))),
 'Storing driving tools safely': ('a place for every tool', P(('toolbox', 'toolbox or rack'), ('hammer', ''), ('spanner', ''))),
 'Why driving tools are important': ('they build and repair', P(('hammer', 'build'), ('chair', 'furniture'), ('house', 'houses'), ('gear', 'machines'))),
 'Key inquiry question: How are driving tools used in day-to-day life?': ('the answer', P(('toolbox', 'driving tools'), ('hammer', 'nails'), ('screwdriver', 'screws'), ('spanner', 'nuts and bolts'), ('t_rubber', 'strike safely'))),
}
for f in ('4-1-holding-tools.json', '4-2-driving-tools.json'):
    path = os.path.join(D, f); m = json.load(open(path, encoding='utf-8')); n = 0
    for t in m['topics']:
        for it in t['items']:
            if it['type'] != 'lesson': continue
            for p in it['pages']:
                if p.get('type') == 'notes' and p['title'] in S:
                    sub, pics = S[p['title']]; p['slide'] = {'sub': '… ' + sub, 'lead': 'Key points:', 'pics': pics}; n += 1
    json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(f, n, 'slides')

# ---- de-duplication: the same facts used to appear in 5-6 places per topic. Keep one teaching slide per idea, the interactive pages, and ONE complete revision-notes sheet.
DROP_TITLES = {'Common holding tools', 'Tasks and the tools for them', 'Common driving tools'}          # covered by the cards, the hub, the simulation and the revision tables
for f in ('4-1-holding-tools.json', '4-2-driving-tools.json'):
    path = os.path.join(D, f); m = json.load(open(path, encoding='utf-8')); removed = 0
    for t in m['topics']:
        keep = []
        for it in t['items']:
            if it['type'] == 'lesson':
                for pg in it['pages']:
                    if pg.get('type') == 'story': pg.pop('bullets', None)                                  # the story no longer repeats the slide as a summary card
                before = len(it['pages']); it['pages'] = [pg for pg in it['pages'] if not (pg.get('type') == 'notes' and (pg.get('title') in DROP_TITLES or str(pg.get('title', '')).startswith('Key inquiry question')))]
                removed += before - len(it['pages'])
                if not it['pages']: continue
            keep.append(it)
        t['items'] = keep
    json.dump(m, open(path, 'w', encoding='utf-8'), indent=2, ensure_ascii=False); print(f, 'duplicate note pages removed:', removed)
