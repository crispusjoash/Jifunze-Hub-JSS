import json,re,collections,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
import mathcheck
issues=[]; subjects=[]; kinds=collections.Counter(); games=collections.Counter(); modules=[]
for mp in sorted((root/'content').glob('grade[789]/*/curriculum-map.json')):
 if mp.parent.name.startswith('_'):continue
 grade=int(mp.parts[-3][-1]); count=0
 for strand in json.loads(mp.read_text(encoding='utf8'))['strands']:
  for entry in strand['subStrands']:
   count+=1;file=entry.get('file'); path=mp.parent/(file or 'MISSING')
   if not file or not path.is_file():issues.append(dict(kind='missing-module',file=str(path)));continue
   d=json.loads(path.read_text(encoding='utf8')); rel=path.relative_to(root).as_posix()
   for field in ['topics','outcomes','game','assessment']:
    if not d.get(field):issues.append(dict(kind='missing-'+field,file=rel))
   for topic in d.get('topics',[]):
    items=topic.get('items',[])
    for ident in ['nt','nc','rv']:
     if not any(i.get('id')==ident for i in items):issues.append(dict(kind='missing-item',file=rel,topic=topic.get('id'),item=ident))
    for item in items:
     if item.get('type')=='lesson' and not item.get('pages'):issues.append(dict(kind='empty-lesson',file=rel,item=item.get('id')))
     for p in item.get('pages',[]):
      kinds[p['type']]+=1
      if p['type']=='revnotes' and not p.get('sections'):issues.append(dict(kind='empty-revision',file=rel,topic=topic.get('id')))
   games[d.get('game',{}).get('type','default')]+=1
   try:
    beats,bad=mathcheck.check(path)
    for where,message in bad:issues.append(dict(kind='board-layout',file=rel,where=where,message=message))
   except Exception as e:issues.append(dict(kind='mathcheck-error',file=rel,message=str(e)))
   modules.append(dict(file=rel,topics=len(d.get('topics',[])),title=d.get('title')))
 subjects.append(dict(grade=grade,subject=mp.parent.name,modules=count))
out=root/'test_screenshots/o';out.mkdir(parents=True,exist_ok=True)
report=dict(subjects=subjects,moduleCount=len(modules),modules=modules,pageTypes=dict(kinds),gameTypes=dict(games),issueCounts=dict(collections.Counter(i['kind'] for i in issues)),issues=issues,languageEvidence=[p.name for p in (root/'art').glob('verify-*.tsv')])
(out/'jss-finish-static.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in report.items() if k not in ['modules','issues']},ensure_ascii=False,indent=2))
