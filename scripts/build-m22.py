"""Builds content/grade9/pre-technical/2-2-visual-programming.json (KICD Grade 9 PTS, sub-strand 2.2) and links it in the curriculum map."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'grade9', 'pre-technical')
def mcq(t, q, right, wrongs, **kw): d = {'topic': t, 'q': q, 'options': [{'text': x, 'correct': True} for x in ([right] if isinstance(right, str) else right)] + [{'text': x, 'correct': False} for x in wrongs]}; d.update(kw); return d
def tf(t, q, a, **kw): d = {'topic': t, 'type': 'tf', 'q': q, 'answer': a}; d.update(kw); return d
def fill(t, text, ans, bank, **kw): d = {'topic': t, 'type': 'fill', 'q': 'Fill the gaps', 'text': text, 'answers': ans, 'bank': bank}; d.update(kw); return d
def img(t, q, opts, **kw): d = {'topic': t, 'type': 'image', 'q': q, 'options': opts}; d.update(kw); return d
def quiz(i, qs): return {'id': i, 'type': 'quiz', 'title': 'Quick questions', 'intro': f'Let us check what you learned in this topic. Try the {len(qs)} questions that follow.', 'questions': qs}
def lesson(i, title, pages): return {'id': i, 'type': 'lesson', 'title': title, 'pages': pages}
def notes(title, bullets, char='amani', pose='point'): return {'type': 'notes', 'bg': 'school', 'char': char, 'pose': pose, 'title': title, 'bullets': bullets}
def part(label, text, **k): return {'label': label, 'text': text, **k}
def blk(t, **v): b = {'t': t, 'v': v}; return b
def c(t, a, b=None, **v): d = {'t': t, 'v': v, 'a': a}; d['b'] = b if b is not None else []; return d if t == 'ifAns' else {'t': t, 'v': v, 'a': a}

T1 = 'Explain the application areas of visual programming software in solving problems'
T2 = 'Create an application using visual programming software for solving problems'
T3 = 'Embrace the use of visual programming in day-to-day life'

# ---- programs (solutions)
S_REACH = [blk('move', n=190), blk('turnL', n=90), blk('move', n=90)]
S_SQUARE = [blk('penDown'), c('repeat', [blk('move', n=100), blk('turnR', n=90)], n=4)]
S_STORY = [blk('say', s='Hello! I am Bundi the owl.'), blk('say', s='I live in a big tree.'), blk('say', s='Today I am learning to code!')]
S_WELCOME = [blk('ask', s='What is your name?'), blk('sayJoin', s='Hello, ')]
S_QUIZ = [blk('ask', s='What is the capital city of Kenya?'), c('ifAns', [blk('say', s='Correct! Well done.')], [blk('say', s='Try again!')], s='Nairobi')]
S_SAFE = [blk('ask', s='Is the floor under the ladder wet? (yes or no)'), c('ifAns', [blk('say', s='Dry the floor first!')], [blk('say', s='It is safe to climb.')], s='yes')]

m = {
 'id': 'g9-pts-2-2', 'title': 'Visual Programming', 'hero': 'baraka', 'draft': True,
 'kiq': ['How are applications developed using visual programming software?'],
 'outcomes': [
  {'id': 'a', 'text': 'Explain the application areas of visual programming software in solving problems', 'topic': T1},
  {'id': 'b', 'text': 'Create an application using visual programming software for solving problems in day-to-day life', 'topic': T2},
  {'id': 'c', 'text': 'Embrace the use of visual programming in day-to-day life', 'topic': T3}],
 'glossary': [
  {'term': 'Visual programming', 'def': 'Making programs by snapping together blocks or connecting pictures instead of typing lines of code.'},
  {'term': 'Block', 'def': 'A piece of a program that does one job, such as moving a character or asking a question.'},
  {'term': 'Sprite', 'def': 'A character or object on the stage that the program controls.'},
  {'term': 'Stage', 'def': 'The screen area where the program runs and you see the result.'},
  {'term': 'Script', 'def': 'A stack of blocks that runs from top to bottom.'},
  {'term': 'Loop', 'def': 'A block that repeats the blocks inside it a number of times.'},
  {'term': 'Condition', 'def': 'A test, such as "if the answer is yes", that decides which blocks run.'},
  {'term': 'Debugging', 'def': 'Finding and fixing mistakes in a program.'}],
 'topics': [
  {'id': 't1', 'title': T1, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('What is visual programming?', ['A way of making programs by <b>snapping blocks together</b> instead of typing code', 'Each block does <b>one job</b>, such as move, say, repeat or ask', 'Blocks only fit together in ways that <b>make sense</b>, so beginners make fewer errors', 'You press <b>Run</b> and see the result straight away on the <b>stage</b>', 'It is used to learn programming and to build <b>real, useful apps</b> quickly']),
     notes('Application areas of visual programming', ['<b>Games:</b> a character that moves, scores points and avoids obstacles', '<b>Interactive stories:</b> characters that talk and scenes that change', '<b>Animations:</b> moving pictures, cartoons and greeting cards', '<b>Learning apps:</b> quizzes, spelling and maths practice', '<b>Simulations:</b> traffic lights, plant growth, and how a ladder slips', '<b>Everyday tools:</b> calculators, reminders and checklists', '<b>Controlling devices:</b> robots and small sensors']),
     notes('Solving problems with visual programming', ['<b>Learning:</b> a quiz app helps a class revise for a test', '<b>Farming:</b> a reminder app tells a farmer when to water or spray', '<b>Business:</b> a calculator app adds up prices and change for a kiosk', '<b>Safety:</b> a checklist app reminds workers to check a ladder before climbing', '<b>Health:</b> an animated story teaches handwashing to young children', '<b>Community:</b> a game that teaches road safety to pupils'])]),
   lesson('n2', 'The parts of a programming screen', [{'type': 'explore', 'bg': 'school', 'title': 'The parts of a visual programming screen', 'img': {'vpl': True}, 'parts': [
     part('Run bar', 'The green flag runs your program. The red square stops it.', at='run'),
     part('Block categories', 'Blocks are grouped by colour and job: Motion, Looks, Control, Sensing and more.', at='cats'),
     part('Block palette', 'The blocks you can use. Drag a block, or click it, to add it to your script.', at='blocks'),
     part('Script area', 'Where you snap blocks together. The program runs from the top block downwards.', at='script'),
     part('Hat block', 'A block that starts the script, such as "when green flag clicked".', at='hat'),
     part('Stage', 'The screen where the program runs and you see what it does.', at='stage'),
     part('Sprite', 'The character or object that your blocks control. Here it is the owl.', at='sprite')]}]),
   lesson('n3', 'Match and sort', [
     {'type': 'match', 'bg': 'school', 'char': 'zuri', 'prompt': 'Match each problem to the kind of app that could solve it', 'pairs': [['Pupils want to revise for a test', 'A quiz app'], ['A farmer keeps forgetting to water seedlings', 'A reminder app'], ['A kiosk owner must add up prices', 'A calculator app'], ['Children need to learn handwashing steps', 'An animated story'], ['A club wants a fun way to teach road safety', 'A game']]},
     {'type': 'sort', 'bg': 'school', 'char': 'zuri', 'prompt': 'Which application area does each idea belong to?', 'bins': [{'id': 'g', 'label': 'Games', 'icon': 'ghs-exclam'}, {'id': 's', 'label': 'Stories and animations', 'icon': 'tArt'}, {'id': 'u', 'label': 'Useful tools', 'icon': 'tCoding'}], 'items': [
       {'label': 'A character that collects stars', 'icon': 'tSport', 'bin': 'g'}, {'label': 'A cartoon that waves hello', 'icon': 'tArt', 'bin': 's'}, {'label': 'A shopping calculator', 'icon': 'tCoding', 'bin': 'u'},
       {'label': 'A race against time', 'icon': 'tSport', 'bin': 'g'}, {'label': 'A story with talking animals', 'icon': 'tArt', 'bin': 's'}, {'label': 'A watering reminder', 'icon': 'tFarming', 'bin': 'u'}]}]),
   quiz('t1q', [
     mcq(T1, 'Which are application areas of visual programming?', ['Games', 'Interactive stories', 'Animations', 'Quizzes and learning apps'], ['Making paper']),
     tf(T1, 'In visual programming you build programs by snapping blocks together.', True),
     mcq(T1, 'How can a farmer use a visual programming app?', 'As a reminder to water or spray the crops', ['To print money', 'To change the weather']),
     fill(T1, 'In visual programming you drag and snap {1} together, and the result appears on the {2}.', ['blocks', 'stage'], ['stage', 'blocks', 'wires', 'paper']),
     mcq(T1, 'Which block category does "move 10 steps" belong to?', 'Motion', ['Looks', 'Sensing']),
     tf(T1, 'Visual programming can be used to make useful everyday tools such as calculators.', True),
     img(T1, 'Which picture shows a career that uses programming?', [{'label': 'A', 'icon': 'cDeveloper', 'correct': True}, {'label': 'B', 'icon': 'cAgri'}, {'label': 'C', 'icon': 'cAthlete'}])])]},

  {'id': 't2', 'title': T2, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('Block categories', ['<b>Motion</b> (purple): move, turn', '<b>Pen</b>: draw a line as the sprite moves', '<b>Looks</b> (amber): say something, change costume', '<b>Control</b> (green): repeat a set of blocks, or decide with "if"', '<b>Sensing</b> (blue): ask a question and use the answer', 'Blocks of the same job share a <b>colour</b>, so they are easy to find']),
     notes('Steps in making an application', ['<b>1. Identify the problem</b> the app should solve', '<b>2. Plan:</b> decide what it asks, shows and does', '<b>3. Build:</b> snap the blocks together', '<b>4. Run and test</b> it with different answers', '<b>5. Fix and improve</b> any mistakes: this is called debugging', '<b>6. Share</b> the finished app with other people']),
     notes('Loops and decisions', ['A <b>loop</b> repeats blocks, so you do not repeat them yourself', '"<b>repeat 4</b> { move 100, turn 90° }" draws a square', 'A <b>decision</b> chooses what to do: "if the answer is yes, say <i>Dry the floor</i>, else say <i>Safe</i>"', 'The <b>order</b> of blocks matters: the program runs from top to bottom', 'Use <b>clear messages</b> so that people know what to type'])]),
   lesson('n2', 'Block puzzles', [
     {'type': 'blocks', 'bg': 'school', 'title': 'Puzzle 1: reach the flag', 'goal': 'Snap blocks together so the owl reaches the flag. The owl starts facing right. <b>Hint:</b> go right, turn left, then go up.', 'palette': ['move', 'turnR', 'turnL'], 'start': {'x': 40, 'y': 220, 'dir': 0}, 'flag': {'x': 230, 'y': 130}, 'check': {'kind': 'reach'}, 'hint': 'First move right by 190. Then turn left 90° so the owl faces up, and move 90.', 'solution': [blk('move', n=190), blk('turnL', n=90), blk('move', n=90)]},
     {'type': 'blocks', 'bg': 'school', 'title': 'Puzzle 2: draw a square with a loop', 'goal': 'Draw a square with sides of 100. Use <b>pen down</b> and a <b>repeat</b> block. You may use at most 5 blocks.', 'palette': ['penDown', 'move', 'turnR', 'repeat'], 'start': {'x': 150, 'y': 230, 'dir': 0}, 'check': {'kind': 'square', 'maxBlocks': 5, 'needs': ['penDown', 'repeat']}, 'hint': 'A square has 4 equal sides and 4 turns of 90°. Put "move" and "turn right" inside "repeat 4".', 'solution': S_SQUARE},
     {'type': 'blocks', 'bg': 'school', 'title': 'Puzzle 3: tell a story', 'goal': 'Make the owl tell a short story. Add at least <b>3 different say blocks</b>. The first must say <b>Hello</b>. Change the words in the boxes.', 'palette': ['say', 'move'], 'start': {'x': 230, 'y': 190, 'dir': 0}, 'preload': [blk('say', s='Hello!')], 'check': {'kind': 'story', 'min': 3, 'first': 'hello'}, 'hint': 'Add two more "say" blocks below and type something new in each one.', 'solution': S_STORY}]),
   lesson('n3', 'Build your own app', [
     {'type': 'blocks', 'bg': 'school', 'title': 'Build 1: a welcome app', 'goal': 'Build an app that <b>asks the user\'s name</b> and then <b>greets them by name</b>. Use "ask" and "say ... and the answer". Then click <b>Check my app</b>.', 'palette': ['ask', 'sayJoin', 'say'], 'start': {'x': 230, 'y': 190, 'dir': 0}, 'check': {'kind': 'trials', 'trials': [{'answer': 'Wanjiru', 'expect': 'wanjiru'}, {'answer': 'Otieno', 'expect': 'otieno'}], 'pass': 'It greets everyone by name!'}, 'hint': 'Put "ask" first. Then "say Hello, and the answer". The answer block uses what the user typed.', 'solution': S_WELCOME},
     {'type': 'blocks', 'bg': 'school', 'title': 'Build 2: a quiz app', 'goal': 'Build a one-question quiz: <b>ask</b> "What is the capital city of Kenya?" and use <b>if answer = Nairobi</b> to say <b>Correct</b>, and otherwise say <b>Try again</b>.', 'palette': ['ask', 'ifAns', 'say'], 'start': {'x': 230, 'y': 190, 'dir': 0}, 'check': {'kind': 'trials', 'trials': [{'answer': 'Nairobi', 'expect': 'correct'}, {'answer': 'nairobi ', 'expect': 'correct'}, {'answer': 'Mombasa', 'expect': 'try again'}], 'pass': 'Your quiz marks right and wrong answers correctly!'}, 'hint': 'Put an "if answer = ..." block after "ask". Type Nairobi in the box. Put a "say Correct" block inside, and a "say Try again" block under "else".', 'solution': S_QUIZ},
     {'type': 'blocks', 'bg': 'school', 'title': 'Build 3: a ladder safety checker', 'goal': 'Solve a real problem from Module 1.1: ask "Is the floor under the ladder wet?" If the answer is <b>yes</b>, say <b>Dry the floor first</b>. Otherwise say <b>It is safe to climb</b>.', 'palette': ['ask', 'ifAns', 'say', 'sayJoin'], 'start': {'x': 230, 'y': 190, 'dir': 0}, 'check': {'kind': 'trials', 'trials': [{'answer': 'yes', 'expect': 'dry the floor'}, {'answer': 'no', 'expect': 'safe to climb'}], 'pass': 'Your safety app gives the right advice.'}, 'hint': 'Use the same pattern as the quiz: ask, then "if answer = yes" with an else.', 'solution': S_SAFE}]),
   lesson('n4', 'Put the steps in order', [{'type': 'order', 'bg': 'school', 'char': 'zuri', 'prompt': 'Put the steps for developing an application in the right order', 'items': ['Identify the problem to solve', 'Plan what the app will ask and do', 'Build the app by snapping blocks together', 'Run and test it with different answers', 'Fix mistakes and share the app']}]),
   lesson('k1', 'Key question: how are applications developed?', [notes('Key inquiry question: How are applications developed using visual programming software?', ['<b>Identify</b> the problem and decide what the app must do', '<b>Plan</b> the steps: what it asks, shows and decides', '<b>Choose</b> blocks from the palette and <b>snap them together</b> in the script area, starting with a hat block', 'Use <b>loops</b> to repeat and <b>conditions</b> to decide', '<b>Run</b> the program on the stage and <b>test</b> it with different inputs', '<b>Debug</b> mistakes, improve the app and <b>share</b> it'])]),
   quiz('t2q', [
     mcq(T2, 'How are applications developed using visual programming software?', ['Plan what the app will do', 'Snap blocks together in a script', 'Test it and fix mistakes'], ['Never run it']),
     fill(T2, 'A {1} repeats blocks, and an {2} block decides what to do with an answer.', ['loop', 'if'], ['if', 'loop', 'sprite', 'stage']),
     tf(T2, 'The blocks in a script run from top to bottom.', True),
     mcq(T2, 'What is debugging?', 'Finding and fixing mistakes in a program', ['Drawing a picture', 'Turning off the computer']),
     mcq(T2, 'Which blocks draw a square most simply?', 'Pen down, then repeat 4 of: move 100, turn right 90°', ['Move 100 once', 'Say Hello four times']),
     mcq(T2, 'Which block asks the user a question and waits for an answer?', 'ask ... and wait', ['move 10 steps', 'pen down']),
     tf(T2, 'You should test an app with different answers before you share it.', True),
     mcq(T2, 'Which is the correct FIRST step in making an app?', 'Identify the problem the app should solve', ['Share it with everyone', 'Fix the mistakes'])])]},

  {'id': 't3', 'title': T3, 'items': [
   lesson('n1', 'Notes and examples', [
     notes('Why visual programming helps in daily life', ['It lets <b>anyone</b> build an app, even without typing code', 'You can make a <b>tool for your own problem</b>, such as a revision quiz or a reminder', 'It builds <b>problem-solving and logical thinking</b>', 'It is a <b>first step</b> to careers such as software developer and robotics', 'Apps can be shared so that <b>many people</b> benefit']),
     notes('Using it responsibly', ['<b>Take care of digital devices</b>: keep them clean, charged and safe', '<b>Share devices and resources fairly</b> when working in groups', '<b>Stay safe online</b> when searching for ideas: do not share personal details', '<b>Give credit</b> to people whose ideas, pictures or sounds you use', '<b>Respect others</b> and test that your app does no harm', 'Use your skills to <b>help your community</b>'])]),
   lesson('n2', 'What would you do?', [{'type': 'scenario', 'bg': 'school', 'char': 'zuri', 'title': 'Share the computer', 'story': 'Two groups must build an app, but there is only one computer. Group A has finished using it for 40 minutes. Group B has not started. What is the fairest action?', 'choices': [
     {'text': 'Group A keeps using it until they finish everything', 'ok': False, 'feedback': 'That is not fair. Everyone should have a turn.'}, {'text': 'Take turns with a fixed time for each group, and plan on paper while waiting', 'ok': True, 'feedback': 'Correct! Sharing fairly and using waiting time well shows responsibility.'}, {'text': 'Group B takes the computer without asking', 'ok': False, 'feedback': 'Taking it without asking is disrespectful. Agree on turns together.'}]},
     {'type': 'scenario', 'bg': 'school', 'char': 'zuri', 'title': 'Using someone else\'s picture', 'story': 'You find a nice picture online and want to use it in your app. What should you do?', 'choices': [
     {'text': 'Use it and say you drew it', 'ok': False, 'feedback': 'That is dishonest. Always give credit.'}, {'text': 'Check that it may be used and credit the creator', 'ok': True, 'feedback': 'Correct! Respect other people\'s work and follow the licence.'}, {'text': 'Share your name and phone number to download it', 'ok': False, 'feedback': 'Never share personal details just to download something.'}]}]),
   lesson('n3', 'Match the habit', [{'type': 'match', 'bg': 'school', 'char': 'zuri', 'prompt': 'Match each responsible habit to the reason for it', 'pairs': [['Clean the keyboard and screen carefully', 'Looks after digital devices'], ['Take turns on the computer', 'Shares resources fairly'], ['Do not give personal details online', 'Keeps you safe on the internet'], ['Credit the maker of a picture', 'Shows honesty and respect'], ['Test the app before sharing', 'Avoids harm to others']]}]),
   quiz('t3q', [
     mcq(T3, 'Why is visual programming useful in daily life?', ['You can make a tool for your own problem', 'It builds problem-solving skills', 'Anyone can start without typing code'], ['It makes devices break']),
     tf(T3, 'You should share computers fairly when working in groups.', True),
     mcq(T3, 'What should you NOT share when searching online for ideas?', 'Your personal details', ['The title of your project', 'Your favourite colour of block']),
     fill(T3, 'We take {1} of digital devices and give {2} to the people whose work we use.', ['care', 'credit'], ['credit', 'care', 'blame', 'notes']),
     tf(T3, 'Visual programming can lead to careers such as software development.', True),
     mcq(T3, 'Which shows responsibility when making an app?', ['Testing it so it does no harm', 'Giving credit for pictures you use'], ['Hiding mistakes'])])]}],

 'game': {'rounds': [
  {'clue': 'Making programs by snapping blocks together', 'answer': 'visual'},
  {'clue': 'A block that repeats the blocks inside it', 'answer': 'loop'},
  {'clue': 'The character or object that your blocks control', 'answer': 'sprite'},
  {'clue': 'Finding and fixing mistakes in a program', 'answer': 'debugging'},
  {'clue': 'The screen area where your program runs', 'answer': 'stage'}]},

 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': [
  mcq(T1, 'Which are application areas of visual programming?', ['Games', 'Animations', 'Quizzes and learning apps'], ['Building bridges with bricks'], outcome='a'),
  tf(T1, 'Visual programming can help solve everyday problems such as reminders.', True, outcome='a'),
  mcq(T1, 'What is a sprite?', 'The character or object that the blocks control', ['The colour of the stage', 'A kind of keyboard'], outcome='a'),
  fill(T1, 'Blocks are dragged into the {1} area, and the program runs on the {2}.', ['script', 'stage'], ['stage', 'script', 'paper', 'palette'], outcome='a'),
  tf(T1, 'Motion blocks, such as "move", make a sprite travel.', True, outcome='a'),
  mcq(T2, 'Which step comes first in making an app?', 'Identify the problem', ['Share it', 'Test it'], outcome='b'),
  mcq(T2, 'How can you draw a square using the fewest blocks?', 'Pen down and repeat 4 of: move, turn right 90°', ['Say Hello', 'Turn left 10°'], outcome='b'),
  tf(T2, 'The order of blocks in a script matters.', True, outcome='b'),
  mcq(T2, 'Which block lets an app decide between two actions?', 'if ... else', ['pen up', 'move'], outcome='b'),
  fill(T2, 'We find and fix mistakes by {1}, and we should always {2} the app before sharing it.', ['debugging', 'test'], ['test', 'debugging', 'delete', 'hide'], outcome='b'),
  tf(T2, 'A loop repeats the blocks inside it.', True, outcome='b'),
  mcq(T3, 'Which shows responsible use of computers?', ['Taking turns', 'Looking after the devices'], ['Taking all the time yourself'], outcome='c'),
  tf(T3, 'You should give credit to people whose pictures you use.', True, outcome='c'),
  mcq(T3, 'Which is a way visual programming helps in daily life?', 'Making your own revision quiz or reminder', ['Making your internet slower', 'Avoiding all learning'], outcome='c'),
  tf(T3, 'It is safe to give your phone number to download a picture.', False, outcome='c'),
  mcq(T3, 'Visual programming skills can lead to careers such as:', 'Software developer', ['None at all', 'Only weather forecaster'], outcome='c')]}
}
json.dump(m, open(os.path.join(D, '2-2-visual-programming.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
mp = os.path.join(D, 'curriculum-map.json'); d = json.load(open(mp, encoding='utf-8'))
for s in d['strands']:
    for x in s['subStrands']:
        if x['id'] == '2.2': x['file'] = '2-2-visual-programming.json'; x['status'] = 'drafted'
json.dump(d, open(mp, 'w', encoding='utf-8'), indent=2)
print('module 2.2 written:', sum(len(t['items']) for t in m['topics']) + 2, 'map links;', {t['title'][:28]: sum(len(i['questions']) for i in t['items'] if i['type'] == 'quiz') for t in m['topics']}, 'assessment', len(m['assessment']['questions']), {o['id']: sum(1 for q in m['assessment']['questions'] if q.get('outcome') == o['id']) for o in m['outcomes']})
