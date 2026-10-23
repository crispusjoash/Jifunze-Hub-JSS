"""Builds content/grade9/pre-technical/1-3-self-exploration.json (module 1.3) and links it in the curriculum map."""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); C = os.path.join(R, 'content', 'grade9', 'pre-technical')

def mcq(topic, q, right, wrongs, **kw):
    opts = [{'text': t, 'correct': True} for t in ([right] if isinstance(right, str) else right)] + [{'text': t, 'correct': False} for t in wrongs]
    d = {'topic': topic, 'q': q, 'options': opts}; d.update(kw); return d
def tf(topic, q, ans, **kw): d = {'topic': topic, 'type': 'tf', 'q': q, 'answer': ans}; d.update(kw); return d
def fill(topic, text, answers, bank): return {'topic': topic, 'type': 'fill', 'q': 'Fill the gaps', 'text': text, 'answers': answers, 'bank': bank}
def img(topic, q, opts): return {'topic': topic, 'type': 'image', 'q': q, 'options': opts}
def scene(bg, chars, lines): return {'type': 'scene', 'bg': bg, 'chars': chars, 'lines': lines}
def quiz(i, intro, qs): return {'id': i, 'type': 'quiz', 'title': 'Quick questions', 'intro': intro, 'questions': qs}
def lesson(i, title, pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': pages}
def notes(bg, char, title, bullets, pose='point'): return {'type': 'notes', 'bg': bg, 'char': char, 'pose': pose, 'title': title, 'bullets': bullets}

T1, T2, T3, T4, T5 = 'Talents and abilities', 'Nurturing talents', 'Talents and careers', 'Using talents ethically', 'Choosing a career'
m = {
 'id': 'g9-pts-1-3', 'title': 'Self-Exploration and Career Development', 'hero': 'baraka', 'draft': True,
 'outcomes': [
  {'id': 'a', 'text': 'Explain ways of nurturing talents and abilities', 'topic': T2},
  {'id': 'b', 'text': 'Relate talents and abilities to career pathways', 'topic': T3},
  {'id': 'c', 'text': 'Analyse ethical and unethical use of talents and abilities', 'topic': T4},
  {'id': 'd', 'text': 'Choose a career based on talents and abilities', 'topic': T5}],
 'glossary': [
  {'term': 'Talent', 'def': 'A natural gift for doing something well, such as singing or football.'},
  {'term': 'Ability', 'def': 'A skill you can build with learning and practice, such as solving problems or leading a team.'},
  {'term': 'Self-exploration', 'def': 'Finding out what you are good at, what you enjoy and what matters to you.'},
  {'term': 'Career pathway', 'def': 'The route of learning and work that leads to a job or profession.'},
  {'term': 'Mentor', 'def': 'An experienced person who guides and encourages you.'},
  {'term': 'Ethical', 'def': 'Honest and fair; doing the right thing.'},
  {'term': 'Unethical', 'def': 'Dishonest or unfair; doing the wrong thing, such as cheating.'}],
 'topics': [
  {'id': 't1', 'title': T1, 'items': [
   lesson('t1a', "What's happening now?", [scene('talent-show', [{'who': 'zuri', 'x': 150}, {'who': 'baraka', 'x': 420}, {'who': 'amani', 'x': 700}], [
     {'who': 'zuri', 'text': 'The school talent show is next week! Everyone seems to be good at something, except me.', 'poses': {'zuri': 'think'}},
     {'who': 'baraka', 'text': 'That is not true, Zuri. You explain things so clearly. That is a talent too!', 'poses': {'baraka': 'point', 'zuri': 'stand'}},
     {'who': 'amani', 'text': 'Baraka is right. Everyone has talents and abilities. Let us discover yours.', 'poses': {'amani': 'wave', 'baraka': 'stand'}}])]),
   lesson('t1b', 'Talents and abilities', [
     notes('talent-show', 'amani', 'Talents and abilities', ['A <b>talent</b> is a natural gift, like a great singing voice', 'An <b>ability</b> is a skill you build with learning and practice', 'Most people have <b>several</b> talents and abilities', 'Self-exploration helps you <b>discover</b> yours']),
     {'type': 'cards', 'bg': 'talent-show', 'char': 'zuri', 'title': 'Types of talent', 'cards': [
       {'front': 'Music', 'back': 'Singing, playing an instrument or composing songs.', 'icon': 'tMusic'},
       {'front': 'Sport', 'back': 'Football, running, netball and other games that need fitness and teamwork.', 'icon': 'tSport'},
       {'front': 'Art', 'back': 'Drawing, painting, design and making things with your hands.', 'icon': 'tArt'},
       {'front': 'Technology', 'back': 'Solving problems with computers, building apps and fixing devices.', 'icon': 'tCoding'},
       {'front': 'Farming', 'back': 'Growing crops and caring for animals; a skill many families value.', 'icon': 'tFarming'},
       {'front': 'Speaking', 'back': 'Explaining ideas, leading discussions and speaking in public.', 'icon': 'tSpeech'}]}]),
   lesson('t1c', 'Spot the talent', [{'type': 'match', 'bg': 'talent-show', 'char': 'zuri', 'prompt': 'Match each learner to the talent or ability they show', 'pairs': [
     ['Njeri sings the lead in every school concert', 'Music'], ['Kamau scores goals and encourages his team', 'Sport'], ['Achieng paints posters for every school event', 'Art'], ['Salim builds a simple app to help his class', 'Technology'], ['Mercy grows the best vegetables in her family shamba', 'Farming']]}]),
   quiz('t1q', 'Let us see how well you know talents and abilities. Try the 3 questions that follow.', [
     tf(T1, 'A talent is a natural gift for doing something well.', True),
     img(T1, 'Which picture shows a talent in technology?', [{'label': 'A', 'icon': 'tMusic'}, {'label': 'B', 'icon': 'tCoding', 'correct': True}, {'label': 'C', 'icon': 'tFarming'}]),
     fill(T1, 'A {1} is a natural gift, and an {2} is a skill you build with practice.', ['talent', 'ability'], ['ability', 'talent', 'accident', 'habit'])])]},

  {'id': 't2', 'title': T2, 'items': [
   lesson('t2a', "What's happening now?", [scene('talent-show', [{'who': 'baraka', 'x': 200}, {'who': 'amani', 'x': 600}], [
     {'who': 'baraka', 'text': 'Mr Amani, I love football but I am not the best player yet. Will I ever be?', 'poses': {'baraka': 'think'}},
     {'who': 'amani', 'text': 'Talents grow when you look after them. Let us see how to nurture a talent.', 'poses': {'amani': 'point', 'baraka': 'stand'}}])]),
   lesson('t2b', 'Ways of nurturing talents', [notes('talent-show', 'amani', 'How to nurture a talent', [
     '<b>Practise</b> regularly, a little every day', 'Join <b>clubs and societies</b> in your school', 'Take part in <b>shows, matches and competitions</b>', 'Learn from a <b>mentor</b> or a resource person', 'Welcome <b>feedback</b> and keep improving', 'Look after your <b>health, rest and attitude</b>'])]),
   lesson('t2c', 'Grow it or hold it back?', [{'type': 'sort', 'bg': 'talent-show', 'char': 'baraka', 'prompt': 'Does each action help a talent grow, or hold it back?', 'bins': [
     {'id': 'grow', 'label': 'Helps it grow', 'icon': 'tSport'}, {'id': 'hold', 'label': 'Holds it back', 'icon': 'ghs-exclam'}], 'items': [
     {'label': 'Practise every day', 'icon': 'tMusic', 'bin': 'grow'}, {'label': 'Join the drama club', 'icon': 'tSpeech', 'bin': 'grow'}, {'label': 'Ask a mentor for tips', 'icon': 'tArt', 'bin': 'grow'},
     {'label': 'Give up after one mistake', 'icon': 'ghs-exclam', 'bin': 'hold'}, {'label': 'Ignore feedback', 'icon': 'ghs-exclam', 'bin': 'hold'}, {'label': 'Never try in front of others', 'icon': 'ghs-exclam', 'bin': 'hold'}]}]),
   quiz('t2q', 'Let us check how you can nurture a talent. Try the 3 questions that follow.', [
     mcq(T2, 'Which of these help nurture a talent?', ['Practising regularly', 'Joining a club', 'Learning from a mentor'], ['Ignoring all advice']),
     tf(T2, 'Feedback from others can help your talent grow.', True),
     fill(T2, 'You can show your talent through {1} and societies, and by learning from a {2}.', ['clubs', 'mentor'], ['mentor', 'clubs', 'rival', 'noise'])])]},

  {'id': 't3', 'title': T3, 'items': [
   lesson('t3a', "What's happening now?", [scene('career-fair', [{'who': 'zuri', 'x': 160}, {'who': 'baraka', 'x': 430}, {'who': 'amani', 'x': 700}], [
     {'who': 'zuri', 'text': 'Look at all these career tents! How do I know which job matches me?', 'poses': {'zuri': 'think'}},
     {'who': 'amani', 'text': 'Start with what you are good at and what you enjoy. Every talent can lead to a career pathway.', 'poses': {'amani': 'point', 'zuri': 'stand'}}])]),
   lesson('t3b', 'Real people, real careers', [{'type': 'cards', 'bg': 'career-fair', 'char': 'amani', 'title': 'Real Kenyans using their talents', 'cards': [
     {'front': 'Athlete', 'back': 'Eliud Kipchoge, a Kenyan marathon champion, turned a talent for running into a career. Photo: ianwakefield1967, CC0.', 'icon': 'photo-kipchoge'},
     {'front': 'Teacher', 'back': 'Peter Tabichi, a Kenyan science teacher, won the 2019 Global Teacher Prize. Photo: Rich Taylor/DFID, CC BY 2.0.', 'icon': 'photo-tabichi'},
     {'front': 'Farmer', 'back': 'Farming skills can grow into a career in food, trade or new farm technology. Photo: USAID, public domain.', 'icon': 'photo-farmer'}]}]),
   lesson('t3c', 'From talent to career', [{'type': 'match', 'bg': 'career-fair', 'char': 'amani', 'prompt': 'Match each talent to a career pathway it could lead to', 'pairs': [
     ['Music', 'Musician or sound engineer'], ['Sport', 'Professional athlete or coach'], ['Art', 'Graphic designer or architect'], ['Technology', 'Software developer'], ['Farming', 'Agricultural officer'], ['Speaking', 'Presenter or lawyer']]}]),
   lesson('t3d', 'Explore your interests', [{'type': 'profile', 'bg': 'career-fair', 'char': 'zuri', 'title': 'Career explorer', 'hint': 'Tap up to three things you enjoy. Careers that match them light up.',
     'interests': [{'id': 'music', 'label': 'Music', 'icon': 'tMusic'}, {'id': 'sport', 'label': 'Sport', 'icon': 'tSport'}, {'id': 'art', 'label': 'Art', 'icon': 'tArt'}, {'id': 'tech', 'label': 'Technology', 'icon': 'tCoding'}, {'id': 'farm', 'label': 'Plants and animals', 'icon': 'tFarming'}, {'id': 'speak', 'label': 'Speaking', 'icon': 'tSpeech'}],
     'careers': [{'label': 'Musician', 'icon': 'cMusician', 'needs': ['music'], 'info': 'Performs, records or teaches music.'}, {'label': 'Athlete or coach', 'icon': 'cAthlete', 'needs': ['sport'], 'info': 'Competes or trains others.'},
       {'label': 'Graphic designer', 'icon': 'cDesigner', 'needs': ['art', 'tech'], 'info': 'Creates images and layouts, often on computers.'}, {'label': 'Software developer', 'icon': 'cDeveloper', 'needs': ['tech'], 'info': 'Builds apps and websites.'},
       {'label': 'Agricultural officer', 'icon': 'cAgri', 'needs': ['farm', 'tech'], 'info': 'Helps farmers grow more with modern methods.'}, {'label': 'Presenter', 'icon': 'cPresenter', 'needs': ['speak', 'music', 'art'], 'info': 'Speaks to audiences on radio, TV or online.'}]}]),
   quiz('t3q', 'Let us see how talents link to careers. Try the 3 questions that follow.', [
     img(T3, 'Which career could a talent for running lead to?', [{'label': 'A', 'icon': 'cAthlete', 'correct': True}, {'label': 'B', 'icon': 'cAgri'}, {'label': 'C', 'icon': 'cDeveloper'}]),
     tf(T3, 'One talent can lead to more than one career pathway.', True),
     fill(T3, 'A talent for farming could lead to a career as an {1} officer, and a talent for coding to a software {2}.', ['agricultural', 'developer'], ['developer', 'agricultural', 'footballer', 'singer'])])]},

  {'id': 't4', 'title': T4, 'items': [
   lesson('t4a', "What's happening now?", [scene('talent-show', [{'who': 'baraka', 'x': 220}, {'who': 'zuri', 'x': 520}], [
     {'who': 'baraka', 'text': 'Zuri, I heard someone is planning to copy a song and claim it as their own in the talent show.', 'poses': {'baraka': 'think'}},
     {'who': 'zuri', 'text': 'That is unfair to the real composer. Using a talent honestly matters just as much as having one.', 'poses': {'zuri': 'point', 'baraka': 'stand'}}])]),
   lesson('t4b', 'Ethical or unethical?', [notes('talent-show', 'amani', 'Using talents ethically', ['<b>Ethical</b> means honest, fair and respectful', '<b>Give credit</b> to people whose work or ideas you use', 'Use your talent to <b>help others</b>, not to harm or cheat them', 'Be <b>honest</b> about what you can do', 'Share the stage: show <b>respect</b> for other performers'])]),
   lesson('t4c', 'Sort the actions', [{'type': 'sort', 'bg': 'talent-show', 'char': 'zuri', 'prompt': 'Is each action ethical or unethical?', 'bins': [{'id': 'eth', 'label': 'Ethical', 'icon': 'tSport'}, {'id': 'unet', 'label': 'Unethical', 'icon': 'ghs-exclam'}], 'items': [
     {'label': 'Crediting the artist who inspired you', 'icon': 'tArt', 'bin': 'eth'}, {'label': 'Using your coding skills to help your class', 'icon': 'tCoding', 'bin': 'eth'}, {'label': 'Performing your own song', 'icon': 'tMusic', 'bin': 'eth'},
     {'label': 'Copying someone else\'s drawing as yours', 'icon': 'ghs-exclam', 'bin': 'unet'}, {'label': 'Cheating to win a race', 'icon': 'ghs-exclam', 'bin': 'unet'}, {'label': 'Using your skills to trick people', 'icon': 'ghs-exclam', 'bin': 'unet'}]}]),
   lesson('t4d', 'What would you do?', [{'type': 'scenario', 'bg': 'talent-show', 'char': 'zuri', 'title': 'A tough choice', 'story': 'Wanjala designs a poster for the school talent show. He finds a better drawing online by another artist and thinks about submitting it as his own. What should he do?', 'choices': [
     {'text': 'Submit the drawing as his own work', 'ok': False, 'feedback': 'That is unethical: it takes credit for someone else\'s work.'},
     {'text': 'Draw his own poster and, if he uses ideas, give credit', 'ok': True, 'feedback': 'Well done! Honest work and giving credit is the ethical choice.'},
     {'text': 'Copy it but change the colours so nobody notices', 'ok': False, 'feedback': 'Still unethical. Changing a few details does not make it your work.'}]}]),
   quiz('t4q', 'Let us check how you judge actions. Try the 3 questions that follow.', [
     tf(T4, 'Giving credit to people whose ideas you use is ethical.', True),
     mcq(T4, 'Which are unethical uses of a talent?', ['Cheating to win a competition', 'Copying someone\'s work and claiming it'], ['Practising honestly', 'Helping a friend learn']),
     fill(T4, 'Using a talent {1} means being honest and fair, and it is unethical to {2} to win.', ['ethically', 'cheat'], ['cheat', 'ethically', 'rest', 'laugh'])])]},

  {'id': 't5', 'title': T5, 'items': [
   lesson('t5a', "What's happening now?", [scene('career-fair', [{'who': 'zuri', 'x': 200}, {'who': 'amani', 'x': 600}], [
     {'who': 'zuri', 'text': 'I like helping people learn, and I enjoy science and speaking. Could I be a teacher?', 'poses': {'zuri': 'think'}},
     {'who': 'amani', 'text': 'Possibly! Choosing a career takes steps: know yourself, find out more, then plan. Let us walk through them.', 'poses': {'amani': 'point', 'zuri': 'stand'}}])]),
   lesson('t5b', 'Steps to choose a career', [notes('career-fair', 'amani', 'Choosing a career', ['<b>Know yourself:</b> your talents, interests and values', '<b>Find out</b> about careers from books, the internet and resource people', '<b>Talk</b> to people who do the job and to your teachers', '<b>Match</b> your talents to what the career needs', '<b>Plan</b> the subjects and training you will need'])]),
   lesson('t5c', 'Put the steps in order', [{'type': 'order', 'bg': 'career-fair', 'char': 'zuri', 'prompt': 'Put the steps for choosing a career in a sensible order', 'items': ['List your talents and interests', 'Research careers that match them', 'Talk to someone who works in that career', 'Make a plan for the subjects and training you need']}]),
   lesson('t5d', 'Choose a career', [{'type': 'scenario', 'bg': 'career-fair', 'char': 'zuri', 'title': 'Who is choosing well?', 'story': 'Njoki loves building apps and solving puzzles, and her maths marks are good. Which choice is based on her talents and abilities?', 'choices': [
     {'text': 'Become a software developer, because it matches her talent', 'ok': True, 'feedback': 'Yes. She is matching her talents and interests to the career.'},
     {'text': 'Choose the job her friend picked, without checking if it suits her', 'ok': False, 'feedback': 'A career should match your own talents, not just your friend\'s choice.'},
     {'text': 'Pick any job with the highest pay, whatever it needs', 'ok': False, 'feedback': 'Pay matters, but it should not be the only reason. Consider your talents and interests too.'}]}]),
   quiz('t5q', 'Let us think about choosing a career. Try the 3 questions that follow.', [
     tf(T5, 'It is a good idea to talk to someone who does the job before choosing a career.', True),
     mcq(T5, 'What should a career choice be based on?', ['Your talents and abilities', 'Your interests and values'], ['Only what your friends choose']),
     fill(T5, 'Choosing a career starts with knowing {1} and then doing {2} about the job.', ['yourself', 'research'], ['research', 'yourself', 'nothing', 'gossip'])])]}],

 'game': {'rounds': [
  {'clue': 'A natural gift for doing something well', 'answer': 'talent'},
  {'clue': 'A skill you build with practice', 'answer': 'ability'},
  {'clue': 'An experienced person who guides you', 'answer': 'mentor'},
  {'clue': 'Honest and fair behaviour', 'answer': 'ethical'},
  {'clue': 'The route of learning and work towards a job', 'answer': 'career'}]},

 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': [
  mcq(T2, 'Which of these helps nurture a talent?', 'Practising regularly', ['Giving up quickly', 'Hiding it from everyone'], outcome='a'),
  tf(T2, 'Clubs and societies are places to show and develop talents.', True, outcome='a'),
  fill(T2, 'You can nurture a talent by {1} often and learning from a {2}.', ['practising', 'mentor'], ['mentor', 'practising', 'sleeping', 'fighting'], ) | {'outcome': 'a'},
  img(T3, 'Which career could a talent for music lead to?', [{'label': 'A', 'icon': 'cMusician', 'correct': True}, {'label': 'B', 'icon': 'cAgri'}, {'label': 'C', 'icon': 'cAthlete'}]) | {'outcome': 'b'},
  tf(T3, 'A talent for coding can lead to a career as a software developer.', True, outcome='b'),
  mcq(T4, 'Which is an unethical use of a talent?', 'Copying someone else\'s work and claiming it', ['Giving credit to an artist', 'Performing your own song'], outcome='c'),
  tf(T4, 'Cheating in a competition is ethical if you win.', False, outcome='c'),
  mcq(T5, 'What should a career choice be based on?', 'Your talents, abilities and interests', ['Only your friends\' choices', 'Only the pay'], outcome='d'),
  fill(T5, 'First {1} yourself, then {2} careers, then make a {3}.', ['know', 'research', 'plan'], ['plan', 'know', 'research', 'forget']) | {'outcome': 'd'},
  tf(T5, 'Talking to someone who does a job can help you choose a career.', True, outcome='d')]}
}
json.dump(m, open(os.path.join(C, '1-3-self-exploration.json'), 'w', encoding='utf8'), indent=2, ensure_ascii=False)
mp = os.path.join(C, 'curriculum-map.json'); d = json.load(open(mp, encoding='utf8'))
for s in d['strands']:
    for x in s['subStrands']:
        if x['id'] == '1.3': x['file'] = '1-3-self-exploration.json'; x['status'] = 'drafted'
json.dump(d, open(mp, 'w', encoding='utf8'), indent=2)
n = sum(len(t['items']) for t in m['topics']); print('module 1.3 written:', n, 'topic items + game + assessment =', n + 2)
