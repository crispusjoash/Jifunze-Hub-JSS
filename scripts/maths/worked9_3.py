"""Worked examples for Grade 9 Mathematics, strand 3 (Measurements): area, volume, mass and density."""
WORKED = {}

# ---------------- 3.1 Area
WORKED[('3-1', 1)] = [
 ('A regular hexagon has side 6 cm. It splits into six triangles, each of base 6 cm and height 5.2 cm. Find its area.', [('Area of one triangle = ½ × base × height', 'Formula.'), ('= ½ × 6 × 5.2 = 15.6 cm²', 'One triangle.'), ('Hexagon = 6 × 15.6', 'Six equal triangles.'), ('= 93.6 cm²', 'Multiply.')], '93.6 cm²'),
 ('A regular pentagon has side 10 cm and the distance from the centre to a side is 6.9 cm. Find its area.', [('Split into 5 triangles with base 10 and height 6.9', 'Join the centre to the corners.'), ('One triangle = ½ × 10 × 6.9 = 34.5 cm²', 'Area of one.'), ('Pentagon = 5 × 34.5', 'Five triangles.'), ('= 172.5 cm²', 'Multiply.')], '172.5 cm²'),
 ('A regular hexagon has side 8 cm. Find its area, giving the answer to 1 decimal place.', [('Each of the 6 triangles is equilateral with side 8', 'The sides from the centre equal the side.'), ('Height = √(8² − 4²) = √48 = 6.93 cm', 'Pythagoras on half the triangle.'), ('One triangle = ½ × 8 × 6.93 = 27.72 cm²', 'Area of one.'), ('Hexagon = 6 × 27.72 = 166.3 cm²', 'Multiply.')], '166.3 cm²')]
WORKED[('3-1', 2)] = [
 ('Find the surface area of a cuboid 5 cm by 4 cm by 3 cm.', [('Faces: 5 × 4, 5 × 3 and 4 × 3, each twice', 'Three pairs of faces.'), ('Area = 2(20 + 15 + 12)', 'Add the three face areas, double.'), ('= 2 × 47 = 94 cm²', 'Calculate.')], '94 cm²'),
 ('A triangular prism has a right-angled triangle of sides 3, 4 and 5 cm at its ends and is 10 cm long. Find its surface area.', [('Two triangles = 2 × ½ × 3 × 4 = 12 cm²', 'The ends.'), ('Perimeter of the triangle = 3 + 4 + 5 = 12 cm', 'Rectangles wrap round it.'), ('Rectangles = 12 × 10 = 120 cm²', 'Perimeter times length.'), ('Total = 12 + 120 = 132 cm²', 'Add.')], '132 cm²'),
 ('An open box 20 cm by 10 cm by 8 cm has no lid. Find the area of material used.', [('Base = 20 × 10 = 200 cm²', 'One face at the bottom.'), ('Two long sides = 2 × 20 × 8 = 320 cm²', 'Front and back.'), ('Two short sides = 2 × 10 × 8 = 160 cm²', 'Left and right.'), ('Total = 200 + 320 + 160 = 680 cm²', 'No lid, so no top.')], '680 cm²')]
WORKED[('3-1', 3)] = [
 ('A square pyramid has a base of side 6 cm and slant height 5 cm. Find its surface area.', [('Base = 6 × 6 = 36 cm²', 'The square.'), ('One triangle = ½ × 6 × 5 = 15 cm²', 'Slant height is the triangle height.'), ('Four triangles = 4 × 15 = 60 cm²', 'Four faces.'), ('Total = 36 + 60 = 96 cm²', 'Add.')], '96 cm²'),
 ('A pyramid has a rectangular base 8 cm by 6 cm. The triangles on the 8 cm edges have height 5 cm and those on the 6 cm edges have height 6 cm. Find its surface area.', [('Base = 8 × 6 = 48 cm²', 'Rectangle.'), ('Two triangles = 2 × ½ × 8 × 5 = 40 cm²', 'On the 8 cm edges.'), ('Two triangles = 2 × ½ × 6 × 6 = 36 cm²', 'On the 6 cm edges.'), ('Total = 48 + 40 + 36 = 124 cm²', 'Add.')], '124 cm²'),
 ('A square pyramid has a base of side 10 cm and a vertical height of 12 cm. Find its surface area.', [('Slant height² = 12² + 5² = 144 + 25 = 169', 'Half the base is 5 cm.'), ('Slant height = 13 cm', 'Square root.'), ('Four triangles = 4 × ½ × 10 × 13 = 260 cm²', 'Sides.'), ('Total = 100 + 260 = 360 cm²', 'Add the base 10 × 10.')], '360 cm²')]
