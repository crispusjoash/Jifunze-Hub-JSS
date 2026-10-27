"""Four small extension topics, one per module: truncation and propagation of errors (3.6), continued proportion (1.4),
simultaneous inequalities (2.3) and the area of irregular shapes (3.1).  Each class below is wired in by a tiny module x_<id>.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

def err_notes():
    a = board('Truncation and propagation of errors', [
        B('Truncating a number means cutting off the digits after a chosen place without rounding. Truncated to 2 decimal places, 3.789 becomes 3.78, but rounded it would be 3.79. The truncation error is 3.789 minus 3.78, which is 0.009.', head('Truncation'), TBL([['number', '2 d.p. rounded', '2 d.p. truncated'], ['3.789', '3.79', '3.78']], 190, 200, 300, 70, s=40, cws=[220, 300, 340]), W('truncation error = 0.009', 640, 400, s=52, c=Y, k='center'), clear=True),
        B('Errors in measurements combine. Two lengths are 5.2 and 3.4 centimetres, each correct to the nearest 0.1, so each could be 0.05 out. The sum is 8.6. The biggest sum is 5.25 plus 3.45, which is 8.7, and the smallest is 8.5.', head('Adding measurements'), steps(['5.2 ± 0.05  and  3.4 ± 0.05', 'sum = 8.6', 'max = 8.7,  min = 8.5', 'absolute errors add: ± 0.1'], 130, 215, dy=82, s=48, colors=[BL, OR, GR, Y]), clear=True),
        B('For a product, find the largest and smallest values. A rectangle of 8 by 5 centimetres, each correct to the nearest centimetre, has an area of 40. The largest area is 8.5 times 5.5, which is 46.75. The smallest is 7.5 times 4.5, which is 33.75.', head('Multiplying measurements'), steps(['area = 8 × 5 = 40 cm²', 'max = 8.5 × 5.5 = 46.75', 'min = 7.5 × 4.5 = 33.75'], 130, 235, dy=100, s=50, colors=[BL, GR, OR]), clear=True),
        B('The error in the area is up to 46.75 minus 40, which is 6.75, or 40 minus 33.75, which is 6.25. The largest error is 6.75, so the percentage error is 6.75 over 40 times 100, about 16.9 percent. Errors grow when we multiply.', head('How big is the error?'), steps(['largest error = 46.75 − 40 = 6.75', '% error = ' + F('6.75', 40) + ' × 100', '≈ 16.9%'], 130, 240, dy=100, s=50, colors=[OR, BL, Y]), clear=True),
    ])
    return {'e1': [a]}

def err_practice():
    return {'e1': solve('Truncation and propagation', [P_('Truncate 3.789 to 2 decimal places.', '3.78', 'Cut off, do not round.', ['3.78']), P_('Find the truncation error: 3.789 − 3.78.', '0.009', 'Subtract.', ['0.009']), P_('5.2 and 3.4 are each correct to ±0.05. Find the largest possible sum.', '8.7', '5.25 + 3.45.', ['8.7']), P_('A rectangle 8 cm by 5 cm (each to the nearest cm). Find the largest possible area (cm²).', '46.75', '8.5 × 5.5.', ['46.75'], 'cm²'), P_('Find the smallest possible area of that rectangle (cm²).', '33.75', '7.5 × 4.5.', ['33.75'], 'cm²')])}

def err_rev():
    return ({'e1': [Q('How do we truncate numbers and find the error when measurements are added or multiplied?', UL('<b>Truncating</b> cuts digits off without rounding: 3.789 → 3.78 (rounded: 3.79).', 'For sums, the <b>absolute errors add</b>: 5.2 ± 0.05 and 3.4 ± 0.05 give 8.6 ± 0.1.', 'For products, work out the <b>largest and smallest</b> values from the limits of each measurement.'), TB(['8 cm × 5 cm (nearest cm)', 'Value'], ['Largest area', '8.5 × 5.5 = 46.75'], ['Smallest area', '7.5 × 4.5 = 33.75'], ['Largest error', '6.75 (about 16.9%)']))]},
            {'e1': [('Two lengths 12.4 cm and 7.6 cm are correct to the nearest 0.1 cm. Find the greatest possible sum. (2 marks)', '12.45 + 7.65 = 20.1 cm.')]})

def err_quiz():
    T = 'Truncate numbers and find the error when measurements are added or multiplied'
    return {'e1': [mcq(T, 'Truncating 3.789 to 2 decimal places gives:', '3.78', ['3.79', '3.8', '3.7']), mcq(T, 'When measurements are added, the absolute errors:', 'Add', ['Multiply', 'Cancel', 'Are ignored']), mcq(T, 'The largest area of a rectangle 8 cm by 5 cm (nearest cm) is:', '46.75 cm²', ['40 cm²', '45 cm²', '48 cm²']), tf(T, 'Truncating always rounds the last digit up.', False, wrong='Truncating just cuts the digits off.')]}

def cp_notes():
    a = board('Continued proportion', [
        B('Numbers are in continued proportion when the ratio of the first to the second equals the ratio of the second to the third. For 2, 6 and 18: 2 to 6 is 1 to 3, and 6 to 18 is also 1 to 3. Each number is multiplied by the same ratio.', head('a : b = b : c'), W('2 : 6 = 6 : 18', 640, 240, s=76, c=Y, k='center'), W(F(2, 6) + ' = ' + F(6, 18) + ' = ' + F(1, 3), 640, 400, s=64, c=GR, k='center'), clear=True),
        B('A test: the middle number squared equals the first times the last. For 2, 6, 18 the middle squared is 36, and 2 times 18 is also 36. If the numbers are 4, x and 9 in continued proportion, x squared is 36, so x is 6.', head('b² = a × c'), steps(['2, 6, 18:  6² = 36 = 2 × 18  ✓', '4, x, 9:  x² = 4 × 9 = 36', 'x = 6'], 130, 240, dy=100, s=50, colors=[BL, OR, GR]), clear=True),
        B('Sharing in continued proportion. Share 91 shillings in the continued ratio 1, 3, 9. The parts add up to 13, so one part is 91 over 13, which is 7. The shares are 7, 21 and 63 shillings.', head('Sharing'), steps(['parts = 1 + 3 + 9 = 13', 'one part = 91 ÷ 13 = 7', 'shares: 7,  21,  63'], 130, 240, dy=100, s=50, colors=[BL, OR, GR]), clear=True),
    ])
    return {'e1': [a]}

def cp_practice():
    return {'e1': solve('Continued proportion', [P_('Are 2, 6 and 18 in continued proportion? Type yes or no.', 'yes', '6² = 2 × 18.', ['yes']), P_('4, x and 9 are in continued proportion. Find x.', '6', 'x² = 4 × 9.', ['6']), P_('Share sh 91 in the ratio 1 : 3 : 9. What is the smallest share (sh)?', '7', '91 ÷ 13.', ['7']), P_('What is the largest share in that ratio (sh)?', '63', '9 × 7.', ['63'])])}

def cp_rev():
    return ({'e1': [Q('How do we work with continued proportions?', UL('a, b, c are in <b>continued proportion</b> if a : b = b : c.', 'Test: <b>b² = a × c</b>.'), TB(['Numbers', 'Check'], ['2, 6, 18', '6² = 36 = 2 × 18 ✓'], ['4, x, 9', 'x² = 36, x = 6']), P('Share 91 in 1 : 3 : 9 → parts 13, one part 7 → 7, 21, 63.'))]},
            {'e1': [('3, x and 12 are in continued proportion. Find x. (2 marks)', 'x² = 36, x = 6.')]})

def cp_quiz():
    T = 'Work with continued proportions'
    return {'e1': [mcq(T, 'a, b, c are in continued proportion when:', 'b² = a × c', ['b = a + c', 'a = b = c', 'a + b = c']), mcq(T, '4, x, 9 in continued proportion gives x =', '6', ['5', '36', '6.5']), mcq(T, 'Sharing 91 in the ratio 1 : 3 : 9 gives a smallest share of:', '7', ['13', '9', '3']), tf(T, '2, 6, 18 are in continued proportion.', True)]}

def si_notes():
    a = board('Simultaneous inequalities', [
        B('Sometimes two inequalities must both be true. Solve each one separately, then find the values that satisfy both. For 2x minus 1 greater than 3 and x plus 4 at most 9: the first gives 2x greater than 4, so x is greater than 2.', head('Two conditions'), steps(['2x − 1 > 3', '2x > 4', 'x > 2'], 130, 240, dy=100, s=54, colors=[BL, OR, GR]), clear=True),
        B('The second inequality: x plus 4 is at most 9, so x is at most 5. Both must be true, so x is greater than 2 and at most 5. We write this as 2 less than x less than or equal to 5.', head('The second one'), steps(['x + 4 ≤ 9', 'x ≤ 5', 'both:  2 < x ≤ 5'], 130, 240, dy=100, s=54, colors=[BL, OR, Y]), clear=True),
        B('On a number line, put an open circle at 2 because x is not equal to 2, and a closed circle at 5 because x can equal 5. Shade between them. The whole numbers that fit are 3, 4 and 5.', head('Number line'), NL(0, 7, marks=[{'v': 2, 'c': 'o', 't': 'open'}, {'v': 5, 'c': 'g', 't': 'closed'}], x=140, y=300, w=1000), W('2 < x ≤ 5', 640, 440, s=60, c=Y, k='center'), W('integers: 3, 4, 5', 640, 200, s=48, c=GR, k='center'), clear=True),
        B('A compound inequality can be solved in one go. For negative 3 less than 2x plus 1, at most 7: subtract 1 from every part to get negative 4 less than 2x, at most 6. Divide every part by 2 to get negative 2 less than x, at most 3.', head('Compound inequality'), steps(['−3 < 2x + 1 ≤ 7', '−4 < 2x ≤ 6', '−2 < x ≤ 3'], 130, 240, dy=100, s=54, colors=[BL, OR, GR]), clear=True),
    ])
    return {'e1': [a]}

def si_practice():
    return {'e1': solve('Simultaneous inequalities', [P_('Solve 2x − 1 > 3. Give x > ? (number only).', '2', '2x > 4.', ['x > 2']), P_('Solve x + 4 ≤ 9. Give x ≤ ? (number only).', '5', 'x ≤ 5.', ['x ≤ 5']), P_('List the whole numbers with 2 < x ≤ 5, separated by commas (e.g. 1,2).', '3,4,5', '3, 4 and 5.', ['3, 4, 5']), P_('Solve −3 < 2x + 1 ≤ 7. What is the upper limit for x?', '3', '2x ≤ 6.', ['x ≤ 3']), P_('What is the lower limit for x in −3 < 2x + 1 ≤ 7?', '-2', '2x > −4.', ['x > −2'])])}

def si_rev():
    return ({'e1': [Q('How do we solve simultaneous and compound inequalities?', OL('Solve each inequality on its own.', 'Keep the values that make <b>both</b> true.', 'Show the answer on a number line: <b>open circle</b> for < or >, <b>closed circle</b> for ≤ or ≥.'), TB(['Inequalities', 'Solution'], ['2x − 1 > 3 and x + 4 ≤ 9', '2 < x ≤ 5'], ['−3 < 2x + 1 ≤ 7', '−2 < x ≤ 3']), P('For a compound inequality do the <b>same step to every part</b>.'))]},
            {'e1': [('Solve 3 ≤ 2x − 1 < 9 and list the integer values. (3 marks)', '2 ≤ x < 5; integers 2, 3, 4.')]})

def si_quiz():
    T = 'Solve simultaneous and compound inequalities'
    return {'e1': [mcq(T, 'Both 2x − 1 > 3 and x + 4 ≤ 9 are true when:', '2 < x ≤ 5', ['x > 5', 'x ≤ 2', 'x < 2']), mcq(T, 'Integers satisfying 2 < x ≤ 5 are:', '3, 4, 5', ['2, 3, 4, 5', '3, 4', '2, 5']), mcq(T, 'A closed circle on a number line shows:', 'The value is included', ['The value is not included', 'An error', 'A negative value']), tf(T, 'In a compound inequality we do the same step to every part.', True)]}

def ar_notes():
    ys = [0, 3, 5, 6, 4, 0]; X0, Y0, K, Hh = 180, 430, 150, 40       # 2 m strips: x pixels per strip K, y pixels per m Hh
    pts = [(X0 + i * K, Y0 - y * Hh) for i, y in enumerate(ys)]
    shape = [LN(pts[i], pts[i + 1], BL, width=6) for i in range(5)] + [LN((X0, Y0), (X0 + 5 * K, Y0), WH, width=5)] + [LN((X0 + i * K, Y0), (X0 + i * K, Y0 - ys[i] * Hh), OR) for i in range(1, 5)]
    a = board('Area of irregular shapes', [
        B('An irregular shape has no formula. We can count squares: count the whole squares inside, and count squares that are more than half covered as whole. Smaller squares give a better estimate, but it takes longer.', head('Counting squares'), steps(['count whole squares inside', 'more than half → count as 1', 'less than half → ignore', 'add up and multiply by area of 1 square'], 130, 215, dy=82, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('A better way is the trapezium rule. Draw a base line and divide it into strips of equal width, here 2 metres. Measure the heights, called ordinates, at each division: 0, 3, 5, 6, 4 and 0 metres.', head('Strips and ordinates'), *shape, W('0', 160, 455, s=34, c=GY), W('3', 330, 455, s=34, c=GY), W('5', 480, 455, s=34, c=GY), W('6', 630, 455, s=34, c=GY), W('4', 780, 455, s=34, c=GY), W('width of strip = 2 m', 1000, 280, s=40, c=Y, k='center'), clear=True),
        B('Each strip is almost a trapezium. The area is half the strip width, times the first plus the last ordinate, plus twice the sum of the middle ordinates. Here: half of 2 is 1, times 0 plus 0 plus 2 times 3 plus 5 plus 6 plus 4, which is 36.', head('The trapezium rule'), W('A = ' + F('w', 2) + ' [ first + last + 2 (sum of the others) ]', 640, 230, s=52, c=Y, k='center'), steps(['= 1 × [0 + 0 + 2(3 + 5 + 6 + 4)]', '= 1 × 36 = 36 m²'], 640, 350, dy=90, s=46, colors=[BL, GR], k='center'), clear=True),
    ])
    return {'e1': [a]}

def ar_practice():
    return {'e1': solve('Area of irregular shapes', [P_('Ordinates 0, 3, 5, 6, 4, 0 with strip width 2 m. Find the sum of the middle ordinates (3 + 5 + 6 + 4).', '18', 'Add.', ['18']), P_('Using A = (w/2)[first + last + 2(sum of the others)], find the area (m²).', '36', '1 × (0 + 0 + 36).', ['36'], 'm²'), P_('Ordinates 2, 4, 6, 4, 2 with strip width 1 m. Find the area (m²).', '16', 'Middle ordinates 4 + 6 + 4 = 14; ½ [2 + 2 + 2 × 14].', ['½ × (4 + 28) = 16'], 'm²')])}

def ar_rev():
    return ({'e1': [Q('How do we find the area of an irregular shape?', UL('<b>Counting squares</b>: whole squares plus squares more than half covered.', '<b>Trapezium rule</b>: divide into strips of equal width w and measure the ordinates.'), BOX('A = (w ÷ 2) × [first + last + 2 × (sum of the other ordinates)]'), TB(['Ordinates (w = 2 m)', 'Area'], ['0, 3, 5, 6, 4, 0', '1 × [0 + 0 + 2(18)] = 36 m²']))]},
            {'e1': [('Ordinates 2, 4, 6, 4, 2 with strip width 1 m. Use the trapezium rule to find the area. (3 marks)', '½ [2 + 2 + 2(14)] = 16 m².')]})

def ar_quiz():
    T = 'Find the area of an irregular shape'
    return {'e1': [mcq(T, 'When counting squares, a square more than half covered is counted as:', '1', ['0', '½', '2']), mcq(T, 'The trapezium rule uses:', 'Equal strips and ordinates', ['Only the perimeter', 'Circles', 'The radius']), mcq(T, 'Ordinates 0, 3, 5, 6, 4, 0 with strip width 2 m give an area of:', '36 m²', ['18 m²', '72 m²', '12 m²']), tf(T, 'Smaller strips give a more accurate area.', True)]}
