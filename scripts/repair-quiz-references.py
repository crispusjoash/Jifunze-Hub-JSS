"""Make the remaining mathematical-table quiz questions self-contained."""
import json,copy,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 changed=0;references=0
 for mid in ['1-2','4-4']:
  f=next((ROOT/'content/grade9/mathematics').glob(mid+'-*.json'));m=json.loads(f.read_text(encoding='utf-8'));before=copy.deepcopy(m)
  tables=[d for t in m['topics']for i in t['items']for p in i.get('pages',[])for s in p.get('steps',[])for d in s.get('teaching',[])if d['kind']=='table']
  trig=next((d for d in tables if all(x in [c.lower()for c in d['cols']]for x in ['sin','cos','tan'])and len(d['rows'])>2),None)
  def visit(value):
   nonlocal references
   if isinstance(value,dict):
    q=value.get('q','')
    if isinstance(q,str)and isinstance(value.get('options'),list)and (q.startswith('From the table 4.27')or value.get('givenCubeValue')):
     target=.427 if '0.427' in q else 42.7;value['q']=f'Using 4.27³ ≈ 77.85 (four significant figures), estimate {target:g}³.';value['givenCubeValue']=dict(base=4.27,value=77.85,target=target)
    match=re.search(r'From tables, (sin|cos|tan) (\d+)°',q)if isinstance(q,str)and isinstance(value.get('options'),list)else None
    if match:
     assert trig;function,angle=match.group(1),int(match.group(2));at=next(i for i,row in enumerate(trig['rows'])if float(re.sub('[^0-9.]','',row[0]))==angle);rows=trig['rows'][max(0,at-1):min(len(trig['rows']),at+2)];data=dict(kind='table',caption='Trigonometric table extract',cols=trig['cols'],rows=rows,source='shared-lesson-table');value['referenceTeaching']=[data];value['tableRef']=dict(table='trigonometric-ratios',angle=angle,column=function)
     column=[c.lower()for c in trig['cols']].index(function);expected=float(trig['rows'][at][column]);correct=[op for op in value.get('options',[])if op.get('correct')];assert len(correct)==1 and abs(float(correct[0]['text'])-expected)<1e-8,(q,correct,expected);references+=1
    for child in list(value.values()):visit(child)
   elif isinstance(value,list):
    for child in value:visit(child)
  visit(m)
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');changed+=1
 print(json.dumps(dict(modulesChanged=changed,attachedQuizReferences=references)))
if __name__=='__main__':main()
