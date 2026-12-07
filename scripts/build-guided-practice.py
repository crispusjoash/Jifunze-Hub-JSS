"""Convert generated summary cards into clear, source-based guided practice."""
import json,re,html,textwrap,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STOP=set('what which why how when where who would should could can does do did is are the a an to for from with on in of and or you your this that these those given people important importance learn learning lesson theme main idea text key words extract identify explain discuss describe'.split())
def plain(s):return html.unescape(re.sub('<[^>]+>',' ',s or '')).strip()
def terms(s):return {w[:7]for w in re.findall(r'[^\W\d_]{4,}',plain(s).lower())if w not in STOP}

def complete_reviews(page,tasks,sw):
 current=0;seen=set();beats=[]
 for beat in page['beats']:
  match=re.match(r'(?:Worked example|Mfano|Guided practice|Jizoeze) (\d+)\.',beat.get('say',''))
  if match:current=int(match.group(1))
  if not beat.get('practiceReview')or current not in tasks:beats.append(beat);continue
  if current in seen:continue
  seen.add(current);points=tasks[current]['points']
  for i,point in enumerate(points):
   full=plain(point);lines=textwrap.wrap(full,width=54,break_long_words=False,break_on_hyphens=False)or['']
   for start in range(0,len(lines),7):
    chunk=lines[start:start+7];caption=('Hoja %d kati ya %d'if sw else'Reference point %d of %d')%(i+1,len(points))
    ops=[dict(o='w',t=caption,x=60,y=74,s=46,c='yellow')]+[dict(o='w',t=line,x=60,y=150+j*44,s=32,c='white')for j,line in enumerate(chunk)]
    beats.append(dict(say=' '.join(chunk),full=full,ops=ops,clear=True,practiceReview=True,referenceExample=current,referencePoint=i+1,referencePart=start//7+1))
 page['beats']=beats
def main():
 records=[];counts=collections.Counter()
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_')or f.parent.name in ['mathematics','integrated-science']:continue
  grade=int(f.parent.parent.name[-1]);folder=f.parent.name;m=json.loads(f.read_text(encoding='utf-8-sig'));before=json.dumps(m,sort_keys=True);sw=folder=='kiswahili'
  if grade==9 and folder=='pre-technical'and re.search(r'1-[123]$',m['id']):continue
  for t in m.get('topics',[]):
   taskmap={};nc=next((i for i in t['items']if i['id']=='nc'),None)
   if not nc:continue
   nwork=0
   for p in nc.get('pages',[]):
    work=p.get('work')
    if not work:continue
    nwork+=1
    if p.get('ptWalkthrough')or p.get('learningModel'):continue
    if not p.get('guidedPractice')and not work.get('answer','').startswith(('Summary:','Muhtasari:')):continue
    existing=p.get('guidedPractice',{});old=existing.get('originalQuestion')or plain(p['steps'][0]['t'].split('<p class="wk-go">')[0]).removeprefix('Question').strip()
    relevant=bool(terms(old)&terms(t['title']+' '+' '.join(s['line']for s in work['steps'])));goal=old if relevant else ('Jizoeze: 'if sw else 'Apply this lesson: ')+t['title']+'.'
    points=[s['line']for s in work['steps']]
    action_count=sum(bool(re.match(r'^(?:write|read|choose|look|say|use|build|compare|select|draw|sketch|practise|practice|ask|answer|take|make|check|identify|discuss|listen|repeat|andika|soma|taja|chagua|tumia|linganisha|fuata|uliza|jibu|fanya)\b',plain(s),re.I))for s in points)
    p['guidedPractice']=dict(version=1,goal=goal,mode='actions'if action_count>=max(1,len(points)/2)else'points',originalQuestion=old,questionRepaired=not relevant)
    p['title']=('Jizoeze: 'if sw else 'Guided practice: ')+t['title'];work['title']=p['title'];work['alabel']='Hoja za somo'if sw else 'Reference points';work['answer']='<ul>'+''.join('<li>'+s+'</li>'for s in points)+'</ul>'
    p['steps'][0]['t']='<div class="wk-q"><i>'+('Jizoeze'if sw else 'Practice task')+'</i><span>'+html.escape(goal)+'</span></div>'
    taskmap[nwork]=dict(goal=goal,old=old,points=points);counts[folder]+=1;records.append(dict(grade=grade,folder=folder,file=f.name,topic=t['id'],example=nwork,goal=goal,repaired=not relevant))
   if not taskmap:continue
   for item in t['items']:
    for p in item.get('pages',[]):
     if p.get('type')=='board'and ('worked examples'in p.get('title','').lower()or p.get('practiceDelivery')):
      current=0
      for b in p['beats']:
       match=re.match(r'(?:Worked example|Mfano|Guided practice|Jizoeze) (\d+)\.',b.get('say',''))
       if match:current=int(match.group(1))
       if current not in taskmap:continue
       task=taskmap[current]
       if match:
        b['say']=('Jizoeze 'if sw else 'Guided practice ')+str(current)+'. '+task['goal'];b['practiceQuestion']=True
        b['ops']=[o for o in b['ops']if not(o.get('o')=='w'and o.get('y',0)>100 and not o.get('blend'))]
        for o in b['ops']:
         if o.get('o')=='w'and o.get('y',999)<=100:o['t']='Jizoeze'if sw else 'Guided practice'
        b['ops'] +=[dict(o='w',t=line,x=60,y=145+n*36,s=28,c='yellow')for n,line in enumerate(textwrap.wrap(task['goal'],width=46))]
       elif b.get('practiceReview')or b.get('say','').startswith(('So the answer is:','Jibu ni:')):
        b['say']='Tumia hoja hizi kujizoeza.'if sw else 'Use these points in your own response. Check it against the lesson notes.';b['practiceReview']=True
        for o in b['ops']:
         if o.get('o')=='w'and(o.get('t','').startswith(('Answer:','Jibu:'))or'Summary:'in o.get('t','')or'Muhtasari:'in o.get('t','')):o['t']='Kagua hoja za somo.'if sw else 'Review the lesson points.'
      p['practiceDelivery']=True
      complete_reviews(p,taskmap,sw)
     if p.get('type')=='revnotes':
      for section in p.get('sections',[]):
       for b in section.get('b',[]):
        if b.get('k')=='wk'and b.get('n')in taskmap:
         task=taskmap[b['n']];b['q']=[task['goal']];b['isPractice']=True;b['a']='<ul>'+''.join('<li>'+s+'</li>'for s in task['points'])+'</ul>'
  if json.dumps(m,sort_keys=True)!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 out=ROOT/'test_screenshots/guided-practice';out.mkdir(parents=True,exist_ok=True);report=dict(pages=len(records),subjects=counts,repairedQuestions=sum(r['repaired']for r in records),records=records);(out/'build-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:v for k,v in report.items()if k!='records'}))
if __name__=='__main__':main()
