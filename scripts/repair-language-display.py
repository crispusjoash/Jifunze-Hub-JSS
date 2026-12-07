"""Repair Arabic word arrays and restore contextual Kiswahili example numbers."""
import json,re,copy,sys,textwrap,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts/ar78'))
from gen import make

def transform(value,fn):
 if isinstance(value,str):return fn(value)
 if isinstance(value,list):return [transform(x,fn)for x in value]
 if isinstance(value,dict):return {k:transform(v,fn)for k,v in value.items()}
 return value

def main():
 stats=collections.Counter()
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  folder=f.parent.name;grade=int(f.parent.parent.name[-1]);m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m)
  if folder=='arabic'and grade in [7,8]and not m.get('contentRepairs',{}).get('arabicWholeWords'):
   mid=re.match(r'\d+-\d+',f.name).group();spec=make(grade,mid)[5]
   for topic,authored in zip(m['topics'],spec):
    lookup={h:items.split('|')if isinstance(items,str)else items for say,h,items in authored['beats']}
    for item in topic['items']:
     for page in item.get('pages',[]):
      if page.get('type')!='board':continue
      for beat in page['beats']:
       if beat.get('photo'):continue
       h=next((o.get('t')for o in beat['ops']if o.get('o')=='w'and o.get('y',999)<105),None)
       if h not in lookup:continue
       lines=[]
       for value in lookup[h]:lines.extend(textwrap.wrap(value,width=48,break_long_words=False,break_on_hyphens=False))
       assert len(lines)<=8,(f,h,lines)
       top=[o for o in beat['ops']if(o.get('o')=='w'and o.get('y',999)<105)or(o.get('o')=='ln'and max(o['a'][1],o['b'][1])<105)]
       beat['ops']=top+[dict(o='w',t=line,x=90,y=148+i*44,s=32,c=['blue','green','orange','pink'][i%4])for i,line in enumerate(lines)]
       stats['arabicBoards']+=1
   m.setdefault('contentRepairs',{})['arabicWholeWords']=1;stats['arabicModules']+=1
  if folder=='kiswahili':
   for topic in m.get('topics',[]):
    pages=[p for item in topic['items']for p in item.get('pages',[])];works=[p for p in pages if p.get('type')=='npad'and p.get('work')];total=len(works)
    for page in pages:
     if page.get('type')=='board':
      example=step=0
      for beat in page['beats']:
       if re.match(r'Mfano (?:\x01|\d+)\.',beat.get('say','')):example+=1;step=0
       if re.match(r'Hatua ya (?:\x01|\d+)\.',beat.get('say','')):step+=1
       def fix(s):
        s=re.sub('(?<=Mfano )\x01',str(example),s);s=re.sub('(?<=hatua ya )\x02',str(step),s);s=re.sub('(?<=Hatua ya )\x01',str(step),s)
        s=s.replace('mifano \x01',f'mifano {total}').replace('Mifano \x01',f'Mifano {total}')
        return s
       new=transform(beat,fix);beat.clear();beat.update(new)
     elif page.get('work'):
      example=works.index(page)+1
      page.update(transform(page,lambda s:s.replace('Mfano \x01',f'Mfano {example}').replace('Mifano \x01',f'Mifano {total}')))
    # Any remaining placeholder is a real unresolved defect, not an arbitrary number.
    assert not re.search(r'\\u000[12]',json.dumps(topic)),f'Unresolved numbering: {f}/{topic["id"]}'
   if m!=before:m.setdefault('contentRepairs',{})['kiswahiliNumbering']=1;stats['kiswahiliModules']+=1
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'language-display.json').write_text(json.dumps(stats,indent=2),encoding='utf-8');print(json.dumps(stats))
if __name__=='__main__':main()