WORKED[('3-1', 4)] = [
 ('Find the area of a sector of radius 7 cm and angle 90°. Use π = 22/7.', [('Area = θ/360 × πr²', 'Formula.'), ('= 90/360 × 22/7 × 7 × 7', 'Substitute.'), ('= 1/4 × 154', 'πr² = 154.'), ('= 38.5 cm²', 'Quarter of 154.')], '38.5 cm²'),
 ('Find the area of a sector of radius 6 cm and angle 60°. Use π = 3.14.', [('Area = 60/360 × 3.14 × 6 × 6', 'Substitute.'), ('= 1/6 × 113.04', 'πr² = 113.04.'), ('= 18.84 cm²', 'Divide by 6.')], '18.84 cm²'),
 ('Find the area of the segment cut off by a chord that subtends 60° at the centre of a circle of radius 6 cm. Use π = 3.14.', [('Sector = 18.84 cm²', 'From the example above.'), ('Triangle = ½ × 6 × 6 × sin 60° = 18 × 0.866 = 15.59 cm²', 'Triangle formed by the radii and the chord.'), ('Segment = sector − triangle', 'Remove the triangle.'), ('= 18.84 − 15.59 = 3.25 cm²', 'Subtract.')], '3.25 cm²')]
WORKED[('3-1', 5)] = [
 ('Find the total surface area of a cone of radius 7 cm and slant height 10 cm. Use π = 22/7.', [('Total = πr² + πrl', 'Base plus curved surface.'), ('πr² = 22/7 × 49 = 154', 'Base.'), ('πrl = 22/7 × 7 × 10 = 220', 'Curved part.'), ('Total = 154 + 220 = 374 cm²', 'Add.')], '374 cm²'),
 ('A cone has radius 3 cm and slant height 5 cm. Find its total surface area. Use π = 3.14.', [('πr² = 3.14 × 9 = 28.26', 'Base.'), ('πrl = 3.14 × 3 × 5 = 47.1', 'Curved part.'), ('Total = 28.26 + 47.1 = 75.36 cm²', 'Add.')], '75.36 cm²'),
 ('A cone has radius 6 cm and vertical height 8 cm. Find its total surface area. Use π = 3.14.', [('l² = 6² + 8² = 100', 'Pythagoras.'), ('l = 10 cm', 'Slant height.'), ('Total = πr(r + l) = 3.14 × 6 × 16', 'Factor the formula.'), ('= 301.44 cm²', 'Multiply.')], '301.44 cm²')]
WORKED[('3-1', 6)] = [
 ('Find the surface area of a sphere of radius 7 cm. Use π = 22/7.', [('Area = 4πr²', 'Formula.'), ('= 4 × 22/7 × 7 × 7', 'Substitute.'), ('= 4 × 22 × 7', 'Cancel one 7.'), ('= 616 cm²', 'Multiply.')], '616 cm²'),
 ('A ball has diameter 7 cm. Find its surface area. Use π = 22/7.', [('Radius = 7 ÷ 2 = 3.5 cm', 'Halve the diameter.'), ('Area = 4 × 22/7 × 3.5 × 3.5', 'Substitute.'), ('= 4 × 22 × 1.75', '3.5 × 3.5 ÷ 7 = 1.75.'), ('= 154 cm²', 'Multiply.')], '154 cm²'),
 ('Find the total surface area of a solid hemisphere of radius 7 cm. Use π = 22/7.', [('Curved surface = 2πr²', 'Half a sphere.'), ('Flat circle = πr²', 'The base.'), ('Total = 3πr² = 3 × 22/7 × 49', 'Add the two parts.'), ('= 462 cm²', 'Calculate.')], '462 cm²')]
