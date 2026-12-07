"""Publish the full-app audit with confirmed failures separate from review flags."""
import json,collections,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/'test_screenshots/visual-promises/audit.json').read_text(encoding='utf-8'))
counts=report['counts']
lines=['# JSS visual-instruction audit','',f"Scanned {report['modules']} modules, {report['pages']} lesson pages and {report['boards']} Watch and Learn boards across Grades 7, 8 and 9.",'',
'The scan evaluates the runtime relevance filters. A source image does not count as visible if the player removes it. Keyword flags need editorial review; a written calculation is often a complete demonstration, and a play’s plot is not a chart. This audit does not certify that every existing image is semantically correct.','',
'## Repairs completed','',
'- Corrected the oblique-cube artwork, which had contained a circulation diagram, and regenerated its four construction stages.',
'- Restored two learner-controlled box and L-block construction demonstrations.',
'- Restored authored drawing pages using their lesson context while keeping scene-level relevance rules for ordinary notes.',
'- Removed eleven generated anatomy-copy cards from sports and photography; their source is retained in the module metadata for traceability.',
'- Added matching market, scenery and physical-feature pictures and food illustrations to four Arabic topic exercises, including revision notes.',
'- Added twelve separate distance-time and velocity-time graphs using each worked question’s stated data. The reference appears with the question; a larger view is available.',
'- Restricted the terrace fallback to terrace-specific wording rather than all soil-erosion explanations.','',
'## Current automated findings','',
'| Finding | Count |','|---|---:|']
for reason in ['visual-reference-without-visual','authored-line-drawing-removed','notes-visual-reference-without-illustration','revision-visual-reference-needs-review','drawing-or-demonstration-without-visual']:
 lines.append(f"| {reason} | {counts.get(reason,0)} |")
priority=[c for c in report['candidates']if c['folder']!='mathematics'and not __import__('re').search(r'plot of a play',c['title'],__import__('re').I)]
lines+=['','## Priority demonstration review','',
'These practical lessons are the first authoring candidates. Check the adjacent lesson pages as well: a separate construction demonstration may already follow the introduction.','']
for c in priority:lines.append(f"- Grade {c['grade']} · {c['folder']} · **{c['title']}** ({c['file']}).")
lines+=['','## Complete review list','',
'These are flags for authoring review, not a claim that every page below is broken. In particular, the mathematics list includes staged arithmetic calculations whose working is already displayed. A geometry introduction may also be followed by a separate illustrated example in the same topic.','',
'| Grade | Subject | Module | Topic | Lesson |','|---|---|---|---|---|']
for c in report['candidates']:
 file=ROOT/'content'/f"grade{c['grade']}"/c['folder']/c['file']
 lines.append('| '+' | '.join([str(c['grade']),c['folder'],f"[{c['file']}]({file.as_posix()})",c['topic'].replace('|','/'),c['title'].replace('|','/')])+' |')
lines+=['','## Reproduce','',
'Run the local server on port 5173, then run `scripts/audit-visual-promises.cjs` with Electron. Run `scripts/report-visual-promises.py` to refresh this document. `scripts/test-oblique-visuals.cjs` and `scripts/test-visual-support.cjs` verify the repaired screens, actual image loading, initial question diagrams, enlargement and revision figures.','']
target=ROOT/'docs/JSS-VISUAL-INSTRUCTION-AUDIT.md';target.write_text('\n'.join(lines),encoding='utf-8')
with (ROOT/'docs/JSS-VISUAL-INSTRUCTION-AUDIT.csv').open('w',encoding='utf-8-sig',newline='')as out:
 writer=csv.DictWriter(out,fieldnames=['grade','folder','file','topic','title','reason','ti','ii','pi','text']);writer.writeheader()
 for c in report['candidates']:writer.writerow({key:c.get(key,'')for key in writer.fieldnames})
print('Published',target)
