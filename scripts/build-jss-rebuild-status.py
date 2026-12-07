"""Report delivery coverage separately from individually authored model coverage."""
import json,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
records=[];totals=collections.Counter();subjects={}
for f in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
 if f.parent.name.startswith('_'):continue
 m=json.loads(f.read_text(encoding='utf-8-sig'))
 if not m.get('topics'):continue
 g=int(f.parent.parent.name[-1]);folder=f.parent.name;key=f'{g}/{folder}';entry=subjects.setdefault(key,collections.Counter());entry['modules']+=1
 for t in m['topics']:
  for item in t['items']:
   for pi,p in enumerate(item.get('pages',[])):
    if p.get('type')!='npad':continue
    if p.get('ptWalkthrough'):delivery='authored-foundations'
    elif p.get('learningModel'):delivery='authored-model'
    elif p.get('story',{}).get('beats'):delivery='authored-story'
    elif g==9 and folder=='pre-technical'and re.search(r'1-[123]$',m['id']):delivery='reference-delivery'
    elif p.get('guidedPractice'):delivery='guided-practice'
    elif p.get('work'):delivery='guided-working'
    else:delivery='topic-workspace'
    totals[delivery]+=1;entry[delivery]+=1;entry['cards']+=1
    records.append(dict(grade=g,folder=folder,file=f.name,topic=t['id'],item=item['id'],page=pi,title=p['title'],delivery=delivery))
checks={}
for key,file in {'anatomy-figures':'anatomy/result.json','maths-tools':'maths-tools/result.json','content-gate':'content-repair/validation.json','reported-screen-coverage':'content-repair/core-coverage.json','reported-screen-rendering':'content-repair/core/result.json','language-revision-and-quiz-repairs':'content-repair/runtime-result.json','repeatable-repairs':'content-repair/idempotence.json'}.items():
 path=ROOT/'test_screenshots'/file
 if path.exists():checks[key]=json.loads(path.read_text(encoding='utf-8'))
for key,file in {'practical-models':'lesson-models/result.json','card-pagination':'card-fit/result.json','card-controls':'card-fit/interaction-result.json','statement-context':'statement-context/result.json','model-gallery':'lesson-models/review-result.json','topic-workspaces':'topic-workspace/result.json','guided-practice':'guided-practice/result.json','watch-and-learn':'guided-board/result.json','drawing-label-layout':'line-labels/audit.json','grade-8-integration':'grade8-notes/catalog-result.json'}.items():
 path=ROOT/'test_screenshots'/file
 if path.exists():checks[key]=json.loads(path.read_text(encoding='utf-8'))
report=dict(objective='Rebuild Jifunze Hub JSS Grades 7–9 with ICT Quest-style, silent learner-controlled content delivery.',state='in_progress',note='Delivery coverage does not certify that every lesson has been individually re-authored or visually reviewed.',modules=sum(s['modules']for s in subjects.values()),notesCards=len(records),deliveryCounts=totals,subjects=subjects,checks=checks,pages=records)
(ROOT/'docs/JSS-REBUILD-STATUS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# JSS content-delivery rebuild','',report['objective'],'','Status: in progress. The user has approved the whole JSS rebuild. Continue across all subjects without requesting approval for each pack.','','Delivery coverage is separate from individual lesson authoring. Source facts and complete notes remain available. Do not mark every lesson reviewed merely because its shared renderer has changed. The additional mathematics lab and diagram-parts explorer were removed from the application as requested by the user.','','## Current delivery coverage','','| Delivery | Notes Cards |','|---|---:|']
for k,v in totals.items():lines.append(f'| {k} | {v} |')
lines+=['','## Subject coverage','','| Grade / subject | Modules | Cards |','|---|---:|---:|']
for key,s in subjects.items():lines.append(f'| {key} | {s["modules"]} | {s["cards"]} |')
lines+=['','## Checks','','| Check | Latest result |','|---|---|']
for key,check in checks.items():lines.append(f'| {key} | {check.get("status","not run")} |')
lines+=['','## Continue the rebuild','','- Keep the whole-curriculum workspace, practice and Watch and Learn checks passing after content changes.','- Continue inspecting representative screens at regular and narrow sizes and with larger text.','- Keep expanding and reviewing subject-specific diagrams and manipulations where the lesson calls for them.','- Preserve the native Grade 9 Pre-technical Strand 1 reference lessons and the original global navigation.','- Use the image review gallery and visual-instruction audit after content changes.','- Record new authored models and test results here. No voiceover, timed slideshow or blanket generic picture is needed.','']
(ROOT/'docs/JSS-REBUILD-STATUS.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps(dict(modules=report['modules'],notesCards=len(records),deliveryCounts=totals)))
