"""Check live renderer page-title evidence for one module per grade/language."""
import json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'test_screenshots/o'
run=json.loads((out/'full-run-2026-11-26.json').read_text(encoding='utf8'))
issues=[];samples=[]
for grade in (7,8,9):
 for lang,folder in (('fr','french'),('de','german')):
  index=3 if (grade,lang)==(9,'fr') else 0
  module_id=f'g{grade}-{lang}{grade}-s1-m{index}'
  record=next((r for r in run['records'] if r['id']==module_id),None)
  if not record or record['status']!='PASS':
   issues.append([module_id,'Passing rerun not yet available']);continue
  module=json.loads((root/f'content/grade{grade}'/folder/record['file']).read_text(encoding='utf8'))
  log=(root/record['log']).read_text(encoding='utf8')
  checked=[]
  for topic in (module['topics'][0],module['topics'][2]):
   for kind,title in (('board',topic['title']+': worked examples'),('revnotes',topic['title'])):
    if f'JSS_TEST page {kind} {title}' not in log:issues.append([module_id,kind,title])
    checked.append(dict(kind=kind,title=title))
  samples.append(dict(id=module_id,status=record['status'],headings=checked,log=record['log']))
report=dict(status='FAIL' if issues else 'PASS',samples=samples,issues=issues)
(out/'language-heading-runtime-2026-11-27.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(status=report['status'],samples=len(samples),issues=issues),indent=2))
sys.exit(bool(issues))
