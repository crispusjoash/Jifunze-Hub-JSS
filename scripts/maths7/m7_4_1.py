"""Grade 7 Mathematics 4.1 Angles (KICD design: 10 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '4-1', 'Angles'
KIQ = ['How are angles related in lines, shapes and polygons?', 'Where do we use angles in real life?']
OUT = [('a', 'Relate angles on a straight line and angles at a point'), ('b', 'Relate angles on a transversal'), ('c', 'Solve angles in a parallelogram'), ('d', 'Relate interior and exterior angles to the number of sides of polygons up to the hexagon')]
GLOSS = [('Angle', 'The amount of turn between two lines that meet at a point, measured in degrees.'), ('Transversal', 'A line that cuts across two or more other lines.'), ('Parallel lines', 'Lines that stay the same distance apart and never meet.'), ('Interior angle', 'An angle inside a polygon at a vertex.'), ('Exterior angle', 'The angle between a side of a polygon and the extension of the next side.'), ('Polygon', 'A closed shape with straight sides.'), ('Vertically opposite angles', 'Equal angles opposite each other where two lines cross.')]
T = [
 dict(name='Angles on a Straight Line and at a Point',
  beats=[('Angles on a straight line add up to 180°. If one angle is 65°, the other is 180° − 65° = 115°. Angles at a point add up to 360°. Angles 90°, 120° and x at a point give x = 360° − 210° = 150°. Where two lines cross, vertically opposite angles are equal.', 'Straight line and point', ['straight line: 180°', '180° − 65° = 115°', 'at a point: 360°', 'vertically opposite: equal']),
         ('We can write angle facts as equations. Three angles on a straight line are 2x, 3x and 4x. Then 9x = 180°, so x = 20° and the angles are 40°, 60° and 80°. Angles at a point 2y, 90° and 3y + 10°: 5y + 100° = 360°, so y = 52°.', 'Equations', ['2x + 3x + 4x = 180°', 'x = 20°', '40°, 60°, 80°', '5y + 100° = 360°, y = 52°'])],
  prac=[('Two angles on a straight line: one is 48°. Find the other (degrees).', '132', '180 − 48.', ['132']), ('Angles at a point are 100°, 130° and x. Find x (degrees).', '130', '360 − 230.', ['130']), ('Angles on a straight line are 3x and 2x. Find x (degrees).', '36', '5x = 180.', ['36']), ('Two straight lines cross. One angle is 70°. Find the vertically opposite angle (degrees).', '70', 'They are equal.', ['70'])],
  rev=('ul', 'What are the angle facts for lines and points?', ['Angles on a <b>straight line</b> add up to <b>180°</b>.', 'Angles at a <b>point</b> add up to <b>360°</b>.', '<b>Vertically opposite</b> angles are equal.'], False),
  ex=('Angles on a straight line are x, 2x + 15° and 45°. Find x. (3 marks)', '3x + 60° = 180°; x = 40°.'),
  quiz=[('m', 'Angles at a point add up to:', '360°', ['180°', '90°', '270°']), ('m', 'Angles on a straight line add up to:', '180°', ['360°', '90°', '100°']), ('t', 'Vertically opposite angles are equal.', True)]),
 dict(name='Angles on a Transversal',
  beats=[('A transversal is a line that crosses two parallel lines. It makes pairs of related angles. Corresponding angles are equal, like the angles in the same position at each crossing (F shape). Alternate angles are equal (Z shape). Co-interior angles add up to 180° (C or U shape).', 'Pairs of angles', ['corresponding: equal (F)', 'alternate: equal (Z)', 'co-interior: add to 180° (C)', 'lines must be parallel']),
         ('Find the angles. If one angle at the top crossing is 70°, its corresponding angle at the bottom is 70°, the alternate angle is 70°, and the co-interior angle is 180° − 70° = 110°. Use arrows on lines to show they are parallel.', 'Using the rules', ['70° corresponding: 70°', 'alternate: 70°', 'co-interior: 110°', 'arrows show parallel'])],
  prac=[('Corresponding angles on parallel lines: one is 55°. Find the other (degrees).', '55', 'Equal.', ['55']), ('Alternate angles: one is 68°. Find the other (degrees).', '68', 'Equal.', ['68']), ('Co-interior angles: one is 112°. Find the other (degrees).', '68', '180 − 112.', ['68']), ('Parallel lines are cut by a transversal. An angle 3x equals its alternate angle 75°. Find x (degrees).', '25', '3x = 75.', ['25'])],
  rev=('tb', 'How are angles related on a transversal?', ['Pair', 'Shape', 'Rule'], [['Corresponding', 'F', 'equal'], ['Alternate', 'Z', 'equal'], ['Co-interior', 'C', 'add up to 180°'], ['Vertically opposite', 'X', 'equal']], False),
  ex=('Parallel lines are cut by a transversal. Two co-interior angles are 2x and x + 30°. Find x. (3 marks)', '3x + 30° = 180°; x = 50°.'),
  quiz=[('m', 'Alternate angles on parallel lines are:', 'equal', ['supplementary', 'right angles', 'zero']), ('m', 'Co-interior angles add up to:', '180°', ['90°', '360°', '100°']), ('t', 'The angle rules for transversals need parallel lines.', True)]),
 dict(name='Angles in a Parallelogram',
  beats=[('A parallelogram has two pairs of parallel sides. Opposite angles are equal and angles next to each other add up to 180°. If one angle is 65°, the opposite angle is 65° and the other two angles are 115° each. The four angles add up to 360°.', 'Parallelogram angles', ['opposite angles equal', 'adjacent angles add to 180°', '65°, 115°, 65°, 115°', 'total 360°']),
         ('A rectangle has four right angles. A rhombus is a parallelogram with equal sides, and its opposite angles are equal too. In a parallelogram ABCD, if angle A = 2x and angle B = x + 60°, then 3x + 60° = 180°, so x = 40° and angle A = 80°, angle B = 100°.', 'Solving', ['rectangle: four 90°', 'rhombus: opposite angles equal', '2x + x + 60° = 180°', 'x = 40°; A = 80°, B = 100°'])],
  prac=[('One angle of a parallelogram is 72°. Find the angle next to it (degrees).', '108', '180 − 72.', ['108']), ('One angle of a parallelogram is 85°. Find the opposite angle (degrees).', '85', 'Equal.', ['85']), ('Two adjacent angles of a parallelogram are x and 2x. Find x (degrees).', '60', '3x = 180.', ['60']), ('Find the sum of the angles in a parallelogram (degrees).', '360', 'Four angles.', ['360'])],
  rev=('ul', 'What are the angle properties of a parallelogram?', ['<b>Opposite angles are equal</b>.', '<b>Adjacent angles add up to 180°</b>.', 'All four angles add up to <b>360°</b>.'], False),
  ex=('In a parallelogram, one angle is 3x − 10° and the angle next to it is 2x + 30°. Find the four angles. (4 marks)', '5x + 20° = 180°; x = 32°; 86°, 94°, 86°, 94°.'),
  quiz=[('m', 'In a parallelogram, opposite angles are:', 'equal', ['supplementary', '90° each', 'different']), ('m', 'If one angle is 60°, the adjacent angle is:', '120°', ['60°', '30°', '300°']), ('t', 'The angles of a parallelogram add up to 360°.', True)]),
 dict(name='Interior and Exterior Angles of Polygons',
  beats=[('A polygon is a closed shape with straight sides. Triangle (3 sides), quadrilateral (4), pentagon (5) and hexagon (6). A polygon with n sides can be divided into (n − 2) triangles, so the sum of its interior angles is (n − 2) × 180°. For a pentagon, 3 × 180° = 540°. For a hexagon, 4 × 180° = 720°.', 'Sum of interior angles', ['triangle 180°', 'quadrilateral 360°', 'pentagon (5 − 2) × 180° = 540°', 'hexagon 4 × 180° = 720°']),
         ('The exterior angles of any polygon add up to 360°. In a regular polygon all sides and angles are equal, so each exterior angle is 360° ÷ n. For a regular hexagon each exterior angle is 360° ÷ 6 = 60°, so each interior angle is 180° − 60° = 120°. For a regular pentagon, 72° and 108°.', 'Exterior angles', ['exterior angles add to 360°', 'regular: 360° ÷ n each', 'hexagon: 60° and 120°', 'pentagon: 72° and 108°'])],
  prac=[('Find the sum of the interior angles of a pentagon (degrees).', '540', '3 × 180.', ['540']), ('Find each exterior angle of a regular hexagon (degrees).', '60', '360 ÷ 6.', ['60']), ('Find each interior angle of a regular pentagon (degrees).', '108', '180 − 72.', ['108']), ('How many sides has a regular polygon with exterior angle 90°?', '4', '360 ÷ 90.', ['4'])],
  rev=('tb', 'What are the angle facts for polygons?', ['Polygon', 'Sides', 'Sum of interior angles'], [['Triangle', '3', '180°'], ['Quadrilateral', '4', '360°'], ['Pentagon', '5', '540°'], ['Hexagon', '6', '720°']], True),
  ex=('Four angles of a pentagon are 100°, 110°, 120° and 95°. Find the fifth angle. (3 marks)', '540° − 425° = 115°.'),
  worked=[('Find the sum of the interior angles of a hexagon.', [('Number of triangles = 6 − 2 = 4', 'n − 2.'), ('4 × 180°', 'Each triangle is 180°.'), ('= 720°', 'Work out.')], '720°'),
          ('Find each interior angle of a regular hexagon.', [('Exterior angle = 360° ÷ 6 = 60°', 'Regular polygon.'), ('Interior angle = 180° − 60°', 'On a straight line.'), ('= 120°', 'Work out.')], '120°'),
          ('A regular polygon has exterior angle 45°. How many sides does it have?', [('n = 360° ÷ 45°', 'Exterior angles add to 360°.'), ('= 8', 'Work out.')], '8 sides')],
  quiz=[('m', 'Sum of interior angles of a quadrilateral:', '360°', ['180°', '540°', '720°']), ('m', 'Each exterior angle of a regular pentagon:', '72°', ['108°', '60°', '90°']), ('t', 'Exterior angles of a polygon add up to 360°.', True)])
]
GAME = [('A line that crosses two other lines', 'transversal'), ('Lines that never meet', 'parallel lines'), ('A closed shape with straight sides', 'polygon'), ('An angle inside a polygon', 'interior angle')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
