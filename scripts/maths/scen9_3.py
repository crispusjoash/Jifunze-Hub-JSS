"""Grade 9 Mathematics real-life scenario problems: 3.1 Area, 3.2 Volume of solids, 3.3 Mass, volume, weight and density. Step text is 'line | why'."""
WORKED = {}
def E(q, st, a): return (q, [tuple(s.split(' | ')) for s in st], a)

# ---------------- 3.1 Area
WORKED[('3-1', 1)] = [
 E('A hexagonal paving slab has sides of 10 cm. It splits into 6 triangles of base 10 cm and height 8.66 cm. Find the area of the slab.',
   ['One triangle = ½ × 10 × 8.66 | Half base times height.', '= 43.3 cm² | One triangle.', 'Slab = 6 × 43.3 | Six equal triangles.', '= 259.8 cm² | Area.'], '259.8 cm²'),
 E('A pentagonal flower bed has sides of 4 m. The distance from its centre to each side is 2.75 m. Find its area.',
   ['One triangle = ½ × 4 × 2.75 = 5.5 m² | Base times height ÷ 2.', 'Five triangles | A pentagon has five sides.', 'Area = 5 × 5.5 | Multiply.', '= 27.5 m² | Result.'], '27.5 m²'),
 E('A hexagonal gazebo floor has sides of 2 m. Find its area (height of each triangle = √3 m) and the cost of tiles at Ksh 1 200 per m².',
   ['Triangle = ½ × 2 × 1.732 = 1.732 m² | Height √3 = 1.732.', 'Floor = 6 × 1.732 = 10.39 m² | Six triangles.', 'Cost = 10.39 × 1 200 | Rate times area.', '= Ksh 12 470 (to the nearest Ksh 10) | Result.'], '10.39 m²; about Ksh 12 470')]
WORKED[('3-1', 2)] = [
 E('A closed mabati water tank is 2 m long, 1 m wide and 1.5 m high. Find the area of mabati needed and its cost at Ksh 600 per m².',
   ['Faces: 2 × 1, 2 × 1.5 and 1 × 1.5 (twice each) | Three pairs.', 'Area = 2(2 + 3 + 1.5) | Add and double.', '= 13 m² | Area.', 'Cost = 13 × 600 = 7 800 | Shillings.'], '13 m²; Ksh 7 800'),
 E('A tent is a triangular prism. Each end is a right-angled triangle with sides 3 m, 4 m and 5 m, and the tent is 6 m long. Find the canvas needed.',
   ['Two ends = 2 × ½ × 3 × 4 = 12 m² | Triangles.', 'Perimeter of the triangle = 12 m | 3 + 4 + 5.', 'Rectangles = 12 × 6 = 72 m² | Perimeter times length.', 'Total = 12 + 72 = 84 m² | Add.'], '84 m²'),
 E('An open trough is 2 m long, 0.5 m wide and 0.6 m deep. Paint covers 4 m² per litre. How many litres cover the outside and the inside?',
   ['Base = 2 × 0.5 = 1 m² | Floor.', 'Long sides = 2 × 2 × 0.6 = 2.4 m² | Two sides.', 'Short sides = 2 × 0.5 × 0.6 = 0.6 m² | Two ends.', 'One surface = 4 m²; both = 8 m² | Inside and outside.', 'Litres = 8 ÷ 4 = 2 | Divide.'], '2 litres')]
