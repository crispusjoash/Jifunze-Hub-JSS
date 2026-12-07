"""Resolve additional local-table references found by the new build gate."""
import json,re,copy,math
from pathlib import Path
from mathboard import B,TBL,head
ROOT=Path(__file__).resolve().parents[1]
SPECS=[
 ('grade8/mathematics/4-2-coordinates-and-graphs.json','t3','Table of Values for a Linear Equation','Complete the table',dict(kind='table',caption='Values for y = 2x + 1',cols=['x','y = 2x + 1'],rows=[[str(x),str(2*x+1)]for x in [-1,0,1,2]])),
 ('grade9/mathematics/4-1-coordinates-and-graphs.json','t2','Drawing a straight line','Plot the points',dict(kind='table',caption='Points for y = 2x + 1',cols=['x','y'],rows=[[str(x),str(2*x+1)]for x in [-2,-1,0,1]])),
 ('grade9/mathematics/1-2-cubes-and-cube-roots.json','t4','Cube roots from tables','∛43.6',dict(kind='table',caption='Cube-root table extract (four significant figures)',cols=['Row']+[str(n)for n in range(10)],rows=[[str(base)]+[format((base+n/10)**(1/3),'#.4g')for n in range(10)]for base in [43,44]])),
 ('grade8/creative-arts-sports/3-1-analysis-of-creative-arts-and-sports.json','t1','Criteria for Evaluating Creative Arts and Sports','A scoring table',dict(kind='table',caption='Example mark scale',cols=['Mark','Meaning'],rows=[['1','Needs improvement'],['3','Good'],['5','Excellent']])),
 ('grade9/arabic/2-8-reading-for-information-visuals.json','t2','Summarising a Text into a Visual','A weather table',dict(kind='table',caption='Example weather entries',cols=['اليوم','الطقس'],rows=[['الاثنين','مشمس'],['الثلاثاء','غائم'],['الأربعاء','ممطر']]))
]
def main():
 specs=list(SPECS)
 # Reuse the module's own authored face/edge/vertex convention, including its
 # distinction between curved and flat surfaces. Do not invent a new convention.
 rel='grade8/mathematics/4-4-common-solids.json';m=json.loads((ROOT/'content'/rel).read_text(encoding='utf-8'))
 data=next(copy.deepcopy(b)for t in m['topics']for i in t['items']for p in i.get('pages',[])if p.get('type')=='revnotes'for s in p['sections']for b in s.get('b',[])if b.get('k')=='table'and b.get('sol'))
 specs.append((rel,'t4','Making Models of Solids','Check your model',dict(kind='table',caption='Faces, edges and vertices',cols=data['cols'],rows=data['rows'])))
 changed=0
 for rel,tid,title,heading,data in specs:
  f=ROOT/'content'/rel;m=json.loads(f.read_text(encoding='utf-8'));before=copy.deepcopy(m);t=next(t for t in m['topics']if t['id']==tid);pages=[p for i in t['items']for p in i.get('pages',[])];card=next(p for p in pages if p.get('type')=='npad'and p.get('title')==title)
  for s in card['steps']:
   h=re.search(r'<h[34]>(.*?)</h[34]>',s.get('t',''))
   if h and h.group(1)==heading:s.update(kind='table',table=data,teaching=[data])
  for p in pages:
   if p.get('type')!='board'or p.get('title')!=title:continue
   identity=title+'/'+heading;p['beats']=[b for b in p['beats']if b.get('referenceContext')!=identity];at=next((i for i,b in enumerate(p['beats'])if any(o.get('o')=='w'and o.get('y',999)<105 and o.get('t')==heading for o in b['ops'])),None)
   if at is not None:
    rows=[data['cols']]+data['rows'];rh=min(60,350/len(rows));header=head(data['caption']);header[0]['s']=min(46,1100/max(1,len(data['caption'])*.62));header[1]['b'][0]=min(1200,header[1]['b'][0]);b=B('Use this reference table with the next explanation.',header,TBL(rows,60,135,1160/len(data['cols']),rh,s=22,wrap=True),clear=True);b['referenceContext']=identity;p['beats'].insert(at,b)
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');changed+=1
 print(json.dumps(dict(localTableReferences=len(specs),modulesChanged=changed)))
if __name__=='__main__':main()