WORKED[('3-1', 7)] = [
 ('A shape on squared paper covers 12 whole squares and 8 part squares (each square is 1 cm²). Estimate its area.', [('Whole squares = 12', 'Count them.'), ('Part squares count as half each: 8 × ½ = 4', 'Estimate.'), ('Area ≈ 12 + 4 = 16 cm²', 'Add.')], 'About 16 cm²'),
 ('A field is split into 4 strips each 2 m wide. The lengths across at the edges are 0, 3, 5, 4 and 0 m. Estimate the area by the trapezium rule.', [('Area = width × [(first + last) ÷ 2 + the middle ones]', 'Trapezium rule.'), ('= 2 × [(0 + 0) ÷ 2 + 3 + 5 + 4]', 'Substitute.'), ('= 2 × 12', 'Add.'), ('= 24 m²', 'Multiply.')], 'About 24 m²'),
 ('A shape is divided into 4 strips each 3 cm wide with mid-ordinates 2, 4, 5 and 3 cm. Estimate the area.', [('Area = width × sum of the mid-ordinates', 'Mid-ordinate rule.'), ('= 3 × (2 + 4 + 5 + 3)', 'Substitute.'), ('= 3 × 14', 'Add.'), ('= 42 cm²', 'Multiply.')], 'About 42 cm²')]

# ---------------- 3.2 Volume of solids
WORKED[('3-2', 1)] = [
 ('Find the volume of a cuboid 6 cm by 4 cm by 3 cm.', [('Volume = length × width × height', 'Formula.'), ('= 6 × 4 × 3', 'Substitute.'), ('= 72 cm³', 'Multiply.')], '72 cm³'),
 ('A triangular prism has a triangle of base 6 cm and height 4 cm at its ends and is 10 cm long. Find its volume.', [('Area of the end = ½ × 6 × 4 = 12 cm²', 'The triangle.'), ('Volume = area of end × length', 'Prism formula.'), ('= 12 × 10 = 120 cm³', 'Multiply.')], '120 cm³'),
 ('A tent is a triangular prism with a triangle of base 2.4 m and height 1.5 m and is 3 m long. Find the volume of air inside.', [('Area of the end = ½ × 2.4 × 1.5 = 1.8 m²', 'The triangle.'), ('Volume = 1.8 × 3', 'Area times length.'), ('= 5.4 m³', 'Multiply.')], '5.4 m³')]
WORKED[('3-2', 2)] = [
 ('Find the volume of a pyramid with a square base of side 6 cm and height 10 cm.', [('Volume = ⅓ × base area × height', 'Pyramid formula.'), ('Base area = 6 × 6 = 36 cm²', 'The square.'), ('V = ⅓ × 36 × 10', 'Substitute.'), ('= 120 cm³', 'Calculate.')], '120 cm³'),
 ('Find the volume of a pyramid with a rectangular base 8 cm by 5 cm and height 9 cm.', [('Base area = 8 × 5 = 40 cm²', 'Rectangle.'), ('V = ⅓ × 40 × 9', 'Substitute.'), ('= 120 cm³', '40 × 9 ÷ 3.')], '120 cm³'),
 ('A pyramid has a rectangular base 5 cm by 6 cm and volume 150 cm³. Find its height.', [('Base area = 5 × 6 = 30 cm²', 'Rectangle.'), ('150 = ⅓ × 30 × h', 'Substitute.'), ('150 = 10h', '⅓ of 30 is 10.'), ('h = 15 cm', 'Divide by 10.')], '15 cm')]
