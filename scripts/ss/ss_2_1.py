"""Grade 9 Social Studies 2.1 Community Service-Learning Project (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '2-1', 'Community Service-Learning Project'
KIQ = ['What does one consider while implementing a project?', 'Why is reflection important in a project?']
OUT = [('a', 'Identify a problem in the community'), ('b', 'Design a solution to the identified problem'), ('c', 'Plan to solve the identified problem in the community'), ('d', 'Implement the plan to solve the problem'), ('e', 'Write a report on the concluded project'), ('f', 'Appreciate teamwork in addressing community problems')]
GLOSS = [('Community service-learning', 'Learning by doing a project that helps solve a real problem in the community.'), ('Problem statement', 'A short description of the problem the project will address.'), ('Solution', 'A way of solving a problem.'), ('Implementation', 'Carrying out the plan.'), ('Reflection', 'Thinking back on what you did, what you learned and how to improve.'),
         ('Stakeholder', 'A person or group who is affected by or helps with the project.'), ('Resources', 'The people, money, materials and time needed for a project.'), ('Report', 'A written account of what was done and what was achieved.')]

def flow(steps_, x0=100, y=300, w=170, gap=30, c=BL):
    o = []
    for i, t in enumerate(steps_):
        x = x0 + i * (w + gap); o += [BX(x, y - 50, w, 100, [BL, GR, OR, PK, Y, BL][i % 6]), W(t, x + w / 2, y + 8, s=28, c=WH, k='center')]
        if i: o.append(AR((x - gap + 2, y), (x - 2, y), Y))
    return o

def notes():
    a = board('Finding a problem', [
        B('Community service-learning means learning by doing a project that solves a real problem in the community. First we must find a problem. Look around your class, school or community for problems, gaps or opportunities that need attention.', head('Look around'), steps(['class, school, community', 'problems, gaps, opportunities', 'issues that matter today'], 160, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Examples of problems: littering, a dry or dirty water point, drug abuse, bullying, poor hygiene, lack of trees, or children out of school. Talk to people, observe and take notes. Choose one problem that your group can really help to solve.', head('Examples'), steps(['littering and dirty surroundings', 'water and hygiene problems', 'bullying, drug abuse', 'lack of trees; children out of school'], 160, 225, dy=80, s=46, colors=[GR, BL, RD, OR]), clear=True),
        B('Write a problem statement: a short description of the problem. It tells what the problem is, where it is, who it affects and why it matters. Give the project a clear title. For example: "Keeping our school compound clean".', head('Problem statement'), steps(['what is the problem?', 'where is it, who is affected?', 'why does it matter?', 'give the project a title'], 160, 225, dy=80, s=46, colors=[Y, BL, OR, GR]), clear=True),
    ])
    b = board('Designing a solution', [
        B('Now search for and discuss possible solutions with your group. List several ideas, and check each one: Is it safe? Can we do it with the time, money and skills we have? Will it solve the real cause of the problem? Choose the best one.', head('Choose the best solution'), steps(['list possible solutions', 'is it safe?', 'can we do it with our resources?', 'does it solve the cause?'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Write down the solution you have chosen, with the goal of the project and what will change when it is done. Involve people who are affected, and those who can help, such as teachers, parents, local leaders and community groups. They are your stakeholders.', head('Write it down'), steps(['state the goal of the project', 'say what will change', 'involve stakeholders', 'teachers, parents, local leaders'], 160, 225, dy=80, s=46, colors=[Y, GR, BL, OR]), clear=True),
    ])
    c = board('Planning the project', [
        B('A plan says what will be done, by whom, when, and with what resources. Write the activities in order, give each person a role, set dates, and list the materials and money needed. Plan for safety, and for what to do if something goes wrong.', head('A project plan'), TBL([['activity', 'who', 'when', 'resources'], ['visit the site', 'Amina, Otieno', 'week 1', 'notebook'], ['collect materials', 'whole group', 'week 2', 'gloves, bags'], ['do the work', 'whole group', 'week 3', 'tools'], ['report', 'secretary', 'week 4', 'paper']], 110, 175, 290, 58, s=28, cws=[330, 330, 220, 280]), clear=True),
        B('Remember to consider the people and the environment. Ask permission from the right people, use resources wisely, protect the environment, and keep the budget honest. A good plan makes the work smooth and shared fairly.', head('Things to consider'), steps(['ask permission', 'use resources wisely', 'protect the environment', 'be honest with money and time'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Implementing the plan', [
        B('Carry out the plan prudently, which means carefully and wisely. Follow the plan, keep to the dates, and keep safe by wearing gloves and using tools properly. Work with your team and your stakeholders, and keep a record of what you do each day.', head('Do the work'), steps(['follow the plan and the dates', 'be careful and safe', 'work as a team', 'keep a record each day'], 160, 225, dy=80, s=46, colors=[GR, RD, BL, Y]), clear=True),
        B('Problems will arise. Meet to talk about them, think of solutions, and change the plan if needed. Be patient and respectful with one another, and keep going. Take photographs or notes to show what was achieved.', head('When problems arise'), steps(['meet and discuss the problem', 'think of solutions', 'change the plan if needed', 'keep notes and photographs'], 160, 225, dy=80, s=46, colors=[OR, BL, GR, Y]), clear=True),
    ])
    e = board('Writing the report', [
        B('When the project ends, write a report to the CSL teacher. A report has a title, the names of the group, the problem statement, the solution, what was done, the results, the challenges faced, and the lessons learned. Write it in clear, simple, honest language.', head('Parts of a report'), steps(['title and group names', 'problem and solution', 'what was done and the results', 'challenges and lessons learned'], 160, 225, dy=80, s=46, colors=[Y, BL, GR, OR]), clear=True),
        B('Now reflect on the whole project. Think about what you learned, what went well, what was hard, and what you would do differently. Reflection helps us to improve, and to apply what we learned to the next project. Include it in your report.', head('Reflection'), steps(['what did we learn?', 'what went well?', 'what was hard?', 'what would we change?'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, PK]), clear=True),
    ])
    f = board('Teamwork', [
        B('Teamwork makes projects succeed. Each member has a role, and the team shares the work, listens to everyone, and respects different ideas. Together a team can do more than one person alone, and everyone learns from each other.', head('Why teamwork?'), steps(['everyone has a role', 'share the work', 'listen and respect ideas', 'more done, more learned'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Solving community problems builds responsibility, citizenship and care for others. Appreciate your team, thank those who helped, and celebrate the results together. The community becomes better when young people serve it.', head('Serve the community'), steps(['responsibility and citizenship', 'care for others', 'thank those who helped', 'celebrate together'], 160, 225, dy=80, s=48, colors=[GR, BL, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e], 't6': [f]}

def practice():
    return {'t1': [SORT('Could it be a good problem for a school project?', [('y', 'Good project problem'), ('n', 'Not suitable')], [('Litter in the school compound', 'y'), ('A dirty water point near the school', 'y'), ('Bullying in the playground', 'y'), ('The price of oil in another country', 'n'), ('Something nobody can change safely', 'n')]),
                   ACT('Problem statement', 'Identify a problem and write a problem statement.', ['Walk around your school or community and list three problems.', 'Choose one that your group can help to solve.', 'Write what the problem is, where it is, who it affects and why it matters.', 'Give your project a title.'])],
            't2': [ORDER('Put the steps of choosing a solution in order', ['List possible solutions', 'Check if each is safe', 'Check if we have the resources', 'Choose the best solution', 'Write it down with the goal']),
                   SORT('Is the person a stakeholder?', [('y', 'Stakeholder'), ('n', 'Not a stakeholder')], [('A teacher who helps', 'y'), ('A parent whose child is affected', 'y'), ('A local leader', 'y'), ('A stranger who is not involved at all', 'n')])],
            't3': [ORDER('Put the parts of a project plan in order', ['Write the activities', 'Give each person a role', 'Set the dates', 'List the resources needed', 'Plan for safety and problems']),
                   ACT('Project plan', 'Plan to solve your problem.', ['List the activities in order.', 'Say who does each activity and when.', 'List the materials, money and time needed.', 'Share your plan with your teacher.'])],
            't4': [SCEN('Behind schedule', 'Halfway through a project, your group is behind schedule because two members are absent. What should you do?', ('Meet, discuss, share the work again and adjust the plan', 'Correct! Teams solve problems together.'), [('Give up the project', 'You can adjust the plan.'), ('Blame the absent members', 'Blaming does not solve the problem.')])],
            't5': [MATCH('Match each part of a report to what it contains', [('Problem statement', 'What the problem was'), ('Solution', 'What the group chose to do'), ('Results', 'What was achieved'), ('Reflection', 'What was learned and what to improve')])],
            't6': [ACT('Thank the team', 'Show appreciation for teamwork.', ['Write one thing each team member did well.', 'Thank the people who helped from outside your group.', 'Say how you would work together better next time.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do we identify a problem in the community, and what does one consider when implementing a project?', UL('Look at your <b>class, school or community</b> for problems, gaps or opportunities.', 'Choose a problem your group can really help to solve.', 'Write a <b>problem statement</b> and a project title.'), kiq=True)]
    EX['t1'] = [('Give three examples of community problems a school project can address. (3 marks)', 'Littering, a dirty water point, bullying.')]
    RV['t2'] = [Q('How do we design a solution to the problem?', OL('List possible solutions.', 'Check each: safe, possible with our resources, solves the cause.', 'Choose the best one and write down the <b>goal</b>.', 'Involve <b>stakeholders</b>.'))]
    EX['t2'] = [('State two things to check when choosing a solution. (2 marks)', 'It is safe; we have the resources.')]
    RV['t3'] = [Q('How do we plan to solve the problem?', TB(['Plan part', 'Content'], ['Activities', 'What will be done, in order'], ['People', 'Who does each task'], ['Time', 'When each task is done'], ['Resources', 'Materials, money, tools'], ['Safety', 'What to do if problems arise']))]
    EX['t3'] = [('Name four things a project plan includes. (4 marks)', 'Activities, people, dates, resources.')]
    RV['t4'] = [Q('How do we implement the plan?', UL('Follow the plan and dates; be <b>safe and careful</b>.', 'Work as a <b>team</b> and keep daily <b>records</b>.', 'When problems arise, <b>discuss and adjust</b> the plan.'))]
    EX['t4'] = [('Give two tips for implementing a project. (2 marks)', 'Follow the plan; keep records.')]
    RV['t5'] = [Q('How do we write a report, and why is reflection important?', UL('A report has the <b>title, group, problem, solution, what was done, results, challenges and lessons learned</b>.', '<b>Reflection</b> means thinking about what we learned, what went well and what to change.', 'Reflection helps us <b>improve</b> in the next project.'), kiq=True)]
    EX['t5'] = [('Explain why reflection is important. (2 marks)', 'It helps us learn from the project and improve next time.')]
    RV['t6'] = [Q('Why is teamwork important in addressing community problems?', UL('Members <b>share the work</b> and ideas.', 'More is achieved together, and everyone <b>learns</b>.', 'It builds <b>responsibility, citizenship and care</b> for others.'))]
    EX['t6'] = [('State two benefits of teamwork. (2 marks)', 'The work is shared; more is achieved.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Community service-learning means:', 'Learning by solving a real problem', ['Learning only from books', 'Watching TV', 'Selling goods']), mcq(T[0], 'A problem statement describes:', 'The problem the project will address', ['The final results', 'The price', 'The teacher']), mcq(T[0], 'Which is a community problem?', 'Litter in the compound', ['A holiday', 'A nice garden', 'A trophy']), tf(T[0], 'A project needs a clear title.', True)]
    Q_['t2'] = [mcq(T[1], 'A stakeholder is:', 'A person affected by or helping with the project', ['Only the teacher', 'A tool', 'A building']), mcq(T[1], 'The best solution is one that is:', 'Safe and possible with our resources', ['The most expensive', 'The easiest to ignore', 'Dangerous']), tf(T[1], 'We should check whether a solution solves the real cause.', True)]
    Q_['t3'] = [mcq(T[2], 'A project plan says:', 'What, who, when and with what', ['Only the name', 'Only the cost', 'Nothing']), mcq(T[2], 'Resources include:', 'People, money, materials and time', ['Only money', 'Only tools', 'Only time']), tf(T[2], 'Ask for permission from the right people.', True)]
    Q_['t4'] = [mcq(T[3], 'Implementing prudently means:', 'Carefully and wisely', ['Carelessly', 'Secretly', 'Slowly for no reason']), mcq(T[3], 'During the project we keep:', 'A record', ['No notes', 'Secrets', 'Rubbish']), tf(T[3], 'We adjust the plan when problems arise.', True)]
    Q_['t5'] = [mcq(T[4], 'A report is written to:', 'Account for what was done', ['Hide results', 'Entertain', 'Pay fees']), mcq(T[4], 'Reflection is:', 'Thinking back on what we learned', ['Forgetting the project', 'Blaming others', 'Selling goods']), tf(T[4], 'A report should be honest.', True)]
    Q_['t6'] = [mcq(T[5], 'Teamwork means:', 'Working together and sharing the work', ['Working alone', 'Blaming', 'Competing against teammates']), tf(T[5], 'We should thank those who helped.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Learning by solving a community problem', 'service-learning'), ('A short description of the problem', 'problem statement'), ('Thinking back on what we learned', 'reflection'), ('A person affected by or helping with a project', 'stakeholder')], hero='amani')