WORKED[('3-1', 3)] = [
 E('A roof is a square pyramid with base side 6 m and slant height 5 m. Mabati sheets cover 1.5 m² each. How many sheets are needed for the four sloping faces?',
   ['One face = ½ × 6 × 5 = 15 m² | Triangle.', 'Four faces = 4 × 15 = 60 m² | Total.', 'Sheets = 60 ÷ 1.5 | Area ÷ sheet area.', '= 40 sheets | Result.'], '40 sheets'),
 E('A pyramid tent has a square floor of side 4 m and vertical height 1.5 m. Find the slant height and the total canvas including the floor.',
   ['Slant² = 1.5² + 2² = 2.25 + 4 = 6.25 | Pythagoras with half the side.', 'Slant = 2.5 m | Square root.', 'Four faces = 4 × ½ × 4 × 2.5 = 20 m² | Triangles.', 'Total = 20 + 16 = 36 m² | Add the floor 4 × 4.'], '36 m²'),
 E('A pyramid monument has a square base of side 16 m and vertical height 15 m. Find its total surface area.',
   ['Half the base = 8 m | For Pythagoras.', 'Slant² = 15² + 8² = 225 + 64 = 289 | Slant height.', 'Slant = 17 m | Square root.', 'Faces = 4 × ½ × 16 × 17 = 544 m² | Four triangles.', 'Total = 544 + 256 = 800 m² | Add the base.'], '800 m²')]
WORKED[('3-1', 4)] = [
 E('A sprinkler waters a sector of radius 7 m and angle 120°. Find the area watered. Use π = 22/7.',
   ['Area = 120/360 × πr² | Sector formula.', '= 1/3 × 22/7 × 49 | Substitute.', '= 1/3 × 154 | πr² = 154.', '= 51.33 m² | Result.'], '51.33 m²'),
 E('A slice of a round cake is a sector of radius 14 cm and angle 45°. Find its top area. Use π = 22/7.',
   ['Area = 45/360 × 22/7 × 14 × 14 | Substitute.', '= 1/8 × 616 | πr² = 616.', '= 77 cm² | Result.', 'The whole cake top is 616 cm² | Check: 8 slices × 77.'], '77 cm²'),
 E('A chord subtends 90° at the centre of a circle of radius 10 cm. Find the area of the minor segment. Use π = 3.14.',
   ['Sector = 90/360 × 3.14 × 100 = 78.5 cm² | Quarter circle.', 'Triangle = ½ × 10 × 10 = 50 cm² | Right-angled triangle.', 'Segment = 78.5 − 50 | Sector minus triangle.', '= 28.5 cm² | Result.'], '28.5 cm²')]
WORKED[('3-1', 5)] = [
 E('A party hat is a cone with no base, radius 6 cm and slant height 15 cm. Find the paper needed. Use π = 3.14.',
   ['Curved area = πrl | No base.', '= 3.14 × 6 × 15 | Substitute.', '= 282.6 cm² | Multiply.', 'About 283 cm² of paper | Rounded.'], '282.6 cm²'),
 E('A cone-shaped paper cup has radius 7 cm and slant height 25 cm. Find the area of the curved surface. Use π = 22/7.',
   ['Curved area = πrl | Formula.', '= 22/7 × 7 × 25 | Substitute.', '= 22 × 25 | Cancel the 7s.', '= 550 cm² | Result.'], '550 cm²'),
 E('A rondavel roof is a cone of radius 3 m and vertical height 4 m. Thatch costs Ksh 200 per m². Find the cost. Use π = 3.14.',
   ['Slant² = 3² + 4² = 25 | Pythagoras.', 'Slant = 5 m | Square root.', 'Area = 3.14 × 3 × 5 = 47.1 m² | πrl.', 'Cost = 47.1 × 200 = 9 420 | Shillings.'], 'Ksh 9 420')]
WORKED[('3-1', 6)] = [
 E('A football has a radius of 11 cm. Find the area of its surface. Use π = 3.14.',
   ['Area = 4πr² | Formula.', '= 4 × 3.14 × 11 × 11 | Substitute.', '= 4 × 3.14 × 121 | 11² = 121.', '= 1 519.76 cm² | Result.'], '1 519.76 cm²'),
 E('A hemispherical dome has a radius of 7 m. Find its curved roof area. Use π = 22/7.',
   ['Curved area = 2πr² | Half of a sphere.', '= 2 × 22/7 × 7 × 7 | Substitute.', '= 2 × 22 × 7 | Cancel a 7.', '= 308 m² | Result.'], '308 m²'),
 E('A spherical tank has a diameter of 4 m. One litre of paint covers 10 m². How many litres cover it? Use π = 3.14.',
   ['Radius = 4 ÷ 2 = 2 m | Halve the diameter.', 'Area = 4 × 3.14 × 2 × 2 = 50.24 m² | 4πr².', 'Litres = 50.24 ÷ 10 = 5.02 | Divide.', 'Buy 6 litres | Whole litres.'], '6 litres')]
