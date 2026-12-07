from pathlib import Path
import json,copy,re,shutil
root=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(root/'scripts'))
import mathcheck
changes=[]
backup=root/'test_screenshots/o/source-before-finish'
for mp in sorted((root/'content').glob('grade[789]/*/curriculum-map.json')):
 if mp.parent.name.startswith('_'):continue
 for strand in json.loads(mp.read_text(encoding='utf8'))['strands']:
  for entry in strand['subStrands']:
   path=mp.parent/entry['file'];data=json.loads(path.read_text(encoding='utf8'));modified=[]
   for topic in data['topics']:
    items=topic['items']
    if not any(i['id']=='nc' for i in items):
     source=next(i for i in items if i['id']=='nt');cards=[]
     for page in source.get('pages',[]):
      if page['type']=='npad':cards.append(copy.deepcopy(page))
      elif page['type']=='reveal':
       steps=[dict(t=point['t'],**({'pic':point['img']} if point.get('img') else {})) for point in page['points']]
       first=next((p['img'] for p in page['points'] if p.get('img')),None)
       pics=[dict(img=first,x=320,y=230,w=300)] if first else []
       cards.append(dict(type='npad',title=page['title'],steps=steps,pics=pics))
      elif page['type']=='compare':
       for side in ['a','b']:
        block=page[side];cards.append(dict(type='npad',title=block['title'],steps=[dict(t='<ul>'+''.join('<li>'+p+'</li>' for p in block['points'])+'</ul>')],pics=copy.deepcopy(block.get('pics',[]))))
     if not cards:raise ValueError('No source cards for '+str(path)+' '+topic['id'])
     items.insert(items.index(source)+1,dict(id='nc',type='lesson',title='Notes cards',pages=cards))
     modified.append('Notes cards for '+topic['id'])
    for item in items:
     for page in item.get('pages',[]):
      if page['type']!='board':continue
      revised=[]
      for beat in page['beats']:
       for op in beat.get('ops',[]):
        if op.get('o')!='w':continue
        if op.get('t')=='200 learners' and op.get('y')==510:op['y']=480;modified.append('Pie chart caption moved above footer')
        width=mathcheck.tw(op['t'],op.get('s',40));left=op['x']-width/2 if op.get('k')=='center' else op['x']-width if op.get('k')=='right' else op['x']
        if left+width>1268 and op['x']==70 and 'cables before use' in op['t']:
         op['s']=round(op.get('s',40)*(1267-op['x'])/width,2);modified.append('Electrical safety label width')
       original_say=beat.get('say','');text=(beat.get('full') or original_say) if (path.name,page['title']) in {('1-1-fire-and-data-safety.json','Firefighting Techniques'),('1-3-consumer-and-investor-protection.json','How the Government Protects Consumers, Investors and Traders'),('1-5-electrical-safety-and-first-aid.json','First Aid for Electric Shock')} else original_say
       if len(re.sub('<[^>]+>','',text))<=245:
        if len(re.sub('<[^>]+>','',original_say))>245:beat['sourceNarration']=original_say;beat['say']=text;modified.append('Full explanation retained: '+page['title'])
        revised.append(beat);continue
       parts=[];current=''
       for sentence in re.split(r'(?<=[.!?;])\s+',text):
        if len(re.sub('<[^>]+>','',current+' '+sentence))<=245:current=(current+' '+sentence).strip();continue
        if current:parts.append(current);current=''
        for word in sentence.split():
         if len(re.sub('<[^>]+>','',current+' '+word))>245:parts.append(current);current=''
         current=(current+' '+word).strip()
       if current:parts.append(current)
       for index,part in enumerate(parts):
        continuation=copy.deepcopy(beat) if index==0 else dict(ops=[],clear=False)
        continuation['say']=part
        if index==0 and text!=original_say:continuation['sourceNarration']=original_say
        if 'full' in continuation:continuation['full']=part
        revised.append(continuation)
       modified.append('Caption continued without dropping words: '+page['title'])
      page['beats']=revised
   if modified:
    rel=path.relative_to(root);dest=backup/rel;dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists():shutil.copy2(path,dest)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8');changes.append(dict(file=rel.as_posix(),changes=modified))
history=root/'test_screenshots/o/finish-content-changes.json'
previous=json.loads(history.read_text(encoding='utf8')) if history.exists() else []
by_file={item['file']:item for item in previous}
for item in changes:
 old=by_file.setdefault(item['file'],dict(file=item['file'],changes=[]))
 old['changes']=list(dict.fromkeys(old['changes']+item['changes']))
history.write_text(json.dumps(list(by_file.values()),indent=2),encoding='utf8')
print(json.dumps(dict(changedModules=len(changes),files=[m['file'] for m in changes]),indent=2))
