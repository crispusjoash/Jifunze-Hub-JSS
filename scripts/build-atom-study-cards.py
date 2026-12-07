"""Reference study-card set, using the original science author's element data."""
import ast,json,copy,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 constants={}
 for node in ast.parse((ROOT/'scripts/sci/s_1_1.py').read_text(encoding='utf-8')).body:
  if isinstance(node,ast.Assign)and len(node.targets)==1 and isinstance(node.targets[0],ast.Name)and node.targets[0].id in ['EL','ARR']:constants[node.targets[0].id]=ast.literal_eval(node.value)
 f=ROOT/'content/grade9/integrated-science/1-1-structure-of-the-atom.json';m=json.loads(f.read_text(encoding='utf-8'));before=copy.deepcopy(m);t=m['topics'][1]
 pages=[p for i in t['items']for p in i.get('pages',[])];card=next(p for p in pages if p.get('type')=='npad'and not p.get('work'));board=next(p for p in pages if p.get('type')=='board'and p.get('title')=='Atomic number and mass number')
 def frame(index):
  ops=[copy.deepcopy(o)for o in board['beats'][index]['ops']if not(o['o']=='w'and o.get('y',999)<105)and not(o['o']=='ln'and max(o['a'][1],o['b'][1])<=105)]
  return dict(kind='boardfig',caption=['Sodium: Z = 11, A = 23','Sodium particle counts'][index],ops=ops,source='authored-board')
 def table(start,end):return dict(kind='table',caption=f'Elements {start+1} to {end}',cols=['Element','Symbol','Z','A'],rows=[[str(x)for x in row]for row in constants['EL'][start:end]],source='authored-table-data')
 first,second=table(0,10),table(10,20);calcium=copy.deepcopy(second);calcium['hl']=dict(row=9)
 values=[
  ('idea','Z and A','An element’s <b>atomic number Z</b> is its number of protons. Its <b>mass number A</b> is protons plus neutrons.<br>Sodium: Z = 11, A = 23.',frame(0)),
  ('rule','Count the particles','In a neutral atom, electrons = protons.<br><b>Neutrons = A − Z.</b><br>Sodium: 23 − 11 = 12 neutrons.',frame(1)),
  ('table','Elements 1 to 10','The table gives atomic number Z and mass number A for the first ten elements. Hydrogen has one proton and no neutrons. Mass number A is a whole number.',first),
  ('table','Elements 11 to 20','Read Z and A from the table to count the particles in an atom. In a neutral atom, the electron count equals Z.',second),
  ('example','Using the table','<b>Calcium:</b> Z = 20, A = 40.<br>Neutrons = A − Z<br>= 40 − 20<br><b>20 neutrons.</b><br>A neutral calcium atom also has 20 protons and 20 electrons.',calcium)
 ]
 card['v']=2;card['src']=dict(page=board['title']);card['studyTemplate']=1;card['steps']=[]
 for kind,h,text,data in values:
  step=dict(kind=kind,h=h,t='<h4>'+h+'</h4><p>'+text+'</p>',teaching=[data])
  if data['kind']=='table':step['table']=data
  card['steps'].append(step)
 for index,data in [(2,first),(3,second)]:board['beats'][index]['teaching']=[data]
 # Keep complete particle-count tables in revision notes using the same data.
 for p in pages:
  if p.get('type')=='revnotes':
   for sec in p['sections']:
    for b in sec.get('b',[]):
     if b.get('k')=='table'and b.get('cap')in ['Elements 1 to 10','Elements 11 to 20']:
      data=first if b['cap']=='Elements 1 to 10'else second;b.update(cols=data['cols'],rows=data['rows'])
 # The author supplies all twenty arrangements as typed constants. These are
 # much more readable as a paged table than as a reduced full-board image.
 electron=m['topics'][2];data=dict(kind='table',caption='Electron arrangements of the first twenty elements',cols=['Element','Symbol','Electrons in each shell'],rows=[[name,symbol,constants['ARR'][z]]for name,symbol,z,a in constants['EL']],source='authored-table-data')
 for item in electron['items']:
  for p in item.get('pages',[]):
   if p.get('type')=='npad'and not p.get('work'):
    for step in p['steps']:
     if 'arrangements of the first twenty' in re.sub('<[^>]+>','',step.get('t','')).lower():step.update(kind='table',table=data,teaching=[data])
   if p.get('type')=='board':
    for b in p['beats']:
     if 'arrangements of the first twenty'in b.get('say','').lower():b['teaching']=[data]
   if p.get('type')=='revnotes'and not any(b.get('atomArrangementData')for s in p['sections']for b in s.get('b',[])):p['sections'][0]['b'].append(dict(k='table',cols=data['cols'],rows=data['rows'],cap=data['caption'],atomArrangementData=True))
 if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('Atom study cards: 5 steps; 20 element records and 20 electron arrangements retained.')
if __name__=='__main__':main()
