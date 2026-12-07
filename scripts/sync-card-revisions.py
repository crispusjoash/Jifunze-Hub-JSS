"""Reuse complete card tables/lists in revision notes; never flatten table cells."""
import json,copy,html,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIGURES={('grade7','mathematics','1-1','Even, Odd and Prime Numbers'),('grade7','mathematics','2-3','Inequalities on a Number Line'),('grade7','mathematics','3-6','Temperature in Real Life'),('grade9','creative-arts','1-2','The scale of F major'),('grade9','mathematics','4-1','Gradients of parallel lines'),('grade9','social-studies','4-1','Cross-sections')}
def norm(v):return re.sub(r'\s+',' ',html.unescape(str(v))).casefold().strip()
def sig(d):return json.dumps([list(map(norm,d.get('cols',[]))),[list(map(norm,row))for row in d.get('rows',[])]],ensure_ascii=False)
def main():
 stats=collections.Counter()
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_'):continue
  m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m);mid=re.match(r'\d+-\d+',f.name).group()
  for topic in m.get('topics',[]):
   pages=[p for item in topic['items']for p in item.get('pages',[])];notes=[p for p in pages if p.get('type')=='npad'];revs=[p for p in pages if p.get('type')=='revnotes'];tables={};lists=[];figures={}
   for p in notes:
    for step in p.get('steps',[]):
     if step.get('kind')=='list'and step.get('items'):lists.append(step['items'])
     for d in step.get('teaching',[]):
      if d['kind']=='table':tables[sig(d)]=d
      elif (f.parent.parent.name,f.parent.name,mid,p['title'])in FIGURES:figures[d['caption']]=d
   for p in revs:
    p['sections']=[s for s in p['sections']if not s.get('cardSource')]
    blocks=[b for s in p['sections']for b in s.get('b',[])];known={sig(b)for b in blocks if b.get('k')=='table'};extra=[]
    for key,d in tables.items():
     if key not in known:extra.append(dict(k='table',cap=d['caption'],cols=d['cols'],rows=d['rows'],cardSource=True));known.add(key);stats['tables']+=1
    for items in lists:
     if not any(b.get('k')in ['ol','ul']and b.get('items')==items for b in blocks):extra.append(dict(k='ol',items=items,cardSource=True));stats['lists']+=1
    for caption,d in figures.items():
     if not any(b.get('k')=='boardfig'and b.get('cap')==caption and b.get('ops')==d['ops']for b in blocks):extra.append(dict(k='boardfig',ops=d['ops'],cap=caption,cardSource=True));stats['figures']+=1
    if extra:p['sections'].append(dict(t='q',h='Reference tables and diagrams',b=extra,cardSource=True))
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');stats['modulesChanged']+=1
 print(json.dumps(stats))
if __name__=='__main__':main()
