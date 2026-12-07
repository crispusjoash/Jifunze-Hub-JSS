"""Restore explicit oblique drawing demonstrations after board conversion."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 file=ROOT/'content/grade9/pre-technical/2-1-oblique-projection.json'
 m=json.loads(file.read_text(encoding='utf-8'));changed=0
 def projection_terms(value):
  if isinstance(value,str):return value.replace('Depth is drawn half its length','Cabinet uses half depth; cavalier uses full depth').replace('True front, 45 degree depth, half length','True front; parallel receding lines at a stated angle; appropriate depth scale').replace('Cavalier or cabinet.','Choose the depth scale for the stated projection.')
  if isinstance(value,list):return [projection_terms(x)for x in value]
  if isinstance(value,dict):return {k:projection_terms(x)for k,x in value.items()}
  return value
 revised=projection_terms(m)
 if revised!=m:m=revised;changed+=1
 demos={
  'Steps for sketching an oblique block':dict(type='drawsteps',shape='box',proj='cabinet',angle=45,w=150,h=110,d=120),
  'Steps for drawing a shaped block (cabinet)':dict(type='drawsteps',shape='L',proj='cabinet',angle=45,w=150,h=110,d=120),
 }
 for t in m['topics']:
  for item in t['items']:
   if item['id']!='nt':continue
   for p in item.get('pages',[]):
    if p.get('type')=='board' and p.get('title') in demos:
     p['originalBoard']={'beats':p.pop('beats')};p.update(demos[p['title']],bg='workshop',manual=True,visualRepair='oblique-v1');changed+=1
    elif p.get('visualRepair')=='oblique-v1' and not p.get('manual'):
     p['manual']=True;changed+=1
 if changed:file.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(f'Oblique drawing demonstrations restored: {changed}')
 # Remove automatically generated anatomy-copy cards from sports and photography.
 # These were not demonstrations of the skill named by the lesson.
 removed=0
 for file in (ROOT/'content').glob('grade[89]/creative-*/*.json'):
  m=json.loads(file.read_text(encoding='utf-8'));dirty=False
  for t in m.get('topics',[]):
   for item in t.get('items',[]):
    pages=item.get('pages',[]);keep=[]
    for p in pages:
     refs=[o.get('src')for b in p.get('beats',[])for o in b.get('ops',[])if o.get('o')=='im']
     if p.get('ld') and any(r in ['ld_heart','ld_lungs','ld_circulation','ld_skeleton','ld_eye']for r in refs):
      m.setdefault('omittedUnrelatedCopyCards',[]).append({'topic':t['id'],'item':item['id'],'page':p});dirty=True;removed+=1
     else:keep.append(p)
    if 'pages'in item:item['pages']=keep
  if dirty:file.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(f'Unrelated generated anatomy-copy cards omitted: {removed}')
 # Curated picture exercises: bind the picture to the actual task rather than
 # infer relevance from romanised Arabic or a punctuation icon.
 studies=[(7,'3-3','t3',['vd_ar_market']),(8,'3-5','t2',['vd_ar_travel']),(8,'1-8','t2',['vd_ar_features']),(8,'2-6','t1',['x_bread','x_k_milk'])]
 for grade,prefix,tid,refs in studies:
  file=next((ROOT/f'content/grade{grade}/arabic').glob(prefix+'-*.json'));m=json.loads(file.read_text(encoding='utf-8'))
  for t in m['topics']:
   if t['id']!=tid:continue
   for item in t['items']:
    for p in item.get('pages',[]):
     if p.get('type')=='npad':
      p['visualSupport']=refs;p['pics']=[dict(img=r,label='',x=0,y=0,w=400)for r in refs]
      if p.get('work'):p['work'].update(diagram=refs[0],diagramAtQuestion=True)
     if p.get('type')=='board':
      p['visualSupport']=refs
      for b in p.get('beats',[]):
       if b.get('clear') or re.search(r'look at.*picture',b.get('say',''),re.I):
        b['ops']=[o for o in b['ops']if not(o.get('o')=='im'and(o.get('blend')or o.get('src')in refs))]
        b['ops']+=[dict(o='im',src=r,x=820+(n%2)*200,y=160,w=190 if len(refs)>1 else 400,h=270)for n,r in enumerate(refs)]
        for o in b['ops']:
         if o.get('o')=='w'and o.get('y',0)>100:o['s']=min(o.get('s',30),27)
     if p.get('type')=='revnotes':
      if p.get('sections') and not any(b.get('visualRepair')=='picture-study'for s in p['sections']for b in s.get('b',[])):
       p['sections'][0].setdefault('b',[]).insert(0,dict(k='fig',imgs=[dict(img=r,cap='')for r in refs],cap='Picture study',visualSupport=refs,visualRepair='picture-study'))
      for section in p.get('sections',[]):
       blocks=section.get('b',[])
       for n,b in enumerate(list(blocks)):
        if re.search(r'look at.*picture',json.dumps(b),re.I) and not any(x.get('visualRepair')=='picture-study'for x in blocks):
         blocks.insert(n,dict(k='fig',imgs=[dict(img=r,cap='')for r in refs],cap='Picture for this writing exercise',visualSupport=refs,visualRepair='picture-study'))
       for b in blocks:
        if b.get('visualRepair')=='picture-study':
         b.pop('img',None);b['imgs']=[dict(img=r,cap='')for r in refs]
  text=json.dumps(m,ensure_ascii=False,indent=2)
  if grade==8 and prefix=='1-8':text=text.replace('How do poor listening habits affect learning?','How can you describe physical features using Arabic?')
  if grade==8 and prefix=='3-5':text=text.replace('How would texts be if there were no punctuation marks?','How do you write about a place using a picture?')
  file.write_text(text+'\n',encoding='utf-8')
 # Each of the twelve graph questions receives its own stated coordinates.
 file=next((ROOT/'content/grade9/mathematics').glob('3-4-*.json'));m=json.loads(file.read_text(encoding='utf-8'))
 for topic_num in [5,6]:
  t=m['topics'][topic_num-1];notes=next(i for i in t['items']if i['id']=='nc');works=[p for p in notes['pages']if p.get('work')]
  for n,p in enumerate(works,1):
   ref=f'vd_g9_graph_t{topic_num}_{n}';p['work'].update(diagram=ref,diagramAtQuestion=True);p['visualSupport']=[ref]
  for item in t['items']:
   for p in item.get('pages',[]):
    if p.get('type')=='board'and 'worked examples' in p.get('title','').lower():
     example=0;p['visualSupport']=[f'vd_g9_graph_t{topic_num}_{n}'for n in range(1,7)]
     for b in p['beats']:
      found=re.match(r'Worked example (\d+)\.',b.get('say',''))
      if found:example=int(found.group(1))
      if example and b.get('clear'):
       b['ops']=[o for o in b['ops']if o.get('o')!='im'];b['ops'].append(dict(o='im',src=f'vd_g9_graph_t{topic_num}_{example}',x=850,y=190,w=380,h=280))
       for o in b['ops']:
        if o.get('o')=='w'and o.get('y',0)>100:o['s']=min(o.get('s',30),26)
        if o.get('o')=='bx':o['w']=min(o['w'],740)
    if p.get('type')=='revnotes':
     for section in p.get('sections',[]):
      for b in section.get('b',[]):
       if b.get('k')=='wk'and 1<=b.get('n',0)<=6:
        ref=f'vd_g9_graph_t{topic_num}_{b["n"]}';b['img']=ref;b['visualSupport']=[ref]
 file.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 # The card is opened independently of the preceding question, so restate the
 # preceding cylinder's actual dimensions instead of referring to "above".
 file=ROOT/'content/grade8/mathematics/3-2-area.json'
 m=json.loads(file.read_text(encoding='utf-8'));before=json.dumps(m,sort_keys=True)
 old='Find the total surface area of the cylinder above (closed).'
 new='Find the total surface area of a closed cylinder with r = 7 cm and h = 10 cm.'
 def clarify(v):
  if isinstance(v,str):return v.replace(old,new).replace('Find the total surface area of a closed cylinder with radius 7 cm and height 10 cm.',new)
  if isinstance(v,list):return [clarify(x)for x in v]
  if isinstance(v,dict):return {k:clarify(x)for k,x in v.items()}
  return v
 m=clarify(m)
 sys.path.insert(0,str(ROOT/'scripts/maths'));import carddia
 for ti,t in enumerate(m['topics'],1):
  for item in t['items']:
   for p in item.get('pages',[]):
    if p.get('work')and new in str(p.get('steps')):
     work=p['work'];clean=lambda value:re.sub('<[^>]+>',' ',value)
     spec=carddia.example_spec(8,'3-2',ti,new,clean(work['answer']),t['title'],[clean(s['line'])for s in work['steps']])
     p['work']['diagram']=carddia.make(spec,8)
 if json.dumps(m,sort_keys=True)!=before:file.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
