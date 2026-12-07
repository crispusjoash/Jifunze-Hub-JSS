"""Repair legacy cube-root spelling and preserve the lesson table's precision.

Only the two affected Grade 9 modules are migrated. Numeric answer fields and
unrelated rounded values are left unchanged; the generators contain the same fix.
"""
import copy,json,math,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def repair(value):
 if isinstance(value,str):
  value=value.replace('^3√','∛')
  # Keep the quoted table entry consistent with its four-figure extract.
  if '43.6' in value:value=re.sub(r'(?<![\d.])3\.52(?!\d)','3.520',value)
  return value
 if isinstance(value,list):return [repair(v)for v in value]
 if not isinstance(value,dict):return value
 value={k:repair(v)for k,v in value.items()}
 rows=value.get('rows');cols=value.get('cols')
 if isinstance(rows,list)and cols and len(cols)==11 and [str(c)for c in cols[1:]]==list('0123456789'):
  # Match the authored cube-root extract by its data, not by an arbitrary
  # caption. It has been copied into cards, board metadata and revision notes.
  for row in rows:
   if not isinstance(row,list)or len(row)!=11:continue
   try:
    base=float(row[0])
    if 40<=base<=44 and all(abs(float(cell)-math.cbrt(base+j/10))<.00051 for j,cell in enumerate(row[1:])):
     row[1:]=[format(float(cell),'.3f')for cell in row[1:]]
    elif 4<=base<=4.3 and all(abs(float(cell)-(base+j/100)**3)<.0051 for j,cell in enumerate(row[1:])):
     row[1:]=[format(float(cell),'.2f')for cell in row[1:]]
   except (ValueError,TypeError):pass
 if isinstance(value.get('ops'),list):
  ops=value['ops']
  if any(op.get('o')=='w'and op.get('t')=='The cube root table'for op in ops):
   for op in ops:
    if op.get('o')=='w'and re.fullmatch(r'3\.\d{1,3}',op.get('t','')):op['t']=format(float(op['t']),'.3f')
  if any(op.get('o')=='w'and op.get('t')=='The cube table'for op in ops):
   for op in ops:
    if op.get('o')=='w'and re.fullmatch(r'(?:6[4-9]|[78]\d)\.\d{1,2}',op.get('t','')):op['t']=format(float(op['t']),'.2f')
 return value

def main():
 changed=0;replaced=0
 for stem in ['1-2','1-3']:
  f=next((ROOT/'content/grade9/mathematics').glob(stem+'-*.json'));original=json.loads(f.read_text(encoding='utf-8-sig'));replaced+=json.dumps(original,ensure_ascii=False).count('^3√');updated=repair(copy.deepcopy(original))
  if updated!=original:f.write_text(json.dumps(updated,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');changed+=1
 print(json.dumps(dict(modulesChanged=changed,legacyCubeRootsReplaced=replaced)))
if __name__=='__main__':main()