WORKED[('3-2', 3)] = [
 ('Find the volume of a cone of radius 7 cm and height 12 cm. Use π = 22/7.', [('V = ⅓ πr²h', 'Formula.'), ('= ⅓ × 22/7 × 7 × 7 × 12', 'Substitute.'), ('= 22 × 7 × 4', 'Cancel.'), ('= 616 cm³', 'Multiply.')], '616 cm³'),
 ('Find the volume of a cone of radius 3 cm and height 4 cm. Use π = 3.14.', [('V = ⅓ × 3.14 × 3 × 3 × 4', 'Substitute.'), ('= 3.14 × 12', '⅓ × 9 × 4 = 12.'), ('= 37.68 cm³', 'Multiply.')], '37.68 cm³'),
 ('A cone of radius 7 cm has volume 462 cm³. Find its height. Use π = 22/7.', [('462 = ⅓ × 22/7 × 49 × h', 'Substitute.'), ('462 = 154/3 × h', '22 × 7 = 154, then ÷ 3.'), ('h = 462 × 3 ÷ 154', 'Make h the subject.'), ('h = 9 cm', 'Calculate.')], '9 cm')]
WORKED[('3-2', 4)] = [
 ('A cone of height 12 cm and radius 6 cm has a small cone of height 6 cm and radius 3 cm cut off the top. Find the volume of the frustum. Use π = 3.14.', [('Large cone = ⅓ × 3.14 × 36 × 12 = 452.16', 'Whole cone.'), ('Small cone = ⅓ × 3.14 × 9 × 6 = 56.52', 'The top that was cut off.'), ('Frustum = 452.16 − 56.52', 'Subtract.'), ('= 395.64 cm³', 'Result.')], '395.64 cm³'),
 ('A cone of height 20 cm and radius 8 cm has a cone of height 10 cm and radius 4 cm cut off the top. Find the volume of the frustum. Use π = 3.14.', [('Large cone = ⅓ × 3.14 × 64 × 20 = 1 339.73', 'Whole cone.'), ('Small cone = ⅓ × 3.14 × 16 × 10 = 167.47', 'Top.'), ('Frustum = 1 339.73 − 167.47', 'Subtract.'), ('= 1 172.26 cm³', 'Result, about 1 172.3.')], 'About 1 172.3 cm³'),
 ('A bucket is a frustum of top radius 14 cm, bottom radius 7 cm and height 12 cm. Find its capacity in litres. Use π = 22/7.', [('Complete the cone: small cone height x, x ÷ (x + 12) = 7 ÷ 14', 'Similar triangles.'), ('x = 12, so the large cone has height 24 cm', 'Solve.'), ('Large cone = ⅓ × 22/7 × 196 × 24 = 4 928 cm³', 'Radius 14.'), ('Small cone = ⅓ × 22/7 × 49 × 12 = 616 cm³', 'Radius 7, height 12.'), ('Frustum = 4 928 − 616 = 4 312 cm³ = 4.312 litres', '1 000 cm³ = 1 litre.')], '4.312 litres')]
WORKED[('3-2', 5)] = [
 ('Find the volume of a sphere of radius 3 cm. Use π = 3.14.', [('V = 4/3 πr³', 'Formula.'), ('= 4/3 × 3.14 × 3 × 3 × 3', 'Substitute.'), ('= 4 × 3.14 × 9', '27 ÷ 3 = 9.'), ('= 113.04 cm³', 'Multiply.')], '113.04 cm³'),
 ('Find the volume of a ball of radius 7 cm. Use π = 22/7.', [('V = 4/3 × 22/7 × 7 × 7 × 7', 'Substitute.'), ('= 4 × 22 × 49 ÷ 3', 'Cancel one 7.'), ('= 4 312 ÷ 3', 'Multiply.'), ('= 1 437.3 cm³', 'Divide.')], '1 437.3 cm³'),
 ('A sphere has volume 36π cm³. Find its radius.', [('4/3 πr³ = 36π', 'Set up.'), ('4/3 r³ = 36', 'Divide by π.'), ('r³ = 36 × 3/4 = 27', 'Make r³ the subject.'), ('r = ∛27 = 3 cm', 'Cube root.')], '3 cm')]

