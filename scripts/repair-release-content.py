"""Idempotent, explicit repairs for the deployment scan (no bulk regeneration)."""
import collections, copy, html, importlib.util, json, os, re, tempfile, time, unicodedata
from pathlib import Path
from assessment_option_review import apply as apply_option_review, revision_options
from release_health import apply as apply_health_review
ROOT=Path(__file__).resolve().parents[1]

def write_json(file,value):
 descriptor,temp=tempfile.mkstemp(prefix='.jss-content-',suffix='.tmp',dir=file.parent)
 try:
  with os.fdopen(descriptor,'w',encoding='utf-8',newline='\n')as handle:handle.write(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
  for attempt in range(20):
   try:os.replace(temp,file);break
   except OSError:
    if attempt==19:raise
    time.sleep(.5)
 finally:
  if os.path.exists(temp):os.unlink(temp)

def plain(value):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',str(value)))).strip()
def folded(value):return unicodedata.normalize('NFKC',plain(value)).casefold()
CLUES={
 ('french','kilo'):'A thousand grams, in French',
 ('french','date'):'A particular day identified by its month and year, in French',
 ('french','football'):'The team sport of kicking a ball into a goal, in French',
 ('french','cinema'):'A place where people watch films, in French',
 ('french','cousin'):"Your aunt's or uncle's child, in French",
 ('french','train'):'Rail transport with a locomotive and carriages, in French',
 ('french','ocean'):'An immense body of salt water, in French',
 ('french','moto'):'A powered vehicle ridden on two wheels, in French',
 ('french','taxi'):'A car hired with a driver to take you somewhere, in French',
 ('german','auge'):'One organ of sight, in German: das ___',
 ('german','post'):'Where you send letters, in German: die ___',
 ('german','lernen'):'To study, in German (infinitive)',
 ('german','spielen'):'To play, in German (infinitive)',
 ('arabic','ramadan'):'The Muslim month of fasting, in Arabic (Latin letters)',
 ('arabic','ahmad'):'Write the name أحمد in Latin letters',
 ('kiswahili','kinyume'):"Jaza: 'refu' na 'fupi' ni maneno yenye maana ___.",
 ('kiswahili','sherehe'):'Shughuli yenye muziki, furaha na wageni',
 ('mandarin','chinese'):'The language called 中文 (English name)',
 ('mathematics','decimal'):'A number with a fractional part written using a point',
 ('mathematics','face'):'A plane boundary of a three-dimensional shape',
 ('creative-arts-sports','bar'):'A measure containing a fixed number of beats',
 ('creative-arts','bar'):'A measure containing a fixed number of beats',
 ('pre-technical','plan'):"A document setting out an enterprise's aims, costs and operations",
}
QUESTION_REWRITES={
 'A story about honesty has the theme of:':'A character admits a mistake and tells the truth. Which theme is shown?',
 'A feminine noun takes an adjective that is:':'An adjective describes بِنْت (a girl). Which grammatical form should it take?',
 'Humankind replaces:':'Which term refers to all people using gender-specific language?',
 'Chicken is cooked enough when:':'What minimum internal temperature should chicken reach?',
 'Which observations match fully cooked chicken?':'What minimum internal temperature should chicken reach?',
 'One sign of HIV and AIDS is:':'Which symptoms may occur in advanced HIV disease?',
 'In the model, arrows show:':'What do arrows represent in an integrated-farm model?',
 'Object between F and P gives an image that is:':'For a concave mirror, an object between F and P forms an image that is:',
 'Ultrasound is used to:':'In antenatal care, ultrasound is used to:',
 'A rift valley can form by:':'Which set lists theories taught for rift-valley formation?',
 '了 (le) after a verb shows:':'What can 了 (le) indicate?',
 'Youths are targeted because of:':'A risk factor that recruiters may exploit among young people is:',
}
def repair_questions(value,counts):
 if isinstance(value,list):
  for item in value:repair_questions(item,counts)
 elif isinstance(value,dict):
  question=value.get('q')
  if isinstance(question,str)and question in QUESTION_REWRITES:
   value['q']=QUESTION_REWRITES[question];counts['questionWording']+=1
   if question in ('Chicken is cooked enough when:','Which observations match fully cooked chicken?')and value.get('options'):
    value['options']=[{'text':text,'correct':index==0}for index,text in enumerate(['74 °C','63 °C','45 °C','90 °C'])];counts['balancedOptionSets']+=1
  for item in value.values():repair_questions(item,counts)

def purge(value,ban):
 """Clear stale derived image/trust lists as well as authored picture slots."""
 if isinstance(value,list):
  value[:]=[v for v in value if not(isinstance(v,dict)and isinstance(v.get('img'),str)and v['img']in ban)]
  for v in value:purge(v,ban)
 elif isinstance(value,dict):
  for field in ('img','pic','diagram'):
   if isinstance(value.get(field),str)and value[field]in ban:value.pop(field)
  for field in ('visualSupport','reviewedPictures','trusted'):
   if isinstance(value.get(field),list):value[field]=[v for v in value[field]if not isinstance(v,str)or v not in ban]
  for v in value.values():purge(v,ban)

def swap_refs(value,swap):
 """Keep derived references consistent with an explicitly reviewed replacement.

 Labelled anatomy cannot inherit another figure's arrows and part coordinates.
 """
 if isinstance(value,list):
  for item in value:swap_refs(item,swap)
 elif isinstance(value,dict):
  if value.get('labels')and value.get('img')in swap:
   raise ValueError('A labelled figure needs a dedicated replacement, not a picture swap')
  for field in ('img','src','pic','diagram'):
   old=value.get(field)
   if isinstance(old,str)and old in swap:
    value[field]=swap[old][0]
    for label in ('label','cap'):
     if label in value and len(str(value[label]))<90:value[label]=swap[old][1]
  for field in ('visualSupport','reviewedPictures','trusted'):
   if isinstance(value.get(field),list):value[field]=[swap[v][0]if isinstance(v,str)and v in swap else v for v in value[field]]
  for child in value.values():swap_refs(child,swap)
  if value.get('type')in ('npad','board','revnotes'):
   def refs(node):
    if isinstance(node,list):return set().union(*(refs(v)for v in node))if node else set()
    if isinstance(node,dict):
     found={v for k,v in node.items()if k in ('img','src','pic','diagram')and isinstance(v,str)}
     return found|set().union(*(refs(v)for v in node.values()))if node else found
    return set()
   reviewed=set(v[0]for v in swap.values())&refs(value)
   # A reviewed image may be trusted without forcing a language vocabulary
   # card to switch to the gallery mode selected by visualSupport.
   if reviewed:value['reviewedPictures']=list(dict.fromkeys(value.get('reviewedPictures',[])+sorted(reviewed)))

def repair_module(module,folder,grade,stem,review,helpers,counts):
 apply_option_review(module,counts)
 repair_questions(module,counts)
 apply_health_review(module,grade,folder,stem,counts)
 revision_options(module,counts,QUESTION_REWRITES,review_all=grade==9 and folder=='pre-technical')
 for topic in module.get('topics',[]):
  key=f'g{grade}:{folder}:{stem}:{topic["id"]}';spec=review.get(key)
  if spec:
   before=json.dumps(topic,sort_keys=True);ban=set(spec.get('ban',[]));swap=spec.get('swap',{})
   helpers.walk_topic(topic,ban,swap)
   helpers.fix_figs(topic,ban,swap)
   swap_refs(topic,swap)
   purge(topic,ban);helpers.sync_caps(topic)
   if json.dumps(topic,sort_keys=True)!=before:counts['confirmedPictureTopics']+=1
  for item in topic.get('items',[]):
   for page in item.get('pages',[]):
    if page.get('type')=='npad':
     for step in page.get('steps',[]):
      text=step.get('t','');text=text.replace('<b>Example</b>s','<b>Examples</b>')
      match=re.match(r'(?s)(\s*<h[34][^>]*>(.*?)</h[34]>\s*<ul[^>]*>)\s*<li>(.*?)</li>(.*)',text)
      if match and folded(match[2])==folded(match[3]) and plain(match[4]):
       text=match[1]+match[4];counts['duplicateCardHeadings']+=1
      if text!=step.get('t'):step['t']=text
    if page.get('type')=='sort':
     signature=(grade,folder,stem,topic['id'])
     if signature in [(7,'islamic-religious-education','6-1','t3'),(8,'integrated-science','2-1','t1')]:
      used={v['bin']for v in page['items']};bins=[b for b in page['bins']if b['id']in used]
      if bins!=page['bins']:
       page['bins']=bins;page['prompt']='Classify the listed responsibilities'if folder=='islamic-religious-education'else'Classify the listed cell structures';counts['emptySortGroups']+=1
    if page.get('type')=='match'and (grade,folder,stem,topic['id'])==(8,'english','3-1','t3'):
     for pair in page.get('pairs',[]):
      if pair==['We ___ not waste water.','do']:pair[:]=['Yesterday, we ___ not waste water.','did'];counts['ambiguousAuxiliaryPairs']+=1
    if page.get('type')=='board':
     for beat in page['beats']:
      if (grade,folder,stem,topic['id'],page.get('title'))==(7,'mathematics','5-1','t1','A frequency table as a bar'):
       label=next((op.get('t','')for op in beat.get('ops',[])if op.get('o')=='w'and re.fullmatch(r'\d+: \d+',op.get('t',''))),None)
       if label:
        mark,frequency=label.split(': ');caption=f'Mark {mark} has a frequency of {frequency}.'
        if beat.get('say')!=caption:beat['say']=caption;counts['frequencyNarration']+=1
      say=beat.get('say','');match=re.fullmatch(r'(.+?[.!?])\s+\1',say,re.S)
      if match:beat['say']=match[1];counts['repeatedNarration']+=1
      elif re.match(r'^(?:Step \d+\.\s*)?([^:]{1,50}):\s*\1\b',say):
       beat['say']=re.sub(r'^((?:Step \d+\.\s*)?)([^:]{1,50}):\s*\2\b',r'\1\2',say);counts['repeatedNarration']+=1
 for rnd in module.get('game',{}).get('rounds',[]):
  answer=folded(rnd.get('answer',''));clue=folded(rnd.get('clue',''));replacement=CLUES.get((folder,answer))
  if len(answer)>1 and answer in clue and replacement and replacement!=rnd['clue']:
   rnd['clue']=replacement;counts['revealingGameClues']+=1
 glossary=[];terms={}
 for entry in module.get('glossary',[]):
  term=entry.get('term',entry.get('word',''));key=folded(term)
  if key and key in terms:
   prior=terms[key];field='def'if'def'in prior else'meaning';new=entry.get('def',entry.get('meaning',''))
   if new and folded(new)not in folded(prior.get(field,'')):prior[field]=prior.get(field,'').rstrip('. ')+'; '+new
   counts['duplicateGlossaryTerms']+=1
  else:glossary.append(entry);terms[key]=entry
 if module.get('glossary')is not None:module['glossary']=glossary
 if module.get('id')=='g8-math-1-1':
  module['glossary']=[g for g in module['glossary']if g.get('term')not in ('Like signs','Unlike signs','Undefined','BODMAS')]

def main():
 counts=collections.Counter();review=json.loads((ROOT/'art/release-picture-review.json').read_text(encoding='utf-8'))['topics']
 canonical=ROOT/'art/pic-review.json';data=json.loads(canonical.read_text(encoding='utf-8'));original=copy.deepcopy(data)
 for key,spec in review.items():
  target=data.setdefault('topics',{}).setdefault(key,{})
  target['ban']=list(dict.fromkeys(target.get('ban',[])+spec.get('ban',[])))
  if spec.get('swap'):target.setdefault('swap',{}).update(spec['swap'])
 if data!=original:canonical.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 spec=importlib.util.spec_from_file_location('picture_review',ROOT/'scripts/apply-pic-review.py');helpers=importlib.util.module_from_spec(spec);spec.loader.exec_module(helpers)
 for file in sorted((ROOT/'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
  if file.parent.name.startswith('_'):continue
  module=json.loads(file.read_text(encoding='utf-8'));before=copy.deepcopy(module);grade=int(file.parent.parent.name[-1]);folder=file.parent.name;stem='-'.join(file.name.split('-')[:2])
  repair_module(module,folder,grade,stem,review,helpers,counts)
  if module!=before:write_json(file,module);counts['modulesChanged']+=1
 for grade,folder,stem in [(8,'mathematics','4-1'),(9,'pre-technical','1-2')]:
  directory=ROOT/f'content/grade{grade}'/folder;file=directory/'curriculum-map.json';data=json.loads(file.read_text(encoding='utf-8'));module=json.loads(next(directory.glob(stem+'-*.json')).read_text(encoding='utf-8'))
  for strand in data['strands']:
   for unit in strand['subStrands']:
    if unit['id']==stem.replace('-','.'):
     outcomes=[o['text']for o in module['outcomes']]
     if unit.get('outcomes')!=outcomes:unit['outcomes']=outcomes;file.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');counts['catalogueOutcomeLists']+=1
 print(json.dumps(counts))
if __name__=='__main__':main()
