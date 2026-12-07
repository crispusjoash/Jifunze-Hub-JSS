"""Bind concrete models to explicit curriculum pages; retain all teaching text."""
import json,re,copy,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def plain(t):return re.sub('<[^>]+>',' ',t or '')
def source_units(p):
 if p.get('work'):return [p['steps'][0]['t']]+[s['line']+' '+s.get('why','')for s in p['work']['steps']]+[p['work']['answer']]
 if p['type']=='board':return [b.get('full',b.get('say',''))for b in p['beats']]
 return [s.get('t','')for s in p.get('steps',[])]
def choose(g,folder,mid,topic,p):
 title=p.get('title','');text=plain(' '.join(source_units(p)));work=p.get('work');typ=None;data={};initial={}
 if (g,folder,mid,topic)==(8,'agriculture-nutrition','1-2','t3'):
  typ='roof'
 elif (g,folder,mid,topic)==(9,'agriculture-nutrition','4-2','t2') and not work and 'worked examples'not in title.lower():typ='dryer'
 elif (g,folder,mid,topic)==(8,'creative-arts-sports','2-6','t2'):
  typ='player'
  if work and '2.5' in text:data['headCm']=2.5
 elif (g,folder,mid,topic)==(8,'pre-technical','2-2','t3') and not work and 'worked examples'not in title.lower():
  typ='scale';rf=re.search(r'1\s*:\s*(20|50|100)',title+' '+text);rf=int(rf.group(1))if rf else 50
  data=dict(rf=rf,max={20:3,50:4,100:6}[rf],real={20:1.7,50:2.3,100:3.5}[rf],unit='m');initial['measure']=data['real']
 elif g==9 and folder=='pre-technical'and mid=='2-1'and not p.get('ld'):
  if work or 'worked examples'in title.lower():typ='uses'if topic=='t4'else'oblique'
  elif 'Instruments for' in title:typ='instruments'
  elif title=='Sketching without instruments':typ='oblique'
  elif title in ['Where oblique drawings are used','Where oblique drawing is used','Why oblique drawings are useful','Key inquiry question']:typ='uses'
 elif (g,folder,mid,topic)==(9,'social-studies','3-1','t3'):
  if not work or 'handaxe' in text.lower():typ='handaxe'
 if not typ:return None
 states=[];problem=''
 for index,unit in enumerate(source_units(p)):
  t=plain(unit).lower();state={}
  if typ=='roof':
   # A section can discuss both structures. Start with the one named first;
   # learners can explicitly switch to the comparison structure.
   first=re.search(r'roof(?: catchment)?|water pans?|open pans|fence the pan',t)
   state['variant']='pan'if first and 'roof'not in first.group()else'roof'
  elif typ=='dryer':state['phase']=4 if index>0 else 0
  elif typ=='player':
   state['phase']=4 if 'pointillism'in t or 'dots'in t else 3 if re.search(r'body shapes|trunk|shirt|chest',t)else 2 if re.search(r'arms|serving|serves|volley|legs',t)else 1 if 'spine'in t else 0
   state['pose']='volley'if 'volleying'in t and not re.search(r'serving|serves',t)else'serve'
  elif typ=='scale':state['phase']=3 if re.search(r'using|use it|measure 2|measure 3|measure 1',t)else 2 if re.search(r'left|sub.division|decimetre',t)else 1 if re.search(r'divide|tick|mark 0',t)else 0
  elif typ=='oblique':
   if not work and re.match(r'(?:worked example|guided practice|mfano) \d+\.',t):problem=t+(' '+problem if 'same block'in t else'')
   current=text.lower()if work else problem+' '+t
   state['shape']='L'if 'l-shaped'in current or 'l shape'in current else'box'
   state['proj']='cavalier'if 'cavalier'in current and ('cabinet'not in current or 'compare the receding' in current or 'full scale'in current)else'cabinet'
   if '40 mm'in current and 'cube'in current:state['dimensions']=dict(w=40,h=40,d=40,unit='mm')
   elif '60 mm'in current:state['dimensions']=dict(w=60,h=30,d=40,unit='mm')
   elif '8 cm'in current and '6 cm'in current:state['dimensions']=dict(w=8,h=6,d=4,unit='cm')
   elif '6 cm'in current and 'cube'in current:state['dimensions']=dict(w=6,h=6,d=6,unit='cm')
   state['phase']=3 if re.search(r'darken|complete|so the answer',t)or(work and index==len(source_units(p))-1)else 2 if re.search(r'join|back corners|back edges',t)else 1 if re.search(r'receding|depth line|half of|length of each',t)else 0
  elif typ=='handaxe':state['phase']=2 if re.search(r'label|compare|discuss',t)else 1 if re.search(r'edge|sharpen',t)else 0
  states.append(state)
 headings={
  'dryer':['Plan the drying chamber','Build the frame','Fit the tray','Fit the cover','Complete the solar dryer'],
  'player':['Plan the proportions','Set the action line','Position the arms and legs','Build the body shapes','Add tone with dots'],
  'scale':['Plan the scale','Mark the main divisions','Subdivide the first division','Read a distance'],
  'handaxe':['Outline the hand axe','Show the cutting edge','Label the hand axe'],
  'oblique':['Draw the front face','Draw the receding depth','Join the back edges','Complete the drawing'],
 }
 labels=[]
 for state in states:
  if typ=='roof':label='Water pan'if state['variant']=='pan'else'Roof catchment'
  elif typ in headings:label=headings[typ][state.get('phase',0)]
  elif typ=='instruments':label='Inspect the drawing instruments'
  else:label='Explore uses of oblique drawings'
  labels.append(label)
 return dict(version=1,type=typ,data=data,initial=initial,states=states,labels=labels,authored=True)
