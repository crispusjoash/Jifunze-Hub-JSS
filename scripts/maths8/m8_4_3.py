"""Grade 8 Mathematics 4.3 Scale Drawing (KICD design: 14 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *

ID, TITLE = '4-3', 'Scale Drawing'
KIQ = ['How do we use scale drawing in real life situations?']
OUT = [('a', 'Interpret and write linear scales'), ('b', 'Convert linear scales from one form to another'), ('c', 'Work out actual lengths and drawing lengths using a scale'), ('d', 'Make scale drawings'), ('e', 'Apply scale drawing in real life situations')]
GLOSS = [('Scale', 'The ratio of a length on a drawing to the matching real length.'), ('Linear scale', 'A scale that compares lengths only, such as 1 cm to 5 m.'), ('Representative fraction', 'A scale written as a ratio with no units, such as 1 : 500.'), ('Actual length', 'The real length of an object.'), ('Drawing length', 'The length on the scale drawing.'),
         ('Map', 'A scale drawing of an area.'), ('Plan', 'A scale drawing of a building or a room.')]
T = [
 dict(name='Interpreting and Writing Linear Scales',
  beats=[('A scale tells how a length on a drawing compares with the real length. A scale of 1 centimetre to 5 metres means that every 1 centimetre on the drawing stands for 5 metres in real life. So 3 centimetres on the drawing stands for 15 metres.', 'What is a scale?', ['scale 1 cm : 5 m', '1 cm stands for 5 m', '3 cm stands for 15 m', 'drawing : real']),
         ('We can also write a scale as a ratio, 1 : 500. This means 1 unit on the drawing stands for 500 of the same units. To write a scale, divide the actual length by the drawing length. A 10 metre room drawn as 2 centimetres has scale 2 cm to 10 m, which is 1 cm to 5 m.', 'Writing a scale', ['room 10 m drawn as 2 cm', '10 ÷ 2 = 5', 'scale 1 cm : 5 m', 'or the ratio 1 : 500'])],
  prac=[('Scale 1 cm to 5 m. What does 3 cm on the drawing stand for in metres?', '15', '3 × 5.', ['15']), ('A room 10 m long is drawn 2 cm long. How many metres does 1 cm stand for?', '5', '10 ÷ 2.', ['5']), ('Scale 1 cm to 2 km. What distance does 6 cm stand for in km?', '12', '6 × 2.', ['12']), ('Scale 1 : 100. What does 5 cm stand for in cm?', '500', '5 × 100.', ['500'])],
  rev=('ul', 'How do we interpret and write linear scales?', ['A <b>scale</b> compares a drawing length with the real length.', '<b>1 cm : 5 m</b> means 1 cm on the drawing stands for 5 m.', 'To write a scale: <b>actual length ÷ drawing length</b>.', 'A scale can be written as a <b>ratio</b>, such as 1 : 500.'], False),
  ex=('A road 3 km long is drawn as 6 cm. Write the scale as 1 cm to ? km. (2 marks)', '1 cm : 0.5 km (3 ÷ 6).'),
  quiz=[('m', 'Scale 1 cm : 4 m. 5 cm stands for:', '20 m', ['9 m', '4 m', '1.25 m']), ('m', 'Scale 1 : 50 means 1 cm stands for:', '50 cm', ['50 m', '5 cm', '1 m']), ('t', 'A scale compares a drawing length with a real length.', True)]),
 dict(name='Converting Linear Scales',
  beats=[('To convert a scale such as 1 centimetre to 5 metres into a ratio, make both units the same. 5 metres is 500 centimetres, so the scale is 1 centimetre to 500 centimetres, which is 1 : 500. We call this a representative fraction.', 'To a ratio', ['1 cm : 5 m', '5 m = 500 cm', '1 cm : 500 cm', '= 1 : 500']),
         ('To go the other way, from 1 : 20 000 to a linear scale, change 20 000 centimetres to larger units. 20 000 cm is 200 metres, so the scale is 1 cm to 200 m. 200 m equals 0.2 km, so 1 cm to 0.2 km. Remember 100 cm = 1 m and 1000 m = 1 km.', 'From a ratio', ['1 : 20 000', '20 000 cm = 200 m', '1 cm to 200 m', '1 cm to 0.2 km'])],
  prac=[('Write 1 cm to 5 m as a ratio 1 : ?', '500', '5 m = 500 cm.', ['500']), ('Write 1 cm to 2 km as 1 : ? (1 km = 100 000 cm)', '200000', '2 × 100 000.', ['200 000']), ('Scale 1 : 20 000. How many metres does 1 cm stand for?', '200', '20 000 cm = 200 m.', ['200']), ('Scale 1 : 50 000. How many km does 1 cm stand for?', '0.5', '50 000 cm = 0.5 km.', ['0.5'])],
  rev=('tb', 'How do we convert linear scales?', ['Linear scale', 'Ratio'], [['1 cm : 5 m', '1 : 500'], ['1 cm : 50 m', '1 : 5 000'], ['1 cm : 1 km', '1 : 100 000'], ['1 cm : 200 m', '1 : 20 000']], False),
  ex=('Convert 1 cm to 4 km into a ratio. (2 marks)', '4 km = 400 000 cm; 1 : 400 000.'),
  quiz=[('m', '1 cm to 1 km as a ratio is:', '1 : 100 000', ['1 : 1 000', '1 : 10 000', '1 : 1 000 000']), ('m', '1 : 200 means 1 cm stands for:', '2 m', ['20 m', '200 m', '0.2 m']), ('t', '100 cm = 1 m.', True)]),
 dict(name='Actual Lengths and Drawing Lengths',
  beats=[('To find the actual length, multiply the drawing length by the scale. A map has scale 1 cm to 5 km. Two towns are 8 cm apart on the map. The actual distance is 8 times 5, which is 40 kilometres.', 'Actual length', ['scale 1 cm : 5 km', 'drawing: 8 cm', 'actual = 8 × 5', '= 40 km']),
         ('To find the drawing length, divide the actual length by the scale. A field 60 metres long is drawn using a scale of 1 cm to 10 m. The drawing length is 60 divided by 10, which is 6 centimetres. Always use the same units.', 'Drawing length', ['actual 60 m, scale 1 cm : 10 m', 'drawing = 60 ÷ 10', '= 6 cm', 'same units'])],
  prac=[('Scale 1 cm to 5 km. The map distance is 8 cm. Find the actual distance in km.', '40', '8 × 5.', ['40']), ('A field 60 m long, scale 1 cm to 10 m. Find the drawing length in cm.', '6', '60 ÷ 10.', ['6']), ('Scale 1 cm : 2 m. A wall is 7 m. Find the drawing length in cm.', '3.5', '7 ÷ 2.', ['3.5']), ('Scale 1 : 500. A line is 4 cm on the plan. Find the actual length in m.', '20', '4 × 500 = 2000 cm.', ['20'])],
  rev=('ul', 'How do we work out actual lengths and drawing lengths?', ['<b>Actual length = drawing length × scale</b>.', '<b>Drawing length = actual length ÷ scale</b>.', 'Use the <b>same units</b> throughout.', 'Example: 8 cm on a 1 cm : 5 km map is <b>40 km</b>.'], False),
  ex=('A map has scale 1 : 50 000. Two villages are 6 cm apart on the map. Find the actual distance in km. (3 marks)', '6 × 50 000 = 300 000 cm = 3 km.'),
  quiz=[('m', 'Scale 1 cm : 3 m. A drawing of 5 cm is:', '15 m', ['1.7 m', '5 m', '3 m']), ('m', 'Drawing length = actual length:', '÷ scale', ['× scale', '+ scale', '− scale']), ('t', 'To find the actual length we multiply the drawing length by the scale.', True)]),
 dict(name='Making Scale Drawings',
  beats=[('To make a scale drawing, choose a suitable scale, work out each drawing length and draw with a ruler. A classroom 8 metres long and 6 metres wide drawn with a scale of 1 centimetre to 2 metres is 4 centimetres by 3 centimetres.', 'Classroom plan', ['room 8 m × 6 m', 'scale 1 cm : 2 m', '8 ÷ 2 = 4 cm', '6 ÷ 2 = 3 cm']),
         ('Steps: choose a scale so that the drawing fits the paper, calculate the drawing lengths, draw the shape with a ruler and a sharp pencil, label the parts, and write the scale beside the drawing. For a door 1 metre wide, the drawing length is 0.5 centimetres.', 'Steps', ['choose a scale', 'calculate drawing lengths', 'draw with a ruler', 'label and write the scale'])],
  prac=[('A room 8 m by 6 m, scale 1 cm : 2 m. Find the drawing length of the 8 m side in cm.', '4', '8 ÷ 2.', ['4']), ('Find the drawing length of the 6 m side in cm.', '3', '6 ÷ 2.', ['3']), ('A door 1 m wide on the same plan. Find the drawing length in cm.', '0.5', '1 ÷ 2.', ['0.5']), ('A field 100 m by 50 m, scale 1 cm : 10 m. Find the drawing length of the 100 m side in cm.', '10', '100 ÷ 10.', ['10'])],
  rev=('ol', 'How do we make scale drawings?', ['Choose a <b>scale</b> so the drawing fits on the paper.', 'Work out the <b>drawing length</b> of each part.', 'Draw with a <b>ruler</b> and <b>sharp pencil</b>.', '<b>Label</b> the drawing and write the <b>scale</b>.'], False),
  ex=('Make a scale drawing of a rectangular garden 20 m by 12 m using a scale of 1 cm : 4 m. Give the drawing sizes. (3 marks)', '5 cm by 3 cm.'),
  quiz=[('m', 'A 12 m wall at scale 1 cm : 3 m is drawn:', '4 cm', ['36 cm', '3 cm', '12 cm']), ('m', 'We write the scale:', 'beside the drawing', ['nowhere', 'on the back', 'only in the book']), ('t', 'A scale drawing should have the scale written on it.', True)]),
 dict(name='Applying Scale Drawing',
  beats=[('Scale drawings are used by builders for house plans, by drivers for road maps and by farmers to plan fields. On a map with scale 1 cm to 5 km, if the road from town A to B measures 7 centimetres, the real road is 35 kilometres.', 'Maps and plans', ['house plans', 'road maps', 'field plans', '7 cm × 5 km = 35 km']),
         ('Bearing and location use scale drawing too. If a school is 4 centimetres east of a market on a map with scale 1 cm to 2 km, the school is 8 kilometres east of the market. Using the scale, we find distances without going there.', 'Locating places', ['1 cm : 2 km', '4 cm east of the market', '4 × 2 = 8 km', 'find distances without travelling'])],
  prac=[('Map scale 1 cm : 5 km. A road is 7 cm on the map. Find the real length in km.', '35', '7 × 5.', ['35']), ('Scale 1 cm : 2 km. A school is 4 cm from the market. Find the distance in km.', '8', '4 × 2.', ['8']), ('A driver travels 60 km. How many cm on a 1 cm : 5 km map?', '12', '60 ÷ 5.', ['12']), ('A plan has scale 1 cm : 50 cm. A table 1.5 m long is drawn how long in cm?', '3', '150 ÷ 50.', ['3'])],
  rev=('ul', 'How do we use scale drawing in real life situations?', ['<b>Builders</b> use plans to build houses.', '<b>Drivers and travellers</b> use maps to find distances.', '<b>Farmers</b> plan fields and fences.', 'Use the <b>scale</b> to find real distances without going there.'], True),
  ex=('On a map of scale 1 : 100 000, two towns are 9 cm apart. Find the real distance in km. (3 marks)', '900 000 cm = 9 km.'),
  quiz=[('m', 'Scale drawings are used to make:', 'house plans', ['sounds', 'smells', 'tastes']), ('m', 'Scale 1 cm : 10 km. 3 cm on a map is:', '30 km', ['13 km', '3 km', '300 km']), ('t', 'Maps are scale drawings.', True)])
]
GAME = [('The ratio of a drawing length to the real length', 'scale'), ('A scale drawing of an area', 'map'), ('A scale drawing of a building', 'plan'), ('The real length of an object', 'actual length')]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
