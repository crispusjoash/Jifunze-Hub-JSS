"""Apply authored parallel options while retaining each question's learning point."""
import copy,hashlib,html,json,re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def norm(text):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',str(text)))).strip().casefold()
@lru_cache(maxsize=1)
def plan():
 baseline=json.loads((ROOT/'art/assessment-option-baseline.json').read_text(encoding='utf-8'))['items']
 reviewed=json.loads((ROOT/'art/assessment-options-reviewed.json').read_text(encoding='utf-8'));lookup=defaultdict(list)
 for key,options in reviewed.items():
  assert key in baseline,('Unknown option-review id',key)
  assert len(options)==4 and all(isinstance(o,str)and o.strip()for o in options),(key,'Four complete choices required')
  assert len({norm(o)for o in options})==4,(key,'Duplicate choice')
  source=baseline[key];lookup[(norm(source['question']),norm(source['correct']))].append((key,options))
 return lookup
def apply(module,counts):
 questions=list(module.get('assessment',{}).get('questions',[]))
 questions += [q for t in module.get('topics',[])for item in t['items']if item.get('type')=='quiz'for q in item.get('questions',[])]
 for q in questions:
  options=q.get('options',[])
  if not options or not all(isinstance(o,dict)for o in options):continue
  correct=[o.get('text','')for o in options if o.get('correct')]
  if len(correct)!=1:continue
  matches=plan().get((norm(q.get('q','')),norm(correct[0])))
  if not matches:continue
  fingerprint=hashlib.sha256(json.dumps([q.get('q'),options],sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:12]
  key,texts=next((m for m in matches if m[0]==q.get('optionReview')),None)or next((m for m in matches if m[0]==fingerprint),matches[0]);replacement=[{'text':text,'correct':index==0}for index,text in enumerate(texts)]
  # Keep saved/source options varied as well as the runtime's normal shuffle.
  rotation=int(key[:8],16)%4;replacement=replacement[rotation:]+replacement[:rotation]
  if q.get('options')!=replacement or q.get('optionReview')!=key:
   q['options']=replacement;q['optionReview']=key;counts['balancedQuestions']+=1
def revision_options(module,counts,question_rewrites,review_all=False):
 from kitmod import rv_exam
 for topic in module.get('topics',[]):
  questions=[q for item in topic['items']if item.get('type')=='quiz'for q in item.get('questions',[])]
  for item in topic['items']:
   for page in item.get('pages',[]):
    if page.get('type')!='revnotes':continue
    for exam in page.get('exam',[]):
     text=exam.get('q','')
     if '<div class="rv-opts">'not in text:continue
     stem=re.sub(r'\s*\(\d+ marks?\)\s*$','',text.split('<div')[0]).strip();stem=question_rewrites.get(stem,stem)
     source=next((q for q in questions if norm(q.get('q'))==norm(stem)),None)
     if source is None:continue
     if not(source.get('optionReview')or review_all or stem in question_rewrites.values()):continue
     replacement=rv_exam({'questions':[copy.deepcopy(source)]})
     if replacement and exam!=replacement[0]:exam.update(replacement[0]);counts['revisionOptionSets']+=1
