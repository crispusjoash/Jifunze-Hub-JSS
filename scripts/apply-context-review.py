"""Compile explicit context decisions into the existing picture-review policy.

Case numbers address an immutable inventory, never today's incidental page order.
No word-overlap heuristic approves or removes a picture here.
"""
import collections,csv,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 baseline=json.loads((ROOT/'art/picture-context-baseline.json').read_text(encoding='utf-8'))['items']
 decisions=json.loads((ROOT/'art/picture-context-decisions.json').read_text(encoding='utf-8'))
 policy_path=ROOT/'art/release-picture-review.json';policy=json.loads(policy_path.read_text(encoding='utf-8'));verdicts={};resolved={}
 for group in decisions['groups']:
  replacement=group.get('replace')
  if replacement and not(ROOT/'art/web/cut'/f'{replacement}.png').is_file():raise ValueError('Missing replacement '+replacement)
  for number in group['cases']:
   case=f'PC{number:04}';assert case not in verdicts,('Case reviewed twice',case)
   item=baseline[case];mid=re.match(r'\d+-\d+',item['file'])[0];key=f"g{item['grade']}:{item['folder']}:{mid}:{item['topic']}"
   spec=policy['topics'].setdefault(key,{'ban':[],'reason':group['reason']});old=item['ref']
   if replacement:
    assert replacement!=old,(case,'No-op replacement')
    target=[replacement,group['label']];prior=spec.setdefault('swap',{}).get(old)
    assert (key,old)not in resolved or resolved[key,old]==target,(case,'Conflicting decisions for the same topic and asset')
    resolved[key,old]=target
    # An authored review can improve an earlier replacement. Migrate that
    # already-applied reference as well as the original source reference.
    if prior is not None and prior!=target:spec['swap'][prior[0]]=target
    assert old not in spec.get('ban',[]),(case,'Replacement conflicts with existing ban')
    spec['swap'][old]=target;status='replace'
   else:
    assert old not in spec.get('swap',{}),(case,'Ban conflicts with replacement')
    spec['ban']=list(dict.fromkeys(spec.get('ban',[])+[old]));status='remove'
   if group['reason']not in spec['reason']:spec['reason']+=' '+group['reason']
   verdicts[case]={'decision':status,'reason':group['reason'],'replacement':replacement or''}
 policy_path.write_text(json.dumps(policy,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 rows=[]
 for case,item in baseline.items():
  verdict=verdicts.get(case)
  if verdict is None:
   if not item['present']:verdict={'decision':'previously_removed','reason':'Already absent after the earlier confirmed-picture repairs.'}
   elif not item['visible']:verdict={'decision':'not_displayed','reason':'The production renderer omits this source image. This is not semantic approval.'}
   else:verdict={'decision':'context_screened','reason':'Retained as a supporting object, theme or skill illustration after the contextual pass; not a certification of every detail of the lesson.'}
  rows.append({'case':case,'grade':item['grade'],'subject':item['folder'],'module':item['file'],'topic':item['topic'],'page':item['title'],'type':item['type'],'picture':item['ref'],'picture_label':item.get('label')or'','shown_before':item['visible'],**verdict,'caption':item['caption']})
 output=ROOT/'docs/PICTURE-CONTEXT-REVIEW.csv'
 with output.open('w',encoding='utf-8-sig',newline='')as handle:
  writer=csv.DictWriter(handle,fieldnames=['case','grade','subject','module','topic','page','type','picture','picture_label','shown_before','decision','reason','replacement','caption']);writer.writeheader();writer.writerows(rows)
 print(json.dumps({'cases':len(rows),'decisions':dict(collections.Counter(row['decision']for row in rows)),'policyTopics':len(policy['topics'])}))
if __name__=='__main__':main()
