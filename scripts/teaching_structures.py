"""Recover authored board tables/figures without flattening them into text cells."""
import copy,html,re,collections

def plain(s):return html.unescape(re.sub('<[^>]+>',' ',s or '')).strip()
def key(s):return re.sub(r'[^\w]+',' ',plain(s).lower()).strip()
def heading(beat):return next((o.get('t','')for o in beat.get('ops',[])if o.get('o')=='w'and o.get('y',999)<105),'')

def structure(beat):
 if beat.get('teaching'):return copy.deepcopy(beat['teaching'][0])
 ops=beat.get('ops',[]);groups=collections.defaultdict(set)
 preserve_ink=bool(re.search(r'sieve|crossing out|stave|staff',beat.get('full',beat.get('say','')),re.I))
 for o in ops:
  if o.get('o')=='ln'and abs(o['a'][1]-o['b'][1])<.1 and o['a'][1]>=105 and abs(o['a'][0]-o['b'][0])>100:
   groups[tuple(round(v,1)for v in sorted([o['a'][0],o['b'][0]]))].add(round(o['a'][1],1))
 for (left,right),ys in sorted(groups.items(),key=lambda kv:len(kv[1]),reverse=True):
  if preserve_ink:break
  ys=sorted(ys)
  if len(ys)<3:continue
  xs=sorted({round(o['a'][0],1)for o in ops if o.get('o')=='ln'and abs(o['a'][0]-o['b'][0])<.1 and left<=o['a'][0]<=right and min(o['a'][1],o['b'][1])<=ys[0]+1 and max(o['a'][1],o['b'][1])>=ys[-1]-1})
  if len(xs)<3 or abs(xs[0]-left)>1 or abs(xs[-1]-right)>1:continue
  cells=[[[]for _ in xs[1:]]for _ in ys[1:]];colors=[]
  for o in ops:
   if o.get('o')!='w':continue
   x,y=o.get('x',0),o.get('y',0)
   if not(left<=x<=right and ys[0]<y<ys[-1]):continue
   r=next((i for i in range(len(ys)-1)if ys[i]<y<=ys[i+1]),None);c=next((i for i in range(len(xs)-1)if xs[i]<=x<xs[i+1]),None)
   if r is not None and c is not None:
    cells[r][c].append((y,x,str(o.get('t',''))))
    if r==0:colors.append(o.get('c'))
  rows=[[' '.join(t[2]for t in sorted(cell))for cell in row]for row in cells]
  if not any(any(row)for row in rows):continue
  header=bool(colors)and all(rows[0])and all(c in ['yellow','#ffe97f','#ffdc7c']for c in colors)
  if not header and sum(bool(c)for row in rows for c in row)<.7*len(rows)*len(rows[0]):continue
  return dict(kind='table',caption=heading(beat),cols=rows[0]if header else[],rows=rows[1:]if header else rows,source='authored-board')
 # Preserve a real drawing, music stave, chart or matrix with its labels.
 meaningful=any(o.get('o')in ['ax','nl','mat','bar','ci','ov','pg','arc','dt']for o in ops)
 lines=[o for o in ops if o.get('o')=='ln'and max(o['a'][1],o['b'][1])>105]
 body_text=[o for o in ops if o.get('o')=='w'and o.get('y',0)>=105]
 promise=re.search(r'here (?:are|is)|the (?:table|receipt|marks|arrangements|field book)|first (?:ten|twenty)|cross.section',beat.get('full',beat.get('say','')),re.I)
 meaningful=meaningful or len(lines)>=3 or bool(promise and len(body_text)>=2)
 if meaningful:
  body=[copy.deepcopy(o)for o in ops if o.get('o')!='im'and not(o.get('o')=='w'and o.get('y',999)<105)and not(o.get('o')=='ln'and max(o['a'][1],o['b'][1])<=105)]
  return dict(kind='boardfig',caption=heading(beat),ops=body,source='authored-board')
 return None

def structures(beat):
 if beat.get('teaching'):return copy.deepcopy(beat['teaching'])
 data=structure(beat)
 return [data]if data else[]

def revision_block(data):
 if data['kind']=='table':return dict(k='table',cols=[html.escape(c)for c in data['cols']],rows=[[html.escape(c)for c in row]for row in data['rows']],cap=data['caption'],auto=1,teachingSource='authored-board')
 return dict(k='boardfig',ops=data['ops'],cap=data['caption'],auto=1,teachingSource='authored-board')