WORKED[('3-1', 7)] = [
 E('A lake on a map covers 18 whole squares and 14 part squares of 1 cm². The scale is 1 cm : 2 km. Estimate the real area.',
   ['Part squares count as half: 14 × ½ = 7 | Estimate.', 'Map area = 18 + 7 = 25 cm² | Add.', '1 cm² = 2 × 2 = 4 km² | Square the scale.', 'Real area = 25 × 4 = 100 km² | Result.'], 'About 100 km²'),
 E('A plot is measured every 5 m across. The widths are 0, 12, 18, 14 and 0 m. Estimate the area by the trapezium rule.',
   ['Area = width × [(first + last) ÷ 2 + the others] | Rule.', '= 5 × [0 + 12 + 18 + 14] | Substitute.', '= 5 × 44 | Add.', '= 220 m² | Result.'], 'About 220 m²'),
 E('A pond is split into 4 strips each 4 m wide with mid-ordinates 3, 5, 6 and 4 m. Estimate the area.',
   ['Area = width × sum of mid-ordinates | Rule.', '= 4 × (3 + 5 + 6 + 4) | Substitute.', '= 4 × 18 | Add.', '= 72 m² | Result.'], 'About 72 m²')]
WORKED[('3-1', 8)] = [
 E('A floor is 6 m by 4 m. Tiles are 40 cm by 40 cm. How many tiles are needed?',
   ['Floor = 6 × 4 = 24 m² | Area.', 'Tile = 0.4 × 0.4 = 0.16 m² | Same units.', 'Tiles = 24 ÷ 0.16 | Divide.', '= 150 tiles | Result.'], '150 tiles'),
 E('A room is 5 m by 4 m and 3 m high. It has a door and windows of 6 m² in all. One litre of paint covers 8 m². How many litres paint the walls?',
   ['Walls = 2(5 + 4) × 3 = 54 m² | Perimeter times height.', 'Paint area = 54 − 6 = 48 m² | Remove the openings.', 'Litres = 48 ÷ 8 | Divide.', '= 6 litres | Result.'], '6 litres'),
 E('A farm plot is 50 m by 40 m. Seed is sown at 25 kg per hectare (1 ha = 10 000 m²). How much seed is needed?',
   ['Area = 50 × 40 = 2 000 m² | Rectangle.', 'In hectares = 2 000 ÷ 10 000 = 0.2 ha | Convert.', 'Seed = 0.2 × 25 | Rate times area.', '= 5 kg | Result.'], '5 kg')]

# ---------------- 3.2 Volume of solids
WORKED[('3-2', 1)] = [
 E('A rectangular tank is 2 m long, 1.5 m wide and 1.2 m high. Find its capacity in m³ and litres.',
   ['Volume = 2 × 1.5 × 1.2 | Length × width × height.', '= 3.6 m³ | Multiply.', '1 m³ = 1 000 litres | Conversion.', '= 3 600 litres | Capacity.'], '3.6 m³ = 3 600 litres'),
 E('A feeding trough is a triangular prism. The triangle has base 0.6 m and height 0.4 m and the trough is 3 m long. Find its volume in litres.',
   ['End area = ½ × 0.6 × 0.4 = 0.12 m² | Triangle.', 'Volume = 0.12 × 3 | Area times length.', '= 0.36 m³ | Multiply.', '= 360 litres | × 1 000.'], '360 litres'),
 E('A maize store is a triangular prism with end triangle of base 4 m and height 1.5 m and length 6 m. Maize weighs 650 kg per m³. Find the mass stored when full.',
   ['End area = ½ × 4 × 1.5 = 3 m² | Triangle.', 'Volume = 3 × 6 = 18 m³ | Prism.', 'Mass = 18 × 650 | Rate times volume.', '= 11 700 kg | Result.'], '11 700 kg')]
