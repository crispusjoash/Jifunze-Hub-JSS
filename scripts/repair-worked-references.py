"""Put required reference data on each question's own board/card/revision screen."""
import json,re,html,textwrap,math,copy,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def plain(s):return html.unescape(re.sub('<[^>]+>',' ',s)).strip()
def table(caption,cols,rows):return dict(kind='table',caption=caption,cols=cols,rows=[[str(v)for v in row]for row in rows],source='question-data')
def table_ops(data):
 cols=data['cols'];rows=[cols]+data['rows'];x,y,w,h=690,145,540,min(46,360/len(rows));cw=w/len(cols);ops=[]
 for i in range(len(rows)+1):ops.append(dict(o='ln',a=[x,y+i*h],b=[x+w,y+i*h],c='grey',width=2))
 for j in range(len(cols)+1):ops.append(dict(o='ln',a=[x+j*cw,y],b=[x+j*cw,y+len(rows)*h],c='grey',width=2))
 for i,row in enumerate(rows):
  for j,value in enumerate(row):ops.append(dict(o='w',t=value,x=x+(j+.5)*cw,y=y+(i+.68)*h,s=23 if len(cols)<5 else 19,c='yellow'if i==0 else'white',k='center'))
 return ops
def markup(data):
 if data['kind']!='table':return''
 return '<table><thead><tr>'+''.join('<th>'+html.escape(c)+'</th>'for c in data['cols'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(c)+'</td>'for c in row)+'</tr>'for row in data['rows'])+'</tbody></table>'
def pie():
 cx,cy,r=950,310,142;points=[[cx,cy]]+[[cx+r*math.cos(math.radians(-90+i)),cy+r*math.sin(math.radians(-90+i))]for i in range(55)];return dict(kind='boardfig',caption='Rice sector: 54° out of 360°; 200 learners',source='question-data',ops=[dict(o='pg',pts=points,close=True,c='orange',fill='#a36c3b',width=3),dict(o='ci',x=cx,y=cy,r=r,c='white',width=3),dict(o='w',t='54° rice',x=1140,y=205,s=30,c='orange'),dict(o='w',t='Other: 306°',x=900,y=340,s=28,c='white'),dict(o='w',t='200 learners',x=cx,y=510,s=30,c='yellow',k='center')])
def references(grade,mid,topic,n,p):
 if (grade,mid,topic,n)==(7,'5-1','t1',2):return [table('Frequency table',['Mark','Frequency'],[[5,5],[6,5],[7,7],[8,3]])]
 if (grade,mid,topic,n)==(7,'5-1','t3',3):return [table('Goals in five matches',['Match','Goals'],enumerate([2,0,3,1,4],1))]
 if (grade,mid,topic,n)==(7,'5-1','t4',2):return [pie()]
 if (grade,mid,topic,n)==(8,'1-4','t1',4):return [table('Squares-table extract',['Row','0','1','2'],[[str(base)]+[f'{(base+j/100)**2:.4f}'for j in range(3)]for base in [3.3,3.4,3.5]])]
 if grade==8 and mid=='5-1'and topic=='t3'and n in [1,2]:return [table('Rainfall data',['Month','Rainfall (mm)'],zip(['Jan','Feb','Mar','Apr'],[20,35,25,45]))]
 return None
def main():
 stats=collections.Counter()
 for grade,mid in [(7,'5-1'),(8,'1-4'),(8,'5-1'),(9,'1-2')]:
  f=next((ROOT/'content'/f'grade{grade}'/'mathematics').glob(mid+'-*.json'));m=json.loads(f.read_text(encoding='utf-8'));before=copy.deepcopy(m)
  for topic in m['topics']:
   if grade==9 and topic['id']=='t1':
    from mathboard import TBL
    cubes=table('The first ten cubes',['n','n³'],[[n,n**3]for n in range(1,11)])
    for item in topic['items']:
     for p in item.get('pages',[]):
      if p.get('type')=='npad'and not p.get('work'):
       for step in p['steps']:
        if 'first ten cubes'in plain(step.get('t','')).lower():step.update(kind='table',table=cubes,teaching=[cubes])
      if p.get('type')=='board':
       for beat in p['beats']:
        if 'first ten cubes'in beat.get('say','').lower():
         top=[o for o in beat['ops']if(o.get('o')=='w'and o.get('y',999)<105)or(o.get('o')=='ln'and max(o['a'][1],o['b'][1])<105)];beat['ops']=top+TBL([cubes['cols']]+cubes['rows'],400,130,180,33,s=24);beat['teaching']=[cubes]
   works=[p for i in topic['items']for p in i.get('pages',[])if p.get('type')=='npad'and p.get('work')];lookup={}
   for n,p in enumerate(works,1):
    data=references(grade,mid,topic['id'],n,p)
    if data:p['work']['referenceTeaching']=data;lookup[n]=(p,data);stats['workedCards']+=1
    if data:
     p['steps'][0]['t']=p['steps'][0]['t'].replace('the table above','the table shown')
   if not lookup:continue
   for item in topic['items']:
    for p in item.get('pages',[]):
     if p.get('type')=='board':
      for b in p['beats']:
       match=re.match(r'Worked example (\d+)\.',b.get('say',''))
       if not match or int(match.group(1))not in lookup:continue
       n=int(match.group(1));card,data=lookup[n];question=plain(card['steps'][0]['t'].split('<p class="wk-go">')[0]).removeprefix('Question').strip();lines=textwrap.wrap(question,width=31,break_long_words=False)
       top=[o for o in b['ops']if(o.get('o')=='w'and o.get('y',999)<105)or(o.get('o')=='ln'and max(o['a'][1],o['b'][1])<105)]
       b['ops']=top+[dict(o='w',t=line,x=50,y=150+j*42,s=30,c='yellow')for j,line in enumerate(lines)]
       for d in data:b['ops']+=table_ops(d)if d['kind']=='table'else d['ops']
       b['referenceTeaching']=data;b['say']=b['say'].replace('the table above','the table shown');stats['watchQuestions']+=1
     if p.get('type')=='revnotes':
      for section in p['sections']:
       for b in section.get('b',[]):
        if b.get('k')=='wk'and b.get('n')in lookup:
         card,data=lookup[b['n']];b['referenceTeaching']=data;b['q']=[q.replace('the table above','the table shown')for q in b['q']if not q.startswith('<table>')]+[markup(d)for d in data if d['kind']=='table'];b.pop('img',None);stats['revisionQuestions']+=1
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'worked-references.json').write_text(json.dumps(stats,indent=2),encoding='utf-8');print(json.dumps(stats))
if __name__=='__main__':main()
