"""Grade 9 Creative Arts and Sports 1.1 Careers in Creative Arts and Sports (KICD design: 4 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '1-1', 'Careers in Creative Arts and Sports'
KIQ = ['What are the career opportunities related to Creative Arts and Sports?']
OUT = [('a', 'Identify careers in Creative Arts and Sports'), ('b', 'Illustrate entrepreneurial opportunities in Creative Arts and Sports'), ('c', 'Appreciate careers in Creative Arts and Sports')]
GLOSS = [('Career', 'The work a person trains for and does for a living over many years.'), ('Entrepreneur', 'A person who starts a business, takes the risks and earns a profit from it.'), ('Visual Arts', 'Art we look at, such as drawing, painting, sculpture, photography and design.'),
         ('Theatre', 'Performing stories live to an audience through acting, voice, movement, costume and set.'), ('Talent', 'A natural gift that can grow with practice.'), ('Physical Education', 'Learning to look after the body through movement, games and sport.')]

def two(title, left, litems, right, ritems, lc=BL, rc=PK):
    return [head(title), W(left, 330, 200, s=50, c=Y, k='center'), steps(litems, 330, 280, dy=70, s=36, colors=[lc, GR, OR], k='center'), W(right, 950, 200, s=50, c=Y, k='center'), steps(ritems, 950, 280, dy=70, s=36, colors=[rc, GR, OR], k='center')]

def notes():
    a = board('Careers in Creative Arts and Sports', [
        B('Creative Arts and Sports has four big areas: Visual Arts, Music, Theatre, and Physical Education and Sports. Each area has many careers, so a person can turn a talent into a job.', head('Four areas'), *HUB('Creative Arts and Sports', ['Visual Arts', 'Music', 'Theatre', 'PE and Sports'], size=42, cs=46), clear=True),
        B('Visual Arts careers include painter, sculptor, potter, graphic designer, photographer and fashion designer. These people make things we can look at and use.', head('Visual Arts'), steps(['painter, sculptor, potter', 'graphic designer', 'photographer', 'fashion designer'], 300, 230, dy=78, s=54, colors=[BL, GR, OR, PK]), clear=True),
        B('Music careers include singer, instrumentalist, composer, music teacher, sound engineer and DJ. Theatre careers include actor, playwright, director, stage manager and costume designer.', *two('Music and Theatre', 'MUSIC', ['singer, instrumentalist', 'composer, music teacher', 'sound engineer, DJ'], 'THEATRE', ['actor, playwright', 'director, stage manager', 'costume designer']), clear=True),
        B('Physical Education and Sports careers include athlete, coach, referee, physiotherapist, fitness trainer and sports journalist. Some people work on the field, others work behind the scenes.', head('PE and Sports'), steps(['athlete, coach, referee', 'physiotherapist', 'fitness trainer', 'sports journalist'], 300, 230, dy=78, s=54, colors=[BL, GR, OR, PK]), clear=True),
    ])
    b = board('Entrepreneurial opportunities', [
        B('An entrepreneur starts a business from an idea, takes the risk, and earns a profit. Creative Arts and Sports are full of business ideas. First find a need, then plan, make or offer the service, market it, and keep records.', head('Be an entrepreneur'), steps(['find a need', 'plan the business', 'make or offer it', 'market and sell', 'keep records, make profit'], 260, 215, dy=66, s=50, colors=[Y, BL, GR, OR, PK]), clear=True),
        B('Visual Arts: sell paintings and crafts, design logos and posters, offer photography for events. Music: teach lessons, record songs, hire out instruments and sound, play at events.', *two('Visual Arts and Music', 'Visual Arts', ['sell paintings, crafts', 'logos and posters', 'event photography'], 'Music', ['teach lessons', 'record songs', 'hire out sound']), clear=True),
        B('Theatre: stage shows, costume hire, master of ceremonies at events. Sports: a coaching academy, a fitness club, a sports shop, or making kit. All of these earn an income.', *two('Theatre and Sports', 'Theatre', ['stage shows', 'costume hire', 'master of ceremonies'], 'Sports', ['coaching academy', 'fitness club', 'sports shop, kit']), clear=True),
    ])
    c = board('Appreciating careers', [
        B('To choose a career, first know yourself: what you are good at and what you enjoy. Acknowledge your own talents and the talents of others, because every career in Creative Arts and Sports is valuable.', head('Know your talents'), steps(['what am I good at?', 'what do I enjoy?', 'what do others say?'], 260, 240, dy=100, s=54, colors=[BL, GR, OR]), clear=True),
        B('Explore careers by visiting a theatre, a recording studio, a gallery or a stadium, or by watching videos. Talk to people who do the work. Then make a decision, using your life skills, about a career that interests you.', head('Explore and decide'), steps(['visit studios, theatres, galleries', 'watch videos, read about careers', 'talk to people in the career', 'decide and plan'], 200, 215, dy=76, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [SORT('Which area of Creative Arts and Sports does each career belong to?', [('v', 'Visual Arts'), ('m', 'Music'), ('t', 'Theatre'), ('p', 'PE and Sports')], [('Painter', 'v'), ('Graphic designer', 'v'), ('Composer', 'm'), ('Sound engineer', 'm'), ('Playwright', 't'), ('Costume designer', 't'), ('Referee', 'p'), ('Physiotherapist', 'p')]),
                  MATCH('Match each career to what the person does', [('Photographer', 'Takes pictures for people and events'), ('Coach', 'Trains athletes and teams'), ('Director', 'Guides actors and the performance'), ('Music teacher', 'Teaches others to sing and play')])],
            't2': [ORDER('Put the steps of starting a creative business in order', ['Find a need or idea', 'Plan the business', 'Make the product or offer the service', 'Market and sell', 'Keep records and review profit']),
                   SCEN('The talented painter', 'Wanjiru paints beautifully. Her neighbours like her paintings. What could she do to earn an income from her talent?', ('Sell her paintings and offer to paint signs and murals', 'Correct! She turns her talent into a small business.'), [('Hide the paintings so nobody copies them', 'Keeping the work hidden earns nothing.'), ('Stop painting and look for any other job', 'She can earn from the talent she already has.')]),
                   ACT('Business idea', 'Think of a business in Creative Arts and Sports.', ['Name the area (Visual Arts, Music, Theatre or Sports).', 'Describe the product or service and who would buy it.', 'List the materials you would need.', 'Share your idea with a partner and give each other feedback.'])],
            't3': [SCEN('Choosing a career', 'Otieno loves football and is good at explaining the game. Which career could suit him?', ('Sports journalist, coach or referee, after finding out more', 'Correct! He matches his talent and interest to careers and learns more.'), [('None, because only the best players get careers', 'Many careers surround sports, not just playing.'), ('He should copy what his friend chooses', 'A good choice is based on your own talents and interests.')]),
                   ACT('My talents', 'Acknowledge your own and others talents.', ['Write three things you are good at and enjoy.', 'Ask a friend what talents they see in you.', 'Pick one career in Creative Arts and Sports that interests you and say why.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the careers in Creative Arts and Sports?', TB(['Area', 'Careers'], ['Visual Arts', 'painter, sculptor, potter, graphic designer, photographer, fashion designer'], ['Music', 'singer, instrumentalist, composer, music teacher, sound engineer, DJ'], ['Theatre', 'actor, playwright, director, stage manager, costume designer'], ['PE and Sports', 'athlete, coach, referee, physiotherapist, fitness trainer, sports journalist']), kiq=True)]
    EX['t1'] = [('Name four areas in which a person can have a career in Creative Arts and Sports, with one career in each. (4 marks)', 'Visual Arts: painter; Music: composer; Theatre: actor; PE and Sports: coach.')]
    RV['t2'] = [Q('What entrepreneurial opportunities are there in Creative Arts and Sports?', DIA('flow', 'Starting a creative business', steps=['Find a need or an idea', 'Plan the business', 'Make the product or offer the service', 'Market and sell', 'Keep records and make a profit'], col='g'), UL('<b>Visual Arts:</b> sell paintings and crafts, design logos, event photography.', '<b>Music:</b> teach lessons, record songs, hire out sound.', '<b>Theatre:</b> stage shows, costume hire, master of ceremonies.', '<b>Sports:</b> coaching academy, fitness club, sports shop, making kit.'))]
    EX['t2'] = [('Describe one business a learner could start from a talent in Creative Arts and Sports. (3 marks)', 'For example selling paintings: find buyers, set a price and keep records.')]
    RV['t3'] = [Q('Why should we appreciate careers in Creative Arts and Sports?', UL('They give people a way to earn a living from their <b>talents</b>.', 'Knowing your talents and interests helps you <b>decide</b> on a career.', 'Visiting studios, theatres and stadiums, and talking to people at work, helps us <b>explore</b> careers.', 'Every career is valuable, so we should <b>respect</b> our own and others talents.'), kiq=True)]
    EX['t3'] = [('Give two ways a learner can find out about a career of interest. (2 marks)', 'Visiting a studio or theatre; talking to a person who does the work; watching videos.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Which is a career in Visual Arts?', 'Graphic designer', ['Referee', 'Composer', 'Stage manager']), mcq(T[0], 'A physiotherapist works in:', 'PE and Sports', ['Music', 'Theatre', 'Visual Arts']), mcq(T[0], 'A playwright writes:', 'Plays', ['Songs only', 'Rules of games', 'Logos']), mcq(T[0], 'Which area does a sound engineer belong to?', 'Music', ['Theatre', 'Visual Arts', 'PE and Sports']), tf(T[0], 'There are careers in Creative Arts and Sports besides performing.', True)]
    Q_['t2'] = [mcq(T[1], 'An entrepreneur is a person who:', 'Starts a business and takes the risk', ['Works only for others', 'Never earns money', 'Only watches sports']), mcq(T[1], 'Which is an entrepreneurial idea in music?', 'Teaching music lessons', ['Refereeing a match', 'Painting a wall only', 'Reading a script']), mcq(T[1], 'What should come first when starting a business?', 'Find a need or idea', ['Spend all the money', 'Sell the goods', 'Close the business']), tf(T[1], 'Keeping records is part of running a business.', True)]
    Q_['t3'] = [mcq(T[2], 'To choose a career we should first:', 'Know our talents and interests', ['Copy a friend', 'Choose the highest paid', 'Avoid asking questions']), mcq(T[2], 'A good way to explore careers is to:', 'Visit places and talk to people at work', ['Ignore them', 'Guess', 'Wait for others to decide']), tf(T[2], 'We should respect the talents of others.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Work a person trains for', 'career'), ('A person who starts a business', 'entrepreneur'), ('Art we can look at', 'visual'), ('A natural gift', 'talent')], hero='zuri')
