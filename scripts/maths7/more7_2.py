"""Grade 7 Mathematics: extra concepts for Algebra and the first Measurements sub-strands (Pythagoras, Length, Area, Volume and Capacity)."""
M = '−'

EXTRA = {
 # ---------------------------------------------------------------- 2.1 Algebraic expressions
 ('2-1', 1): dict(
  beats=[('Algebra uses letters for numbers we do not know yet or numbers that can change. In the expression 3x + 5, x is the variable, 3 is the coefficient of x and 5 is a constant. 3x and 5 are the terms. An expression has no equals sign; an equation does. We say "3 times x plus 5".',
          'Words of algebra', ['variable: a letter, x', 'coefficient: 3 in 3x', 'constant: 5', 'terms: 3x and 5'])],
  revs=[('tb', 'What are the parts of an algebraic expression?', ['Word', 'In 3x + 5'], [['variable', 'x'], ['coefficient', '3'], ['constant', '5'], ['terms', '3x and 5']], False)],
  prac=[('What is the coefficient of y in 7y − 2? Type the number.', '7', 'The number in front of y.', ['7'])],
  quiz=[('m', 'In 4a + 9 the constant is:', '9', ['4', 'a', '4a']), ('t', 'An expression has an equals sign.', False)]),
 ('2-1', 2): dict(
  beats=[('To expand a bracket, multiply every term inside by the number outside. 3(x + 2) = 3x + 6 and 2(a − 3) = 2a − 6. We can then collect like terms: 3(x + 2) + 2x = 3x + 6 + 2x = 5x + 6. Remember that a minus sign outside a bracket changes the signs inside: −(x − 4) = −x + 4.',
          'Expanding brackets', ['3(x + 2) = 3x + 6', '2(a − 3) = 2a − 6', '3(x + 2) + 2x = 5x + 6', '−(x − 4) = −x + 4'])],
  revs=[('ul', 'How do we expand brackets?', ['Multiply <b>every term</b> inside the bracket by the number outside.', 'Then <b>collect like terms</b>.', 'A minus outside <b>changes the signs</b> inside.'], False)],
  prac=[('Expand 4(x + 3) and type the number in front of x plus the constant (like 4 and 12 gives 16).', '16', '4x + 12.', ['16'])],
  quiz=[('m', '2(a − 3) =', '2a − 6', ['2a − 3', 'a − 6', '2a + 6']), ('t', '5x − 2x = 3x.', True)]),
 ('2-1', 3): dict(
  beats=[('A formula is an expression with an equals sign that links quantities. The perimeter of a rectangle is P = 2(l + w). To use it we substitute the numbers: for l = 8 and w = 5, P = 2 × (8 + 5) = 26. When we substitute a negative number, put it in brackets.',
          'Substituting into a formula', ['P = 2(l + w)', 'l = 8, w = 5', 'P = 2 × 13', 'P = 26'])],
  revs=[('ul', 'How do we use algebraic expressions in real life?', ['Write the situation as an <b>expression</b>.', '<b>Substitute</b> the numbers for the letters.', 'Work out using the order of operations <b>BODMAS</b>.'], False)],
  prac=[('Find P = 2(l + w) when l = 8 and w = 5. Type the number.', '26', '2 × 13.', ['26'])],
  quiz=[('m', 'When a = 3 and b = 4, 2a + b equals:', '10', ['7', '24', '14']), ('t', 'In 3n, n = 5 gives 8.', False)]),

 # ---------------------------------------------------------------- 2.2 Linear equations
 ('2-2', 2): dict(
  beats=[('A linear equation can have brackets or the unknown on both sides. For 3(x − 2) = 12: expand, 3x − 6 = 12, add 6, 3x = 18, divide by 3, x = 6. For 5x + 2 = 3x + 10, collect the x terms on one side and the numbers on the other: 2x = 8, so x = 4. Always check by putting the answer back.',
          'Brackets and both sides', ['3(x − 2) = 12', '3x − 6 = 12', '3x = 18, x = 6', 'check: 3 × 4 = 12 ✓']),
         ('An equation is like a balance. Whatever we do to one side we must do to the other so that it stays balanced. We choose the inverse operation: the inverse of adding 5 is subtracting 5, and the inverse of multiplying by 3 is dividing by 3.',
          'The balance method', ['do the same to both sides', 'inverse of + is −', 'inverse of × is ÷', 'check the answer'])],
  revs=[('ul', 'How do we solve linear equations?', ['Do the <b>same to both sides</b> so the equation stays balanced.', 'Use <b>inverse operations</b> to undo each step.', '<b>Check</b> by substituting the answer.'], False)],
  prac=[('Solve 3(x − 2) = 12. Type the value of x.', '6', 'x − 2 = 4.', ['6']), ('Solve 5x + 2 = 3x + 10. Type the value of x.', '4', '2x = 8.', ['4'])],
  quiz=[('m', 'Solve 2x + 3 = 11.', 'x = 4', ['x = 7', 'x = 8', 'x = 14']), ('t', 'Whatever we do to one side of an equation we do to the other.', True)]),

 # ---------------------------------------------------------------- 2.3 Linear inequalities
 ('2-3', 2): dict(
  beats=[('We solve a simple inequality like an equation. For x + 3 > 7 subtract 3 from both sides to get x > 4. For 2x ≤ 10 divide both sides by 2 to get x ≤ 5. Check by trying a number from the answer: x = 6 gives 6 + 3 = 9 > 7, which is true. The symbol stays the same when we add, subtract, or multiply or divide by a positive number.',
          'Solving simple inequalities', ['x + 3 > 7  →  x > 4', '2x ≤ 10  →  x ≤ 5', 'test: x = 6, 9 > 7 ✓', 'same symbol (positive divisor)'])],
  revs=[('ul', 'How do we form and solve simple inequalities?', ['Translate words: "at least" is <b>≥</b>, "at most" is <b>≤</b>.', 'Solve like an equation using <b>inverse operations</b>.', 'The answer is a <b>set of numbers</b>, not one number.'], False)],
  prac=[('Solve x + 3 > 7. Type the smallest whole number that satisfies it.', '5', 'x > 4.', ['5'])],
  quiz=[('m', 'Solve 2x ≤ 10.', 'x ≤ 5', ['x ≥ 5', 'x ≤ 20', 'x = 5']), ('t', '"At most 8" means x ≤ 8.', True)]),

 # ---------------------------------------------------------------- 3.1 Pythagorean relationship
 ('3-1', 3): dict(
  beats=[('A Pythagorean triple is a set of three whole numbers that fit a² + b² = c². The most common are 3, 4, 5 and 5, 12, 13 and 8, 15, 17 and 7, 24, 25. Multiples of a triple also work: 6, 8, 10 and 9, 12, 15. Builders use the 3-4-5 rule to make a right angle at a corner: measure 3 m along one string and 4 m along the other, and the distance between the ends must be exactly 5 m.',
          'Pythagorean triples', ['3, 4, 5', '5, 12, 13', '8, 15, 17', 'builders: 3-4-5 makes a right angle'])],
  revs=[('tb', 'What are some Pythagorean triples?', ['a', 'b', 'c'], [['3', '4', '5'], ['5', '12', '13'], ['8', '15', '17'], ['7', '24', '25'], ['6', '8', '10']], False)],
  prac=[('A triangle has sides 9 cm, 12 cm and a hypotenuse. Find the hypotenuse in cm.', '15', '9² + 12² = 225.', ['15'])],
  quiz=[('m', 'Which set of numbers makes a right-angled triangle?', '5, 12, 13', ['5, 6, 7', '4, 5, 6', '6, 7, 10']), ('t', 'Doubling a Pythagorean triple gives another triple.', True)]),

 # ---------------------------------------------------------------- 3.2 Length
 ('3-2', 1): dict(
  beats=[('We measure length with a ruler, a tape measure, a trundle wheel or a measuring chain. Use a ruler for small lengths in mm and cm, a tape for rooms and a trundle wheel for roads and fields. Before measuring, estimate: a door is about 2 m high and a pace is about 1 m. An estimate helps you notice if a measurement is wrong.',
          'Measuring and estimating', ['ruler: mm and cm', 'tape measure: rooms', 'trundle wheel: roads', 'estimate first'])],
  revs=[('ul', 'How do we measure and convert length?', ['Units: <b>km, m, cm, mm</b>.', 'Smaller unit: <b>multiply</b>; larger unit: <b>divide</b>.', 'Choose the <b>right instrument</b> and estimate first.'], False)],
  prac=[('Change 4.2 km to metres. Type the number (no spaces).', '4200', '× 1 000.', ['4200'])],
  quiz=[('m', 'Which instrument measures the length of a football pitch best?', 'trundle wheel', ['30 cm ruler', 'protractor', 'thermometer']), ('t', '1 km = 1 000 m.', True)]),
 ('3-2', 3): dict(
  beats=[('For a figure made of different parts, add the lengths of all the outside edges only. An L-shaped room with sides 8 m, 5 m, 3 m, 2 m, 5 m and 7 m has perimeter 8 + 5 + 3 + 2 + 5 + 7 = 30 m. Use any lengths that are not given: they come from subtracting the lengths you know. The perimeter of a regular polygon with n sides of length s is n × s.',
          'Perimeter of other shapes', ['add the outside edges only', 'L-shape: 8+5+3+2+5+7 = 30 m', 'regular polygon: n × s', 'rectangle: 2(l + w)'])],
  revs=[('ul', 'How do we find the perimeter of plane figures?', ['Perimeter is the <b>distance round</b> the edge.', 'Rectangle: <b>2(l + w)</b>; square: <b>4s</b>.', 'Add the <b>outside edges</b> of a combined figure.'], False)],
  prac=[('Find the perimeter of a regular hexagon of side 7 cm. Type the number.', '42', '6 × 7.', ['42'])],
  quiz=[('m', 'The perimeter of a square of side 9 cm is:', '36 cm', ['81 cm', '18 cm', '27 cm']), ('t', 'Perimeter is measured in square units.', False)]),
 ('3-2', 4): dict(
  beats=[('The circumference is the distance round a circle. For any circle, circumference ÷ diameter is about 3.14, which we call π (pi). In fraction form π is about 22/7. So C = πd or C = 2πr. To find the diameter from the circumference, divide: d = C ÷ π. A circle of circumference 44 cm and π = 22/7 has d = 44 ÷ 22/7 = 14 cm.',
          'The number π', ['C ÷ d ≈ 3.14', 'π ≈ 22/7 or 3.14', 'C = πd = 2πr', 'd = C ÷ π'])],
  revs=[('ul', 'How do we find the circumference of a circle?', ['<b>C = πd = 2πr</b>.', 'Use <b>π = 22/7</b> when the radius is a multiple of 7, otherwise <b>3.14</b>.', 'Find <b>d</b> from C by dividing by π.'], False)],
  prac=[('Find the diameter of a circle of circumference 44 cm. Use π = 22/7. Type the number.', '14', '44 ÷ 22/7.', ['14'])],
  quiz=[('m', 'C = 2πr uses:', 'the radius', ['the diameter', 'the area', 'the chord']), ('t', 'π is about 3.14.', True)]),

 # ---------------------------------------------------------------- 3.3 Area
 ('3-3', 2): dict(
  beats=[('The area of a triangle is half the base times the height: A = ½ × b × h. A triangle is half of a parallelogram, because two equal triangles fit together to make a parallelogram. A triangle with base 10 cm and height 6 cm has area ½ × 10 × 6 = 30 cm². The height is measured at a right angle to the base.',
          'Area of a triangle', ['A = ½ × b × h', '2 triangles = parallelogram', 'b = 10, h = 6', 'A = 30 cm²'])],
  revs=[('ul', 'What is the area of a triangle?', ['<b>A = ½ × base × height</b>.', 'The height is at a <b>right angle</b> to the base.', 'A triangle is <b>half a parallelogram</b>.'], False)],
  prac=[('Find the area of a triangle with base 10 cm and height 6 cm. Type the number.', '30', '½ × 10 × 6.', ['30'])],
  quiz=[('m', 'The area of a triangle of base 8 cm and height 5 cm:', '20 cm²', ['40 cm²', '13 cm²', '20 cm']), ('t', 'The area of a rhombus is base × height.', True)]),

 # ---------------------------------------------------------------- 3.4 Volume and capacity
 ('3-4', 2): dict(
  beats=[('Volume is the amount of space a solid takes up. We count cubes: a cuboid 4 cm long, 3 cm wide and 2 cm high holds 4 × 3 × 2 = 24 cubes of 1 cm³. Volume of a solid with a constant cross-section = area of the end × length. For a cylinder the end is a circle, so V = πr²h. Volume is in cubic units.',
          'Counting cubes', ['4 × 3 × 2 = 24 cubes', 'V = l × w × h', 'V = area of end × length', 'cylinder: V = πr²h'])],
  revs=[('ul', 'How do we find volume?', ['Cuboid: <b>V = l × w × h</b>; cube: <b>V = s³</b>.', 'Cylinder: <b>V = πr²h</b>.', 'The unit is <b>cubic</b>, for example cm³ or m³.'], False)],
  prac=[('Find the volume of a cuboid 4 cm by 3 cm by 2 cm. Type the number.', '24', '4 × 3 × 2.', ['24'])],
  quiz=[('m', 'The volume of a cube of side 3 cm is:', '27 cm³', ['9 cm³', '18 cm³', '27 cm²']), ('t', 'Volume is measured in cubic units.', True)]),
 ('3-4', 3): dict(
  beats=[('Capacity is how much a container can hold, measured in litres (l) and millilitres (ml). 1 litre = 1 000 ml and 1 litre = 1 000 cm³, so 1 ml = 1 cm³. A small bottle of 500 ml holds 500 cm³ and a water tank of 1 m³ holds 1 000 litres. We use litres for liquids and cubic units for the space a solid takes up.',
          'Litres and millilitres', ['1 l = 1 000 ml', '1 ml = 1 cm³', '1 m³ = 1 000 l', '500 ml = 0.5 l'])],
  revs=[('ul', 'How are volume and capacity related?', ['<b>1 litre = 1 000 cm³</b>.', '<b>1 m³ = 1 000 litres</b>.', 'Divide by 1 000 to change cm³ to <b>litres</b>.'], False)],
  prac=[('How many ml are in 2.5 litres? Type the number.', '2500', '× 1 000.', ['2500'])],
  quiz=[('m', '1 000 cm³ equals:', '1 litre', ['1 ml', '10 litres', '100 ml']), ('t', '1 ml = 1 cm³.', True)]),
}

GLOSS = {
 '2-1': [('Coefficient', 'The number in front of a letter, such as 3 in 3x.'), ('Constant', 'A term with no letter, such as 5 in 3x + 5.')],
 '2-2': [('Inverse operation', 'An operation that undoes another, such as subtracting to undo adding.')],
 '3-1': [('Pythagorean triple', 'Three whole numbers a, b, c with a² + b² = c², such as 3, 4, 5.')],
 '3-2': [('Pi (π)', 'The number circumference ÷ diameter, about 3.14 or 22/7.')],
}
