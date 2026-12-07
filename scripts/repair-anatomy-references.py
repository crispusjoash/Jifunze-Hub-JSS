"""Keep a named, fully labelled reference beside relevant anatomy teaching.

Reuses the figure bank; adds no unrelated picture from a broad 'cell/body' match.
Original beats and narration are retained. Repeating this migration is a no-op.
"""
import copy,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def plain(s):return re.sub('<[^>]*>',' ',s or '')
def main():
 data=json.loads((ROOT/'art/anatomy-diagrams.json').read_text(encoding='utf-8'))['diagrams']
 patterns={
 'plant_cell':r'\bplant cells?\b','animal_cell':r'\banimal cells?\b',
 'flower':r'\bparts of a flower|structure of a flower\b',
 'leaf_section':r'\bpalisade|spongy mesophyll|guard cells|leaf cross.section\b',
 'heart':r'\bhuman heart|four chambers|right atrium|left ventricle\b',
 'lungs':r'\btrachea|bronchioles|breathing system\b',
 'digestive':r'\bdigestive system|alimentary canal\b',
 'kidney':r'\brenal pelvis|renal cortex|structure of the kidney\b',
 'female_repro':r'\bfemale reproductive (?:system|organs)\b',
 'male_repro':r'(?<!fe)\bmale reproductive (?:system|organs)\b',
 'seed_bean':r'\bbean seed|cotyledon|plumule|radicle\b',
 'eye':r'\bstructure of the eye|parts of the eye\b','ear':r'\bstructure of the ear|parts of the ear\b',
 'skin':r'\bepidermis|dermis\b','tooth':r'\bdentine|pulp cavity\b',
 'neuron':r'\bneurone|neuron|axon|dendrites\b','roots':r'\btap root|fibrous roots\b',
 'amoeba':r'\bamoeba\b','bacterium':r'\bstructure of (?:a )?bacteri(?:a|um)\b'}
 changed=0;references=0;report=[]
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name not in ('integrated-science','agriculture-nutrition'):continue
  m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m)
  for t in m.get('topics',[]):
   if f.name=='2-4-the-interdependence-of-life.json' and t['id']=='t1':
    # This topic teaches biotic/abiotic factors, not insect metamorphosis.
    # Legacy whole-module picture matching attached a butterfly life cycle.
    unrelated='ld_life_cycle_frog_butterfly'
    def prune(value):
     if isinstance(value,list):
      value[:]=[v for v in value if not(isinstance(v,dict)and any(v.get(k)==unrelated for k in ('img','src','pic')))]
      for child in value:prune(child)
     elif isinstance(value,dict):
      for child in value.values():prune(child)
    for item in t.get('items',[]):
     if 'pages' in item:item['pages']=[p for p in item['pages']if not(p.get('ld')and unrelated in json.dumps(p))]
     prune(item)
   for item in t.get('items',[]):
    for p in item.get('pages',[]):
     if p.get('type')!='board':continue
     beats=p.get('beats',[]);existing={o.get('src') for b in beats if not b.get('anatomyReference') for o in b.get('ops',[])if o.get('o')=='im'};new=[]
     for b in beats:
      if b.get('anatomyReference'):continue
      new.append(b)
      if b.get('practiceReview') or p.get('guidedPractice'):continue
      headings=' '.join(o.get('t','')for o in b.get('ops',[])if o.get('o')=='w' and o.get('y',0)<105)
      text=plain(headings+' '+b.get('full',b.get('say','')))
      for key,pattern in patterns.items():
       ref='ld_'+key;d=data.get(ref)
       if not d or ref in existing or not re.search(pattern,text,re.I):continue
       # A micro-organism mentioned as an example does not promise its anatomy.
       if key in ('amoeba','bacterium') and not re.search('structur|parts|pseudopod|vacuole',text,re.I):continue
       title=d['title'];new.append(dict(say='Study the labelled diagram. Follow each arrow from its label to the named structure.',full='Study the labelled diagram. Follow each arrow from its label to the named structure.',clear=True,photo=True,anatomyReference=key,ops=[dict(o='w',t=title,x=60,y=74,s=40,c='yellow'),dict(o='im',src=ref,x=80,y=106,w=1120,h=430)]));existing.add(ref);references+=1;report.append(dict(file=f.relative_to(ROOT).as_posix(),topic=t['id'],page=p.get('title'),figure=key))
     # Put references in a stable position relative to the original beat.
     # Existing migration beats are rebuilt from original teaching each run.
     p['beats']=new
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');changed+=1
 out=ROOT/'test_screenshots/anatomy';out.mkdir(parents=True,exist_ok=True)
 # Keep the full coverage inventory even on a no-op repeat.
 inventory=[]
 for f in (ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json'):
  m=json.loads(f.read_text(encoding='utf-8-sig'))
  for t in m.get('topics',[]):
   for item in t.get('items',[]):
    for p in item.get('pages',[]):
     for b in p.get('beats',[]):
      if isinstance(b,dict) and b.get('anatomyReference'):inventory.append(dict(file=f.relative_to(ROOT).as_posix(),topic=t['id'],page=p.get('title'),figure=b['anatomyReference']))
 (out/'reference-coverage.json').write_text(json.dumps(dict(references=len(inventory),records=inventory),ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(dict(modulesChanged=changed,references=len(inventory))))
if __name__=='__main__':main()
