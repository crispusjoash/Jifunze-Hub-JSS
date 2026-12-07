"""Remove authoring role tags from reasoning fields, preserving valid answers called Text.
The source tuples and compiled modules are both corrected; backup precedes any write.
"""
from pathlib import Path
import json,re,copy,html,ast
ROOT=Path(__file__).resolve().parents[1]
BAD=re.compile(r'^(?:text|heading|pictures?|use)\.?$',re.I)
def plain(value):return html.unescape(re.sub('<[^>]*>',' ',value or '')).strip()
def norm(value):return re.sub(r'\W+','',plain(value)).lower()
def question(page):
 text=page.get('steps',[{}])[0].get('t','');match=re.search(r'<span[^>]*>(.*?)</span>',text,re.S)
 return norm(page.get('guidedPractice',{}).get('goal') or (match.group(1) if match else text))
def main():
 backup=ROOT/'test_screenshots/o/answer-use-role-tags-source-before';changes=[];total=0
 for file in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if '_prekit' in str(file):continue
  module=json.loads(file.read_text(encoding='utf-8-sig'));before=copy.deepcopy(module);affected=set();count=0
  for topic in module.get('topics',[]):
   pages=[p for item in topic['items'] for p in item.get('pages',[])]
   for page in pages:
    if not page.get('work'):continue
    for step in page['work'].get('steps',[]):
     if BAD.fullmatch(plain(step.get('why',''))):step['why']='';count+=1;affected.add(question(page))
    if question(page)==norm('How do you recognise a hazardous product?'):
     page['work']['answer']='Check the hazard symbols and read the written warnings on the product label.'
     if len(page['work']['steps'])>=2:
      page['work']['steps'][0]['why']='Hazard symbols show the type of danger.'
      page['work']['steps'][1]['why']='Written warnings explain the precautions to take.'
   for page in pages:
    if page.get('type')=='revnotes':
     for section in page['sections']:
      for block in section.get('b',[]):
       if block.get('k')!='wk':continue
       for step in block.get('steps',[]):
        if len(step)>1 and BAD.fullmatch(plain(step[1])):step[1]='';count+=1
    if page.get('type')=='board':
     active=False
     for beat in page['beats']:
      match=re.match(r'^(?:Worked example|Guided practice|Mfano|Jizoeze)\s+\d+\.\s*(.*)',beat.get('say',''),re.I)
      if match:active=norm(match.group(1)) in affected
      if active:
       for key in ('say','full'):
        if key in beat:beat[key]=re.sub(r'\s+(?:Text|Heading|Pictures?|Use)\.$','',beat[key])
       beat['ops']=[op for op in beat['ops'] if not(op.get('o')=='w' and BAD.fullmatch(plain(str(op.get('t','')))))]
  if before!=module:
   relative=file.relative_to(ROOT);target=backup/relative;target.parent.mkdir(parents=True,exist_ok=True)
   if not target.exists():target.write_text(json.dumps(before,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
   file.write_text(json.dumps(module,ensure_ascii=False,indent=2)+'\n',encoding='utf8');changes.append(dict(file=relative.as_posix(),roleTags=count));total+=count
 # Correct the authoring tuples without changing actual answer strings.
 for file in (ROOT/'scripts/workedx').glob('*.py'):
  source=file.read_text(encoding='utf8');tree=ast.parse(source);lines=source.splitlines(keepends=True);starts=[0]
  for line in lines:starts.append(starts[-1]+len(line))
  edits=[]
  for node in ast.walk(tree):
   if not isinstance(node,ast.Tuple) or len(node.elts)!=3 or not isinstance(node.elts[1],ast.List):continue
   for step in node.elts[1].elts:
    if not isinstance(step,ast.Tuple) or len(step.elts)!=2:continue
    why=step.elts[1]
    if isinstance(why,ast.Constant) and isinstance(why.value,str) and BAD.fullmatch(why.value):edits.append((starts[why.lineno-1]+len(lines[why.lineno-1].encode('utf8')[:why.col_offset].decode('utf8')),starts[why.end_lineno-1]+len(lines[why.end_lineno-1].encode('utf8')[:why.end_col_offset].decode('utf8'))))
  for start,end in sorted(set(edits),reverse=True):source=source[:start]+"''"+source[end:]
  if file.name=='y4_pts.py':source=source.replace("'Warning signs.'","'Hazard symbols show the type of danger.'").replace("'By labels and symbols'","'Check the hazard symbols and read the written warnings on the product label.'").replace("('Warnings like \"keep away from children\"', '')","('Warnings like \"keep away from children\"', 'Written warnings explain the precautions to take.')")
  if source!=file.read_text(encoding='utf8'):
   target=backup/file.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True)
   if not target.exists():target.write_bytes(file.read_bytes())
   file.write_text(source,encoding='utf8')
 report=dict(modules=len(changes),roleTags=total,changes=changes)
 (ROOT/'test_screenshots/o/answer-use-role-tag-repair-2026-11-29.json').write_text(json.dumps(report,indent=2),encoding='utf8');print(json.dumps(dict(modules=len(changes),roleTags=total)))
if __name__=='__main__':main()