# ---------------- 3.3 Mass, volume, weight and density
WORKED[('3-3', 1)] = [
 ('Change 3.5 kg to grams and 4 500 g to kg.', [('1 kg = 1 000 g', 'The relation.'), ('3.5 × 1 000 = 3 500 g', 'To a smaller unit, multiply.'), ('4 500 ÷ 1 000 = 4.5 kg', 'To a larger unit, divide.')], '3 500 g and 4.5 kg'),
 ('Change 2.4 tonnes to kg and 750 kg to tonnes.', [('1 tonne = 1 000 kg', 'The relation.'), ('2.4 × 1 000 = 2 400 kg', 'Multiply.'), ('750 ÷ 1 000 = 0.75 tonnes', 'Divide.')], '2 400 kg and 0.75 tonnes'),
 ('A lorry carries 12 sacks of maize of 90 kg each. Find the total mass in tonnes.', [('Total = 12 × 90', 'Multiply.'), ('= 1 080 kg', 'Calculate.'), ('= 1 080 ÷ 1 000 = 1.08 tonnes', 'Convert to tonnes.')], '1.08 tonnes')]
WORKED[('3-3', 2)] = [
 ('Find the weight of a 5 kg bag of flour on Earth. (g = 10 N/kg)', [('Weight = mass × g', 'Formula.'), ('= 5 × 10', 'Substitute.'), ('= 50 N', 'Multiply.')], '50 N'),
 ('A load has weight 360 N. Find its mass. (g = 10 N/kg)', [('Mass = weight ÷ g', 'Rearrange.'), ('= 360 ÷ 10', 'Substitute.'), ('= 36 kg', 'Divide.')], '36 kg'),
 ('An astronaut has mass 60 kg. Find the weight on Earth (g = 10 N/kg) and on the Moon (g = 1.6 N/kg).', [('Earth: 60 × 10 = 600 N', 'Weight on Earth.'), ('Moon: 60 × 1.6 = 96 N', 'Weight on the Moon.'), ('The mass is 60 kg in both places', 'Mass does not change, weight does.')], '600 N on Earth, 96 N on the Moon')]
WORKED[('3-3', 3)] = [
 ('A metal block has mass 200 g and volume 50 cm³. Find its density.', [('Density = mass ÷ volume', 'Formula.'), ('= 200 ÷ 50', 'Substitute.'), ('= 4 g/cm³', 'Divide.')], '4 g/cm³'),
 ('Aluminium has density 2.7 g/cm³. Find the mass of 40 cm³ of it.', [('Mass = density × volume', 'Rearrange.'), ('= 2.7 × 40', 'Substitute.'), ('= 108 g', 'Multiply.')], '108 g'),
 ('A block 10 cm by 5 cm by 4 cm has mass 1.6 kg. Find its density in g/cm³.', [('Volume = 10 × 5 × 4 = 200 cm³', 'Cuboid.'), ('Mass = 1.6 × 1 000 = 1 600 g', 'Change to grams.'), ('Density = 1 600 ÷ 200', 'Substitute.'), ('= 8 g/cm³', 'Divide.')], '8 g/cm³')]
WORKED[('3-3', 4)] = [
 ('Iron has density 7.8 g/cm³. Find the mass of 250 cm³ of iron.', [('Mass = density × volume', 'Formula.'), ('= 7.8 × 250', 'Substitute.'), ('= 1 950 g (1.95 kg)', 'Multiply.')], '1 950 g'),
 ('An object has mass 300 g and volume 400 cm³. Will it float in water (density 1 g/cm³)?', [('Density = 300 ÷ 400', 'Find the density.'), ('= 0.75 g/cm³', 'Divide.'), ('0.75 is less than 1', 'Compare with water.')], 'Yes, it floats'),
 ('An alloy is made of 60 cm³ of metal A (density 8 g/cm³) and 40 cm³ of metal B (density 5 g/cm³). Find the density of the alloy.', [('Mass of A = 8 × 60 = 480 g', 'Mass of each metal.'), ('Mass of B = 5 × 40 = 200 g', 'Second metal.'), ('Total mass = 680 g; total volume = 100 cm³', 'Add.'), ('Density = 680 ÷ 100 = 6.8 g/cm³', 'Total mass over total volume.')], '6.8 g/cm³')]
