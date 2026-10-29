"""Grade 7 Mathematics 3.5 Time, Distance and Speed (KICD design: 8 lessons; wording is our own)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathspec import *
import more_m7

ID, TITLE = '3-5', 'Time, Distance and Speed'
KIQ = ['How are time, distance and speed related?', 'Where do we use time, distance and speed in real life?']
OUT = [('a', 'Read time and convert units of time'), ('b', 'Convert units of distance and work out speed in km/h and m/s'), ('c', 'Convert speed between km/h and m/s'), ('d', 'Apply time, distance and speed in real life')]
GLOSS = [('Speed', 'The distance covered in one unit of time, such as km per hour.'), ('Distance', 'How far it is from one place to another.'), ('Average speed', 'The total distance divided by the total time.'), ('24-hour clock', 'A way of writing time using 0 to 24 hours, such as 15:30.'), ('km/h', 'Kilometres per hour, a unit of speed.'), ('m/s', 'Metres per second, a unit of speed.')]
T = [
 dict(name='Time and Its Units',
  beats=[('We read time on analogue and digital clocks. 1 hour = 60 minutes, 1 minute = 60 seconds, 1 day = 24 hours, 1 week = 7 days. 2 hours = 120 minutes. 90 minutes = 1 hour 30 minutes = 1.5 hours. 3 minutes = 180 seconds.', 'Units of time', ['1 h = 60 min', '1 min = 60 s', '2 h = 120 min', '90 min = 1.5 h']),
         ('The 24-hour clock avoids am and pm. 3:30 pm is 15:30 and 7:45 am is 07:45. To find a time difference, subtract: from 09:20 to 13:05 is 3 hours 45 minutes. A journey starting at 08:15 and lasting 2 h 50 min ends at 11:05.', '24-hour clock', ['3:30 pm = 15:30', '7:45 am = 07:45', '09:20 to 13:05 = 3 h 45 min', '08:15 + 2 h 50 min = 11:05'])],
  prac=[('Change 3 hours to minutes.', '180', '3 × 60.', ['180']), ('Change 150 minutes to hours. Type the number.', '2.5', '150 ÷ 60.', ['2.5']), ('Write 4:25 pm in 24-hour time, like 16:25.', '16:25', 'Add 12 hours.', ['16:25']), ('How long is it from 10:40 to 14:15 in minutes?', '215', '3 h 35 min.', ['215'])],
  rev=('tb', 'How do we convert units of time?', ['Change', 'Do'], [['hours to minutes', '× 60'], ['minutes to seconds', '× 60'], ['minutes to hours', '÷ 60'], ['seconds to minutes', '÷ 60'], ['pm to 24 hour', 'add 12 hours']], False),
  ex=('A film starts at 6:50 pm and lasts 2 h 25 min. At what time does it end, in 24-hour time? (2 marks)', 'It ends at 21:15.'),
  quiz=[('m', '2.5 hours =', '150 minutes', ['25 minutes', '250 minutes', '120 minutes']), ('m', '8:05 pm in 24-hour time is:', '20:05', ['08:05', '18:05', '20:50']), ('t', '1 hour is 60 minutes.', True)]),
 dict(name='Units of Distance and Speed',
  beats=[('Distance is measured in km and m: 1 km = 1 000 m. 2.5 km = 2 500 m. Speed tells how far something goes in one unit of time. Speed = distance ÷ time. A bus covers 180 km in 3 hours, so its speed is 180 ÷ 3 = 60 km/h.', 'Speed', ['1 km = 1 000 m', 'speed = distance ÷ time', '180 km in 3 h', '= 60 km/h']),
         ('Speed can also be in metres per second. An athlete runs 100 m in 20 s, so speed = 100 ÷ 20 = 5 m/s. The same formula gives distance = speed × time and time = distance ÷ speed. A car at 80 km/h for 2.5 hours covers 80 × 2.5 = 200 km.', 'Distance and time', ['100 m in 20 s: 5 m/s', 'distance = speed × time', 'time = distance ÷ speed', '80 km/h × 2.5 h = 200 km'])],
  prac=[('A cyclist covers 45 km in 3 hours. Find the speed in km/h.', '15', '45 ÷ 3.', ['15']), ('A runner covers 400 m in 50 s. Find the speed in m/s.', '8', '400 ÷ 50.', ['8']), ('A train goes at 90 km/h for 4 hours. How far (km)?', '360', '90 × 4.', ['360']), ('A car travels 150 km at 50 km/h. How long (hours)?', '3', '150 ÷ 50.', ['3'])],
  rev=('ul', 'How do we work out speed, distance and time?', ['<b>Speed = distance ÷ time</b>.', '<b>Distance = speed × time</b>.', '<b>Time = distance ÷ speed</b>. Use km/h with km and hours; m/s with metres and seconds.'], False),
  ex=('A matatu travels from Nakuru to Nairobi, 160 km, in 2 hours 30 minutes. Find its average speed. (3 marks)', '160 ÷ 2.5 = 64 km/h.'),
  worked=[('A bus travels 240 km in 4 hours. Find its speed.', [('Speed = distance ÷ time', 'Formula.'), ('240 ÷ 4', 'Substitute.'), ('= 60', 'Work out.')], '60 km/h'),
          ('A car travels at 72 km/h for 3 hours. How far does it go?', [('Distance = speed × time', 'Formula.'), ('72 × 3', 'Substitute.'), ('= 216', 'Work out.')], '216 km'),
          ('How long does a train going at 80 km/h take to cover 300 km?', [('Time = distance ÷ speed', 'Formula.'), ('300 ÷ 80', 'Substitute.'), ('= 3.75 hours = 3 h 45 min', 'Work out.')], '3 hours 45 minutes')],
  quiz=[('m', 'Speed = ', 'distance ÷ time', ['distance × time', 'time ÷ distance', 'distance + time']), ('m', '120 km in 2 hours is a speed of:', '60 km/h', ['240 km/h', '122 km/h', '6 km/h']), ('t', 'Distance = speed × time.', True)]),
 dict(name='Converting Speed',
  beats=[('To change km/h to m/s, change km to metres (× 1 000) and hours to seconds (÷ 3 600). So multiply by 1 000 and divide by 3 600, which is the same as multiplying by 5/18. 72 km/h = 72 × 5/18 = 20 m/s.', 'km/h to m/s', ['× 1 000 ÷ 3 600', '= × 5/18', '72 km/h = 20 m/s', '36 km/h = 10 m/s']),
         ('To change m/s to km/h, multiply by 18/5, which is 3.6. 15 m/s = 15 × 3.6 = 54 km/h. A sprinter running at 10 m/s goes at 36 km/h. A cheetah at 30 m/s goes at 108 km/h.', 'm/s to km/h', ['× 18/5 (or × 3.6)', '15 m/s = 54 km/h', '10 m/s = 36 km/h', '30 m/s = 108 km/h'])],
  prac=[('Change 54 km/h to m/s.', '15', '× 5/18.', ['15']), ('Change 25 m/s to km/h.', '90', '× 3.6.', ['90']), ('Change 108 km/h to m/s.', '30', '× 5/18.', ['30']), ('Change 8 m/s to km/h.', '28.8', '8 × 3.6.', ['28.8'])],
  rev=('tb', 'How do we convert speed?', ['From', 'To', 'Multiply by'], [['km/h', 'm/s', '5/18'], ['m/s', 'km/h', '18/5 or 3.6']], False),
  ex=('A car goes at 90 km/h and a cyclist at 6 m/s. Which is faster? (3 marks)', '90 km/h = 25 m/s and 6 m/s = 21.6 km/h, so the car.'),
  quiz=[('m', '36 km/h in m/s is:', '10', ['100', '36', '6']), ('m', '5 m/s in km/h is:', '18', ['1.4', '25', '5']), ('t', 'To change m/s to km/h we multiply by 3.6.', True)]),
 dict(name='Time, Distance and Speed in Real Life',
  beats=[('Journeys have a start time, a travel time and an end time. A bus leaves Mombasa at 08:00 and travels 480 km at 80 km/h. Travel time = 480 ÷ 80 = 6 hours, so it arrives at 14:00. Average speed = total distance ÷ total time, including slow parts.', 'Journeys', ['leave 08:00', '480 ÷ 80 = 6 h', 'arrive 14:00', 'average = total ÷ total']),
         ('Two parts of a journey: 60 km at 30 km/h takes 2 h and 120 km at 60 km/h takes 2 h. Total 180 km in 4 h, so the average speed is 45 km/h. This is not (30 + 60) ÷ 2 unless the times are equal. Fuel, safety and planning use speed too.', 'Average speed', ['60 km ÷ 30 = 2 h', '120 km ÷ 60 = 2 h', '180 ÷ 4 = 45 km/h', 'not the mean of the speeds'])],
  prac=[('A bus leaves at 07:30 and travels 270 km at 60 km/h. At what time does it arrive? Type like 12:00.', '12:00', '270 ÷ 60 = 4.5 h.', ['12:00']), ('A car travels 100 km in 2 h then 80 km in 2 h. Average speed (km/h)?', '45', '180 ÷ 4.', ['45']), ('A runner runs at 5 m/s. How far in 2 minutes (m)?', '600', '5 × 120.', ['600']), ('A plane flies 1 800 km in 2 h 30 min. Find its speed in km/h.', '720', '1 800 ÷ 2.5.', ['720'])],
  rev=('ul', 'Where do we use time, distance and speed?', ['<b>Journeys</b>: find arrival times and travel times.', '<b>Average speed</b> = total distance ÷ total time.', '<b>Sports</b>: running and cycling speeds.'], True),
  ex=('Kamau leaves home at 6:45 am and cycles 12 km to school at 16 km/h. At what time does he arrive? (3 marks)', '12 ÷ 16 = 0.75 h = 45 min; arrives at 7:30 am.'),
  quiz=[('m', 'Average speed is found by:', 'total distance ÷ total time', ['adding the speeds', 'time ÷ distance', 'speed × time']), ('m', 'A train leaves at 09:00 and takes 3 h 20 min. It arrives at:', '12:20', ['12:00', '13:20', '11:40']), ('t', 'We can find travel time from distance and speed.', True)])
]
GAME = [('The distance covered in one unit of time', 'speed'), ('Total distance divided by total time', 'average speed'), ('A clock that uses 0 to 24 hours', '24-hour clock'), ('A unit of speed written km/h', 'kilometres per hour')]

T = more_m7.extend(ID, T)
GLOSS = GLOSS + more_m7.GLOSS.get(ID, [])

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
