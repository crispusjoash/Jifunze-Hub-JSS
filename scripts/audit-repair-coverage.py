"""Check all forty reported defects against their exact repaired source surfaces."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STRUCTURED={
 'MC005':('Even, Odd and Prime Numbers',[1]),'MC006':('Inequalities on a Number Line',[1]),'MC007':('Temperature in Real Life',[3]),'MC021':('The scale of F major',[2]),
 'MC023':('Atomic number and mass number',[2]),'MC024':('Atomic number and mass number',[3]),'MC025':('Electron arrangement',[3]),'MC026':('Properties of water',[2]),'MC027':('Hard and soft water',[1]),
 'MC028':('What is a cube?',[3]),'MC029':('Cubes from tables',[1]),'MC030':('Powers of 10 and logarithms',[2]),'MC031':('What is a matrix?',[0,2]),'MC032':('Position of an element',[2]),'MC033':('Value added tax (VAT)',[3]),'MC034':('Gradients of parallel lines',[0]),'MC035':('Survey with a baseline',[1]),'MC036':('Trigonometric tables',[0]),'MC037':('Choosing a class width',[0]),'MC038':('Mean of grouped data',[1]),'MC040':('Cross-sections',[2])}
WORKED={'MC008':2,'MC009':3,'MC010':2,'MC016':4,'MC017':2}
def main():
 baseline=json.loads((ROOT/'docs/JSS-CONTENT-REPAIR-CHECKLIST.json').read_text(encoding='utf-8'));records=[]
 for r in baseline['coreFindings']:
  m=json.loads((ROOT/r['file']).read_text(encoding='utf-8'));tid=r['description'].split()[0];topic=next(t for t in m['topics']if t['id']==tid);pages=[p for i in topic['items']for p in i.get('pages',[])];issue=r['id'];good=False;detail=''
  if issue in STRUCTURED:
   title,steps=STRUCTURED[issue];p=next((p for p in pages if p.get('type')=='npad'and p.get('title','').casefold()==title.casefold()),None)
   good=p is not None and all(len(p.get('steps',[]))>i and p['steps'][i].get('teaching')for i in steps);detail=f'{title}; source step(s) '+','.join(str(i+1)for i in steps)
  elif issue in WORKED:
   works=[p for p in pages if p.get('type')=='npad'and p.get('work')];n=WORKED[issue];good=len(works)>=n and bool(works[n-1]['work'].get('referenceTeaching'));detail=f'Worked example {n}: local reference data attached'
  elif issue=='MC039':
   p=next(p for p in pages if p.get('title')=='What are holding tools?'and p.get('type')=='npad');good=p['steps'][0].get('n')==5 and len(p['steps'][0].get('items',[]))==5;detail='All five named holding tools on the introductory card'
  else:good=any(p.get('coverageRepair')==issue for p in pages);detail='Explicit topic/definition lesson added'
  records.append(dict(id=issue,file=r['file'],topic=tid,status='SOURCE_PASS'if good else'OPEN',detail=detail))
 report=dict(status='PASS'if all(r['status']=='SOURCE_PASS'for r in records)else'FAIL',note='Source coverage gate. Runtime checks independently verify rendering, content, and page fit.',total=len(records),passed=sum(r['status']=='SOURCE_PASS'for r in records),records=records)
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'core-coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(dict(status=report['status'],passed=report['passed'],open=[r for r in records if r['status']=='OPEN'])))
 return report['status']!='PASS'
if __name__=='__main__':raise SystemExit(main())
