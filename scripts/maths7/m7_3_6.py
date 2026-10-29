"""Grade 7 Mathematics 3.6 Temperature (KICD design: 6 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-6', 'Temperature'
KIQ = ['Why do we measure temperature?', 'Where do we use temperature in real life?']
OUT = [('a', 'Describe and compare temperature conditions'), ('b', 'Identify units of temperature and instruments that measure it'), ('c', 'Convert between degrees Celsius and Kelvin'), ('d', 'Work out and compare temperature in real life')]
GLOSS = [('Temperature', 'How hot or cold something is.'), ('Thermometer', 'An instrument used to measure temperature.'), ('Degree Celsius', 'A unit of temperature, written °C. Water freezes at 0 °C and boils at 100 °C.'), ('Kelvin', 'A unit of temperature, written K. 0 °C is 273 K.'), ('Freezing point', 'The temperature at which a liquid turns into a solid; for water 0 °C.'), ('Boiling point', 'The temperature at which a liquid boils; for water 100 °C.')]
T = [
 dict(name='Describing and Comparing Temperature',
  beats=[('Temperature tells how hot or cold something is. We can describe it as cold, cool, warm or hot. Touching is not a safe way to measure it, because hot things can burn us and our hands can be fooled. A thermometer gives a number we can trust.', 'Describing temperature', ['cold, cool, warm, hot', 'touch can mislead', 'never touch hot things', 'thermometer gives a number']),
         ('We compare temperatures using words such as hotter, colder and the same. Nairobi at 24 °C is warmer than Nakuru at 18 °C, and Mombasa at 31 °C is the hottest of the three. Mount Kenya at −5 °C is colder than all of them. Higher number means hotter.', 'Comparing', ['Nairobi 24 °C', 'Nakuru 18 °C', 'Mombasa 31 °C: hottest', 'Mt Kenya −5 °C: coldest'])],
  prac=[('Which is hotter: 28 °C or 35 °C? Type the number.', '35', 'Higher is hotter.', ['35']), ('Which is coldest: 12 °C, −3 °C or 5 °C? Type the number.', '-3', 'Lowest number.', ['−3']), ('Nairobi is 22 °C and Kisumu is 29 °C. How much hotter is Kisumu (°C)?', '7', '29 − 22.', ['7']), ('Is water at 60 °C warm or hot to touch? Type hot.', 'hot', 'Too hot to touch.', ['hot'])],
  rev=('ul', 'How do we describe and compare temperature?', ['Words: <b>cold, cool, warm, hot</b>.', 'A <b>higher number</b> means a hotter place.', 'Use a <b>thermometer</b>, never your hands, for hot things.'], False),
  ex=('Put in order, coldest first: 25 °C, −2 °C, 10 °C, 0 °C. (2 marks)', '−2 °C, 0 °C, 10 °C, 25 °C.'),
  quiz=[('m', 'Which is the hottest?', '40 °C', ['4 °C', '14 °C', '−4 °C']), ('m', 'A device for measuring temperature is a:', 'thermometer', ['barometer', 'ruler', 'balance']), ('t', 'A higher temperature means hotter.', True)]),
 dict(name='Units and Instruments for Temperature',
  beats=[('Temperature is measured in degrees Celsius (°C) and in kelvin (K). On the Celsius scale water freezes at 0 °C and boils at 100 °C. Normal human body temperature is about 37 °C. A hot day in Kenya is about 30 °C and a cold morning in the highlands about 8 °C.', 'Celsius', ['water freezes: 0 °C', 'water boils: 100 °C', 'body: about 37 °C', 'hot day: 30 °C']),
         ('A thermometer has a bulb filled with liquid that rises in a thin tube as it warms. We read the scale at the top of the liquid. A clinical thermometer measures body temperature from 35 to 42 °C. A laboratory thermometer measures from −10 to 110 °C. Digital thermometers show the number on a screen.', 'Thermometers', ['bulb, tube and scale', 'clinical: body temperature', 'laboratory: −10 to 110 °C', 'digital: number on screen'])],
  prac=[('At what temperature in °C does water boil?', '100', 'Boiling point.', ['100']), ('At what temperature in °C does water freeze?', '0', 'Freezing point.', ['0']), ('Which thermometer measures body temperature: clinical or laboratory? Type clinical or laboratory.', 'clinical', 'Range 35 to 42 °C.', ['clinical']), ('A clinical thermometer reads 39 °C. Is the patient above normal body temperature? Type yes or no.', 'yes', 'Normal is about 37 °C.', ['yes'])],
  rev=('ul', 'What are the units and instruments for temperature?', ['Units: <b>degrees Celsius (°C)</b> and <b>kelvin (K)</b>.', 'Water <b>freezes at 0 °C</b> and <b>boils at 100 °C</b>.', 'Instruments: <b>clinical</b>, <b>laboratory</b> and <b>digital</b> thermometers.'], False),
  ex=('State the freezing point and boiling point of water in °C and say what a clinical thermometer measures. (3 marks)', '0 °C and 100 °C; body temperature.'),
  quiz=[('m', 'Water boils at:', '100 °C', ['0 °C', '37 °C', '10 °C']), ('m', 'Normal body temperature is about:', '37 °C', ['27 °C', '47 °C', '100 °C']), ('t', 'Kelvin is a unit of temperature.', True)]),
 dict(name='Celsius and Kelvin',
  beats=[('The Kelvin scale starts at the coldest possible temperature, called absolute zero. 0 K is about −273 °C. A change of 1 °C is the same as a change of 1 K. To change °C to K add 273: 25 °C = 25 + 273 = 298 K. Water freezes at 273 K and boils at 373 K.', 'Celsius to Kelvin', ['K = °C + 273', '25 °C = 298 K', 'water freezes: 273 K', 'water boils: 373 K']),
         ('To change K to °C subtract 273: 300 K = 300 − 273 = 27 °C. A temperature of 100 K is 100 − 273 = −173 °C. Kelvin is never negative, but Celsius can be negative for very cold places.', 'Kelvin to Celsius', ['°C = K − 273', '300 K = 27 °C', '100 K = −173 °C', 'kelvin is never negative'])],
  prac=[('Change 20 °C to kelvin.', '293', '+ 273.', ['293']), ('Change 310 K to °C.', '37', '− 273.', ['37']), ('Change 0 °C to kelvin.', '273', '+ 273.', ['273']), ('Change 400 K to °C.', '127', '− 273.', ['127'])],
  rev=('tb', 'How do we change between Celsius and Kelvin?', ['To change', 'Do', 'Example'], [['°C to K', 'add 273', '25 °C = 298 K'], ['K to °C', 'subtract 273', '300 K = 27 °C']], False),
  ex=('Change 37 °C to kelvin and 373 K to °C. (2 marks)', '310 K; 100 °C.'),
  worked=[('Change 15 °C to kelvin.', [('K = °C + 273', 'Formula.'), ('15 + 273', 'Substitute.'), ('= 288', 'Work out.')], '288 K'),
          ('Change 350 K to degrees Celsius.', [('°C = K − 273', 'Formula.'), ('350 − 273', 'Substitute.'), ('= 77', 'Work out.')], '77 °C'),
          ('The temperature of a liquid is 5 °C. It rises by 20 K. Find the new temperature in °C and in K.', [('A rise of 20 K is a rise of 20 °C', 'Same size of step.'), ('5 + 20 = 25 °C', 'New Celsius.'), ('25 + 273 = 298 K', 'Convert.')], '25 °C = 298 K')],
  quiz=[('m', '0 °C in kelvin is:', '273 K', ['0 K', '100 K', '373 K']), ('m', '293 K in °C is:', '20 °C', ['566 °C', '−20 °C', '2 °C']), ('t', 'To change °C to K we add 273.', True)]),
 dict(name='Temperature in Real Life',
  beats=[('Temperature matters in weather, cooking, health and farming. A fever is a body temperature above 38 °C. Milk is pasteurised at about 72 °C. Maize drying and tea growing depend on temperature. Weather stations record the highest and lowest temperature each day.', 'Uses', ['fever: above 38 °C', 'milk pasteurised: 72 °C', 'farming and weather', 'daily highest and lowest']),
         ('We find the range of temperature as the highest minus the lowest. If a day has a maximum of 28 °C and a minimum of 14 °C, the range is 28 − 14 = 14 °C. The mean of three morning temperatures 18, 20 and 22 °C is 60 ÷ 3 = 20 °C. At high altitude it is cooler: temperature falls by about 6 °C for each 1 000 m climbed.', 'Range and change', ['range = highest − lowest', '28 − 14 = 14 °C', 'mean of 18, 20, 22 is 20', 'cooler by 6 °C per 1 000 m'])],
  prac=[('The maximum is 30 °C and the minimum 16 °C. Find the range (°C).', '14', '30 − 16.', ['14']), ('A town at 1 000 m is 24 °C. About what is the temperature 2 000 m higher (°C)?', '12', '24 − 12.', ['12']), ('Mean of 22, 25 and 28 °C?', '25', 'Add and ÷ 3.', ['25']), ('The temperature is −4 °C and rises by 9 °C. Find the new temperature (°C).', '5', '−4 + 9.', ['5'])],
  rev=('ul', 'Where do we use temperature?', ['In <b>weather, health, cooking and farming</b>.', '<b>Range</b> = highest − lowest.', 'Temperature <b>falls with altitude</b>.'], True),
  ex=('The temperature at 6 am was −2 °C and at noon 16 °C. Find the rise in temperature. (2 marks)', '16 − (−2) = 18 °C.'),
  quiz=[('m', 'A day with a maximum of 25 °C and a minimum of 11 °C has a range of:', '14 °C', ['36 °C', '11 °C', '25 °C']), ('m', 'A fever is a body temperature above:', '38 °C', ['30 °C', '20 °C', '100 °C']), ('t', 'Temperature usually falls as we climb higher.', True)])
]
GAME = [('How hot or cold something is', 'temperature'), ('An instrument for measuring temperature', 'thermometer'), ('A unit of temperature written K', 'kelvin'), ('Water turns to ice at this temperature', 'freezing point')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
