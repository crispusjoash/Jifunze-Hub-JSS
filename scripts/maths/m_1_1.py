"""Grade 9 Mathematics 1.1 Integers (KICD design: 5 lessons).  Board lessons, Try it, Revision notes, Quick questions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathboard import *
from revision import Q, P, UL, OL, TB, BOX, DIA
from mathmod import add_worked, cards

ID, TITLE = '1-1', 'Integers'
KIQ = ['How do we carry out operations of integers in real life situations?', 'How do we apply integers in daily activities?']
OUT = [('a', 'Perform basic operations on integers in different situations'), ('b', 'Work out combined operations on integers in different situations'), ('c', 'Apply integers to real life situations'),
       ('d', 'Use IT or other resources to learn more on integers'), ('e', 'Appreciate use of integers in real life situations')]
GLOSS = [('Integer', 'A whole number that can be positive, negative or zero, such as −3, 0 and 5.'), ('Positive integer', 'An integer greater than zero. It is found to the right of zero on a number line.'),
         ('Negative integer', 'An integer less than zero. It is found to the left of zero on a number line.'), ('Opposite', 'Two integers the same distance from zero on opposite sides, such as 4 and −4.'),
         ('Number line', 'A straight line on which numbers are placed in order, used to show and work out operations.'), ('Absolute value', 'The distance of a number from zero. Both 4 and −4 have an absolute value of 4.'),
         ('BODMAS', 'The order for combined operations: Brackets, Orders (powers), Division, Multiplication, Addition, Subtraction.'), ('Sign', 'The + or − that shows whether an integer is positive or negative.')]

def line_nl(start, end, text, say, mn=-6, mx=6, up=False, c=None, label='start', eq=None, ls=26, step=1, lab=1):
    c = c or (GR if end > start else BL)
    return B(say, NL(mn, mx, marks=[{'v': start, 'c': OR, 't': label}], hops=[{'a': start, 'b': end, 'c': c, 't': text, 'dn': end < start}], ls=ls, step=step, label=lab), W(eq, 640, 480, s=64, c=Y, k='center') if eq else None, clear=True)

def notes():
    # ------------------------------------------------ a) basic operations
    meet = board('Meet the integers', [
        B('<b>Integers</b> are all the whole numbers: the positive numbers, the negative numbers, and zero.', head('Integers'), W('…, −3, −2, −1, 0, 1, 2, 3, …', 640, 280, s=66, k='center'), clear=True),
        B('Look at this number line. <b>Zero</b> is in the middle. It is neither positive nor negative.', NL(-6, 6, marks=[{'v': 0, 'c': Y, 't': 'zero', 'up': 40}]), clear=True),
        B('Numbers to the <b>left</b> of zero are <b>negative</b>. Numbers to the <b>right</b> of zero are <b>positive</b>.', W('negative numbers', 300, 190, s=44, c=BL), AR((300, 210), (300, 260), BL), W('positive numbers', 980, 190, s=44, c=GR, k='center'), AR((980, 210), (980, 260), GR)),
        B('Numbers the same distance from zero, on opposite sides, are called <b>opposites</b>. Four and negative four are opposites.',
          NL(-6, 6, marks=[{'v': -4, 'c': BL, 't': '−4'}, {'v': 4, 'c': GR, 't': '4'}], hops=[{'a': -4, 'b': 0, 'c': BL, 't': '4 steps'}, {'a': 4, 'b': 0, 'c': GR, 't': '4 steps', 'dn': True}]), W('−4 and 4 are opposites', 640, 490, s=54, c=Y, k='center'), clear=True),
        B('The further <b>right</b> a number is, the <b>bigger</b> it is. So negative five is less than two.', NL(-6, 6, marks=[{'v': -5, 'c': BL, 't': '−5'}, {'v': 2, 'c': GR, 't': '2'}]), W('−5 < 2', 640, 430, s=70, c=Y, k='center'), W('the further right, the bigger', 640, 482, s=34, c=GY, k='center'), clear=True),
    ])
    add = board('Adding integers', [
        B('We can add integers by moving along the number line. Adding a <b>positive</b> number means moving <b>right</b>. Adding a <b>negative</b> number means moving <b>left</b>.', head('Adding integers'), W('add a positive: move right', 640, 230, s=48, c=GR, k='center'), W('add a negative: move left', 640, 320, s=48, c=BL, k='center'), clear=True),
        line_nl(2, 5, '+3', 'Example one: two plus three. Start at <b>2</b> and move <b>3 steps right</b>. We land on <b>5</b>.', eq='2 + 3 = 5'),
        line_nl(2, -3, '−5', 'Example two: two plus negative five. Start at <b>2</b> and move <b>5 steps left</b>. We land on <b>negative 3</b>.', eq='2 + (−5) = −3'),
        line_nl(-3, -5, '−2', 'Example three: negative three plus negative two. Start at <b>−3</b> and move <b>2 steps left</b>. We land on <b>−5</b>.', eq='(−3) + (−2) = −5'),
        line_nl(-4, 2, '+6', 'Example four: negative four plus six. Start at <b>−4</b>, move <b>6 steps right</b>, and we land on <b>2</b>.', eq='(−4) + 6 = 2'),
        B('A quick rule. When the signs are the <b>same</b>, add the numbers and keep the sign. When the signs are <b>different</b>, subtract the smaller number from the larger, and keep the sign of the bigger number.',
          head('The rule for adding'), W('Same signs', 70, 200, s=46, c=BL), W('add the numbers, keep the sign', 380, 200, s=40), W('(−3) + (−2) = −5', 380, 262, s=44, c=Y),
          W('Different signs', 70, 370, s=46, c=OR), W('subtract the smaller from the larger,', 430, 370, s=38), W('keep the sign of the bigger number', 430, 420, s=38), W('(−7) + 4 = −3', 430, 482, s=44, c=Y), clear=True),
    ])
    sub = board('Subtracting integers', [
        B('To subtract a positive number, move <b>left</b>. To subtract a <b>negative</b> number, we do the opposite and move <b>right</b>.', head('Subtracting integers'), W('minus a positive: move left', 640, 230, s=48, c=BL, k='center'), W('minus a negative: move right', 640, 320, s=48, c=GR, k='center'), clear=True),
        line_nl(5, -3, '−8', 'Example one: five minus eight. Start at <b>5</b> and move <b>8 steps left</b>. We land on <b>−3</b>.', mn=-6, mx=6, eq='5 − 8 = −3'),
        B('Example two: three minus negative two. Subtracting a negative number is the same as <b>adding</b> its opposite. So we move <b>2 steps right</b>.', NL(-6, 6, marks=[{'v': 3, 'c': OR, 't': 'start'}], hops=[{'a': 3, 'b': 5, 'c': GR, 't': '+2'}]), W('3 − (−2) = 3 + 2 = 5', 640, 480, s=60, c=Y, k='center'), clear=True),
        B('Example three: negative four minus negative six. Change “minus a negative” into “plus a positive”. Then negative four plus six is two.', head('(−4) − (−6)'), steps(['(−4) − (−6)', '= −4 + 6', '= 2'], 360, 240, dy=88, s=64, colors=[WH, BL, GR]), W('minus a negative becomes plus', 760, 330, s=36, c=OR), AR((730, 320), (560, 326), OR), clear=True),
        B('Remember: <b>subtracting a negative is the same as adding a positive</b>.', W('− (−a) = + a', 640, 270, s=96, c=Y, k='center'), W('subtracting a negative = adding a positive', 640, 380, s=46, c=GR, k='center'), W('3 − (−5) = 3 + 5 = 8', 640, 480, s=52, k='center'), clear=True),
    ])
    mul = board('Multiplying and dividing integers', [
        B('Here are the sign rules for multiplying. <b>Same signs</b> give a <b>positive</b> answer. <b>Different signs</b> give a <b>negative</b> answer.', head('Sign rules'),
          W('(+) × (+) = (+)', 140, 220, s=54, c=GR), W('(−) × (−) = (+)', 140, 310, s=54, c=GR), W('(+) × (−) = (−)', 700, 220, s=54, c=BL), W('(−) × (+) = (−)', 700, 310, s=54, c=BL),
          W('same signs: positive', 330, 440, s=44, c=GR, k='center'), W('different signs: negative', 900, 440, s=44, c=BL, k='center'), clear=True),
        B('Example one: three times negative four. Think of it as <b>three groups of negative four</b>. Added together that is negative twelve.', head('3 × (−4)'), steps(['3 × (−4)', '= (−4) + (−4) + (−4)', '= −12'], 640, 240, dy=88, s=60, colors=[WH, BL, GR], k='center'), clear=True),
        B('Example two: negative five times negative six. The signs are the <b>same</b>, so the answer is <b>positive</b>: thirty.', head('(−5) × (−6)'), steps(['(−5) × (−6)', 'same signs: positive', '= 30'], 640, 240, dy=88, s=60, colors=[WH, OR, GR], k='center'), clear=True),
        B('Dividing follows exactly the <b>same sign rules</b> as multiplying.', head('Dividing integers'), W('(−12) ÷ 3 = −4', 200, 230, s=56, c=BL), W('(−12) ÷ (−3) = 4', 200, 320, s=56, c=GR), W('12 ÷ (−3) = −4', 200, 410, s=56, c=BL), W('same signs: positive', 760, 320, s=40, c=GR), W('different signs: negative', 760, 230, s=40, c=BL), clear=True),
    ])
    # ------------------------------------------------ b) combined operations
    bod = board('Combined operations', [
        B('When a sum has several operations, we follow <b>BODMAS</b>: brackets first, then orders such as powers, then division and multiplication from left to right, and finally addition and subtraction from left to right.',
          head('BODMAS'), W('BODMAS', 640, 210, s=100, c=Y, k='center'), W('B  Brackets', 220, 300, s=44, c=PK), W('O  Orders (powers)', 220, 360, s=44, c=OR), W('D M  Division and Multiplication, left to right', 220, 420, s=44, c=BL), W('A S  Addition and Subtraction, left to right', 220, 480, s=44, c=GR), clear=True),
        B('Example one: negative three plus four times negative two. <b>Multiply first</b>: four times negative two is negative eight. Then add: negative three plus negative eight is negative eleven.', head('Example 1'),
          steps(['−3 + 4 × (−2)', '= −3 + (−8)', '= −11'], 220, 240, dy=90, s=64, colors=[WH, BL, GR]), W('multiply first', 780, 330, s=38, c=OR), AR((770, 320), (640, 326), OR), clear=True),
        B('Example two: brackets first. Negative twelve divided by three is negative four. Then negative four plus five is one.', head('Example 2'),
          steps(['(−12 ÷ 3) + 5', '= (−4) + 5', '= 1'], 220, 240, dy=90, s=64, colors=[WH, BL, GR]), W('brackets first', 780, 330, s=38, c=OR), AR((770, 320), (640, 326), OR), clear=True),
        B('Example three: work out the bracket, negative two plus five, which is three. Then three times negative three is negative nine.', head('Example 3'),
          steps(['(−2 + 5) × (−3)', '= 3 × (−3)', '= −9'], 220, 240, dy=90, s=64, colors=[WH, BL, GR]), W('bracket first', 780, 330, s=38, c=OR), AR((770, 320), (610, 326), OR), clear=True),
        B('Example four: eight minus negative four times two. Multiply first to get negative eight. Then eight minus negative eight is eight plus eight: sixteen.', head('Example 4'),
          steps(['8 − (−4) × 2', '= 8 − (−8)', '= 8 + 8', '= 16'], 220, 230, dy=80, s=60, colors=[WH, BL, OR, GR]), clear=True),
    ])
    # ------------------------------------------------ c) real life
    temp = board('Integers in real life', [
        B('<b>Temperature.</b> On Mount Kenya the temperature at dawn is negative three degrees. By midday it rises by eight degrees. What is the temperature?', head('Temperature'),
          NL(-10, 10, marks=[{'v': -3, 'c': OR, 't': '−3°C'}], hops=[{'a': -3, 'b': 5, 'c': GR, 't': '+8'}], ls=24), W('−3 + 8 = 5°C', 640, 490, s=62, c=Y, k='center'), clear=True),
        B('<b>Lifts.</b> Basements are negative floors. A lift starts in basement two, which is floor negative two, and goes up five floors. It stops at floor three.', head('Lifts and floors'),
          NL(-3, 6, marks=[{'v': -2, 'c': OR, 't': 'floor −2'}], hops=[{'a': -2, 'b': 3, 'c': GR, 't': '+5'}], ls=30), W('−2 + 5 = 3', 640, 490, s=62, c=Y, k='center'), clear=True),
        B('<b>Money.</b> Mama Njeri owes the shop one hundred and fifty shillings, so her balance is negative 150. She pays 500. Her balance is now 350 shillings.', head('Money'),
          steps(['balance: −150', 'she pays 500', '−150 + 500 = 350', 'KES 350 left'], 300, 200, dy=84, s=56, colors=[RD, GR, Y, WH]), clear=True),
        B('<b>Below sea level.</b> A diver is thirty metres below the surface, at negative thirty. She swims up twelve metres to negative eighteen.', head('Below sea level'),
          NL(-40, 0, step=5, label=1, marks=[{'v': -30, 'c': OR, 't': '−30 m'}], hops=[{'a': -30, 'b': -18, 'c': GR, 't': '+12'}], ls=22), W('−30 + 12 = −18 m', 640, 490, s=60, c=Y, k='center'), clear=True),
        B('To solve a real-life problem: read carefully, decide which numbers are positive and which are negative, write a number sentence, work it out, and check that the answer makes sense.', head('Solving problems'),
          BX(30, 200, 270, 110, BL), W('1 Read', 165, 268, s=42, c=BL, k='center'), AR((304, 255), (352, 255), WH), BX(356, 200, 270, 110, GR), W('2 Decide + or −', 491, 268, s=34, c=GR, k='center'), AR((630, 255), (678, 255), WH),
          BX(682, 200, 270, 110, OR), W('3 Write the sum', 817, 268, s=34, c=OR, k='center'), AR((956, 255), (1004, 255), WH), BX(1008, 200, 242, 110, PK), W('4 Check', 1129, 268, s=42, c=PK, k='center'), clear=True),
    ])
    # ------------------------------------------------ d) IT and other resources
    calc = board('Using a calculator', [
        B('Many calculators have a <b>sign-change key</b>, often marked plus-minus or <b>(−)</b>, for typing a negative number. It is different from the minus key. To work out negative three plus four times negative two, press these keys in order.', head('Calculator'),
          *[[BX(40 + i * 150, 230, 120, 100, c), W(t, 100 + i * 150, 300, s=46, c=c, k='center')] for i, (t, c) in enumerate([('(−)', OR), ('3', WH), ('+', BL), ('4', WH), ('×', BL), ('(−)', OR), ('2', WH), ('=', GR)])], clear=True),
        B('The calculator follows BODMAS for you, so it multiplies first. The display shows <b>−11</b>. Always check that the answer matches what you worked out by hand.', head('Check the answer'), W('−3 + 4 × (−2)', 640, 250, s=60, k='center'), W('= −11', 640, 340, s=84, c=GR, k='center'), W('same as the hand-worked answer', 640, 460, s=40, c=Y, k='center'), clear=True),
        B('A spreadsheet can also work with integers. In cell B1 type an equals sign, then the sum. Spreadsheets use the ordinary minus key, with brackets around negatives. Press Enter and the answer appears.', head('Spreadsheet'),
          BX(180, 190, 160, 70, WH), W('A', 260, 238, s=40, c=GY, k='center'), BX(340, 190, 560, 70, WH), W('B', 620, 238, s=40, c=GY, k='center'), BX(180, 260, 160, 80, WH), W('−3', 260, 312, s=46, c=BL, k='center'), BX(340, 260, 560, 80, WH), W('=A1+4*(-2)', 620, 312, s=44, c=OR, k='center'),
          W('Press Enter', 640, 410, s=40, c=GY, k='center'), W('B1 shows −11', 640, 480, s=56, c=GR, k='center'), clear=True),
        B('You can learn more from <b>school textbooks</b>, <b>charts</b>, number-line apps, number games and educational websites. Use them to practise and to check your working.', head('More ways to learn'),
          BX(90, 190, 480, 110, BL), W('textbooks and charts', 330, 258, s=44, c=BL, k='center'), BX(700, 190, 480, 110, GR), W('number-line apps', 940, 258, s=44, c=GR, k='center'), BX(90, 350, 480, 110, OR), W('number games', 330, 418, s=44, c=OR, k='center'), BX(700, 350, 480, 110, PK), W('educational websites', 940, 418, s=44, c=PK, k='center'), clear=True),
    ])
    # ------------------------------------------------ e) appreciate
    world = board('Integers around us', [
        B('Integers are everywhere. Temperature, money, lifts, heights and even football tables all use <b>positive and negative</b> numbers.', head('Integers around us'), OV(640, 330, 130, 62, Y), W('Integers', 640, 342, s=52, c=Y, k='center'),
          W('temperature', 190, 220, s=40, c=BL, k='center'), AR((290, 235), (510, 300), BL), W('money', 1090, 220, s=40, c=GR, k='center'), AR((990, 235), (770, 300), GR), W('lifts and floors', 190, 470, s=40, c=OR, k='center'), AR((240, 440), (520, 372), OR), W('height and depth', 1090, 470, s=40, c=PK, k='center'), AR((1040, 440), (760, 372), PK), clear=True),
        B('Money: a profit is positive and a <b>loss</b> or a <b>debt</b> is negative. Temperature: below freezing is negative. Height: above sea level is positive, below is negative.', head('Positive and negative'),
          W('profit  +', 200, 230, s=52, c=GR), W('loss  −', 700, 230, s=52, c=RD), W('above sea level  +', 200, 350, s=52, c=GR), W('below sea level  −', 700, 350, s=52, c=RD), W('above zero  +', 200, 470, s=52, c=GR), W('below zero  −', 700, 470, s=52, c=RD), clear=True),
        B('So, how do we apply integers in daily activities? We use them to <b>record</b>, <b>compare</b> and <b>work out</b> changes: in money, weather, travel and games. Knowing integers helps us make good decisions.', head('Why integers matter'),
          steps(['record gains and losses', 'compare temperatures and heights', 'work out changes and balances', 'make good decisions'], 220, 220, dy=82, s=54, colors=[GR, BL, OR, PK]), clear=True),
    ])
    return {'t1': [meet, add, sub, mul], 't2': [bod], 't3': [temp], 't4': [calc], 't5': [world]}

def practice():
    S = {}
    S['t1'] = solve('Basic operations on integers', [
        P_('Work out: (−3) + 7', '4', 'Start at −3 on the number line and move 7 steps to the right.', ['−3 + 7', '= 4']),
        P_('Work out: (−8) + (−5)', '-13', 'Both are negative, so add the numbers and keep the negative sign.', ['(−8) + (−5)', '= −(8 + 5)', '= −13']),
        P_('Work out: 6 − 11', '-5', 'Start at 6 and move 11 steps to the left.', ['6 − 11', '= −5']),
        P_('Work out: 4 − (−3)', '7', 'Subtracting a negative is the same as adding a positive.', ['4 − (−3)', '= 4 + 3', '= 7']),
        P_('Work out: (−6) × 4', '-24', 'Different signs give a negative answer.', ['(−6) × 4', '= −24']),
        P_('Work out: (−48) ÷ (−6)', '8', 'Same signs give a positive answer.', ['(−48) ÷ (−6)', '= 8']),
    ])
    S['t2'] = solve('Combined operations', [
        P_('Work out: −5 + 3 × 4', '7', 'Multiply before you add.', ['3 × 4 = 12', '−5 + 12', '= 7']),
        P_('Work out: (−2 + 8) × (−3)', '-18', 'Do the bracket first.', ['(−2 + 8) = 6', '6 × (−3)', '= −18']),
        P_('Work out: 20 ÷ (−4) + 6', '1', 'Divide first, then add.', ['20 ÷ (−4) = −5', '−5 + 6', '= 1']),
        P_('Work out: 7 − 2 × (−5)', '17', 'Multiply first: 2 × (−5) = −10. Then subtract a negative.', ['2 × (−5) = −10', '7 − (−10)', '= 7 + 10', '= 17']),
        P_('Work out: (−9) + 12 ÷ (−3)', '-13', 'Divide first: 12 ÷ (−3) = −4.', ['12 ÷ (−3) = −4', '(−9) + (−4)', '= −13']),
    ])
    S['t3'] = solve('Integers in real life', [
        P_('At night the temperature was −4°C. By midday it had risen by 11 degrees. What was the temperature at midday?', '7', 'Add 11 to −4.', ['−4 + 11', '= 7'], '°C'),
        P_('A lift is at floor 6 and goes down 9 floors. Which floor is it on? (Basements are negative floors.)', '-3', 'Subtract 9 from 6.', ['6 − 9', '= −3, which is basement 3']),
        P_('Otieno has KES 200 and spends KES 350 using Fuliza. What is his balance?', '-150', 'Subtract what he spends from what he has.', ['200 − 350', '= −150'], 'KES'),
        P_('A fish is at −12 m. It swims up 5 m, then down 9 m. Where is it now?', '-16', 'Up is positive, down is negative.', ['−12 + 5 − 9', '= −7 − 9', '= −16'], 'm'),
        P_('A team scored 14 goals and conceded 19 goals. What is its goal difference?', '-5', 'Goal difference = goals scored − goals conceded.', ['14 − 19', '= −5']),
    ])
    S['t4'] = solve('Using IT and other resources', [
        P_('Use a calculator if you wish: (−15) × 12 ÷ (−9)', '20', 'Multiply and divide from left to right. Same signs give a positive.', ['(−15) × 12 = −180', '(−180) ÷ (−9)', '= 20']),
        P_('Work out, then check on a calculator: −3 + 4 × (−2)', '-11', 'BODMAS: multiply first.', ['4 × (−2) = −8', '−3 + (−8)', '= −11']),
        P_('In a spreadsheet, cell A1 holds −7. What does the formula =A1*(-3)+2 show?', '23', 'Multiply −7 by −3 first, then add 2.', ['(−7) × (−3) = 21', '21 + 2', '= 23']),
    ])
    S['t5'] = solve('Integers in our world', [
        P_('A freezer is at −18°C and the room is at 25°C. By how many degrees is the room warmer than the freezer?', '43', 'Find the difference: 25 − (−18).', ['25 − (−18)', '= 25 + 18', '= 43'], '°C'),
        P_('A shop made a loss of KES 2,500 on Monday and a profit of KES 4,000 on Tuesday. What is the total result for the two days?', '1500', 'A loss is negative, a profit is positive.', ['−2500 + 4000', '= 1500 profit'], 'KES'),
    ])
    return S

def revision():
    TOP = {}
    TOP['t1'] = [
        Q('What are integers?', P('<b>Integers</b> are the whole numbers: positive numbers, negative numbers and zero.'), DIA('numline', 'Integers on a number line: negative to the left, positive to the right', min=-6, max=6, marks=[{'v': 0, 'c': 'p', 't': 'zero'}, {'v': -4, 'c': 'b', 't': '−4'}, {'v': 4, 'c': 'g', 't': '4'}]),
          UL('<b>Positive</b> integers are to the right of zero; <b>negative</b> integers are to the left.', '<b>Opposites</b> are the same distance from zero on opposite sides, for example 4 and −4.', 'The further right a number is, the bigger it is: −5 < 2.')),
        Q('How do we add integers?', DIA('numline', '(−4) + 6 = 2: start at −4 and move 6 steps right', min=-6, max=6, marks=[{'v': -4, 'c': 'o', 't': 'start'}], hops=[{'a': -4, 'b': 2, 'c': 'g', 't': '+6'}]),
          TB(['Signs', 'What to do', 'Example'], ['<b>Same</b>', 'Add the numbers and keep the sign', '(−3) + (−2) = −5'], ['<b>Different</b>', 'Subtract the smaller from the larger; keep the sign of the bigger number', '(−7) + 4 = −3']),
          BOX('Adding a positive: move right. Adding a negative: move left.')),
        Q('How do we subtract integers?', DIA('numline', '5 − 8 = −3: start at 5 and move 8 steps left', min=-6, max=6, marks=[{'v': 5, 'c': 'o', 't': 'start'}], hops=[{'a': 5, 'b': -3, 'c': 'b', 't': '−8', 'dn': True}]),
          P('<b>Subtracting a negative is the same as adding a positive:</b> 3 − (−2) = 3 + 2 = 5.'), UL('Subtract a positive: move <b>left</b>.', 'Subtract a negative: move <b>right</b>.')),
        Q('How do we multiply and divide integers?', TB(['Signs', 'Answer', 'Example'], ['Same', '<b>Positive</b>', '(−5) × (−6) = 30 and (−12) ÷ (−3) = 4'], ['Different', '<b>Negative</b>', '3 × (−4) = −12 and (−12) ÷ 3 = −4']), BOX('Division follows exactly the same sign rules as multiplication.')),
    ]
    TOP['t2'] = [
        Q('In what order do we work out combined operations?', DIA('flow', 'BODMAS', steps=['Brackets', 'Orders (powers)', 'Division and Multiplication (left to right)', 'Addition and Subtraction (left to right)'], col='p', mix=True),
          P('Work from <b>B</b> to <b>S</b>. Division and multiplication have equal rank, and so do addition and subtraction: do them from left to right.')),
        Q('How do we work out a combined operation with integers?', OL('Do the <b>brackets</b> first.', 'Then <b>divide and multiply</b> from left to right.', 'Then <b>add and subtract</b> from left to right.', 'Keep careful track of the <b>signs</b> at every step.'),
          TB(['Sum', 'Working', 'Answer'], ['−3 + 4 × (−2)', '−3 + (−8)', '<b>−11</b>'], ['(−12 ÷ 3) + 5', '(−4) + 5', '<b>1</b>'], ['(−2 + 5) × (−3)', '3 × (−3)', '<b>−9</b>'], ['8 − (−4) × 2', '8 − (−8) = 8 + 8', '<b>16</b>'])),
    ]
    TOP['t3'] = [
        Q('How do we apply integers to real life situations?', DIA('numline', 'Temperature: −3°C rises by 8 degrees to 5°C', min=-6, max=8, marks=[{'v': -3, 'c': 'o', 't': '−3°C'}], hops=[{'a': -3, 'b': 5, 'c': 'g', 't': '+8'}]),
          TB(['Situation', 'Positive means', 'Negative means'], ['<b>Temperature</b>', 'above zero', 'below zero'], ['<b>Money</b>', 'profit or credit', 'loss or debt'], ['<b>Lifts</b>', 'floors above ground', 'basements'], ['<b>Height</b>', 'above sea level', 'below sea level'])),
        Q('How do we solve a real-life problem with integers?', DIA('flow', 'Steps in solving a problem', steps=['Read the problem carefully', 'Decide which numbers are positive and which are negative', 'Write the number sentence', 'Work it out', 'Check the answer makes sense'], col='b')),
    ]
    TOP['t4'] = [
        Q('How do we use a calculator or a spreadsheet with integers?', UL('Use the <b>sign-change key</b> (marked (−) or plus-minus) to type a negative number. It is not the same as the minus key.', 'A calculator follows <b>BODMAS</b>, but you should still check the answer by hand.', 'In a spreadsheet type an <b>equals sign</b> then the sum, for example <b>=A1+4*(-2)</b>, and press Enter.'),
          TB(['Tool', 'To work out −3 + 4 × (−2)', 'Result'], ['Calculator', '(−) 3 + 4 × (−) 2 =', '−11'], ['Spreadsheet', 'A1 = −3, B1 = A1+4*(-2)', '−11'])),
        Q('Which other resources help us learn more about integers?', UL('<b>Textbooks</b> and <b>charts</b>.', '<b>Number-line apps</b> and number games.', '<b>Educational websites</b> and videos.', 'Always <b>check</b> an answer with a second method.')),
    ]
    TOP['t5'] = [
        Q('How do we apply integers in daily activities?', UL('To <b>record</b> gains and losses, such as profit and loss.', 'To <b>compare</b> temperatures and heights.', 'To <b>work out changes</b> in balances, floors and scores.', 'To make good <b>decisions</b> in money, weather, travel and games.'), kiq=True),
        Q('How do we carry out operations of integers in real life situations?', OL('Decide which numbers are <b>positive</b> and which are <b>negative</b>.', 'Write a <b>number sentence</b>.', 'Use the <b>sign rules</b> and BODMAS to work it out.', '<b>Check</b> that the answer makes sense in the situation.'), kiq=True),
        Q('Why is it important to appreciate integers?', UL('They describe real situations that <b>ordinary counting numbers cannot</b>, such as debts and temperatures below zero.', 'They help us <b>manage money</b> and understand the weather and maps.', 'They are the <b>foundation</b> for algebra and later mathematics.')),
    ]
    EXAM = {
        't1': [('Work out (−7) + 3 and explain how you moved on the number line. (2 marks)', '−4. Start at −7 and move 3 steps to the right.'), ('Work out 5 − (−4). (2 marks)', '9, because 5 − (−4) = 5 + 4.'), ('What is the sign of (−5) × (−6)? Give the product. (2 marks)', 'Positive; the product is 30.')],
        't2': [('Work out −6 + 2 × (−3). (3 marks)', '−12. Multiply first: 2 × (−3) = −6, then −6 + (−6) = −12.'), ('Work out (−8 + 3) × (−4). (3 marks)', '20. Bracket first: −5. Then (−5) × (−4) = 20.')],
        't3': [('A diver at −25 m swims up 10 m. Where is she now? (2 marks)', '−15 m.'), ('Mwangi had KES 100 and spent KES 340 using Fuliza. State his balance. (2 marks)', '−KES 240.')],
        't4': [('Which key do you use on a calculator to type a negative number? (1 mark)', 'The sign-change key, marked (−) or plus-minus.'), ('A1 holds −5. What does =A1*(-2)+1 give? (2 marks)', '11. (−5) × (−2) = 10, and 10 + 1 = 11.')],
        't5': [('Give two examples from daily life where negative numbers are used. (2 marks)', 'For example: temperatures below zero; a debt or loss of money; basements in a lift; depths below sea level.')],
    }
    return TOP, EXAM

def quiz():
    T = {n_: t for n_, t in [('t1', OUT[0][1]), ('t2', OUT[1][1]), ('t3', OUT[2][1]), ('t4', OUT[3][1]), ('t5', OUT[4][1])]}
    Q_ = {}
    Q_['t1'] = [mcq(T['t1'], 'What is (−3) + 7?', '4', ['−4', '10', '−10']), mcq(T['t1'], 'What is 4 − (−3)?', '7', ['1', '−7', '−1']), mcq(T['t1'], 'Which is the opposite of −8?', '8', ['−1/8', '0', '−80']),
                tf(T['t1'], 'A negative number multiplied by a negative number gives a positive number.', True, right='Same signs give a positive answer.'), tf(T['t1'], '−5 is greater than 2.', False, wrong='The further right on the number line, the greater the number. −5 is to the left of 2.'),
                mcq(T['t1'], 'What is (−24) ÷ 6?', '−4', ['4', '−18', '18']), fill(T['t1'], 'Subtracting a {1} number is the same as {2} a positive number.', ['negative', 'adding'])]
    Q_['t2'] = [mcq(T['t2'], 'What is the first thing to work out in 6 − (2 + 3) × 4?', 'The bracket (2 + 3)', ['6 − 2', '3 × 4', 'The subtraction']), mcq(T['t2'], 'Work out −5 + 3 × 4.', '7', ['8', '−8', '−7']), mcq(T['t2'], 'Work out (−2 + 8) × (−3).', '−18', ['18', '−24', '0']),
                mcq(T['t2'], 'What does BODMAS tell us?', 'The order of working out operations', ['How to read numbers', 'How to draw a number line', 'How to round numbers']), tf(T['t2'], 'In a combined operation, multiplication is worked out before addition.', True), mcq(T['t2'], 'Work out 20 ÷ (−4) + 6.', '1', ['−11', '11', '−1'])]
    Q_['t3'] = [mcq(T['t3'], 'The temperature is −4°C and rises by 11 degrees. What is it now?', '7°C', ['−7°C', '15°C', '−15°C']), mcq(T['t3'], 'A lift on floor 6 goes down 9 floors. Which floor is it on?', 'Floor −3', ['Floor 3', 'Floor 15', 'Floor −15']),
                mcq(T['t3'], 'Which number shows a debt of KES 150?', '−150', ['150', '0', '+150']), tf(T['t3'], 'A diver at −20 m who swims up 5 m is at −15 m.', True), mcq(T['t3'], 'A team scores 14 goals and concedes 19. The goal difference is:', '−5', ['5', '33', '−33']), tf(T['t3'], 'A profit is shown with a negative number.', False, wrong='A profit is positive. A loss is negative.')]
    Q_['t4'] = [mcq(T['t4'], 'Which calculator key types a negative number?', 'The sign-change key (−)', ['The division key', 'The equals key', 'The memory key']), mcq(T['t4'], 'A spreadsheet formula starts with:', 'An equals sign (=)', ['A plus sign only', 'A question mark', 'A bracket']), mcq(T['t4'], 'A1 holds −7. What is =A1*(-3)+2?', '23', ['−19', '19', '−23']),
                tf(T['t4'], 'You should still check a calculator answer by estimating or working by hand.', True), tf(T['t4'], 'The minus key and the sign-change key are the same key.', False, wrong='The minus key subtracts; the sign-change key makes a number negative.'), mcq(T['t4'], 'Which is a good resource for learning more about integers?', 'A number-line app', ['A recipe book', 'A map of Kenya', 'A bus ticket'])]
    Q_['t5'] = [mcq(T['t5'], 'Which situation uses a negative number?', 'A temperature below freezing', ['The number of pupils in a class', 'The cost of a book', 'The length of a desk']), mcq(T['t5'], 'A shop loses KES 2,500 on Monday and gains KES 4,000 on Tuesday. The total is:', 'KES 1,500 profit', ['KES 6,500 profit', 'KES 1,500 loss', 'KES 6,500 loss']), tf(T['t5'], 'We use integers to record gains and losses.', True),
                mcq(T['t5'], 'A depth below sea level is shown by a:', 'Negative integer', ['Positive integer', 'Fraction only', 'Letter']), tf(T['t5'], 'Integers are not used in everyday life.', False, wrong='We use them for money, weather, lifts, heights and sports.')]
    return Q_

def assessment():
    A = []
    for t in quiz().values():
        for q in t[:3]:
            if 'options' in q: A.append({**q})
    return {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': A}

def module():
    NT, PR, (RV, EXAM), QZ = notes(), practice(), revision(), quiz()
    add_worked(ID, OUT, NT, RV)
    topics = []
    for i, (oid, otext) in enumerate(OUT):
        tid = 't%d' % (i + 1)
        rv = {'type': 'revnotes', 'auto': True, 'v': 2, 'title': otext, 'outcome': '%s (KICD outcome %s)' % (otext, oid), 'sections': RV[tid], 'exam': [{'q': q, 'a': a} for q, a in EXAM[tid]]}
        topics.append({'id': tid, 'title': otext, 'outcome': oid, 'items': [
            {'id': 'nt', 'type': 'lesson', 'title': 'Watch and learn', 'pages': NT[tid]}, {'id': 'nc', 'type': 'lesson', 'title': 'Notes cards', 'pages': cards(NT[tid], GLOSS, 'amani', (9, ID, i + 1, otext))}, {'id': 'pr', 'type': 'lesson', 'title': 'Try it', 'pages': [PR[tid]]},
            {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes', 'pages': [rv]},
            {'id': tid + 'q', 'type': 'quiz', 'title': 'Quick questions', 'intro': 'Let us check what you learned in this topic. Try the %d questions that follow.' % len(QZ[tid]), 'questions': QZ[tid]}]})
    return {'id': 'g9-math-' + ID, 'title': TITLE, 'hero': 'amani', 'draft': True, 'kiq': KIQ, 'outcomes': [{'id': a, 'text': b, 'topic': b} for a, b in OUT], 'glossary': [{'term': a, 'def': b} for a, b in GLOSS], 'topics': topics,
            'game': {'rounds': [{'clue': 'A whole number that can be positive, negative or zero', 'answer': 'integer'}, {'clue': 'Numbers the same distance from zero on opposite sides', 'answer': 'opposites'}, {'clue': 'The order for combined operations', 'answer': 'bodmas'}, {'clue': 'A line on which numbers are placed in order', 'answer': 'number line'}]},
            'assessment': assessment()}
