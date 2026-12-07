"""Keep outcome-level feedback when questions are moved or supplemented."""
import json,copy,collections
from assessment_helpers import repair_assessment_links
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 counts=collections.Counter()
 for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if f.parent.name.startswith('_'):continue
  m=json.loads(f.read_text(encoding='utf-8-sig'));before=copy.deepcopy(m);assessment=m.get('assessment',{})
  if not isinstance(assessment,dict):continue
  counts.update(repair_assessment_links(m))
  if m!=before:f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');counts['modulesChanged']+=1
 print(json.dumps(counts))
if __name__=='__main__':main()
