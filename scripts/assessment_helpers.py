"""Preserve real outcome ids; '+' denotes supplementary teaching, not an id."""
import copy, collections, json

def repair_assessment_links(module):
 """Resolve legacy lesson names using the quizzes' actual parent topics.

 An old display title is not an outcome id. Match exact source questions or
 unambiguous legacy titles; never assign an outcome by question position.
 """
 counts=collections.Counter();valid={o['id']for o in module.get('outcomes',[])if isinstance(o,dict)and'id'in o}
 by_name=collections.defaultdict(set);by_question=collections.defaultdict(set);topics={};supplementary_names=set();supplementary_questions=set()
 def signature(q):
  return json.dumps({k:q[k]for k in ('type','q','text','options','answers','answer','bank')if k in q},sort_keys=True,ensure_ascii=False)
 for topic in module.get('topics',[]):
  outcome=topic.get('outcome')
  if outcome=='+':
   supplementary_names.update([topic.get('id'),topic.get('title')])
   for item in topic.get('items',[]):
    if item.get('type')=='quiz':
     for q in item.get('questions',[]):
      supplementary_names.add(q.get('topic'));supplementary_questions.add(signature(q))
   continue
  if outcome not in valid:
   matches=[o['id']for o in module.get('outcomes',[])if isinstance(o,dict)and o.get('text')==topic.get('title')]
   if len(matches)==1:outcome=matches[0]
  if outcome not in valid:continue
  topics[outcome]=topic
  for name in (topic.get('id'),topic.get('title')):
   if name:by_name[name].add(outcome)
  for item in topic.get('items',[]):
   if item.get('type')!='quiz':continue
   for q in item.get('questions',[]):
    by_question[signature(q)].add(outcome)
    if q.get('topic'):by_name[q['topic']].add(outcome)
 # Relabel the quick-quiz feedback to the same title learners see in the menu.
 if str(module.get('id','')).startswith(('g7-math','g8-math')):
  for topic in module.get('topics',[]):
   for item in topic.get('items',[]):
    if item.get('type')=='quiz':
     for q in item.get('questions',[]):
      if q.get('topic')!=topic['title']:q['topic']=topic['title'];counts['quizTitles']+=1
 assessment_questions=[]
 for q in module.get('assessment',{}).get('questions',[]):
  outcome=q.get('outcome')
  if outcome not in valid:
   candidates=by_question.get(signature(q),set()) or by_name.get(q.get('topic'),set())
   if len(candidates)==1:q['outcome']=outcome=next(iter(candidates));counts['questionTags']+=1
   elif module.get('id')=='g8-math-4-1' and (signature(q)in supplementary_questions or q.get('topic')in supplementary_names or outcome=='+'):
    # Prerequisite/stretch topics retain their own quick quizzes. They cannot
    # produce meaningful formal outcome feedback without a declared outcome.
    counts['supplementaryAssessmentQuestionsExcluded']+=1;continue
   elif outcome=='+':q.pop('outcome');counts['supplementaryMarkersCleared']+=1
  if outcome in topics and q.get('topic')!=topics[outcome]['title']:
   q['topic']=topics[outcome]['title'];counts['assessmentTitles']+=1
  assessment_questions.append(q)
 if isinstance(module.get('assessment'),dict):module['assessment']['questions']=assessment_questions
 return counts
def questions_for_assessment(module):
 valid={o['id']for o in module.get('outcomes',[])if isinstance(o,dict)and'id'in o};result=[]
 for topic in module.get('topics',[]):
  for item in topic['items']:
   if item.get('type')!='quiz':continue
   for question in item.get('questions',[]):
    entry=copy.deepcopy(question)
    if topic.get('outcome')in valid:entry['outcome']=topic['outcome']
    elif entry.get('outcome')not in valid:entry.pop('outcome',None)
    result.append(entry)
 return result