WORKED[('3-2', 2)] = [
 E('A heap of sand is a pyramid with a square base of side 3 m and height 2 m. Find its volume.',
   ['Volume = ⅓ × base area × height | Formula.', 'Base = 3 × 3 = 9 m² | Square.', '= ⅓ × 9 × 2 | Substitute.', '= 6 m³ | Result.'], '6 m³'),
 E('The attic of a house is a pyramid on a 8 m by 6 m floor with a height of 3 m. Find the volume of air.',
   ['Base = 8 × 6 = 48 m² | Rectangle.', 'Volume = ⅓ × 48 × 3 | Substitute.', '= 48 m³ | 48 × 3 ÷ 3.', 'The air space is 48 m³ | Units.'], '48 m³'),
 E('A pyramid has a 5 cm by 6 cm base and volume 100 cm³. Find its height.',
   ['Base = 30 cm² | Rectangle.', '100 = ⅓ × 30 × h | Substitute.', '100 = 10h | ⅓ of 30.', 'h = 10 cm | Divide.'], '10 cm')]
WORKED[('3-2', 3)] = [
 E('A heap of grain is a cone of radius 1.5 m and height 1.2 m. Find its volume. Use π = 3.14.',
   ['V = ⅓πr²h | Formula.', '= ⅓ × 3.14 × 2.25 × 1.2 | r² = 2.25.', '= 3.14 × 0.9 | ⅓ × 2.25 × 1.2 = 0.9.', '= 2.826 m³ | Result.'], '2.826 m³'),
 E('A funnel is a cone of radius 3.5 cm and height 12 cm. Find the volume it holds. Use π = 22/7.',
   ['V = ⅓ × 22/7 × 3.5 × 3.5 × 12 | Substitute.', '= 22/7 × 12.25 × 4 | ⅓ of 12 = 4.', '= 22 × 1.75 × 4 | 12.25 ÷ 7 = 1.75.', '= 154 cm³ | Result.'], '154 cm³'),
 E('A rondavel roof is a cone of radius 3 m and height 4 m. Find the volume of the roof space. Use π = 3.14.',
   ['V = ⅓ × 3.14 × 3 × 3 × 4 | Substitute.', '= 3.14 × 12 | ⅓ × 9 × 4 = 12.', '= 37.68 m³ | Multiply.', 'The roof space is 37.68 m³ | Units.'], '37.68 m³')]
WORKED[('3-2', 4)] = [
 E('A plastic basin is a frustum with top radius 20 cm, bottom radius 10 cm and height 30 cm. Find its capacity in litres. Use π = 3.14.',
   ['Small cone height x: x ÷ (x + 30) = 10 ÷ 20 | Similar cones.', 'x = 30, so the large cone has height 60 cm | Solve.', 'Large = ⅓ × 3.14 × 400 × 60 = 25 120 cm³ | Cone.', 'Small = ⅓ × 3.14 × 100 × 30 = 3 140 cm³ | Cone.', 'Frustum = 21 980 cm³ = 21.98 litres | Subtract.'], '21.98 litres'),
 E('A flower pot has top radius 6 cm, bottom radius 4 cm and height 10 cm. Find its volume. Use π = 3.14.',
   ['x ÷ (x + 10) = 4 ÷ 6, so x = 20 | Small cone height.', 'Large cone: height 30, radius 6 | Complete the cone.', 'Large = ⅓ × 3.14 × 36 × 30 = 1 130.4 | Cone.', 'Small = ⅓ × 3.14 × 16 × 20 = 334.9 | Cone.', 'Frustum = 795.5 cm³ | Subtract.'], '795.5 cm³'),
 E('A cup has top radius 4 cm, bottom radius 3 cm and height 8 cm. Find its volume. Use π = 3.14.',
   ['x ÷ (x + 8) = 3 ÷ 4, so x = 24 | Small cone height.', 'Large cone: height 32, radius 4 | Complete.', 'Large = ⅓ × 3.14 × 16 × 32 = 535.9 | Cone.', 'Small = ⅓ × 3.14 × 9 × 24 = 226.1 | Cone.', 'Frustum = 309.8 cm³ | Subtract.'], '309.8 cm³')]
