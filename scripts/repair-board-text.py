"""Recover clipped board wording from its local authored lesson, then wrap it.

No invented sentence endings: unresolved text stays visible in the report.
"""
import argparse,collections,copy,html,json,re
from pathlib import Path
from PIL import ImageFont
ROOT=Path(__file__).resolve().parents[1]
FONT=ROOT/'app/fonts/Kalam-Bold.ttf'
fonts={}
def font(size):
 size=round(size)
 if size not in fonts:fonts[size]=ImageFont.truetype(str(FONT),size)
 return fonts[size]
def plain(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',str(s)))).strip()
def strings(value):
 if isinstance(value,str):
  yield plain(value)
  if 'wk-q'in value:
   yield re.sub(r'^Question\s*','',plain(value.split('<p class="wk-go">')[0]))
  for part in re.findall(r'<(?:b|strong|h[234])[^>]*>(.*?)</(?:b|strong|h[234])>',value,re.S):yield plain(part)
 elif isinstance(value,list):
  for v in value:yield from strings(v)
 elif isinstance(value,dict):
  if isinstance(value.get('q'),list):yield ' '.join(plain(v)for v in value['q'])
  for key,v in value.items():
   if key not in ('ops','textRepair'):yield from strings(v)
def width(text,size):return font(size).getlength(text)
def wrap(text,size,max_width):
 lines=[];line=''
 for word in text.split():
  candidate=(line+' '+word).strip()
  if line and width(candidate,size)>max_width:lines.append(line);line=word
  else:line=candidate
 if line:lines.append(line)
 return lines
def recover(text,candidates,say):
 prefix=re.sub(r'(?:\s*…|\.{3})$','',text).strip();lead=''
 match=re.match(r'^(•\s*|\d+\s+(?=[A-Za-z])|[Aa]nswer:\s*)(.*)',prefix)
 if match:lead=match[1];prefix=match[2]
 if prefix.casefold().startswith(('what does a normal working','pick up glass and sharp','strength, looks, cost and')):
  position=say.casefold().find(prefix.casefold())
  if position>=0:return lead+re.split(r'(?<=[.?!])\s+',say[position:],maxsplit=1)[0]
 candidates=list(candidates)
 spoken=re.sub(r'^(?:Step\s+\d+\.\s*|So the answer is:?\s*)','',say,flags=re.I)
 candidates.append(spoken)
 options=[]
 for candidate in candidates:
  if not candidate or candidate.endswith(('…','...')):continue
  if candidate.casefold().replace('ksh','sh').startswith(prefix.casefold().replace('ksh','sh'))and len(candidate)>len(prefix)+1:
   options.append(candidate)
 if not options:return None
 return lead+min(options,key=len)
def main(apply=False):
 counts=collections.Counter();unresolved=[];changed_pages=[];repairs=[]
 for file in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if file.parent.name.startswith('_'):continue
  grade=file.parent.parent.name;folder=file.parent.name
  in_scope=(grade=='grade7'and folder=='mathematics')or(grade in ('grade8','grade9')and folder=='pre-technical')or(grade=='grade8'and folder=='mandarin'and file.name.startswith('3-2-reading-places'))
  if not in_scope:continue
  module=json.loads(file.read_text(encoding='utf-8'));before=copy.deepcopy(module)
  for topic in module.get('topics',[]):
   topic_candidates=list(strings(topic))
   works={int(match[1]):p['work']for it in topic['items']for p in it.get('pages',[])if p.get('work')for match in [re.match(r'Worked example (\d+)',p.get('title',''))]if match}
   for it in topic['items']:
    for p in it.get('pages',[]):
     if p.get('type')=='revnotes':
      for section in p.get('sections',[]):
       for block in section.get('b',[]):
        if block.get('k')=='wk'and block.get('n')in works and re.search(r'…|\.{3}',str(block.get('a',''))):
         block['a']=works[block['n']]['answer'];counts['revisionWorkedAnswers']+=1
   for item in topic['items']:
    for page in item.get('pages',[]):
     if page.get('type')!='board':continue
     changed=False
     peers=[p for it in topic['items']for p in it.get('pages',[])if p.get('type')!='board'and p.get('title')==page.get('title')]
     preferred=[s for p in peers for s in strings(p)]
     work_number=None
     for beat in page.get('beats',[]):
      heading=next((op.get('t','')for op in beat.get('ops',[])if op.get('o')=='w'and re.match(r'Worked example \d+',op.get('t',''))),'')
      match=re.match(r'Worked example (\d+)',heading)
      if match:work_number=int(match[1])
      if work_number in works and re.match(r'So the answer is',beat.get('say',''))and re.search(r'…|\.{3}',beat['say']):
       answer=works[work_number]['answer'];items=re.findall(r'<li[^>]*>(.*?)</li>',answer,re.S);answer='; '.join(plain(x)for x in items)if items else plain(answer)
       if not re.search(r'…|\.{3}',answer):
        beat['say']='So the answer is: '+answer
        if 'full'in beat:beat['full']=beat['say']
        beat['clear']=True;beat['answerOnly']=True;beat['ops']=[{'o':'w','t':f'Worked example {work_number}: answer','x':60,'y':74,'s':40,'c':'green'}]+[{'o':'w','t':line,'x':70,'y':150+i*38,'s':32,'c':'green'}for i,line in enumerate(wrap(answer,32,1150))]
        counts['completeWorkedAnswerFrames']+=1;changed=True
      new=[]
      for op in beat.get('ops',[]):
       if op.get('o')!='w':new.append(op);continue
       old=op.get('t','');restored=False
       if re.search(r'(?:…|\.{3})$',old)and len(old)>8:
        full=page['title']if op.get('y',0)<105 and page['title'].startswith(re.sub(r'(?:\s*…|\.{3})$','',old))else recover(old,preferred or topic_candidates,beat.get('full',beat.get('say','')))
        if not full:full=recover(old,topic_candidates,beat.get('full',beat.get('say','')))
        if full:
         op['t']=full;op['textRepair']={'from':old,'source':'local authored lesson'};counts['restoredLines']+=1;restored=True;changed=True
         repairs.append({'file':file.relative_to(ROOT).as_posix(),'topic':topic['id'],'page':page['title'],'from':old,'to':full})
        elif re.search(r'[A-Za-z]{3}[^\d]*[.\u2026]$',old):
         unresolved.append({'file':file.relative_to(ROOT).as_posix(),'topic':topic['id'],'page':page['title'],'text':old,'say':beat.get('say','')})
       text=op['t'];size=op.get('s',42);x=op.get('x',0);center=op.get('k')=='center';available=min(x-24,1256-x)*2 if center else x-24 if op.get('k')=='right' else 1256-x
       # Markup has its own mathematical metrics; the three measured overflow
       # defects and the recovered prose are plain text.
       targeted_overflow=(file.parent.name=='pre-technical'and file.name.startswith(('1-3-consumer','2-1-oblique')))or(file.parent.name=='mandarin'and file.name.startswith('3-2-reading-places'))
       overflow=targeted_overflow and not re.search(r'\\f\{|\^|_\{',text)and width(text,size)>available
       if targeted_overflow and '你要去商场做什么'in text and '? 'in text:
        chinese,pinyin=text.split('? ',1);rows=[chinese+'?',pinyin]
        for index,row in enumerate(rows):new.append(dict(op,t=row,y=min(op['y'],200)+index*round(size*1.2)))
        counts['wrappedLines']+=1;changed=True;continue
       if not restored and not(overflow and targeted_overflow):new.append(op);continue
       if op.get('y',0)<105:
        while size>24 and width(text,size)>available:size-=1
        op['s']=size;op['layoutExact']=True;new.append(op);continue
       boxes=[b for b in beat.get('ops',[])if b.get('o')=='bx'and b.get('x',0)<x<b.get('x',0)+b.get('w',0)and b.get('y',0)<op.get('y',0)<b.get('y',0)+b.get('h',0)]
       if boxes:
        box=min(boxes,key=lambda b:b['w']);available=min(available,box['w']-32);size=min(size,26)
       elif restored:size=min(size,24 if text.startswith('•')and width(text,min(size,32))>available else 32)
       if re.match(r'answer:',text,re.I)and width(text,size)>available:
        # A complete answer gets its own clear frame instead of overlapping
        # the working retained from earlier beats.
        beat['clear']=True;beat['answerOnly']=True;new=[{'o':'w','t':'Answer','x':60,'y':74,'s':44,'c':'green'}]
        op=dict(op,x=70,y=160,k=None,s=32);x=70;center=False;size=32;available=1160
       lines=wrap(text,size,max(available,100));dy=round(size*1.18);y=op.get('y',180)
       if boxes and len(lines)>1:
        size=min(size,24);lines=wrap(text,size,available);dy=round(size*1.18);y=boxes[0]['y']+size+2
       if y+dy*(len(lines)-1)>490:y=490-dy*(len(lines)-1)
       for number,line in enumerate(lines):
        row=dict(op,t=line,s=size,y=y+number*dy,layoutExact=True);row.pop('k',None)if row.get('k')is None else None;new.append(row)
       if len(lines)>1:counts['wrappedLines']+=1
       changed=True
      beat['ops']=new
     if changed:changed_pages.append({'file':file.relative_to(ROOT).as_posix(),'topic':topic['id'],'page':page['title']})
     match=re.match(r'Drawing example (\d+)',page.get('title',''))
     if match and page['beats'][-1].get('answerOnly')and int(match[1])in works:
      work=works[int(match[1])];ref=work.get('diagram','');parts=re.fullmatch(r'((?:fb[789]_|g[789]m_).*)_(\d+)',ref)
      if parts and int(parts[2])==len(page['beats'])-1:
       work['diagram']=parts[1]+'_'+str(len(page['beats'])-2);counts['workingDiagramFrames']+=1
  if module!=before:
   counts['modulesChanged']+=1
   if apply:file.write_text(json.dumps(module,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 out=ROOT/'test_screenshots/release-repairs';out.mkdir(parents=True,exist_ok=True)
 report={'applied':apply,'counts':dict(counts),'unresolved':unresolved,'pages':changed_pages,'repairs':repairs};(out/('board-text.json'if apply else'board-text-proposed.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'counts':dict(counts),'unresolved':len(unresolved)}))
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');main(parser.parse_args().apply)
