import json,re,copy,html,textwrap,collections
from pathlib import Path
from language_alignment import MAIN,PURPOSE,READER,MAIN_QUIZ,PURPOSE_QUIZ,align_generated_headings
from assessment_helpers import questions_for_assessment
ROOT=Path(__file__).resolve().parents[1]

def pages(t):return [p for i in t['items']for p in i.get('pages',[])]
def insert_lesson(t,title,beats):
 nt=next(i for i in t['items']if i['id']=='nt');nc=next(i for i in t['items']if i['id']=='nc');headings={re.sub('<[^>]+>','',s.get('t','')).strip()for p in nc.get('pages',[])for s in p.get('steps',[])}
 if any(p.get('contentRepair')==title for p in nc['pages']):return
 board=[];steps=[]
 for say,h,items in beats:
  ops=[dict(o='w',t=h,x=60,y=74,s=48,c='yellow')]+[dict(o='w',t=line,x=90,y=150+j*43,s=32,c='white')for j,line in enumerate(items)]
  board.append(dict(say=say,full=say,clear=True,ops=ops));steps.append(dict(t='<h4>'+html.escape(h)+'</h4><p>'+html.escape(say)+'</p>'))
 nt['pages'].insert(0,dict(type='board',title=title,beats=board,contentRepair=title));nc['pages'].insert(0,dict(type='npad',title=title,steps=steps,contentRepair=title))
 for p in pages(t):
  if p.get('type')=='revnotes':p['sections'].insert(0,dict(t='q',h=title,b=[dict(k='p',p='<b>'+html.escape(h)+'.</b> '+html.escape(say))for say,h,items in beats],contentRepair=title))

def questions(spec,title):return [dict(topic=title,q=q,options=[dict(text=ok,correct=True)]+[dict(text=x,correct=False)for x in bad])for kind,q,ok,bad in spec]

def main():
 counts=collections.Counter()
 for f in sorted((ROOT/'content').glob('grade[789]/*/[23]-[0-9]*.json')):
  if f.parent.name not in ['french','german']:continue
  m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m)
  if m.get('contentRepairs',{}).get('languageAlignment'):
   if align_generated_headings(m):f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
   continue
  skill=f.name[0];t1,t2,t3=m['topics'][:3]
  if skill=='2':
   # Move whole teaching/quiz surfaces, retaining each target outcome and menu id.
   primary=[p for p in pages(t1)if p.get('type')=='npad'and not p.get('work')]
   if any('pronunciation' in p.get('title','').lower()or'reading aloud'in p.get('title','').lower()for p in primary):t1['items'],t3['items']=t3['items'],t1['items']
   model=next((p for p in pages(t2)if p.get('type')=='board'and not p.get('practiceDelivery')),None)
   beats=[MAIN]
   if model:
    first=next((b for b in model['beats']if not b.get('photo')),None)
    if first:
     text=first.get('full',first.get('say',''));beats.append((text,'Read the model text',['read once for the main idea','read again for supporting details','check the meaning in context']))
   insert_lesson(t1,'Finding the main idea',beats);quiz=next(i for i in t1['items']if i.get('type')=='quiz');quiz['questions']=questions(MAIN_QUIZ,t1['title'])+quiz['questions'][2:];counts['readingModules']+=1
  else:
   insert_lesson(t3,'Why writing matters',[PURPOSE,READER]);quiz=next(i for i in t3['items']if i.get('type')=='quiz');quiz['questions']=questions(PURPOSE_QUIZ,t3['title'])+quiz['questions'][2:];counts['writingModules']+=1
  for topic in m['topics']:
   for item in topic['items']:
    if item.get('type')=='quiz':
     item['id']=topic['id']+'q'
     for q in item.get('questions',[]):q['topic']=topic['title']
    for p in item.get('pages',[]):
     if p.get('type')=='revnotes':
      out=next((o for o in m.get('outcomes',[])if isinstance(o,dict)and o.get('id')==topic.get('outcome')),None)
      if out:p['outcome']=out.get('text',p.get('outcome',''))
  if isinstance(m.get('assessment'),dict)and 'questions'in m['assessment']:m['assessment']['questions']=questions_for_assessment(m)
  align_generated_headings(m)
  m.setdefault('contentRepairs',{})['languageAlignment']=1
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'language-alignment.json').write_text(json.dumps(counts,indent=2),encoding='utf-8');print(json.dumps(counts))
if __name__=='__main__':main()
