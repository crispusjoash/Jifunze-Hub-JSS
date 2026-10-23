"""Align modules 1.1-1.3 to the KICD Grade 9 Pre-Technical Studies design:
 - mind-map branches are the specific learning outcomes (KICD wording, learner-friendly),
 - the invented "What's happening now?" story lessons are removed,
 - each module carries its key inquiry questions (shown on the opening title card).
Idempotent: safe to run more than once."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')

def load(f): return json.load(open(os.path.join(D, f), encoding='utf-8'))
def save(f, m): json.dump(m, open(os.path.join(D, f), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

def rename_topics(m, mapping):
    for t in m['topics']:
        if t['title'] in mapping: t['title'] = mapping[t['title']]
        t['outcome'] = t['title']
    for o in m.get('outcomes', []):
        if o.get('topic') in mapping: o['topic'] = mapping[o['topic']]
    def fix(qs):
        for q in qs:
            if q.get('topic') in mapping: q['topic'] = mapping[q['topic']]
    for t in m['topics']:
        for it in t['items']:
            if it['type'] == 'quiz': fix(it['questions'])
    fix(m['assessment']['questions'])

def drop_stories(m):
    for t in m['topics']:
        t['items'] = [i for i in t['items'] if i['title'] != "What's happening now?"]

# ---- 1.1
m = load('1-1-raised-platforms.json'); drop_stories(m)
rename_topics(m, {'Types of raised platforms': 'Identify types of raised platforms', 'Risks of working at height': 'Describe the risks of working on raised platforms',
                  'Working safely': 'Observe safety when working on raised platforms', 'Why safety matters': 'Appreciate the need for safety'})
m['kiq'] = ['What is the importance of observing safety when working on raised platforms?']; save('1-1-raised-platforms.json', m)

# ---- 1.2
m = load('1-2-hazardous-substances.json'); drop_stories(m)
rename_topics(m, {'Hazardous substances around us': 'Identify hazardous substances in the environment', 'Poisonous, flammable or corrosive?': 'Classify hazardous substances',
                  'Reading labels': 'Describe safe ways of handling hazardous substances', 'Handling safely': 'Handle hazardous substances safely', 'Why it matters': 'Appreciate the importance of safety'})
m['kiq'] = ['Why are hazardous substances labelled?', 'How are hazardous substances handled?']; save('1-2-hazardous-substances.json', m)

# ---- 1.3 (merge "Talents and abilities" + "Nurturing talents" into the first KICD outcome)
m = load('1-3-self-exploration.json'); drop_stories(m)
ids = [t['id'] for t in m['topics']]
if 't2' in ids and m['topics'][0]['title'] == 'Talents and abilities':
    a, b = m['topics'][0], m['topics'][1]
    qa = next(i for i in a['items'] if i['type'] == 'quiz'); qb = next(i for i in b['items'] if i['type'] == 'quiz')
    lessons = [i for i in a['items'] if i['type'] == 'lesson'] + [i for i in b['items'] if i['type'] == 'lesson']
    quiz = dict(qb); quiz['id'] = 't2q'; quiz['intro'] = 'Let us check what you know about talents, abilities and how to nurture them. Try the 6 questions that follow.'; quiz['questions'] = qa['questions'] + qb['questions']
    merged = {'id': 't1', 'title': 'Explain ways of nurturing talents and abilities', 'items': lessons + [quiz]}
    m['topics'] = [merged] + m['topics'][2:]
rename_topics(m, {'Talents and abilities': 'Explain ways of nurturing talents and abilities', 'Nurturing talents': 'Explain ways of nurturing talents and abilities',
                  'Talents and careers': 'Relate talents and abilities to career pathways', 'Using talents ethically': 'Analyse ethical and unethical use of talents and abilities',
                  'Choosing a career': 'Choose a career based on talents and abilities'})
m['kiq'] = ['How are talents and abilities nurtured?', 'Why is self-exploration necessary for career development?']; save('1-3-self-exploration.json', m)
for f in ('1-1-raised-platforms.json', '1-2-hazardous-substances.json', '1-3-self-exploration.json'):
    mm = load(f); print(f, [(t['title'][:48], len(t['items'])) for t in mm['topics']])
