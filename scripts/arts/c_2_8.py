"""Grade 9 Creative Arts and Sports 2.8 Play (KICD design: 12 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-8', 'Play'
KIQ = ['How can a play performance be made believable to an audience?', 'Why is it important to decorate props to be used for a performance?']
OUT = [('a', 'Describe the format of a play script'), ('b', 'Create a one act play addressing a societal issue'), ('c', 'Act a role in a play performance'), ('d', 'Recognise play performance as a channel of addressing societal issues')]
GLOSS = [('Script', 'The written text of a play, with the dialogue and instructions for the actors.'), ('Playwright', 'The person who writes a play.'), ('Act', 'A major part of a play. A one act play has only one act.'), ('Scene', 'A smaller part of an act, in one place and time.'), ('Stage direction', 'An instruction in a script that tells actors what to do or how to say a line, usually in brackets.'),
         ('Dialogue', 'The words the characters say to each other.'), ('Props', 'Objects that actors use or carry during a play, such as a bag or a phone.'), ('Costume', 'The clothes worn by actors to show their characters.'), ('Rehearsal', 'Practising a play before the performance.'), ('Believable', 'Seeming real or true to the audience.')]

def stage(x=130, y=150, w=700, h=290):
    o = [BX(x, y, w, h, WH), LN((x + w / 3, y), (x + w / 3, y + h), GY), LN((x + 2 * w / 3, y), (x + 2 * w / 3, y + h), GY), LN((x, y + h / 3), (x + w, y + h / 3), GY), LN((x, y + 2 * h / 3), (x + w, y + 2 * h / 3), GY)]
    names = [['upstage left', 'upstage centre', 'upstage right'], ['stage left', 'centre', 'stage right'], ['downstage left', 'downstage centre', 'downstage right']]
    for r in range(3):
        for c in range(3): o.append(W(names[r][c], x + w * (c + 0.5) / 3, y + h * (r + 0.5) / 3 + 8, s=26, c=GR if r == 1 and c == 1 else GY, k='center'))
    return o + [W('audience', x + w / 2, y + h + 34, s=34, c=Y, k='center')]

def notes():
    a = board('The format of a play script', [
        B('A script is the written text of a play. It starts with the title and the name of the playwright. Next it lists the characters, then the setting. The play is divided into acts, and the acts into scenes.', head('Parts of a script'), steps(['title and playwright', 'characters', 'setting: time and place', 'acts and scenes'], 200, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Below is the layout. The character\'s name comes first, followed by a colon, then the words they say. Stage directions go in brackets, and tell actors how to move or speak. Each speaker starts a new line.', head('Dialogue and stage directions'), W('TITLE: The Borehole', 130, 215, s=40, c=Y), W('Act 1, Scene 1: a village well', 130, 275, s=34, c=GY), W('MAMA: (calling) Come, we must fetch water!', 130, 340, s=38, c=BL), W('OTIENO: (tired) It is too far, Mama.', 130, 400, s=38, c=GR), W('(MAMA picks up the jerrycan.)', 130, 460, s=34, c=OR), clear=True),
        B('The elements of a play also appear in the script: the theme, characters, plot, setting, conflict and language. A one act play has only one act and tells a short story. Stage directions describe the scenery and the actions.', head('Elements in the script'), steps(['theme, characters, plot', 'setting, conflict, resolution', 'language of the dialogue', 'one act = one main part'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    b = board('Creating a play', [
        B('First brainstorm in a group to find an idea for a short play that addresses a problem in society, such as bullying, drug abuse, littering, early marriage or cheating in exams. Choose the theme, the message you want the audience to take away.', head('Find the idea'), steps(['brainstorm in a group', 'choose a societal issue', 'decide the message (theme)'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Plan the plot with a beginning, a middle and an end. At the beginning introduce the characters and the setting. In the middle, show the conflict, the problem. At the end, show the resolution, and the lesson learned.', head('Plan the plot'), steps(['beginning: characters, setting', 'middle: conflict, the problem', 'end: resolution, the lesson'], 200, 240, dy=95, s=50, colors=[BL, OR, GR]), clear=True),
        B('Write the script. Give each character a name and a clear personality. Write the dialogue so that it sounds natural, and add stage directions. Be original and honest: write your own story and do not copy another play.', head('Write the script'), steps(['name each character', 'natural dialogue', 'stage directions in brackets', 'be original: no copying'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Choose props, costumes and music that match the story. Decorate the props so that they look real and attractive and help the audience believe the story. Use digital devices to find or play suitable music.', head('Props, costume and music'), steps(['props: objects actors use', 'costumes show the character', 'music sets the mood', 'decorate props so they look real'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    c = board('Acting a role', [
        B('Before rehearsal, warm up your voice and body. Vocal warm-ups include humming, tongue twisters and breathing exercises. Physical warm-ups include stretching, shaking out the arms and legs, and walking around the space.', head('Warm up'), W('VOICE', 330, 215, s=54, c=Y, k='center'), steps(['humming', 'tongue twisters', 'deep breathing'], 330, 290, dy=60, s=38, colors=[BL, GR, OR], k='center'), W('BODY', 950, 215, s=54, c=Y, k='center'), steps(['stretching', 'shake out arms and legs', 'walk around the space'], 950, 290, dy=60, s=36, colors=[BL, GR, OR], k='center'), clear=True),
        B('Rehearse your role. Use your voice with the right volume, clear words and the right feeling. Use your body: face the audience, gesture and move. Know where you stand on the stage, and use the props and costume.', head('Rehearse'), steps(['voice: loud, clear, feeling', 'body: posture, gesture, movement', 'space: know your place', 'props and costume'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('The stage is divided into areas. Upstage is the back, away from the audience, downstage is the front, close to the audience. Left and right are from the actor\'s point of view, as they face the audience.', head('The stage areas'), *stage(), W('actor faces the audience', 1000, 280, s=36, c=BL, k='center'), clear=True),
        B('A play feels believable when actors speak and move as their characters would, show real feeling, listen to each other, and stay in character even if something goes wrong. Believable acting, props and costumes help the audience enjoy the play.', head('Believable acting'), steps(['speak and move like the character', 'show real feeling', 'listen and react to others', 'stay in character'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('When you perform, speak so that everyone can hear, and do not turn your back to the audience. Afterwards, write your experiences in a journal: what went well, what to improve, and how you felt on stage.', head('Perform and reflect'), steps(['speak so all can hear', 'do not turn your back', 'write in your journal', 'what went well, what to improve'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Plays and society', [
        B('A play can show real problems of society and make people think. Seeing a problem acted out helps people understand it, feel for the people affected, and want to change. Plays raise awareness on issues like drugs, bullying and the environment.', head('Plays raise awareness'), steps(['show real problems', 'make people think and feel', 'inspire change'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Taking part in a play also builds confidence, teamwork, speaking skills and peace, because we work in harmony in rehearsal. It can help to find and grow talent in acting and other roles, from costume to music and stage management.', head('What we gain'), steps(['confidence and self-esteem', 'teamwork and peace', 'talents grow', 'many roles: acting, costume, music'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each part of a script to its purpose', [('Title', 'Names the play'), ('Stage direction', 'Tells actors what to do, in brackets'), ('Dialogue', 'The words characters say'), ('Scene', 'A smaller part of an act'), ('Playwright', 'The person who writes the play')]),
                   SORT('Is it dialogue or a stage direction?', [('d', 'Dialogue'), ('s', 'Stage direction')], [('MAMA: Come, we must fetch water!', 'd'), ('(MAMA picks up the jerrycan.)', 's'), ('OTIENO: It is too far, Mama.', 'd'), ('(OTIENO sighs and sits.)', 's')])],
            't2': [ORDER('Put the steps of creating a play in order', ['Brainstorm a societal issue', 'Plan the plot: beginning, middle, end', 'Write the script with dialogue and stage directions', 'Choose props, costumes and music', 'Rehearse and perform']),
                   SCEN('Whose script?', 'Your group is short of time and one member says: "Let us copy a play we found online." What should the group do?', ('Write their own original play, using their own ideas', 'Correct! Integrity means creating your own honest work.'), [('Copy it word for word', 'That is plagiarism.'), ('Give up the play', 'Writing an original play is possible with teamwork.')]),
                   ACT('Write a one act play', 'Create a short play that addresses a societal issue.', ['Brainstorm an issue and the message of your play.', 'Plan the beginning, middle and end.', 'Write a short script with names, dialogue and stage directions.', 'Choose and decorate at least two props.'], 'Use safe materials for props and costumes.')],
            't3': [SORT('Is it a vocal or a physical warm-up?', [('v', 'Vocal warm-up'), ('p', 'Physical warm-up')], [('Humming', 'v'), ('Tongue twisters', 'v'), ('Stretching', 'p'), ('Shaking out the arms and legs', 'p'), ('Deep breathing exercises', 'v')]),
                   MATCH('Match each stage area to its meaning', [('Upstage', 'The back of the stage, away from the audience'), ('Downstage', 'The front of the stage, close to the audience'), ('Stage left', 'The actor\'s left as they face the audience'), ('Stage right', 'The actor\'s right as they face the audience')]),
                   ACT('Rehearse and perform', 'Act a role in your play.', ['Do vocal and physical warm-ups.', 'Rehearse your lines with voice, body, movement and props.', 'Perform for an audience, speaking clearly and facing them.', 'Write in your journal what went well.'], 'Move carefully on the stage and keep it clear of trip hazards.')],
            't4': [SCEN('A play for change', 'Your school has a littering problem. How could a play help?', ('Show the effects of littering and a better way, so people understand and change', 'Correct! Plays make people think about issues and act.'), [('A play cannot change anything', 'Plays can raise awareness.'), ('Only a speech can help', 'Plays are another strong way to inform and inspire.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What is the format of a play script?', TB(['Part', 'What it contains'], ['Title and playwright', 'Name of the play and who wrote it'], ['Characters', 'List of the people or animals in the play'], ['Setting', 'Time and place'], ['Acts and scenes', 'Parts of the play'], ['Dialogue', 'Name: words spoken'], ['Stage directions', 'Instructions in brackets for actors']))]
    EX['t1'] = [('Name four parts of a play script. (4 marks)', 'Title, characters, setting, dialogue, stage directions, acts and scenes (any four).')]
    RV['t2'] = [Q('How do we create a one act play, and why decorate props?', OL('Brainstorm an idea about a <b>societal issue</b>.', 'Plan the <b>plot</b>: beginning, conflict, resolution.', 'Write the <b>script</b> with dialogue and stage directions.', 'Choose <b>props, costumes and music</b>.'), UL('<b>Decorating props</b> makes them look real and attractive, so the performance is more <b>believable and enjoyable</b>.', 'Be <b>original</b>: do not copy another play.'), kiq=True)]
    EX['t2'] = [('Give two reasons for decorating props. (2 marks)', 'To make them look real; to help the audience believe the story.')]
    RV['t3'] = [Q('How can a play performance be made believable to the audience?', UL('Warm up the <b>voice</b> and <b>body</b> before rehearsal.', 'Use <b>voice</b> (volume, clarity, feeling), <b>body</b>, <b>movement</b> and <b>space</b>.', 'Use suitable <b>props, costume and music</b>.', 'Stay in <b>character</b> and listen to other actors.', 'Record experiences in a <b>journal</b>.'), kiq=True)]
    EX['t3'] = [('State two ways of making a play believable. (2 marks)', 'Stay in character; use suitable props and costumes.')]
    RV['t4'] = [Q('How is a play a channel for addressing societal issues?', UL('It shows real <b>problems</b> such as drugs, bullying or littering.', 'It helps people <b>understand</b>, feel and <b>change</b>.', 'It builds <b>confidence, teamwork and peace</b> in those who take part.'))]
    EX['t4'] = [('Name one societal issue a play can address. (1 mark)', 'Bullying (or drug abuse, littering).')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The person who writes a play is the:', 'Playwright', ['Director', 'Actor', 'Audience']), mcq(T[0], 'Instructions for actors in brackets are:', 'Stage directions', ['Dialogue', 'Titles', 'Props']), mcq(T[0], 'The words characters say are the:', 'Dialogue', ['Scene', 'Setting', 'Act']), tf(T[0], 'A one act play has one main act.', True)]
    Q_['t2'] = [mcq(T[1], 'A good first step in creating a play is to:', 'Brainstorm an idea', ['Perform it', 'Sell tickets', 'Paint the stage']), mcq(T[1], 'Objects actors use are:', 'Props', ['Costumes', 'Scenes', 'Acts']), mcq(T[1], 'A play should be:', 'Original', ['Copied', 'Silent', 'Without a plot']), tf(T[1], 'Decorating props can make them look real.', True)]
    Q_['t3'] = [mcq(T[2], 'Before rehearsal we should:', 'Warm up voice and body', ['Skip warm-ups', 'Shout the whole time', 'Leave the stage']), mcq(T[2], 'Upstage is:', 'The back of the stage', ['The front', 'Behind the curtain', 'The audience']), mcq(T[2], 'Humming is a:', 'Vocal warm-up', ['Physical warm-up', 'Prop', 'Costume']), tf(T[2], 'We should face the audience and speak clearly.', True)]
    Q_['t4'] = [mcq(T[3], 'A play can help to:', 'Raise awareness on societal issues', ['Hide problems', 'Stop all communication', 'Replace schools']), tf(T[3], 'Taking part in a play can build confidence.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The written text of a play', 'script'), ('The person who writes a play', 'playwright'), ('Objects actors use', 'props'), ('Practising before the show', 'rehearsal'), ('The words characters say', 'dialogue')], hero='zuri')
