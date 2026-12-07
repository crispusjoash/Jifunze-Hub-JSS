"""Attach the silent Identifying Integers pilot to its existing notes cards.

The original notes, questions and working remain intact as the fallback.
Imported by build-math8.py; run directly to update the current module only.
"""
import html
import json
import re
from pathlib import Path


def beat(title, caption, visual, label='Watch and learn'):
    return dict(title=title, caption=caption, visual=visual, label=label)


def tiles(items, **kwargs):
    return dict(kind='tiles', items=items, **kwargs)


def plain(value):
    value = value.replace('<i>Question</i>', '')
    value = re.sub(r'</(?:span|div|p|li)>', ' ', value)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', value))).strip()


def attach(module):
    pages = module['topics'][0]['items'][1]['pages']
    if len(pages) != 7 or any('work' not in page for page in pages[1:]):
        raise ValueError('Identifying Integers pilot expects a concept card and six worked examples')
    integers = ['−3', '−2', '−1', '0', '1', '2', '3']
    pages[0]['story'] = {'beats': [
        beat('Whole numbers, real life', 'Integers are whole numbers. They can be positive, negative or zero.', tiles(integers), 'The idea'),
        beat('Positive integers', 'The positive integers 1, 2, 3, … are also called natural numbers.', tiles(integers, focus=['1', '2', '3']), 'The idea'),
        beat('Negative integers', 'Negative integers are whole numbers below zero. The minus sign tells us which side of zero they belong to.', tiles(integers, focus=['−3', '−2', '−1']), 'The idea'),
        beat('Zero is an integer', 'Zero is neither positive nor negative. It is our starting point for comparing changes.', tiles(integers, focus=['0']), 'The idea'),
        beat('Start at ground level', 'Imagine a lift at the ground floor. We call this floor 0.', {'kind': 'building', 'value': 0}, 'Floors'),
        beat('Three floors up', 'From ground level, go up three floors. Up is positive: the lift reaches floor +3.', {'kind': 'building', 'value': 3}, 'Floors'),
        beat('Back to the starting point', 'Return to ground level. We will use the same starting point to describe a basement.', {'kind': 'building', 'value': 0}, 'Floors'),
        beat('Two floors below ground', 'From ground level, go down two floors. Below ground is negative: this is floor −2.', {'kind': 'building', 'value': -2}, 'Floors'),
        beat('A profit is positive', 'A profit of 500 shillings is written as +500. The plus sign describes a gain.', {'kind': 'money', 'value': 500, 'label': 'Profit: money gained'}, 'Money'),
        beat('A loss is negative', 'A loss of 200 shillings is written as −200. Debts and losses are described using negative integers.', {'kind': 'money', 'value': -200, 'label': 'Loss: money lost'}, 'Money'),
        beat('Below zero', 'A temperature of 5 degrees below zero is −5°C. Watch the thermometer move below 0°C.', {'kind': 'temperature', 'value': -5}, 'Temperature'),
        beat('Above sea level', 'A height of 40 metres above sea level is +40 m. Sea level is the starting point, 0.', {'kind': 'sea', 'above': 40, 'below': -30, 'focus': 'above'}, 'Height and depth'),
        beat('Below sea level', 'A depth of 30 metres below sea level is −30 m. The minus sign describes a position below the starting level.', {'kind': 'sea', 'above': 40, 'below': -30, 'focus': 'below'}, 'Height and depth'),
        beat('Remember the three groups', 'Integers are positive whole numbers, negative whole numbers and zero. Use Next to explore the worked examples.', tiles(integers), 'Remember'),
    ]}

    choices = [dict(label=str(n), integer=True) for n in ['7', '−3', '0', '−12']]
    choices += [dict(label='0.5', integer=False), dict(label='2½', integer=False)]
    visuals = [
        [dict(kind='money', value=-250, label='A loss of KSh 250'), dict(kind='sea', above=15), dict(kind='temperature', value=-6)],
        [tiles(choices), tiles(choices, focus=['7'], reveal=True), tiles(choices, focus=['−3', '0', '−12'], reveal=True), tiles(choices, focus=['0.5', '2½'], reveal=True)],
        [dict(kind='building', value=5), dict(kind='building', value=-3), dict(kind='building', value=-3), dict(kind='building', value=-3)],
        [dict(kind='money', value=500, label='Starting balance · bill: KSh 750'), dict(kind='money', value=-250, label='Balance after paying the bill'), dict(kind='money', value=-250, label='KSh 250 owed')],
        [dict(kind='sea', above=1850, below=-12, focus='above'), dict(kind='sea', above=1850, below=-12, focus='below'), dict(kind='sea', above=1850, below=-12), tiles(['−12', '0', '1 850'])],
        [dict(kind='temperature', value=-4), dict(kind='temperature', value=5), dict(kind='temperature', value=-2)],
    ]
    headings = [
        ['A loss', 'Above sea level', 'Below zero'],
        ['Look for whole numbers', 'A positive whole number', 'Negative integers and zero', 'Numbers with parts'],
        ['Up five floors', 'Down eight floors', 'Combine the moves', 'The third basement'],
        ['Compare the amounts', 'Subtract the bill', 'A negative balance'],
        ['Nakuru: above sea level', 'Diani: below sea level', 'Sea level is zero', 'Smallest to largest'],
        ['At 6 am', 'By noon', 'In the evening'],
    ]
    endings = [tiles(['−250', '+15', '−6']), tiles(choices, reveal=True), dict(kind='building', value=-3),
               dict(kind='money', value=-250, label='Final balance · KSh 250 owed'), tiles(['−12', '0', '1 850']), tiles(['−4°C', '+5°C', '−2°C'])]
    beginnings = [dict(kind='overview'), tiles(choices), dict(kind='building', value=0),
                  dict(kind='money', value=500, label='Starting balance'), dict(kind='sea', above=1850, below=-12), dict(kind='temperature', value=-4)]
    for index, page in enumerate(pages[1:]):
        work = page['work']
        question = plain(page['steps'][0]['t'].split('<p class="wk-go">')[0])
        scenes = [beat('Let us work it out', question, beginnings[index], 'Your question')]
        if len(work['steps']) != len(visuals[index]):
            raise ValueError('Worked-example steps changed; review the scene mapping')
        for step, (working, visual, heading) in enumerate(zip(work['steps'], visuals[index], headings[index]), 1):
            caption = plain(working['line']).rstrip('.') + '. ' + plain(working.get('why', ''))
            scenes.append(beat(heading, caption.strip(), visual, f'Step {step}'))
        scenes.append(beat('The answer', plain(work['answer']) + '. Read it again, replay, or use Next to continue.', endings[index], 'Answer'))
        page['story'] = {'beats': scenes}
    return module


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1] / 'content/grade8/mathematics/1-1-integers.json'
    module = attach(json.loads(path.read_text(encoding='utf-8')))
    path.write_text(json.dumps(module, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('Attached silent scenes to all seven Identifying Integers notes cards')
