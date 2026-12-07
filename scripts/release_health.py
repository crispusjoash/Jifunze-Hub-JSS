"""Keep the reviewed health questions taught and medically accurate.

References are recorded in docs/RELEASE-HEALTH-SOURCES.md. No online resource
is needed to display these lessons.
"""
import copy,re
def replace_text(value,replacements):
 if isinstance(value,str):
  for old,new in replacements:value=re.sub(re.escape(old),lambda _:new,value,flags=re.I)
  return value
 if isinstance(value,list):return [replace_text(v,replacements)for v in value]
 if isinstance(value,dict):return {k:replace_text(v,replacements)for k,v in value.items()}
 return value
def lesson(topic,key,title,caption,cols,rows,counts):
 from mathboard import W,TBL
 if any(p.get('releaseHealth')==key for item in topic['items']for p in item.get('pages',[])):return
 data={'kind':'table','caption':title,'cols':cols,'rows':rows,'source':'release-health-review'}
 notes=next(item for item in topic['items']if item.get('id')=='nc')
 page={'type':'npad','title':title,'releaseHealth':key,'steps':[{'t':f'<h4>{title}</h4><p>{caption}</p>','kind':'table','teaching':[copy.deepcopy(data)],'table':copy.deepcopy(data)}]}
 position=next((i for i,p in enumerate(notes['pages'])if p.get('work')),len(notes['pages']));notes['pages'].insert(position,page)
 board=next(item for item in topic['items']if item.get('id')=='nt')
 ops=[W(title,60,74,s=44,c='yellow')]+TBL([cols]+rows,100,160,520,78,s=30,cws=[520,520])
 page={'type':'board','title':title,'releaseHealth':key,'beats':[{'say':caption,'clear':True,'ops':ops,'teaching':[copy.deepcopy(data)]}]}
 position=next((i for i,p in enumerate(board['pages'])if 'worked examples'in p.get('title','').lower()),len(board['pages']));board['pages'].insert(position,page);counts['healthLessonPairs']+=1
def apply(module,grade,folder,stem,counts):
 if (grade,folder,stem)==(7,'agriculture-nutrition','2-4'):
  updated=replace_text(module,[
   ('Cook meat and chicken through, with no pink or raw meat','Check chicken with a food thermometer in the thickest part, avoiding bone; it must reach at least 74 °C (165 °F)'),
   ('Roast until tender and golden, turning as needed; the juices of roast chicken should run clear','Roast until cooked, turning as needed; use a food thermometer to check that chicken reaches at least 74 °C (165 °F)')])
  module.clear();module.update(updated)
  topic=next(t for t in module['topics']if t['id']=='t3')
  lesson(topic,'poultry-temperature','Checking chicken is cooked','Check chicken with a food thermometer in the thickest part, avoiding bone. It must reach at least 74 °C (165 °F). Colour alone cannot confirm safety.',['Food','Minimum internal temperature'],[['Chicken (poultry)','74 °C (165 °F)']],counts)
 for topic in module.get('topics',[]):
  questions=[q for item in topic['items']if item.get('type')=='quiz'for q in item.get('questions',[])]
  if any(q.get('q')=='COVID-19 spreads mainly through:'for q in questions):
   lesson(topic,'respiratory-particles','How COVID-19 spreads','COVID-19 spreads through infectious respiratory particles released into the air when an infected person breathes, speaks, coughs or sneezes. These include droplets and smaller aerosols.',['Particle','What to know'],[['Respiratory droplets','Larger respiratory particles'],['Aerosols','Small particles may stay airborne']],counts)
  if any(q.get('q')=='Which symptoms may occur in advanced HIV disease?'for q in questions):
   lesson(topic,'hiv-symptoms-testing','Symptoms and HIV testing','Weight loss and night sweats can occur in advanced HIV disease. Symptoms can also have other causes. An HIV test is needed to establish HIV status.',['Information','Key point'],[['Possible late-stage symptoms','Weight loss; night sweats'],['Knowing HIV status','Requires an HIV test']],counts)
