"""Release-scan regressions plus a separate editorial queue for option lengths."""
import collections,csv,hashlib,json,re,sys,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def walk(value):
 if isinstance(value,dict):
  yield value
  for child in value.values():yield from walk(child)
 elif isinstance(value,list):
  for child in value:yield from walk(child)
def norm(text):return unicodedata.normalize('NFKC',str(text)).strip().casefold()
def plain(text):return re.sub('<[^>]+>','',str(text))
def main():
 errors=[];counts=collections.Counter();candidates=[];seen_questions=set()
 review=json.loads((ROOT/'art/release-picture-review.json').read_text(encoding='utf-8'))['topics']
 for file in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if file.parent.name.startswith('_'):continue
  m=json.loads(file.read_text(encoding='utf-8'));counts['modules']+=1;grade=int(file.parent.parent.name[-1]);folder=file.parent.name;stem='-'.join(file.name.split('-')[:2]);rel=file.relative_to(ROOT).as_posix()
  def fail(rule,detail):errors.append({'rule':rule,'file':rel,'detail':detail})
  if counts['modules']%100==0:print('Release validation:',counts['modules'],flush=True)
  if grade in (7,8)and folder=='mathematics':
   valid={o['id']for o in m['outcomes']};titles={t['title']for t in m['topics']};questions=m['assessment']['questions']
   for q in questions:
    if q.get('outcome')not in valid:fail('assessment-outcome',q.get('q'))
    if q.get('topic')not in titles:fail('assessment-topic-title',q.get('topic'))
   counts['mathsModules']+=1;counts['mappedAssessmentQuestions']+=len(questions)
  terms=[norm(g.get('term',g.get('word','')))for g in m.get('glossary',[])]
  if len(set(terms))!=len(terms):fail('duplicate-glossary','Repeated normalised term')
  for rnd in m.get('game',{}).get('rounds',[]):
   answer=norm(rnd.get('answer',''));clue=norm(rnd.get('clue',''))
   if len(answer)>1 and answer in clue:fail('answer-in-game-clue',rnd)
  for t in m.get('topics',[]):
   key=f'g{grade}:{folder}:{stem}:{t["id"]}';spec=review.get(key,{});ban=set(spec.get('ban',[]))|set(spec.get('swap',{}))
   if ban:
    for node in walk(t):
     for field in ('img','src','pic','diagram'):
      if isinstance(node.get(field),str)and node[field]in ban:fail('confirmed-picture-mismatch',{'topic':t['id'],'image':node[field]})
    counts['reviewedPictureTopics']+=1
   if m.get('id')=='g8-math-1-1'and t['id']=='t5':
    for node in walk(t):
     for field in ('q','t','line','say','answer','a'):
      text=node.get(field)
      if isinstance(text,str)and ('×'in text or'÷'in text or re.search(r'\b(?:multiplying|dividing|multiplication|division)\b',plain(text),re.I)):fail('integer-outcome-scope',text[:160])
   for item in t['items']+([{'type':'quiz','questions':m.get('assessment',{}).get('questions',[])}]if t is m['topics'][-1]else[]):
    if item.get('type')=='quiz':
     for q in item.get('questions',[]):
      options=q.get('options',[]);right=[plain(o.get('text','')).strip()for o in options if o.get('correct')];wrong=[plain(o.get('text','')).strip()for o in options if not o.get('correct')]
      signature=json.dumps([q.get('q'),[{'text':o.get('text',''),'correct':bool(o.get('correct'))}for o in options]],sort_keys=True,ensure_ascii=False)
      if signature in seen_questions:continue
      seen_questions.add(signature)
      if len(right)==1 and len(wrong)>=2 and all(wrong)and len(right[0])>=30 and len(right[0])>1.5*max(map(len,wrong)):
       candidates.append({'id':hashlib.sha256(signature.encode()).hexdigest()[:12],'grade':grade,'subject':folder,'module':file.name,'topic':t['id'],'question':q.get('q',''),'correct':right[0],'distractors':' | '.join(wrong),'ratio':round(len(right[0])/max(map(len,wrong)),2),'decision':'needs_review'})
  for node in walk(m):
   if node.get('k')=='lab'and node.get('labels')and not node.get('img'):fail('blank-labelled-diagram',node.get('cap'))
 out=ROOT/'test_screenshots/release-repairs';out.mkdir(parents=True,exist_ok=True)
 board_report=out/'board-text.json'
 if board_report.exists():
  for issue in json.loads(board_report.read_text(encoding='utf-8')).get('unresolved',[]):errors.append({'rule':'unresolved-board-truncation',**issue})
 queue=ROOT/'docs/ASSESSMENT-OPTION-REVIEW.csv'
 with queue.open('w',encoding='utf-8-sig',newline='')as handle:
  writer=csv.DictWriter(handle,fieldnames=['id','grade','subject','module','topic','question','correct','distractors','ratio','decision']);writer.writeheader();writer.writerows(candidates)
 report={'status':'FAIL'if errors else'PASS','counts':dict(counts),'errors':errors,'editorialOptionCandidates':len(candidates),'optionCriterion':'One correct option, at least 30 characters and more than 1.5 times the longest distractor; topic quizzes and module assessments, deduplicated by question and choices. Candidate status is not a confirmed defect.'}
 (out/'source-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:v for k,v in report.items()if k!='errors'}));return bool(errors)
if __name__=='__main__':raise SystemExit(main())
