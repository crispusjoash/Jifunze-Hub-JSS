from pathlib import Path
from datetime import datetime,timezone,timedelta
import csv,json,time,sys,collections,subprocess
root=Path(__file__).resolve().parents[1];out=root/'test_screenshots/o';docs=root/'docs'
def build():
 static=json.loads((out/'jss-finish-static.json').read_text(encoding='utf8'))
 run=json.loads((out/'full-run-2026-11-26.json').read_text(encoding='utf8'))
 records=run['records']; passed=[r for r in records if r['status']=='PASS']; failed=[r for r in records if r['status']!='PASS'];total=static['moduleCount']
 changes=json.loads((out/'finish-content-changes.json').read_text(encoding='utf8'))
 asset_path=root/'test_screenshots/release-audit/assets.json'
 assets=json.loads(asset_path.read_text(encoding='utf8')) if asset_path.exists() else None
 source_path=docs/'JSS-DESIGN-SOURCE-INDEX-2026-11-26.json'
 sources=json.loads(source_path.read_text(encoding='utf8')) if source_path.exists() else None
 score_path=out/'result-score-audit.json'
 scores=json.loads(score_path.read_text(encoding='utf8')) if score_path.exists() else None
 runtime_path=out/'runtime-version.json'
 runtime=json.loads(runtime_path.read_text(encoding='utf-8-sig')) if runtime_path.exists() else None
 # Finish the evidence even if the interactive chat is unavailable when the
 # sequential Electron run ends. Never mix an older score audit into a new run.
 if len(passed)==total and not failed and (not scores or scores.get('modules')!=total or score_path.stat().st_mtime_ns<(out/'full-run-2026-11-26.json').stat().st_mtime_ns):
  subprocess.run(['node',str(root/'scripts/audit-jss-result-scores.cjs')],cwd=root,check=True,capture_output=True,text=True,encoding='utf8',creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0) if sys.platform=='win32' else 0)
  scores=json.loads(score_path.read_text(encoding='utf8'))
 flags=[]
 for p in (root/'art').glob('verify-*.tsv'):
  with p.open(encoding='utf8',newline='') as stream:
   reader=csv.DictReader(stream,delimiter='\t')
   for line,row in enumerate(reader,2):
    text=' '.join(str(v) for v in row.values()); reasons=[]
    confirmations=next((str(v) for k,v in row.items() if k and k.startswith('confirmations')),None)
    if confirmations and confirmations.isdigit() and int(confirmations)<2:reasons.append('single-source evidence')
    if 'NOT second-source verified' in text or 'own MSA knowledge' in text or 'reviewer knowledge' in text:reasons.append('independent language confirmation needed')
    if '\"), (\"' in text or '\", \"' in text:reasons.append('malformed evidence text')
    if reasons:flags.append(dict(file=p.name,line=line,reasons='; '.join(reasons)))
 with (docs/'JSS-LANGUAGE-REVIEW-2026-11-26.csv').open('w',encoding='utf8',newline='') as stream:
  writer=csv.DictWriter(stream,fieldnames=['file','line','reasons']);writer.writeheader();writer.writerows(flags)
 state='AUTOMATED CHECKS PASSED' if len(passed)==total and not static['issues'] else 'TESTS STILL RUNNING' if len(records)<total else 'FIXES REQUIRED'
 if state=='AUTOMATED CHECKS PASSED':
  if not assets or assets.get('status')!='PASS':state='ASSET CHECK REQUIRED'
  elif not scores or scores.get('modules')!=total:state='FINAL SCORE CHECK PENDING'
  elif scores.get('status')!='PASS':state='SCORE REVIEW REQUIRED'
 lines=['JSS FINISH / VALIDATION REPORT - 2026-11-26',state,'',f'Scope: Grades 7, 8 and 9; {len(static["subjects"])} grade/subject combinations; {total} registered modules.',f'Electron: {len(passed)} passed, {len(failed)} failed, {total-len(records)} not yet completed.',f'Static curriculum-map, lesson-section and board-layout checks: {len(static["issues"])} remaining findings.',f'Modules changed: {len(changes)}. Notes-card sections added: '+str(sum(sum(c.startswith('Notes cards') for c in m['changes']) for m in changes)), 'No commits were made.','', 'What changed: missing separate Notes cards were filled from existing authored lesson content; caption overflow was split without dropping words; two board labels were fitted; the shared worked-example diagram renderer was repaired.','', 'Testing: real Electron, one module at a time, visible window, current-card adapters, fast animation mode. PASS requires done == leaves > 0, zero runtime errors, and no failed game. The generic development-only Electron CSP warning is separated from app errors; this is not a packaged-release security review.','', 'Subject counts:']
 lines[0]='JSS FINISH / VALIDATION REPORT (batch started 2026-11-26)'
 lines.insert(1,'Generated: '+datetime.now(timezone(timedelta(hours=3))).isoformat(timespec='seconds')+' (Africa/Nairobi)')
 for subject in static['subjects']:
  lines.append(f'Grade {subject["grade"]} / {subject["subject"]}: {subject["modules"]} modules in map')
 if runtime:lines+=['',f'Test runtime: Electron {runtime["electronVersion"]}; Windows API version {runtime["windowsVersion"]}. Runtime evidence: test_screenshots/o/runtime-version.json.']
 lines+=['','Changed modules:']
 for change in changes:
  lines.append(change['file']+' | '+'; '.join(change['changes']))
 heading_path=out/'language-heading-fix-2026-11-27.json'
 if heading_path.exists():
  headings=json.loads(heading_path.read_text(encoding='utf8'))
  lines+=['','Language heading correction:',f'{headings["headings"]} stale worked-example/revision headings corrected in {headings["changedModules"]} French/German reading modules; {headings["scannedModules"]} language modules scanned. Lesson bodies, answers, image references and outcomes preserved. The A3 regression check now includes generated headings.', 'Runtime coverage: the complete 796-module baseline was already passing; after the heading-only changes, one affected module per grade and language is rerun (six modules, including Grade 9 French Daily Routine). The other 48 affected modules retain their pre-correction runtime pass; all 54 receive structural and preservation checks.', 'Evidence and original content: test_screenshots/o/language-heading-fix-2026-11-27.json and test_screenshots/o/before-language-heading-fix-2026-11-27/.']
  if headings.get('runtimeWaitAdjustment'):
   lines.append('Test-only timing adjustment: Tower wait increased from 120 to 300 seconds after correct answers and continued animation progress exceeded the old limit. No game rules or pass criteria changed. Two short-budget Daily Routine attempts are retained in test_screenshots/o/language-heading-short-budget/.')
  heading_runtime=out/'language-heading-runtime-2026-11-27.json'
  if heading_runtime.exists():
   verified=json.loads(heading_runtime.read_text(encoding='utf8'))
   lines.append(f'Corrected headings verified in live renderer logs: {verified["status"]}; {len(verified["samples"])} grade/language samples; {len(verified["issues"])} issues. Evidence: test_screenshots/o/language-heading-runtime-2026-11-27.json.')
 lines+=['','Local asset integrity:']
 if assets:
  lines.append(f'{assets["uniqueAssets"]} assets; {assets["references"]} content references; {len(assets["issues"])} findings; {len(assets["unclassifiedReferences"])} unclassified references. Image integrity checked: {assets["imageIntegrityChecked"]}.')
  lines.append('This verifies local reachability, filename case and image decoding. It does not establish image relevance or scientific accuracy.')
 else:lines.append('Asset integrity report not yet available.')
 lines+=['','Curriculum source index:']
 if sources:
  lines.append(f'{sources["subjectCount"]} local design/map pairs; {sources["moduleCount"]} modules indexed; {sources["literalIdentifierMatches"]} literal identifier matches; {sources["reviewCount"]} source-location review flags.')
  lines.append('Source identifiers can differ where modules group a design by theme. Missing literal matches are review candidates, not confirmed missing lessons. See JSS-DESIGN-SOURCE-INDEX-2026-11-26.json.')
  if (docs/'JSS-DESIGN-REVIEW-2026-11-26.txt').exists():lines.append('Source review resolves Mandarin theme numbering, Grade 9 optional sports and two blank PDF pages. Four Grade 8 modules still need explicit source mapping / teacher review; see JSS-DESIGN-REVIEW-2026-11-26.txt.')
 else:lines.append('Local design source index is still being prepared.')
 lines+=['','Recorded scoring check:']
 if scores:
  lines.append(f'{scores["modules"]} completed modules checked; {scores["quizzes"]} quizzes and {scores["assessments"]} assessments; {len(scores["issues"])} score discrepancies; {len(scores["unreadableResults"])} unreadable result summaries.')
  lines.append('Compared with the known correct and deliberately wrong test selections. This validates scoring behaviour, not the factual accuracy of the answer key. Details: test_screenshots/o/result-score-audit.json.')
 else:lines.append('Recorded-score audit not yet available.')
 lines+=['','Earlier failed attempts and their resolution:']
 history=out/'full-run-2026-11-26.txt'
 failed_attempts=collections.defaultdict(list)
 if history.exists():
  for line in history.read_text(encoding='utf8').splitlines():
   if ' attempt ' in line and ' FAIL ' in line:
    module_id=line.split(' ',1)[0];reason=line.split(' FAIL ',1)[1]
    if reason not in failed_attempts[module_id]:failed_attempts[module_id].append(reason)
 current={record['id']:record for record in records}
 for module_id,reasons in failed_attempts.items():
  record=current.get(module_id,{})
  lines.append(module_id+' | '+('resolved: current retest PASS' if record.get('status')=='PASS' else 'not yet resolved in current results'))
  lines.extend('  Earlier attempt: '+reason for reason in reasons)
  for attempt_log in sorted(out.glob(module_id+'-attempt*.txt')):
   for line in attempt_log.read_text(encoding='utf8').splitlines():
    if not line.startswith('eval =>'):continue
    try:
     result=json.loads(line[7:])
     if isinstance(result,str):result=json.loads(result)
     for key,value in result.get('out',[]):
      if 'FAILED' in str(value) or 'NOT PASSED' in str(value):lines.append('  Failed activity in '+attempt_log.name+': '+str(value))
    except (ValueError,TypeError):pass
 if failed_attempts:
  lines.append('Corrections included the Electron launch environment and visibility, adapters for the restored notes-card layout and formatted activity labels, and the shared worked-example diagram renderer. Earlier attempts remain recorded here; only successful current retests count as passes.')
 lines+=['','Open teacher / native-speaker checks:',f'{len(flags)} language-evidence rows need independent confirmation or metadata repair; see JSS-LANGUAGE-REVIEW-2026-11-26.csv. These flags do not establish that the corresponding lesson is wrong.','Kiswahili title evidence is available; complete idiomatic sentence review still needs a qualified speaker.','The local Arabic designs were checked for registered module identifiers (81/81 found). Literal outcome matches differ where lessons paraphrase the English design. This does not certify Arabic spelling or grammar; see ARABIC-DESIGN-CHECK-2026-11-26.json.','Existing curriculum outcomes were retained. No new KICD PDF pages were transcribed in this repair pass, so full independent curriculum-design certification is not claimed. No unreadable page was guessed.','Scientific/anatomical accuracy, pronunciation and curriculum interpretation remain subject to teacher review.','', 'Module results:']
 for record in records:
  result=record.get('result') or {}
  error_count=str(len(result['errs'])) if 'errs' in result else '?'
  lines.append(record['id']+' '+record['status']+' done '+str(result.get('done','?'))+' / '+str(result.get('leaves','?'))+' errs '+error_count+' | '+record['title']+(' | '+record['error'] if record.get('error') else ''))
 lines+=['','Platform scope: validation ran in Electron on this Windows computer. No Windows or Android installers were rebuilt in this pass. This is not device testing across Windows 7-11 or Android.','Detailed results: test_screenshots/o/full-run-2026-11-26.json','Play-through log: test_screenshots/o/full-run-2026-11-26.txt','Static audit: test_screenshots/o/jss-finish-static.json','Source changes: test_screenshots/o/finish-content-changes.json','Original files: test_screenshots/o/source-before-finish/']
 docs.mkdir(exist_ok=True);(docs/'JSS-FINISH-REPORT-2026-11-26.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
 print(state,len(passed),len(failed),total-len(records),flush=True)
 return len(records)>=total
while True:
 try:
  if build() or '--watch' not in sys.argv:break
 except (FileNotFoundError,json.JSONDecodeError):pass
 time.sleep(30)
