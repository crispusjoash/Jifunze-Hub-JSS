"""Extra Matrices topics: multiplication and the identity matrix; determinant and inverse of a 2 by 2 matrix (after topic t5)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

AFTER = 't5'
OUT = [('+', 'Multiply matrices and recognise the identity matrix'), ('+', 'Find the determinant and the inverse of a 2 by 2 matrix')]

def notes():
    mu = board('Multiplying matrices', [
        B('We can multiply two matrices only if the number of columns of the first equals the number of rows of the second. A 2 by 2 matrix times a 2 by 2 matrix works, and gives a 2 by 2 matrix.', head('When can we multiply?'), W('(2 × 2) × (2 × 2)  →  (2 × 2)', 640, 270, s=62, c=Y, k='center'), W('columns of A = rows of B', 640, 400, s=50, c=GR, k='center'), clear=True),
        B('Rule: multiply each row of the first matrix by each column of the second, adding the products. Row 1 times column 1: 1 times 2 plus 2 times 1 gives 4. Row 1 times column 2: 1 times 0 plus 2 times 3 gives 6.', head('Row × column'), MAT([[1, 2], [3, 4]], 280, 270, s=54), W('×', 430, 285, s=60), MAT([[2, 0], [1, 3]], 580, 270, s=54), W('=', 740, 285, s=60), MAT([[4, 6], ['?', '?']], 900, 270, s=54, hl=[[0, 0], [0, 1]]), W('1×2 + 2×1 = 4', 320, 440, s=40, c=BL, k='center'), W('1×0 + 2×3 = 6', 900, 440, s=40, c=GR, k='center'), clear=True),
        B('Row 2 times column 1: 3 times 2 plus 4 times 1 gives 10. Row 2 times column 2: 3 times 0 plus 4 times 3 gives 12. So the product is 4, 6, 10, 12.', head('The second row'), MAT([[1, 2], [3, 4]], 280, 270, s=54), W('×', 430, 285, s=60), MAT([[2, 0], [1, 3]], 580, 270, s=54), W('=', 740, 285, s=60), MAT([[4, 6], [10, 12]], 900, 270, s=54, hl=[[1, 0], [1, 1]]), W('3×2 + 4×1 = 10', 320, 440, s=40, c=BL, k='center'), W('3×0 + 4×3 = 12', 900, 440, s=40, c=GR, k='center'), clear=True),
        B('Order matters: A times B is usually not equal to B times A. The identity matrix I has 1s on the diagonal and 0s elsewhere. Multiplying any matrix by I leaves it unchanged, like multiplying a number by 1.', head('The identity matrix'), MAT([[1, 0], [0, 1]], 300, 270, s=60), W('= I', 470, 285, s=60, c=Y), W('A × I = A', 900, 250, s=60, c=GR, k='center'), W('I × A = A', 900, 360, s=60, c=GR, k='center'), clear=True),
    ])
    iv = board('Determinant and inverse', [
        B('For a 2 by 2 matrix a, b, c, d, the determinant is a times d minus b times c. Multiply the main diagonal, then subtract the product of the other diagonal. For 4, 3, 2, 2 it is 4 times 2 minus 3 times 2, which is 2.', head('The determinant'), MAT([['a', 'b'], ['c', 'd']], 300, 270, s=60), W('det = ad − bc', 800, 230, s=60, c=Y, k='center'), W('4×2 − 3×2 = 2', 800, 360, s=52, c=GR, k='center'), clear=True),
        B('The inverse of a matrix A is the matrix that gives the identity when multiplied by A. For a 2 by 2 matrix, swap a and d, change the signs of b and c, and divide everything by the determinant.', head('The inverse'), MAT([['a', 'b'], ['c', 'd']], 230, 270, s=54), W('⁻¹  =  ' + F(1, 'ad − bc'), 450, 285, s=54, c=Y), MAT([['d', '−b'], ['−c', 'a']], 850, 270, s=54), W('swap a and d', 1090, 250, s=36, c=GR, k='center'), W('change signs of b, c', 1090, 330, s=36, c=OR, k='center'), clear=True),
        B('Example. A is 4, 3, 2, 2. The determinant is 2. Swap 4 and 2, and change the signs of 3 and 2: 2, negative 3, negative 2, 4. Divide by 2 to get 1, negative 1.5, negative 1, 2. That is the inverse.', head('Example'), steps(['det = 4×2 − 3×2 = 2', 'swap, change signs:  2  −3  /  −2  4', 'A⁻¹ = ½ × that = 1  −1.5  /  −1  2'], 120, 250, dy=100, s=44, colors=[BL, OR, GR]), clear=True),
        B('Check: A times its inverse must give the identity. 4 times 1 plus 3 times negative 1 is 1. 4 times negative 1.5 plus 3 times 2 is 0. The other row gives 0 and 1. So the inverse is right. If the determinant is 0, there is no inverse.', head('Check the inverse'), MAT([[4, 3], [2, 2]], 250, 270, s=48), W('×', 380, 285, s=52), MAT([[1, -1.5], [-1, 2]], 560, 270, s=48), W('=', 720, 285, s=52), MAT([[1, 0], [0, 1]], 880, 270, s=48), W('det = 0  →  no inverse', 640, 450, s=44, c=RD, k='center'), clear=True),
    ])
    return {'e1': [mu], 'e2': [iv]}

def practice():
    S = {}
    S['e1'] = solve('Multiplying matrices', [P_('Can a 2 × 3 matrix be multiplied by a 3 × 2 matrix? Type yes or no.', 'yes', 'Columns of first = rows of second.', ['yes']), P_('Find the top left entry of [[1,2],[3,4]] × [[2,0],[1,3]].', '4', '1×2 + 2×1.', ['4']), P_('Find the bottom right entry of the same product.', '12', '3×0 + 4×3.', ['12']), P_('What is A × I, where I is the identity matrix? Type A.', 'a', 'The identity leaves it unchanged.', ['A'])])
    S['e2'] = solve('Determinant and inverse', [P_('Find the determinant of [[4,3],[2,2]].', '2', '4×2 − 3×2.', ['8 − 6 = 2']), P_('Find the determinant of [[3,2],[4,3]].', '1', '3×3 − 2×4.', ['9 − 8 = 1']), P_('The determinant of a matrix is 0. Does it have an inverse? Type yes or no.', 'no', 'Division by 0.', ['no']), P_('The inverse of [[3,2],[4,3]] is [[3,−2],[−4,3]] (det = 1). What is the top right entry? ', '-2', 'Change the sign of b.', ['−2'])])
    return S

def revision():
    RV, EX = {}, {}
    RV['e1'] = [Q('How do we multiply matrices and what is the identity matrix?', OL('Check: <b>columns of the first = rows of the second</b>.', 'Multiply each <b>row</b> by each <b>column</b> and add the products.'), TB(['Product', 'Working', 'Entry'], ['Row 1 × column 1', '1×2 + 2×1', '4'], ['Row 1 × column 2', '1×0 + 2×3', '6'], ['Row 2 × column 1', '3×2 + 4×1', '10'], ['Row 2 × column 2', '3×0 + 4×3', '12']), P('<b>Identity matrix</b> I = [1 0 / 0 1]; A × I = I × A = A. In general AB ≠ BA.'))]
    EX['e1'] = [('Find [[2,1],[0,3]] × [[1,4],[2,0]]. (3 marks)', '[[4,8],[6,0]].')]
    RV['e2'] = [Q('How do we find the determinant and inverse of a 2 by 2 matrix?', BOX('det of [a b / c d] = <b>ad − bc</b>.  Inverse = <b>(1/det) × [d −b / −c a]</b>'), TB(['Matrix [4 3 / 2 2]', 'Result'], ['Determinant', '8 − 6 = 2'], ['Inverse', '[1 −1.5 / −1 2]']), P('If the determinant is <b>0</b>, the matrix has <b>no inverse</b>.'))]
    EX['e2'] = [('Find the inverse of [[3,2],[4,3]]. (3 marks)', 'det = 1, inverse [[3,−2],[−4,3]].')]
    return RV, EX

def quiz():
    Q_ = {}; T = [o[1] for o in OUT]
    Q_['e1'] = [mcq(T[0], 'We can multiply A by B when:', 'Columns of A = rows of B', ['Rows of A = rows of B', 'They have the same entries', 'Both are 3 × 3']), mcq(T[0], 'Row 1 × column 1 of [[1,2],[3,4]] × [[2,0],[1,3]] is:', '4', ['2', '6', '10']), mcq(T[0], 'The identity matrix I has:', '1s on the diagonal and 0s elsewhere', ['All 1s', 'All 0s', 'Only one entry']), tf(T[0], 'A × B is always equal to B × A.', False, wrong='Matrix multiplication usually depends on the order.')]
    Q_['e2'] = [mcq(T[1], 'The determinant of [[a,b],[c,d]] is:', 'ad − bc', ['ad + bc', 'ab − cd', 'a + d']), mcq(T[1], 'The determinant of [[4,3],[2,2]] is:', '2', ['14', '8', '−2']), mcq(T[1], 'A matrix with determinant 0:', 'Has no inverse', ['Is the identity', 'Has inverse 0', 'Is a column matrix']), tf(T[1], 'To find an inverse we swap a and d and change the signs of b and c.', True)]
    return Q_