def main():
 report={'modules':[],'cards':0,'watch':0,'revision':0,'models':collections.Counter()};index=[]
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_'):continue
  g=int(f.parent.parent.name[-1]);folder=f.parent.name;mid=re.match(r'\d+-\d+',f.name).group();m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m);count=0
  for topic in m.get('topics',[]):
   plans=[]
   for item in topic.get('items',[]):
    for pi,p in enumerate(item.get('pages',[])):
     if p.get('type')not in ['npad','board']or p.get('ptWalkthrough'):continue
     plan=choose(g,folder,mid,topic['id'],p)
     if not plan:continue
     p['learningModel']=plan;count+=1;report['cards'if p['type']=='npad'else'watch']+=1;report['models'][plan['type']]+=1
     index.append(dict(grade=g,folder=folder,file=f.name,topic=topic['id'],item=item['id'],page=pi,title=p['title'],type=p['type'],model=plan['type']))
     if not p.get('work')and not any(x['type']==plan['type']for x in plans):plans.append(dict(type=plan['type'],data=plan['data'],title=p['title']))
   if plans:
    for item in topic['items']:
     for p in item.get('pages',[]):
      if p.get('type')=='revnotes':p['learningModels']=plans;report['revision']+=1
  # The drawn handaxe is held at its broad base; do not add a wooden handle.
  if (g,folder,mid)==(9,'social-studies','3-1'):
   def fix(v):
    if isinstance(v,str):return v.replace('Label point, edge and handle','Label point, edge and broad grip area')
    if isinstance(v,list):return [fix(x)for x in v]
    if isinstance(v,dict):return {k:fix(x)for k,x in v.items()}
    return v
   m=fix(m)
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
  if count:report['modules'].append(dict(grade=g,folder=folder,file=f.name,pages=count))
 (ROOT/'app/jss-model-index.json').write_text(json.dumps(dict(version=1,entries=index),ensure_ascii=False,separators=(',',':')),encoding='utf-8')
 out=ROOT/'test_screenshots/lesson-models';out.mkdir(parents=True,exist_ok=True);(out/'build-report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report))
if __name__=='__main__':main()
