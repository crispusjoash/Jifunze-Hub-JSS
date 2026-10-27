"""Grade 9 Mathematics 3.6 Approximations and Errors (KICD design: 5 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

ID, TITLE = '3-6', 'Approximations and Errors'
KIQ = ['How do we estimate measurements of different quantities?']
OUT = [('a', 'Approximate quantities in measurements in different situations'), ('b', 'Determine errors using estimations and actual measurements of quantities'), ('c', 'Determine percentage errors using actual measurements of quantities'), ('d', 'Appreciate approximations and errors in real life situations')]
GLOSS = [('Approximation', 'A value that is close to the exact value but not exactly equal to it.'), ('Estimate', 'A sensible guess of a quantity made without exact measurement.'), ('Actual value', 'The exact value found by careful measurement.'), ('Error', 'The difference between the estimated value and the actual value.'),
         ('Percentage error', 'The error as a percentage of the actual value: (error ÷ actual value) × 100.'), ('Significant figures', 'The digits of a number that carry meaning, counted from the first non-zero digit.'), ('Arbitrary units', 'Informal units such as a hand span, a pace or a cup, used to estimate measurements.')]

def notes():
    est = board('Estimating quantities', [
        B('We often estimate before measuring. We can use arbitrary units such as a hand span or a pace. If a classroom is 12 paces long and one pace is about 0.75 metres, the length is about 12 times 0.75, which is 9 metres.', head('Using paces'), steps(['12 paces × 0.75 m', '≈ 9 m'], 250, 260, dy=120, s=66, colors=[BL, GR]), W('≈  means  “is about”', 640, 470, s=44, c=Y, k='center'), clear=True),
        B('We estimate other quantities too: the mass of a bag by lifting it, the capacity of a cup by comparing it, or the area of a floor by counting tiles. Then we check with a measuring instrument.', head('Other quantities'), W('length: paces, spans', 160, 250, s=50, c=BL), W('mass: lifting and comparing', 160, 340, s=50, c=GR), W('capacity: cups and bottles', 160, 430, s=50, c=OR), W('then measure to check', 900, 340, s=48, c=Y, k='center'), clear=True),
        B('Rounding gives an approximation. Round to the nearest 10, 100, or to a number of decimal places. 3.46 to one decimal place is 3.5. 4567 to the nearest 100 is 4600.', head('Rounding'), TBL([['number', 'rounded to', 'answer'], ['3.46', '1 decimal place', '3.5'], ['4567', 'nearest 100', '4600'], ['0.0372', '2 sig. figures', '0.037']], 150, 180, 330, 66, s=40, cws=[300, 400, 300]), clear=True),
        B('We can estimate a calculation by rounding each number first. 48 times 21 is about 50 times 20, which is 1000. The exact answer is 1008, so the estimate is close.', head('Estimating a calculation'), steps(['48 × 21', '≈ 50 × 20 = 1000', 'exact = 1008'], 250, 240, dy=95, s=58, colors=[WH, BL, GR]), clear=True),
    ])
    er = board('Finding the error', [
        B('The error is how far the estimate is from the actual value. Error is the estimated value minus the actual value, ignoring the sign. We write it as the positive difference.', head('Error'), W('error = |estimate − actual|', 640, 260, s=70, c=Y, k='center'), W('the size of the difference', 640, 400, s=48, c=GY, k='center'), clear=True),
        B('Example: you estimate the length of a table to be 1.5 metres. You measure it and find 1.2 metres. The error is 1.5 minus 1.2, which is 0.3 metres.', head('Example'), steps(['estimate = 1.5 m', 'actual = 1.2 m', 'error = 1.5 − 1.2 = 0.3 m'], 250, 230, dy=95, s=58, colors=[BL, GR, OR]), clear=True),
        B('Rounding also creates errors. If we round 3.46 to 3.5, the error is 3.5 minus 3.46, which is 0.04. The more places we keep, the smaller the error.', head('Rounding error'), steps(['3.46 ≈ 3.5', 'error = 3.5 − 3.46 = 0.04'], 200, 260, dy=120, s=58, colors=[BL, OR]), clear=True),
    ])
    pe = board('Percentage error', [
        B('A small error matters less when the measurement is large. So we compare the error with the actual value, as a percentage. Percentage error is the error divided by the actual value, times 100.', head('Percentage error'), W('% error = ' + F('error', 'actual value') + ' × 100', 640, 270, s=70, c=Y, k='center'), clear=True),
        B('Example: you estimate a rope to be 12 metres, but it is really 10 metres. The error is 2 metres. Percentage error is 2 over 10 times 100, which is 20 per cent.', head('Example 1'), steps(['error = 12 − 10 = 2 m', '% error = ' + F(2, 10) + ' × 100 = 20%'], 200, 260, dy=120, s=56, colors=[OR, GR]), clear=True),
        B('Example: a scale shows 52 kilograms for a mass that is really 50 kilograms. The error is 2, and the percentage error is 2 over 50 times 100, which is 4 per cent. The same error of 2 is much smaller compared with 50.', head('Example 2'), steps(['error = 52 − 50 = 2 kg', '% error = ' + F(2, 50) + ' × 100 = 4%'], 200, 260, dy=120, s=56, colors=[OR, GR]), clear=True),
        B('We can use a spreadsheet or calculator to find errors. Put the estimate in A1 and the actual value in B1. Then the percentage error is the absolute value of A1 minus B1, divided by B1, times 100.', head('Using IT'), W('=ABS(A1-B1)/B1*100', 640, 270, s=66, c=Y, k='center'), W('12 and 10 give 20', 640, 390, s=48, c=GR, k='center'), clear=True),
    ])
    ap = board('Why accuracy matters', [
        B('Approximations and errors matter in real life. A shopkeeper must weigh goods accurately and a tailor must measure carefully. Consumers should check that scales are correct. Scientists reduce errors with the right instrument.', head('Accuracy'), W('shopkeepers weigh goods fairly', 140, 250, s=46, c=BL), W('tailors measure carefully', 140, 340, s=46, c=GR), W('scientists reduce errors', 140, 430, s=46, c=OR), W('accuracy', 900, 340, s=70, c=Y, k='center'), clear=True),
        B('How to reduce errors: use the right instrument, read it at eye level, repeat the measurement and find the average, and take care of measuring tools. Estimate first, so you can notice a mistake.', head('Reducing errors'), steps(['use the right instrument', 'read at eye level', 'repeat and take the average', 'estimate first'], 250, 220, dy=85, s=52, colors=[BL, GR, OR, PK]), clear=True),
    ])
    return {'t1': [est], 't2': [er], 't3': [pe], 't4': [ap]}

def practice():
    S = {}
    S['t1'] = solve('Approximations', [P_('A room is 12 paces long and a pace is 0.75 m. Estimate the length in metres.', '9', '12 × 0.75.', ['= 9'], 'm'), P_('Round 3.46 to 1 decimal place.', '3.5', 'Look at the second decimal.', ['3.5']), P_('Round 4567 to the nearest 100.', '4600', 'Look at the tens digit.', ['4600']), P_('Estimate 48 × 21 by rounding each number to 1 significant figure first (50 × 20).', '1000', 'Round, then multiply.', ['50 × 20 = 1000'])])
    S['t2'] = solve('Errors', [P_('You estimate a table to be 1.5 m but it is 1.2 m. Find the error.', '0.3', '|1.5 − 1.2|.', ['= 0.3'], 'm'), P_('A bag is estimated at 8 kg; its actual mass is 7.4 kg. Find the error.', '0.6', '8 − 7.4.', ['= 0.6'], 'kg'), P_('Rounding 3.46 to 3.5. Find the error.', '0.04', '3.5 − 3.46.', ['= 0.04']), P_('A jug is estimated to hold 2 litres but holds 2.25 litres. Find the error.', '0.25', '2.25 − 2.', ['= 0.25'], 'litres')])
    S['t3'] = solve('Percentage error', [P_('Estimated 12 m, actual 10 m. Find the percentage error.', '20', '(2 ÷ 10) × 100.', ['error 2', '20%'], '%'), P_('A scale shows 52 kg; the actual mass is 50 kg. Find the percentage error.', '4', '(2 ÷ 50) × 100.', ['4%'], '%'), P_('Estimated 45 cm, actual 50 cm. Find the percentage error.', '10', 'Error 5; 5 ÷ 50 × 100.', ['10%'], '%'), P_('A tank is estimated to hold 480 litres but really holds 400 litres. Find the percentage error.', '20', 'Error 80; 80 ÷ 400 × 100.', ['20%'], '%')])
    S['t4'] = solve('Why accuracy matters', [P_('A shopkeeper weighs 2 kg of sugar as 2.1 kg. Find the percentage error.', '5', 'Error 0.1; 0.1 ÷ 2 × 100.', ['5%'], '%'), P_('Name one way to reduce measurement errors. Type: repeat', 'repeat', 'Repeat the measurement and take the average.', ['repeat the measurement'])])
    return S

def revision():
    RV = {}
    RV['t1'] = [Q('How do we approximate and estimate quantities?', UL('Use <b>arbitrary units</b>: hand spans, paces, cups.', '<b>Round</b> numbers to the nearest 10, 100, a decimal place or significant figures.', '<b>Estimate</b> a calculation by rounding each number first.'), TB(['Estimate', 'Working', 'Answer'], ['Room 12 paces (0.75 m each)', '12 × 0.75', '<b>≈ 9 m</b>'], ['48 × 21', '50 × 20', '<b>≈ 1000</b>'], ['3.46 to 1 d.p.', 'round', '<b>3.5</b>']), kiq=True)]
    RV['t2'] = [Q('How do we determine errors?', P('<b>Error = |estimated value − actual value|.</b> The actual value is found by careful measurement.'), TB(['Estimate', 'Actual', 'Error'], ['1.5 m', '1.2 m', '<b>0.3 m</b>'], ['8 kg', '7.4 kg', '<b>0.6 kg</b>'], ['3.5 (rounded)', '3.46', '<b>0.04</b>']))]
    RV['t3'] = [Q('How do we determine percentage errors?', P('<b>Percentage error = (error ÷ actual value) × 100%.</b>'), DIA('flow', 'Finding a percentage error', steps=['Find the error = |estimate − actual|', 'Divide the error by the ACTUAL value', 'Multiply by 100'], col='o'), TB(['Estimate', 'Actual', 'Error', '% error'], ['12 m', '10 m', '2', '<b>20%</b>'], ['52 kg', '50 kg', '2', '<b>4%</b>'], ['45 cm', '50 cm', '5', '<b>10%</b>']))]
    RV['t4'] = [Q('Why do approximations and errors matter in real life?', UL('Shopkeepers must weigh goods <b>fairly</b>; consumers should check scales.', 'Tailors, builders and scientists need <b>accurate</b> measurements.', 'Reduce errors: right instrument, read at eye level, <b>repeat</b> and average, estimate first.'), kiq=True)]
    EX = {'t1': [('Round 5.678 to 2 decimal places. (1 mark)', '5.68.')], 't2': [('A length is estimated as 4.2 m and is really 4.0 m. Find the error. (1 mark)', '0.2 m.')], 't3': [('Estimated mass 52 kg, actual 50 kg. Find the percentage error. (2 marks)', '2/50 × 100 = 4%.')], 't4': [('State two ways of reducing errors in measurement. (2 marks)', 'Use the right instrument and repeat the measurement.')]}
    return RV, EX

def quiz():
    T = {'t%d' % (i + 1): o[1] for i, o in enumerate(OUT)}; Q_ = {}
    Q_['t1'] = [mcq(T['t1'], 'An approximation is a value that is:', 'Close to the exact value', ['Exactly right', 'Always bigger', 'Always negative']), mcq(T['t1'], '3.46 rounded to 1 decimal place is:', '3.5', ['3.4', '3.6', '3.46']), mcq(T['t1'], '4567 rounded to the nearest 100 is:', '4600', ['4500', '4570', '5000']), tf(T['t1'], 'A hand span can be used as an arbitrary unit.', True), mcq(T['t1'], 'A good estimate of 48 × 21 is:', '1000', ['100', '2000', '500'])]
    Q_['t2'] = [mcq(T['t2'], 'Error equals:', '|estimate − actual|', ['estimate + actual', 'estimate × actual', 'estimate ÷ actual']), mcq(T['t2'], 'Estimate 1.5 m, actual 1.2 m. The error is:', '0.3 m', ['2.7 m', '0.8 m', '1.8 m']), mcq(T['t2'], 'Rounding 3.46 to 3.5 gives an error of:', '0.04', ['0.4', '0.14', '0.46']), tf(T['t2'], 'The actual value is found by careful measurement.', True)]
    Q_['t3'] = [mcq(T['t3'], 'Percentage error is:', '(error ÷ actual) × 100', ['(error ÷ estimate) × 10', 'error × actual', 'actual ÷ error']), mcq(T['t3'], 'Estimated 12 m, actual 10 m. The percentage error is:', '20%', ['2%', '10%', '12%']), mcq(T['t3'], 'A scale shows 52 kg and the real mass is 50 kg. The percentage error is:', '4%', ['2%', '5%', '52%']), tf(T['t3'], 'We divide the error by the actual value.', True)]
    Q_['t4'] = [mcq(T['t4'], 'Which helps to reduce errors?', 'Repeating the measurement', ['Guessing', 'Using a broken ruler', 'Reading from the side']), tf(T['t4'], 'Shopkeepers should weigh goods accurately.', True), tf(T['t4'], 'Errors never happen in measurement.', False, wrong='Every measurement has some error; we try to make it small.')]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import x_3_6
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, [x_3_6])
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A value close to the exact value', 'approximation'), ('The difference between estimate and actual value', 'error'), ('A sensible guess of a quantity', 'estimate'), ('Error as a percentage of the actual value', 'percentage error')], groups=None)
