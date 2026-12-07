"""Explicit lesson additions for the audit's missing definitions and topic coverage."""
import json,copy,html,re,textwrap,collections
from pathlib import Path
from assessment_helpers import questions_for_assessment
ROOT=Path(__file__).resolve().parents[1]
SPECS=[
('MC001','grade7/christian-religious-education/2-1-accounts-of-creation.json','t1','Days in the first creation account',[
 ('Human beings and the seventh day',['According to the first creation account, human beings were created on the sixth day. God rested on the seventh day.'],['Event','Day'],[['Creation of human beings','Sixth day'],['God rested','Seventh day']])]),
('MC002','grade7/creative-arts-sports/2-9-kenyan-folk-songs.json','t1','Passing on folk songs',[
 ('From generation to generation',['Folk songs are passed on from generation to generation, often by word of mouth. Older members of a community teach songs to younger people, helping to preserve the songs and their messages.'],['How a song is passed on','What the learner does'],[['An elder sings a song','Listen and learn the words and tune'],['A younger person learns it','Practise, then teach it to others']])]),
('MC003','grade7/english/1-1-personal-responsibility.json','t4','The moral of a story',[
 ('A lesson from the story',['The lesson a story teaches is called its moral. Explain the moral by linking a character’s actions and their consequences. A trickster story can teach honesty or responsibility.'],['Question','What to look for'],[['What did the character do?','Identify the action'],['What happened as a result?','Identify its consequence'],['What can we learn?','State the moral']])]),
('MC004','grade7/islamic-religious-education/1-1-ulumul-qur-an.json','t1','The recipient and purpose of revelation',[
 ('Revelation of the Qur’an',['Muslims believe that the Qur’an was revealed to Prophet Muhammad (S.A.W.) as guidance for humanity. It teaches Muslims how to worship Allah and how to live responsibly with others.'],['Question','Answer'],[['To whom was the Qur’an revealed?','Prophet Muhammad (S.A.W.)'],['What is its purpose?','Guidance for humanity']])]),
('MC011','grade7/pre-technical/1-2-safety-in-the-work-environment.json','t2','Workplace safety rules',[
 ('Rules in a practical work area',['Follow the teacher’s instructions and the safety rules displayed in the work area. Use the correct tool for the task, wear the required protective equipment, and keep floors and exits clear.'],['Rule','Reason'],[['Follow instructions and posted signs','Work within the permitted procedure'],['Use the correct tool','Keep the work controlled'],['Wear required protection','Protect the relevant body parts'],['Keep routes and exits clear','Reduce trips and allow safe movement']]),
 ('Faults and unsafe conditions',['Stop using damaged tools or equipment and report the fault to the teacher. Do not attempt an unauthorised repair or touch exposed electrical parts. Keep others clear while a trained person deals with the problem.'],['Situation','Appropriate action'],[['Damaged equipment','Stop using it and report it'],['An obstructed exit','Tell the teacher and keep the route clear'],['A repair is needed','Wait for an authorised, trained person']])]),
('MC012','grade7/social-studies/5-2-the-constitution-of-kenya.json','t2','Upholding and protecting the Constitution',[
 ('A responsibility for everyone',['Article 3 requires every person to respect, uphold and defend the Constitution. Learn what it provides, respect other people’s rights, and use lawful ways to challenge actions that undermine it.'],['Action','How it supports constitutional values'],[['Learn about the Constitution','Understand rights and responsibilities'],['Respect everyone’s rights','Practise dignity and equal treatment'],['Participate peacefully','Discuss public matters without violence']]),
 ('Responding to a violation',['Article 258 provides for court proceedings when the Constitution is violated or threatened. At school, a learner can tell a trusted adult about a concern and seek help through appropriate, lawful channels. Constitutional disagreements should be handled peacefully.'],['School example','Constitutional responsibility'],[['A learner is treated unfairly','Raise the concern respectfully and seek help'],['People disagree about a decision','Use dialogue and lawful procedures'],['Someone excludes a classmate','Respect dignity and equal treatment']])]),
('MC013','grade8/agriculture-nutrition/4-3-ict-support-services.json','t1','Meaning of ICT',[
 ('Information and Communication Technology',['ICT stands for Information and Communication Technology. ICT tools and services help people collect, store, process and share information. In farming, this can include recording harvests or receiving a market-price message.'],['Part of ICT','Agricultural example'],[['Information','A harvest record or market price'],['Communication','Sharing the information by message'],['Technology','The phone or computer used']])]),
('MC015','grade8/integrated-science/3-1-transformation-of-energy.json','t1','The unit of energy',[
 ('Joules',['Energy is measured in joules. The symbol for the joule is J, so a quantity of energy can be written as 20 J. Metres measure length, kilograms measure mass, and litres measure volume.'],['Quantity','Unit'],[['Energy','joule (J)'],['Length','metre (m)'],['Mass','kilogram (kg)'],['Volume','litre (L)']])]),
('MC018','grade8/social-studies/1-3-emotional-care-and-resilience.json','t2','Resilience and recovering from setbacks',[
 ('What resilience means',['Resilience is the ability to adapt and recover when faced with a difficulty or setback. A resilient person can acknowledge difficult feelings, seek support, learn from an experience and try a suitable next step.'],['Characteristic','Everyday example'],[['Recognising feelings','Acknowledge disappointment after a setback'],['Seeking support','Talk with a trusted adult or supportive friend'],['Learning and adapting','Change a study plan after finding a difficulty'],['Persevering','Work towards a manageable next goal']]),
 ('Building resilience',['Build supportive relationships, break a difficult task into smaller steps, and notice what has helped before. Resilience does not mean hiding feelings or solving every problem alone. Asking for help is a constructive response.'],['Setback','A constructive next step'],[['A task feels too difficult','Ask for help and begin with one manageable part'],['A first attempt does not work','Review it and try a different approach'],['A learner feels overwhelmed','Speak with a trusted adult']])]),
('MC019','grade9/christian-religious-education/1-1-work-god-worked.json','t3','Choosing work that uses talents',[
 ('Talents, interests and service',['Identify your interests, strengths and skills, then consider work in which they could be developed and used to serve others. Learn what training a career requires and discuss your options with a teacher or career guide.'],['Strength or interest','An illustrative career area'],[['Enjoying drawing and design','Art or design'],['Explaining ideas clearly','Teaching or communication'],['Making and repairing things','Technical or craft work']]),
 ('An informed choice',['Choose a career by considering your interests, abilities, values and learning opportunities. Talents develop through practice and training. Christian work ethics such as honesty, diligence and responsibility apply to whichever suitable work a person chooses.'],['Consideration','Question to ask'],[['Interest','What activities do I enjoy learning?'],['Ability and development','What can I do, and what must I practise?'],['Training','What knowledge and qualifications are needed?'],['Service and values','How could this work help other people?']])]),
('MC020','grade9/christian-religious-education/3-1-raising-the-widow-s-son-at-nain.json','t3','Showing compassion',[
 ('Compassion in the Nain account',['Compassion involves recognising another person’s suffering and responding with care. In the account at Nain, Jesus responds to the grieving widow with compassion. Learners can model compassion through respectful, practical acts of kindness.'],['Recognise a need','A compassionate response'],[['A classmate is grieving','Listen respectfully and offer appropriate support'],['Someone is left out','Include the person kindly'],['A person needs help','Ask what help is appropriate and involve a trusted adult when needed']]),
 ('Practise a compassionate response',['In pairs, act out a situation in which one learner is upset. The other listens, speaks kindly and offers an appropriate way to help. Discuss how the response shows care without mocking, blaming or forcing the person to share.'],['Part of the response','What it shows'],[['Listen without ridicule','Respect'],['Use kind words','Concern for the person'],['Offer appropriate help','Care expressed through action']])]),
('MC022','grade9/hindu-religious-education/1-1-enlightened-beings.json','t1','Teachings that support harmonious living',[
 ('From teachings to daily conduct',['The teachings described in this topic connect religious ideas with daily conduct. Care for life, responsibility, truthfulness and self-control can help people live peacefully with others. In Jain teaching, the Tirthankars emphasise ahimsa, or non-violence.'],['Teaching from the topic','Contribution to harmonious living','Everyday application'],[['Care and responsibility','Respect for life and shared surroundings','Care for plants and shared resources'],['Ahimsa','Avoiding harm in thought, speech and action','Speak kindly and resolve conflict peacefully'],['Truthfulness and honesty','Trust between people','Tell the truth and respect others’ property'],['Self-control','Considerate conduct','Pause before responding in anger']])])
]
QUIZZES={
 'MC011':[('What should a learner do with damaged equipment?','Stop using it and report it',['Repair it without permission','Hide it for someone else','Continue using it']),('Why should exits be kept clear?','To allow safe movement',['To store more tools','To block unwanted visitors','To avoid reporting hazards'])],
 'MC012':[('Who has a duty to respect, uphold and defend the Constitution?','Every person',['Only judges','Only teachers','Only elected leaders']),('How should constitutional disagreements be handled?','Through peaceful and lawful procedures',['Through threats','By ignoring everyone’s rights','By using violence'])],
 'MC018':[('What does resilience involve?','Adapting and recovering after a setback',['Never experiencing difficult feelings','Refusing every offer of help','Giving up every goal']),('Which action can help build resilience?','Seek support and work on a manageable next step',['Hide every concern','Avoid all challenges forever','Mock someone who needs help'])],
 'MC019':[('What helps a learner make an informed career choice?','Consider interests, strengths and the training required',['Choose only the most fashionable name','Ignore learning opportunities','Assume a talent needs no practice']),('How can talents develop?','Through practice, learning and training',['Only by being born with them','By avoiding all feedback','By copying a career name'])],
 'MC020':[('Which response shows compassion?','Listen kindly and offer appropriate help',['Mock someone’s grief','Blame an upset classmate','Force someone to share private feelings']),('How can compassion be modelled at school?','Include and support someone who needs care',['Exclude a lonely learner','Laugh at a person’s difficulty','Refuse every request for reasonable help'])],
 'MC022':[('How can ahimsa support harmonious living?','It encourages people to avoid harm and respond peacefully',['It encourages revenge','It requires ridicule','It discourages care for life']),('Why is truthfulness helpful in a community?','It builds trust',['It makes responsibility unnecessary','It replaces every other value','It encourages deceit'])]
}
SOURCES={
 'MC012':['https://www.kenyalaw.org/kl/fileadmin/pdfdownloads/TheConstitutionOfKenya.pdf'],
 'MC018':['https://www.healthychildren.org/English/healthy-living/emotional-wellness/Building-Resilience/Pages/When-Things-Arent-Perfect-Caring-for-Yourself-Your-Children.aspx'],
 'MC022':['https://www.jaina.org/page/aboutjainism']
}
def author(m,t,issue,title,sections):
 def watch_beats():
  from mathboard import B,head,TBL
  result=[]
  for h,paragraphs,cols,rows in sections:
   for paragraph in paragraphs:result.append(B(paragraph,head(h),TBL([cols]+rows,60,135,1160/len(cols),min(68,350/(len(rows)+1)),s=24,wrap=True),clear=True))
  return result
 existing=next((p for i in t['items']for p in i.get('pages',[])if p.get('type')=='board'and p.get('coverageRepair')==issue),None)
 if existing:
  beats=watch_beats()
  if existing['beats']!=beats:existing['beats']=beats;return True
  return False
 nt=next(i for i in t['items']if i['id']=='nt');nc=next(i for i in t['items']if i['id']=='nc');steps=[];beats=[];revision=[]
 for h,paragraphs,cols,rows in sections:
  data=dict(kind='table',caption=h,cols=cols,rows=rows,source='authored-audit-repair');body='<h4>'+html.escape(h)+'</h4>'+''.join('<p>'+html.escape(p)+'</p>'for p in paragraphs)
  steps.append(dict(kind='table',h=h,t=body,table=data,teaching=[data]));revision.extend([dict(k='p',p='<b>'+html.escape(h)+'.</b> '+' '.join(html.escape(p)for p in paragraphs)),dict(k='table',cols=cols,rows=rows,cap=h,coverageRepair=issue)])
  # Keep each board paragraph complete. The table is shared typed source data.
  from mathboard import B,W,head,TBL
  for paragraph in paragraphs:
   lines=textwrap.wrap(paragraph,width=34,break_long_words=False,break_on_hyphens=False)
   for start in range(0,len(lines),8):
    chunk=lines[start:start+8];ops=[W(line,50,145+j*41,s=27,c='white')for j,line in enumerate(chunk)]
    grid=TBL([cols]+rows,700,145,520/len(cols),min(47,350/(len(rows)+1)),s=21)
    beat=B(' '.join(chunk),head(h),ops,grid,clear=True);beat['full']=paragraph;beats.append(beat)
 nt['pages'].insert(0,dict(type='board',title=title,beats=watch_beats(),coverageRepair=issue));nc['pages'].insert(0,dict(type='npad',v=2,title=title,steps=steps,coverageRepair=issue,sources=SOURCES.get(issue,[])))
 for p in [p for i in t['items']for p in i.get('pages',[])if p.get('type')=='revnotes']:p['sections'].insert(0,dict(t='q',h=title,b=revision,coverageRepair=issue))
 if issue in QUIZZES:
  quiz=next(i for i in t['items']if i.get('type')=='quiz');quiz['questions']=[dict(topic=t['title'],q=q,options=[dict(text=ok,correct=True)]+[dict(text=x,correct=False)for x in bad])for q,ok,bad in QUIZZES[issue]]+quiz['questions'][2:]
 return True
