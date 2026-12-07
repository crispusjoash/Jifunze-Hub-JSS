"""Build gate for preserved card structures; ambiguous legacy prose stays reviewable."""
import argparse,json,re,html,collections,unicodedata,math
from pathlib import Path
from teaching_structures import structures,key
ROOT=Path(__file__).resolve().parents[1]
def normalized(value):return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',html.unescape(re.sub('<[^>]+>',' ',str(value))))).strip().casefold()
def signature(data):return ([normalized(c)for c in data.get('cols',[])],[[normalized(c)for c in row]for row in data.get('rows',[])])
def run():
 errors=[];warnings=[];counts=collections.Counter()
 def fail(rule,file,topic,page,message):errors.append(dict(rule=rule,file=file,topic=topic,page=page,message=message))
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_'):continue
  rel=f.relative_to(ROOT).as_posix();m=json.loads(f.read_text(encoding='utf-8-sig'));counts['modules']+=1
  known_outcomes={o['id']for o in m.get('outcomes',[])if isinstance(o,dict)and'id'in o}
  for question in m.get('assessment',{}).get('questions',[]):
   if question.get('outcome')and question['outcome']not in known_outcomes:fail('R10',rel,'','assessment','Assessment refers to an unknown outcome id')
  def controls(v,path=''):
   if isinstance(v,str):
    if re.search('[\x00-\x08\x0b\x0c\x0e-\x1f]',v):fail('R6',rel,'',path,'Raw control character')
   elif isinstance(v,list):
    for i,x in enumerate(v):controls(x,path+'/'+str(i))
   elif isinstance(v,dict):
    if isinstance(v.get('q'),str)and isinstance(v.get('options'),list):
     question=v['q'];correct=[op for op in v['options']if op.get('correct')]
     if re.search(r'from (?:the )?tables?',question,re.I)and not v.get('referenceTeaching'):fail('R1',rel,'',path,'Table-dependent quiz question has no local reference')
     try:
      if v.get('tableRef',{}).get('angle')is not None:
       ref=v['tableRef'];data=v['referenceTeaching'][0];row=next(row for row in data['rows']if float(re.sub('[^0-9.]','',row[0]))==ref['angle']);column=[normalized(c)for c in data['cols']].index(ref['column']);expected=float(row[column]);generated=round(getattr(math,ref['column'])(math.radians(ref['angle'])),4)
       if abs(expected-generated)>1e-8 or len(correct)!=1 or abs(float(correct[0]['text'])-expected)>1e-8:fail('R2',rel,'',path,'Quiz answer disagrees with its generated trigonometric value')
      if v.get('givenCubeValue'):
       ref=v['givenCubeValue'];base=float(format(ref['base']**3,'.4g'));expected=base*(ref['target']/ref['base'])**3;actual=float(re.sub(r'[\s,]','',correct[0]['text']))
       if abs(ref['value']-base)>1e-8 or abs(actual-expected)>max(1,abs(expected))*1e-8:fail('R2',rel,'',path,'Cube-scaling answer disagrees with the four-significant-figure value')
     except (ValueError,KeyError,IndexError,StopIteration,AttributeError,TypeError):fail('R2',rel,'',path,'Invalid mathematical-table question reference')
    for k,x in v.items():controls(x,path+'/'+k)
  controls(m)
  for t in m.get('topics',[]):
   pages=[p for i in t['items']for p in i.get('pages',[])];notes=[p for p in pages if p.get('type')=='npad'and not p.get('work')];revisions=[b for p in pages if p.get('type')=='revnotes'for s in p.get('sections',[])for b in s.get('b',[])];revision_tables=[signature(b)for b in revisions if b.get('k')=='table']
   for p in pages:
    if p.get('type')=='npad':
     counts['cards']+=1
     for index,step in enumerate(p.get('steps',[])):
      teaching=step.get('teaching',[])
      promised=re.search(r'\bhere are (?:the )?first (ten|twenty|\d+) (?:elements|cubes|squares)\b',normalized(step.get('t','')))
      if promised and (p.get('v')==2 or step.get('kind'))and not teaching and not step.get('items'):fail('R1',rel,t['id'],p['title'],'Promised numbered data has no attached structure')
      if step.get('kind')=='list'and step.get('n')is not None and len(step.get('items',[]))!=step['n']:fail('R2',rel,t['id'],p['title'],f'Promised {step["n"]}, supplied {len(step.get("items",[]))}')
      for data in teaching:
       if data['kind']!='table':continue
       counts['cardTables']+=1;width=len(data.get('cols',[]))or(len(data['rows'][0])if data.get('rows')else 0)
       if not width or any(len(row)!=width for row in data.get('rows',[])):fail('R3',rel,t['id'],p['title'],'Malformed table rows')
       if signature(data)not in revision_tables:fail('R9',rel,t['id'],p['title'],'Card table missing from revision notes')
       text=normalized(step.get('t',''));match=re.search(r'first (ten|twenty|\d+) (?:elements|cubes|squares)\b',text)
       if match:
        promised={'ten':10,'twenty':20}.get(match[1],int(match[1])if match[1].isdigit()else 0);actual=len(data['rows']);multiplicity=sum('element'in normalized(c)for c in data.get('cols',[]))or 1
        if actual*multiplicity!=promised:fail('R2',rel,t['id'],p['title'],f'First {promised} promised; table supplies {actual*multiplicity}')
      if re.search(r'\b(?:the table above|previous screen|as we saw)\b',normalized(step.get('t',''))):fail('R5',rel,t['id'],p['title'],'Cross-screen reference needs local wording')
      table_reference=r'\b(?:read|use|using|consult|from|in|look at|refer to|sum up) the table\b|\bthe table (?:gives|shows|lists|below|above)\b|\bcompare (?:\w+ ){0,4}with the table\b|\btable shown\b'
      if (p.get('v')==2 or step.get('kind'))and re.search(table_reference,normalized(step.get('t','')))and not re.search(r'table or|table and|table or a',normalized(step.get('t',''))):
       if not any(d['kind']=='table'for d in teaching):fail('R1',rel,t['id'],p['title'],'Specific table reference has no local table')
    if p.get('type')=='board':
     groups=collections.defaultdict(list)
     for b in p.get('beats',[]):
      if b.get('practiceReview')and b.get('referencePoint'):groups[(b.get('referenceExample'),b['referencePoint'])].append(b)
     for group in groups.values():
      ordered=sorted(group,key=lambda b:b.get('referencePart',1));actual=' '.join(o.get('t','')for b in ordered for o in b.get('ops',[])if o.get('o')=='w'and o.get('y',0)>105)
      if normalized(actual)!=normalized(ordered[0].get('full','')):fail('R6',rel,t['id'],p['title'],'Reference answer is truncated or starts mid-sentence')
     for b in p.get('beats',[]):
      if f.parent.name=='arabic'and f.parent.parent.name in ['grade7','grade8']:
       for o in b.get('ops',[]):
        if o.get('o')=='w'and o.get('y',0)>105 and len(o.get('t','').strip())==1 and re.search('[\u0600-\u06ff\u2066-\u2069]',o.get('t','')):fail('R7',rel,t['id'],p['title'],'Isolated Arabic glyph replaces a word')
      if b.get('practiceReview'):
       counts['reviewScreens']+=1
       if not b.get('referencePoint'):fail('R6',rel,t['id'],p['title'],'Practice answer is not linked to a complete reference point')
      # Explicit source-table contracts are enforceable without guessing the
      # meaning of arbitrary legacy drawings or unrelated numerical quantities.
      for data in b.get('teaching',[]):
       if data['kind']!='table':continue
       matching=[card for card in notes if key(card['title'])==key(p['title'])]
       if matching and not any(signature(d)==signature(data)for card in matching for s in card.get('steps',[])for d in s.get('teaching',[])if d['kind']=='table'):fail('R3',rel,t['id'],p['title'],'Authored board table missing from matching Notes Card')
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);report=dict(status='PASS'if not errors else'FAIL',counts=counts,errorCounts=collections.Counter(e['rule']for e in errors),errors=errors,reviewWarnings=warnings);(out/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(dict(status=report['status'],counts=counts,errorCounts=report['errorCounts'],reviewWarnings=len(warnings))))
 return bool(errors)
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--report-only',action='store_true');args=parser.parse_args();bad=run();raise SystemExit(0 if args.report_only else int(bad))
