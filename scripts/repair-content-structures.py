"""Idempotently restore source-board structures to the matching learning surfaces."""
import argparse,json,re,copy,collections
from pathlib import Path
from teaching_structures import structures,heading,key,revision_block
ROOT=Path(__file__).resolve().parents[1]
def main(files=None):
 stats=collections.Counter();records=[]
 for f in sorted([ROOT/Path(p)for p in files]if files else(ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_'):continue
  m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m)
  for topic in m.get('topics',[]):
   pages=[p for item in topic['items']for p in item.get('pages',[])];boards=[p for p in pages if p.get('type')=='board'and not p.get('practiceDelivery')and not re.search('worked examples|mifano iliyotatuliwa',p.get('title',''),re.I)]
   heads={}
   for board in boards:
    ink=[]
    for beat in board.get('beats',[]):
     if beat.get('photo'):continue
     if beat.get('clear'):ink=[]
     ink+=beat.get('ops',[])
     # Explicit tables are authoritative. Reconstructing only the ink here
     # used to replace six verified tables with generic board snapshots on
     # a later build pass.
     for data in structures(dict(beat,ops=ink)):
      data['caption']=heading(beat)or data['caption']
      heads.setdefault(key(heading(beat)),[]).append((board,beat,data))
   for page in pages:
    if page.get('type')=='npad'and not page.get('work'):
     for step in page.get('steps',[]):
      h=re.search(r'<h[34][^>]*>(.*?)</h[34]>',step.get('t',''),re.S);name=key(re.sub(r'\s*\(continued\)\s*','',h.group(1),flags=re.I))if h else key(page.get('title',''))
      candidates=heads.get(name,[]);same=[x for x in candidates if key(x[0].get('title',''))==key(page.get('title',''))]
      if same:candidates=same
      if len(candidates)==1:
       if any(d.get('kind')=='table'for d in step.get('teaching',[]))and candidates[0][2].get('kind')!='table':continue
       step['teaching']=[copy.deepcopy(candidates[0][2])];stats['notesStructures']+=1
       step['kind']='table'if candidates[0][2]['kind']=='table'else'figure';step['h']=heading(candidates[0][1]);step['src']=dict(page=candidates[0][0]['title'],heading=step['h'])
       if step['kind']=='table':step['table']=copy.deepcopy(candidates[0][2])
       else:step.pop('table',None)
       records.append(dict(file=str(f.relative_to(ROOT)).replace('\\','/'),topic=topic['id'],page=page['title'],heading=name,kind=candidates[0][2]['kind']))
    elif page.get('type')=='revnotes':
     for section in page.get('sections',[]):
      blocks=[];current=''
      for block in section.get('b',[]):
       if block.get('k')=='p'and block.get('auto'):
        h=re.search(r'<b>(.*?)</b>',block.get('p',''));current=key(h.group(1).rstrip('.:!?'))if h else key(page.get('title',''))
       candidates=heads.get(current,[])
       if block.get('teachingSource')and len(heads.get(key(block.get('cap','')),[]))==1:
        candidate=heads[key(block['cap'])][0][2]
        blocks.append(block if block.get('k')=='table'and candidate.get('kind')!='table'else revision_block(candidate))
       elif block.get('auto')and block.get('k')in ['ul','dia']and len(candidates)==1:
        candidate=candidates[0][2]
        if not any(b.get('teachingSource')and b.get('cap')==candidate['caption']for b in blocks):blocks.append(revision_block(candidate));stats['revisionStructures']+=1
       else:blocks.append(block)
      section['b']=blocks
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');stats['modulesChanged']+=1
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'structures.json').write_text(json.dumps(dict(counts=stats,records=records),ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(stats))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--files',nargs='+');main(parser.parse_args().files)