WORKED[('3-2', 5)] = [
 E('A football has radius 11 cm. Find its volume. Use π = 22/7.',
   ['V = 4/3 πr³ | Formula.', '= 4/3 × 22/7 × 11³ | Substitute.', '11³ = 1 331 | Cube.', '= 5 577.5 cm³ | Calculate.'], '5 577.5 cm³'),
 E('A spherical tank has radius 1.5 m. Find its capacity in litres. Use π = 3.14.',
   ['V = 4/3 × 3.14 × 1.5³ | Substitute.', '1.5³ = 3.375 | Cube.', '= 4 × 3.14 × 1.125 = 14.13 m³ | 3.375 ÷ 3 = 1.125.', '= 14 130 litres | × 1 000.'], '14 130 litres'),
 E('Eight spheres of radius 3 cm are melted into one sphere. Find its radius.',
   ['One small volume ∝ 3³ = 27 | Volumes scale with r³.', 'Total ∝ 8 × 27 = 216 | Eight of them.', 'R³ = 216 | One large sphere.', 'R = 6 cm | Cube root.'], '6 cm')]
WORKED[('3-2', 6)] = [
 E('Which holds more: a cylinder of radius 0.5 m and height 1.2 m or a box 1 m by 0.8 m by 1 m? Use π = 3.14.',
   ['Cylinder = 3.14 × 0.5² × 1.2 | πr²h.', '= 3.14 × 0.25 × 1.2 = 0.942 m³ | Multiply.', 'Box = 1 × 0.8 × 1 = 0.8 m³ | Cuboid.', 'The cylinder holds more | 0.942 > 0.8.'], 'The cylinder'),
 E('A jerrican holds 20 litres. Will a box 25 cm by 20 cm by 40 cm hold the same?',
   ['Volume = 25 × 20 × 40 | Cuboid.', '= 20 000 cm³ | Multiply.', '1 litre = 1 000 cm³ | Conversion.', '= 20 litres | Same capacity.'], 'Yes, 20 litres'),
 E('A pump fills a 3 m³ tank at 50 litres per minute. How long does it take?',
   ['3 m³ = 3 000 litres | Convert.', 'Time = 3 000 ÷ 50 | Volume ÷ rate.', '= 60 minutes | Divide.', '= 1 hour | Result.'], '1 hour')]

# ---------------- 3.3 Mass, volume, weight and density
WORKED[('3-3', 1)] = [
 E('A farmer harvests 2.5 tonnes of maize. How many 100 kg bags is that?',
   ['1 tonne = 1 000 kg | Conversion.', '2.5 × 1 000 = 2 500 kg | Multiply.', 'Bags = 2 500 ÷ 100 | Divide.', '= 25 bags | Result.'], '25 bags'),
 E('A tablet has 500 mg of medicine. A patient takes 3 tablets a day for 5 days. How many grams is that?',
   ['1 g = 1 000 mg, so 500 mg = 0.5 g | Convert.', 'Tablets = 3 × 5 = 15 | Count.', 'Mass = 15 × 0.5 | Multiply.', '= 7.5 g | Result.'], '7.5 g'),
 E('A lorry can carry 7 tonnes. How many 50 kg bags of cement can it carry?',
   ['7 tonnes = 7 000 kg | Convert.', 'Bags = 7 000 ÷ 50 | Divide.', '= 140 | Result.', '140 × 50 = 7 000 | Check.'], '140 bags')]
WORKED[('3-3', 2)] = [
 E('Mr Otieno has a mass of 70 kg. Find his weight on Earth. (g = 10 N/kg)',
   ['Weight = mass × g | Formula.', '= 70 × 10 | Substitute.', '= 700 N | Multiply.', 'His mass stays 70 kg | Mass does not change.'], '700 N'),
 E('A lift can support a load of at most 5 000 N. Find the greatest mass it can carry. (g = 10 N/kg)',
   ['Mass = weight ÷ g | Rearrange.', '= 5 000 ÷ 10 | Substitute.', '= 500 kg | Divide.', 'About 7 adults of 70 kg | Interpret.'], '500 kg'),
 E('A rock has a mass of 25 kg. Find its weight on the Moon (g = 1.6 N/kg) and on Earth (g = 10 N/kg).',
   ['Moon: 25 × 1.6 = 40 N | Weight there.', 'Earth: 25 × 10 = 250 N | Weight here.', 'Ratio = 250 ÷ 40 = 6.25 | Compare.', 'The mass is 25 kg in both places | Does not change.'], '40 N on the Moon; 250 N on Earth')]
