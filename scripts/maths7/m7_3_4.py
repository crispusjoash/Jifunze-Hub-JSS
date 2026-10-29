"""Grade 7 Mathematics 3.4 Volume and Capacity (KICD design: 8 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-4', 'Volume and Capacity'
KIQ = ['Why do we measure volume and capacity?', 'Where do we use volume and capacity in real life?']
OUT = [('a', 'Use the cubic metre and convert between m³ and cm³'), ('b', 'Work out the volume of cubes, cuboids and cylinders'), ('c', 'Relate volume to capacity in litres'), ('d', 'Work out the capacity of containers in real life')]
GLOSS = [('Volume', 'The amount of space an object takes up, measured in cubic units.'), ('Capacity', 'The amount of liquid a container can hold, measured in litres or millilitres.'), ('Cubic metre', 'The volume of a cube with sides of 1 metre, written m³.'), ('Cuboid', 'A solid with six rectangular faces, like a box.'), ('Cylinder', 'A solid with two equal circular ends and a curved side, like a tin.'), ('Litre', 'A unit of capacity; 1 litre = 1 000 cm³.')]
T = [
 dict(name='Cubic Units',
  beats=[('Volume is the space a solid takes up. A cube of side 1 cm has a volume of 1 cm³. A cube of side 1 m has volume 1 m³. Because 1 m = 100 cm, 1 m³ = 100 × 100 × 100 = 1 000 000 cm³.', 'Cubic units', ['1 cm³: cube of side 1 cm', '1 m³: cube of side 1 m', '1 m³ = 100 × 100 × 100', '= 1 000 000 cm³']),
         ('To change m³ to cm³ multiply by 1 000 000. 2.5 m³ = 2 500 000 cm³. To change cm³ to m³ divide by 1 000 000. 4 000 000 cm³ = 4 m³. Always give the unit with a cube: cm³ or m³.', 'Converting', ['2.5 m³ = 2 500 000 cm³', '4 000 000 cm³ = 4 m³', 'm³ → cm³: × 1 000 000', 'cm³ → m³: ÷ 1 000 000'])],
  prac=[('Change 3 m³ to cm³.', '3000000', '× 1 000 000.', ['3000000']), ('Change 8 000 000 cm³ to m³.', '8', '÷ 1 000 000.', ['8']), ('Change 0.5 m³ to cm³.', '500000', '× 1 000 000.', ['500000']), ('How many cm³ are in 1 m³?', '1000000', '100 × 100 × 100.', ['1000000'])],
  rev=('ul', 'What are cubic units?', ['<b>1 cm³</b> is the volume of a cube of side 1 cm.', '<b>1 m³ = 1 000 000 cm³</b>.', 'Multiply to change to a smaller unit; divide to change to a larger unit.'], False),
  ex=('Express 6.2 m³ in cm³. (1 mark)', '6 200 000 cm³.'),
  quiz=[('m', '1 m³ =', '1 000 000 cm³', ['1 000 cm³', '100 cm³', '10 000 cm³']), ('m', '5 000 000 cm³ =', '5 m³', ['50 m³', '0.5 m³', '5 000 m³']), ('t', 'Volume is measured in cubic units.', True)]),
 dict(name='Volume of Solids',
  beats=[('The volume of a cube is side × side × side. A cube of side 4 cm has volume 4 × 4 × 4 = 64 cm³. The volume of a cuboid is length × width × height. A box 10 cm by 6 cm by 5 cm has volume 300 cm³. In general volume = area of base × height.', 'Cube and cuboid', ['cube: s × s × s', 's = 4: 64 cm³', 'cuboid: l × w × h', '10 × 6 × 5 = 300 cm³']),
         ('A cylinder has a circular base. Volume = area of base × height = πr²h. For r = 7 cm and h = 10 cm with π = 22/7: V = 22/7 × 7 × 7 × 10 = 1 540 cm³. For a tin of radius 3 cm and height 10 cm with π = 3.14: V = 3.14 × 9 × 10 = 282.6 cm³.', 'Cylinder', ['V = πr²h', 'r = 7, h = 10', '22/7 × 49 × 10 = 1 540', 'cm³'])],
  prac=[('Find the volume of a cube of side 5 cm (cm³).', '125', '5 × 5 × 5.', ['125']), ('Find the volume of a cuboid 12 cm by 5 cm by 4 cm (cm³).', '240', '12 × 5 × 4.', ['240']), ('Find the volume of a cylinder with r = 7 cm, h = 5 cm (π = 22/7), in cm³.', '770', '22/7 × 49 × 5.', ['770']), ('A cuboid has volume 120 cm³, length 6 cm and width 4 cm. Find its height (cm).', '5', '120 ÷ 24.', ['5'])],
  rev=('tb', 'How do we find the volume of solids?', ['Solid', 'Volume'], [['Cube', 's × s × s'], ['Cuboid', 'l × w × h'], ['Cylinder', 'πr²h'], ['Any prism', 'area of base × height']], False),
  ex=('A water tank is a cuboid 2 m long, 1.5 m wide and 1 m high. Find its volume in m³. (2 marks)', '2 × 1.5 × 1 = 3 m³.'),
  worked=[('Find the volume of a cuboid 8 cm by 5 cm by 3 cm.', [('V = l × w × h', 'Formula.'), ('8 × 5 × 3', 'Substitute.'), ('= 120', 'Work out.')], '120 cm³'),
          ('Find the volume of a cylinder of radius 14 cm and height 10 cm. Use π = 22/7.', [('V = πr²h', 'Formula.'), ('22/7 × 14 × 14 × 10', 'Substitute.'), ('= 6 160', 'Work out.')], '6 160 cm³'),
          ('A cube-shaped container has side 20 cm. Find its volume in cm³.', [('V = s³', 'Formula.'), ('20 × 20 × 20', 'Substitute.'), ('= 8 000', 'Work out.')], '8 000 cm³')],
  quiz=[('m', 'Volume of a cube of side 3 cm:', '27 cm³', ['9 cm³', '18 cm³', '12 cm³']), ('m', 'Volume of a cylinder is:', 'πr²h', ['2πr', 'πr²', 'lwh']), ('t', 'Volume of a cuboid is length × width × height.', True)]),
 dict(name='Volume and Capacity',
  beats=[('Capacity is how much liquid a container can hold, and volume is the space the liquid takes up. They are linked: 1 litre = 1 000 cm³, and 1 millilitre = 1 cm³. Also 1 m³ = 1 000 litres, so a tank of 2 m³ holds 2 000 litres.', 'The link', ['1 litre = 1 000 cm³', '1 ml = 1 cm³', '1 m³ = 1 000 litres', '2 m³ = 2 000 litres']),
         ('To change cm³ to litres, divide by 1 000. A box of volume 12 500 cm³ holds 12.5 litres. To change litres to cm³, multiply by 1 000: 3.5 litres = 3 500 cm³. A cube-shaped jerrycan of side 20 cm has volume 8 000 cm³ = 8 litres.', 'Converting', ['12 500 cm³ = 12.5 l', '3.5 l = 3 500 cm³', 'cube of side 20 cm: 8 l', 'cm³ → l: ÷ 1 000'])],
  prac=[('Change 4 500 cm³ to litres. Type the number.', '4.5', '÷ 1 000.', ['4.5']), ('Change 2.5 litres to cm³.', '2500', '× 1 000.', ['2500']), ('Change 3 m³ to litres.', '3000', '× 1 000.', ['3000']), ('A tank holds 5 000 litres. Find its volume in m³.', '5', '÷ 1 000.', ['5'])],
  rev=('tb', 'How are volume and capacity related?', ['Volume', 'Capacity'], [['1 cm³', '1 millilitre'], ['1 000 cm³', '1 litre'], ['1 m³', '1 000 litres']], True),
  ex=('Express 0.75 m³ in litres and 640 ml in cm³. (2 marks)', '750 litres; 640 cm³.'),
  quiz=[('m', '1 litre =', '1 000 cm³', ['100 cm³', '10 cm³', '1 cm³']), ('m', '2 000 litres =', '2 m³', ['20 m³', '200 m³', '0.2 m³']), ('t', '1 millilitre equals 1 cm³.', True)]),
 dict(name='Capacity of Containers',
  beats=[('To find the capacity of a container, find its volume and change to litres. A cuboid tank 50 cm by 40 cm by 30 cm has volume 60 000 cm³, so its capacity is 60 litres. A cylinder of radius 7 cm and height 20 cm (π = 22/7) has volume 3 080 cm³, so its capacity is 3.08 litres.', 'Finding capacity', ['50 × 40 × 30 = 60 000 cm³', '= 60 litres', 'cylinder: 3 080 cm³', '= 3.08 litres']),
         ('Containers are filled and emptied in real life. A tank of capacity 600 litres filled by a tap giving 12 litres per minute takes 600 ÷ 12 = 50 minutes. A 5-litre jug fills 200 cm³ cups: 5 000 ÷ 200 = 25 cups.', 'Filling', ['600 l at 12 l per min', '600 ÷ 12 = 50 min', '5 l = 5 000 cm³', '5 000 ÷ 200 = 25 cups'])],
  prac=[('A tank is 1 m by 80 cm by 50 cm. Find its capacity in litres.', '400', '100 × 80 × 50 = 400 000 cm³.', ['400']), ('A tap fills 15 litres per minute. How long to fill a 450 litre tank (min)?', '30', '450 ÷ 15.', ['30']), ('How many 250 ml glasses can be filled from a 5 litre jug?', '20', '5 000 ÷ 250.', ['20']), ('A cylindrical tin has radius 7 cm and height 10 cm (π = 22/7). Find its capacity in litres.', '1.54', 'V = 1 540 cm³.', ['1.54'])],
  rev=('ul', 'How do we find the capacity of containers?', ['Find the <b>volume</b> in cm³ or m³.', 'Change to <b>litres</b>: ÷ 1 000 from cm³; × 1 000 from m³.', 'Use it to find <b>filling time</b> or the <b>number of cups</b>.'], True),
  ex=('A rectangular tank 2 m by 1 m by 0.8 m is filled by a pipe at 20 litres per minute. How long does it take? (4 marks)', 'V = 1.6 m³ = 1 600 litres; 1 600 ÷ 20 = 80 minutes.'),
  quiz=[('m', 'A tank 100 cm × 100 cm × 100 cm holds:', '1 000 litres', ['100 litres', '10 litres', '1 litre']), ('m', 'A 2 litre bottle fills how many 200 ml cups?', '10', ['100', '2', '20']), ('t', 'To find capacity we first find the volume.', True)])
]
GAME = [('The space an object takes up', 'volume'), ('How much liquid a container can hold', 'capacity'), ('A solid like a box with six rectangular faces', 'cuboid'), ('A unit equal to 1 000 cm³', 'litre')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