def main():
 counts=collections.Counter()
 for issue,rel,tid,title,sections in SPECS:
  f=ROOT/'content'/rel;m=json.loads(f.read_text(encoding='utf-8'));t=next(t for t in m['topics']if t['id']==tid)
  if author(m,t,issue,title,sections):
   if isinstance(m.get('assessment'),dict)and 'questions'in m['assessment']:m['assessment']['questions']=questions_for_assessment(m)
   f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');counts['topicAdditions']+=1
 # Osmosis already has an authored explanation in the next topic. Reuse its
 # introductory surface in the topic whose outcome names both processes.
 f=ROOT/'content/grade8/integrated-science/2-2-movement-of-materials-in-and-out-of-the-cell.json';m=json.loads(f.read_text(encoding='utf-8'));target=next(t for t in m['topics']if t['id']=='t1');source=next(t for t in m['topics']if t['id']=='t2')
 if not any(p.get('coverageRepair')=='MC014'for i in target['items']for p in i.get('pages',[])):
  for kind in ['nt','nc']:
   src=next(i for i in source['items']if i['id']==kind);dst=next(i for i in target['items']if i['id']==kind);p=copy.deepcopy(next(p for p in src['pages']if not p.get('work')and not p.get('practiceDelivery')));p['title']='Osmosis in cells';p['coverageRepair']='MC014';dst['pages'].append(p)
  rv=next(p for i in target['items']for p in i.get('pages',[])if p.get('type')=='revnotes');rv['sections'].append(dict(t='q',h='How does osmosis differ from diffusion?',b=[dict(k='p',p='Osmosis is the movement of water through a selectively permeable membrane from a dilute solution to a more concentrated solution. Diffusion describes the net movement of particles from higher to lower concentration. Osmosis specifically concerns water and requires the membrane.')],coverageRepair='MC014'))
  quiz=next(i for i in target['items']if i.get('type')=='quiz');quiz['questions'][1]=dict(topic=target['title'],q='Which process concerns water moving through a selectively permeable membrane?',options=[dict(text='Osmosis',correct=True),dict(text='Evaporation',correct=False),dict(text='Melting',correct=False),dict(text='Combustion',correct=False)])
  f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');counts['osmosisOverview']=1
 # The introductory holding-tools card must itself deliver all five names.
 f=ROOT/'content/grade9/pre-technical/4-1-holding-tools.json';m=json.loads(f.read_text(encoding='utf-8'));t=m['topics'][0];p=next(p for i in t['items']for p in i.get('pages',[])if p.get('type')=='npad'and p.get('title')=='What are holding tools?');step=p['steps'][0]
 if not step.get('coverageRepair'):
  rows=[['Pliers','Grip and hold small objects'],['G-clamp','Clamp work firmly to a support'],['Bench vice','Hold work at a bench'],['Tongs','Hold materials at a distance'],['Bulldog clip','Hold papers together']];data=dict(kind='table',caption='Five common holding tools',cols=['Tool','Use'],rows=rows,source='authored-audit-repair');step.update(kind='list',h='Five common holding tools',items=[r[0]for r in rows],n=5,teaching=[data],coverageRepair='MC039');step['t']=step['t'].replace('Here are five common holding tools.','The table lists five common holding tools.');f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');counts['holdingToolList']=1
 out=ROOT/'test_screenshots/content-repair';out.mkdir(parents=True,exist_ok=True);(out/'topic-coverage.json').write_text(json.dumps(counts,indent=2),encoding='utf-8');print(json.dumps(counts))
if __name__=='__main__':main()