WORKED[('3-3', 3)] = [
 E('A gold bar has a mass of 1 930 g and a volume of 100 cm³. Find its density.',
   ['Density = mass ÷ volume | Formula.', '= 1 930 ÷ 100 | Substitute.', '= 19.3 g/cm³ | Divide.', 'Gold is very dense | Compare water at 1.'], '19.3 g/cm³'),
 E('Cooking oil has a density of 920 kg/m³. Find the mass of 0.05 m³ of oil.',
   ['Mass = density × volume | Rearrange.', '= 920 × 0.05 | Substitute.', '= 46 kg | Multiply.', '0.05 m³ = 50 litres | Check: about 0.92 kg per litre.'], '46 kg'),
 E('A piece of wood has a mass of 540 g and density 0.6 g/cm³. Find its volume.',
   ['Volume = mass ÷ density | Rearrange.', '= 540 ÷ 0.6 | Substitute.', '= 900 cm³ | Divide.', 'Check: 0.6 × 900 = 540 | Verify.'], '900 cm³')]
WORKED[('3-3', 4)] = [
 E('Petrol has a density of 0.74 g/cm³. A tank holds 40 litres. Find the mass of the petrol.',
   ['40 litres = 40 000 cm³ | 1 litre = 1 000 cm³.', 'Mass = 0.74 × 40 000 | Density × volume.', '= 29 600 g | Multiply.', '= 29.6 kg | Convert.'], '29.6 kg'),
 E('5 litres of milk have a mass of 5.15 kg. Find the density in g/cm³.',
   ['Volume = 5 000 cm³ | 5 litres.', 'Mass = 5 150 g | Convert.', 'Density = 5 150 ÷ 5 000 | Mass ÷ volume.', '= 1.03 g/cm³ | Result.'], '1.03 g/cm³'),
 E('A mixture has 200 cm³ of liquid A (0.8 g/cm³) and 300 cm³ of liquid B (1.0 g/cm³). Find the density of the mixture.',
   ['Mass A = 0.8 × 200 = 160 g | First liquid.', 'Mass B = 1.0 × 300 = 300 g | Second liquid.', 'Total mass 460 g; total volume 500 cm³ | Add.', 'Density = 460 ÷ 500 = 0.92 g/cm³ | Result.'], '0.92 g/cm³')]
WORKED[('3-3', 5)] = [
 E('Oil has a density of 0.92 g/cm³ and water 1.0 g/cm³. Will oil float on water? Explain.',
   ['Compare the densities | Smaller floats.', '0.92 is less than 1.0 | Oil is less dense.', 'So the oil floats | Interpret.', 'This is why an oil spill spreads on the surface | Application.'], 'Yes, oil floats'),
 E('Ice has a density of 0.9 g/cm³ in water of 1.0 g/cm³. What fraction of an iceberg is below the water?',
   ['Submerged = ice ÷ water density | Rule for floating.', '= 0.9 ÷ 1.0 | Substitute.', '= 0.9 = 9/10 | Result.', 'Only 1/10 shows above the water | Interpret.'], '9/10'),
 E('A ship\'s hull of volume 2 000 m³ has a mass of 1 500 tonnes. Will it float in sea water (1 025 kg/m³)? Find its density.',
   ['Mass = 1 500 000 kg | Convert.', 'Density = 1 500 000 ÷ 2 000 | Mass ÷ volume.', '= 750 kg/m³ | Result.', '750 is less than 1 025, so it floats | Compare.'], 'Yes, it floats (750 kg/m³)')]
