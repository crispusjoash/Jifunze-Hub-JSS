"""Grade 7 Mathematics: extra concepts for Time, Temperature, Money, Angles, Constructions and Data Handling."""
M = '−'

EXTRA = {
 # ---------------------------------------------------------------- 3.5 Time, distance and speed
 ('3-5', 1): dict(
  beats=[('Time can be written on the 12-hour clock with a.m. and p.m., or on the 24-hour clock with four digits. After 12 noon add 12 to the hour: 3:25 p.m. is 15:25. Midnight is 00:00. A timetable lists times in the 24-hour form. To find how long a journey takes, subtract the start from the end, working in hours and minutes.',
          '12-hour and 24-hour clocks', ['3:25 p.m. = 15:25', '07:40 a.m. = 07:40', 'midnight = 00:00', 'time taken = end − start'])],
  revs=[('tb', 'How do we change between 12-hour and 24-hour time?', ['12-hour', '24-hour'], [['6:30 a.m.', '06:30'], ['12 noon', '12:00'], ['3:25 p.m.', '15:25'], ['11:45 p.m.', '23:45']], False)],
  prac=[('Write 8:15 p.m. in 24-hour time. Type it like 15:25.', '20:15', 'Add 12 to 8.', ['20:15'])],
  quiz=[('m', '18:40 is the same as:', '6:40 p.m.', ['6:40 a.m.', '8:40 p.m.', '4:40 p.m.']), ('t', '00:00 is midnight.', True)]),
 ('3-5', 2): dict(
  beats=[('Speed tells us how fast something moves. Speed = distance ÷ time. The units are written with a slash: km/h means kilometres per hour and m/s means metres per second. The three quantities can be remembered with a triangle: cover the one you want. distance = speed × time and time = distance ÷ speed.',
          'Speed, distance and time', ['speed = distance ÷ time', 'distance = speed × time', 'time = distance ÷ speed', 'km/h and m/s'])],
  revs=[('ul', 'How do we work out speed?', ['<b>Speed = distance ÷ time</b>.', '<b>Distance = speed × time</b>; <b>time = distance ÷ speed</b>.', 'Use the <b>same units</b> for distance and time.'], False)],
  prac=[('A cyclist covers 36 km in 3 hours. Find the speed in km/h.', '12', '36 ÷ 3.', ['12'])],
  quiz=[('m', 'A car travels 160 km in 2 hours. Its speed is:', '80 km/h', ['320 km/h', '8 km/h', '160 km/h']), ('t', 'Distance = speed × time.', True)]),
 ('3-5', 4): dict(
  beats=[('Average speed is the total distance divided by the total time, including any stops. It is not the average of the speeds. A bus travels 60 km in 1 hour and 120 km in 3 hours: total distance 180 km and total time 4 hours, so the average speed is 180 ÷ 4 = 45 km/h, not (60 + 40) ÷ 2.',
          'Average speed', ['average = total distance ÷ total time', '60 + 120 = 180 km', '1 + 3 = 4 hours', '180 ÷ 4 = 45 km/h'])],
  revs=[('ul', 'How do we use speed in real life?', ['<b>Average speed</b> = total distance ÷ total time.', 'Include the time for <b>stops</b>.', 'Change the <b>units</b> before you divide.'], False)],
  prac=[('A bus travels 60 km in 1 hour and 120 km in 3 hours. Find the average speed in km/h.', '45', '180 ÷ 4.', ['45'])],
  quiz=[('m', 'A runner runs 300 m in 50 s. His speed is:', '6 m/s', ['15 m/s', '0.17 m/s', '60 m/s']), ('t', 'Average speed is the total distance divided by the total time.', True)]),

 # ---------------------------------------------------------------- 3.6 Temperature
 ('3-6', 1): dict(
  beats=[('Temperature tells us how hot or cold something is. We compare temperatures on a number line: the further to the right, the warmer. So 5 °C is warmer than −3 °C, and −12 °C is colder than −5 °C. We also use words such as freezing, cool, warm and hot. The difference between two temperatures is the higher minus the lower.',
          'Comparing temperatures', ['right = warmer', '5 °C > −3 °C', '−12 °C < −5 °C', 'difference = higher − lower'])],
  revs=[('ul', 'How do we compare temperatures?', ['The <b>higher</b> reading is warmer.', 'On a number line, <b>left</b> is colder.', 'The <b>range</b> is the highest minus the lowest.'], False)],
  prac=[('Which is colder, 4 °C or −2 °C? Type the temperature, like 4.', '-2', 'Negative is below zero.', ['-2', '−2'])],
  quiz=[('m', 'Which temperature is the lowest?', '−8 °C', ['−2 °C', '0 °C', '5 °C']), ('t', '10 °C is warmer than −10 °C.', True)]),
 ('3-6', 2): dict(
  beats=[('Temperature is measured with a thermometer. A laboratory thermometer measures from about −10 °C to 110 °C. A clinical thermometer measures body temperature from 35 °C to 42 °C. A maximum and minimum thermometer records the highest and lowest temperature of a day. On the scale first find what one small division stands for, then count up from the nearest labelled mark.',
          'Reading a thermometer', ['laboratory: −10 °C to 110 °C', 'clinical: 35 °C to 42 °C', 'find one division first', 'count up from a labelled mark'])],
  revs=[('ul', 'What units and instruments measure temperature?', ['Units: degree <b>Celsius</b> (°C) and <b>kelvin</b> (K).', 'Instruments: <b>laboratory</b>, <b>clinical</b> and <b>maximum-minimum</b> thermometers.', 'Normal body temperature is about <b>37 °C</b>.'], False)],
  prac=[('A thermometer has 5 small divisions between 20 °C and 30 °C. What does one division stand for in °C? Type the number.', '2', '10 ÷ 5.', ['2'])],
  quiz=[('m', 'Normal body temperature is about:', '37 °C', ['27 °C', '47 °C', '100 °C']), ('t', 'A clinical thermometer measures body temperature.', True)]),
 ('3-6', 4): dict(
  beats=[('Temperature changes can be read from a table or a line graph. In the morning it was 14 °C; by noon it was 26 °C. The rise is 26 − 14 = 12 °C. If it then falls by 5 °C the temperature is 21 °C. When a temperature goes below zero, count down through zero: 3 °C falling by 8 °C gives −5 °C.',
          'Rise and fall', ['rise: final − start', '26 − 14 = 12 °C', 'fall: subtract', '3 − 8 = −5 °C'])],
  revs=[('ul', 'How do we use temperature in real life?', ['A <b>rise</b> is added; a <b>fall</b> is subtracted.', 'Temperatures can go <b>below zero</b>.', 'Convert with <b>K = °C + 273</b>.'], False)],
  prac=[('The temperature is 3 °C and falls by 8 °C. Type the new temperature as a number.', '-5', '3 − 8.', ['-5', '−5'])],
  quiz=[('m', 'From 14 °C to 26 °C the rise is:', '12 °C', ['40 °C', '−12 °C', '14 °C']), ('t', '0 K is −273 °C.', True)]),

 # ---------------------------------------------------------------- 3.7 Money
 ('3-7', 1): dict(
  beats=[('Selling price, buying price and profit are linked. Selling price = buying price + profit, and buying price = selling price − profit. A trader who wants 25% profit on goods that cost Sh 1 200 gets 25% of 1 200 = Sh 300, so the selling price is Sh 1 500. Profit and loss are always compared with the buying price.',
          'Selling price from profit', ['SP = BP + profit', 'BP = SP − profit', '25% of 1 200 = 300', 'SP = 1 500'])],
  revs=[('ul', 'How do we work out profit and loss?', ['<b>Profit</b> = selling price − buying price (SP > BP).', '<b>Loss</b> = buying price − selling price (SP < BP).', '<b>% profit</b> = profit ÷ buying price × 100.'], False)],
  prac=[('Goods cost Sh 1 200. Find the selling price for a 25% profit. Type the number.', '1500', '1 200 + 300.', ['1500'])],
  quiz=[('m', 'A radio bought at Sh 2 500 is sold at Sh 2 000. The loss is:', 'Sh 500', ['Sh 4 500', 'Sh 5 000', 'Sh 20']), ('t', 'Percentage profit is based on the buying price.', True)]),
 ('3-7', 4): dict(
  beats=[('Many bills include Value Added Tax (VAT). VAT in Kenya is charged at 16% on most goods. A bill of Sh 2 000 before tax has VAT of 16% of 2 000 = Sh 320, so the total is Sh 2 320. To read a bill, find each item, its quantity, its price and its amount; check that the amounts add up to the total.',
          'VAT on a bill', ['VAT = 16%', '16% of 2 000 = 320', 'total = 2 000 + 320', 'total = Sh 2 320'])],
  revs=[('ul', 'How do we read and prepare bills?', ['A bill lists <b>item, quantity, price and amount</b>.', 'Amount = <b>quantity × price</b>; add them for the total.', '<b>VAT</b> is a percentage added to the price.'], False)],
  prac=[('Find the VAT at 16% on goods costing Sh 2 000. Type the number.', '320', '16 ÷ 100 × 2 000.', ['320'])],
  quiz=[('m', 'Sh 2 000 plus 16% VAT is:', 'Sh 2 320', ['Sh 2 016', 'Sh 2 160', 'Sh 2 032']), ('t', 'The total on a bill is the sum of the amounts.', True)]),

 # ---------------------------------------------------------------- 4.1 Angles
 ('4-1', 1): dict(
  beats=[('Angles are named by size. An acute angle is less than 90°, a right angle is exactly 90°, an obtuse angle is between 90° and 180°, a straight angle is 180° and a reflex angle is between 180° and 360°. Two angles that add up to 90° are complementary and two that add up to 180° are supplementary. The angles of a triangle add up to 180°.',
          'Types of angles', ['acute < 90°', 'right = 90°', 'obtuse 90°–180°', 'reflex 180°–360°']),
         ('Complementary angles add up to 90° and supplementary angles add up to 180°. If one angle is 35° then its complement is 90 − 35 = 55° and its supplement is 180 − 35 = 145°. Angles on a straight line are supplementary.',
          'Complementary and supplementary', ['complementary: 90°', 'supplementary: 180°', '35° → complement 55°', '35° → supplement 145°'])],
  revs=[('tb', 'What are the types of angles?', ['Angle', 'Size'], [['acute', 'less than 90°'], ['right', '90°'], ['obtuse', 'between 90° and 180°'], ['straight', '180°'], ['reflex', 'between 180° and 360°']], False)],
  prac=[('Find the complement of 35°. Type the number.', '55', '90 − 35.', ['55']), ('Find the supplement of 35°. Type the number.', '145', '180 − 35.', ['145'])],
  quiz=[('m', 'An angle of 120° is:', 'obtuse', ['acute', 'right', 'reflex']), ('t', 'Complementary angles add up to 90°.', True)]),
 ('4-1', 2): dict(
  beats=[('When a transversal cuts two parallel lines, pairs of angles are made. Corresponding angles are in matching positions and are equal (F shape). Alternate angles are on opposite sides of the transversal between the lines and are equal (Z shape). Co-interior angles are between the lines on the same side and add up to 180° (C shape). Vertically opposite angles are equal.',
          'Names of angle pairs', ['corresponding: F, equal', 'alternate: Z, equal', 'co-interior: C, add to 180°', 'vertically opposite: equal'])],
  revs=[('tb', 'Which angle pairs are equal?', ['Pair', 'Rule'], [['corresponding', 'equal'], ['alternate', 'equal'], ['vertically opposite', 'equal'], ['co-interior', 'add up to 180°']], False)],
  prac=[('One of two alternate angles is 72°. Find the other. Type the number.', '72', 'Alternate angles are equal.', ['72'])],
  quiz=[('m', 'Co-interior angles on parallel lines:', 'add up to 180°', ['are equal', 'add up to 90°', 'add up to 360°']), ('t', 'Alternate angles are equal when the lines are parallel.', True)]),
 ('4-1', 3): dict(
  beats=[('Quadrilaterals have special angle properties. The angles of any quadrilateral add up to 360°. A rectangle has four right angles. A parallelogram has equal opposite angles and neighbouring angles that add up to 180°. A rhombus is a parallelogram with equal sides; its diagonals bisect the angles and cross at right angles. A trapezium has two pairs of angles that add up to 180°.',
          'Angles of quadrilaterals', ['any quadrilateral: 360°', 'parallelogram: opposite equal', 'rhombus: diagonals bisect angles', 'rectangle: four 90°'])],
  revs=[('ul', 'What are the angle properties of a parallelogram?', ['<b>Opposite angles</b> are equal.', '<b>Neighbouring angles</b> add up to 180°.', 'The four angles add up to <b>360°</b>.'], False)],
  prac=[('A parallelogram has an angle of 65°. Find a neighbouring angle. Type the number.', '115', '180 − 65.', ['115'])],
  quiz=[('m', 'In a parallelogram two opposite angles are 70° each. The other two are each:', '110°', ['70°', '90°', '20°']), ('t', 'The diagonals of a rhombus cross at right angles.', True)]),

 # ---------------------------------------------------------------- 4.2 Geometrical constructions
 ('4-2', 1): dict(
  beats=[('A protractor has two scales, one starting from 0 on the right and one from 0 on the left. Use the scale that starts at zero on the arm of your angle. To check, an acute angle must read less than 90. When you estimate before you measure, you notice a mistake such as reading 110° for an angle that is clearly acute.',
          'Reading both scales', ['two scales', 'start from 0 on your arm', 'acute angle < 90°', 'estimate before measuring'])],
  revs=[('ul', 'How do we avoid mistakes with a protractor?', ['<b>Centre</b> on the vertex, <b>zero line</b> on one arm.', 'Use the scale that starts at <b>0 on your arm</b>.', '<b>Estimate</b> the angle first.'], False)],
  prac=[('An angle looks a little less than a right angle. Is it acute or obtuse? Type the word.', 'acute', 'Less than 90°.', ['acute'])],
  quiz=[('m', 'The vertex of an angle is:', 'its corner', ['its arm', 'its size', 'its arc']), ('t', 'We place the centre of the protractor on the vertex.', True)]),
 ('4-2', 4): dict(
  beats=[('The parts of a circle: the centre, the radius (centre to the circle), the diameter (across through the centre, twice the radius), the circumference (the distance round), a chord (joins two points on the circle), an arc (part of the circumference) and a sector (a slice between two radii). To construct a circle set the compasses to the radius, put the needle on the centre and turn the pencil.',
          'Parts of a circle', ['radius, diameter', 'chord, arc, sector', 'circumference', 'compasses set to the radius'])],
  revs=[('ul', 'How do we construct circles?', ['Mark the <b>centre</b>, set the compasses to the <b>radius</b>.', 'The <b>diameter</b> is twice the radius.', 'A <b>chord</b> joins two points on the circle.'], False)],
  prac=[('A circle has diameter 9 cm. What radius do you set on the compasses in cm? Type the number.', '4.5', 'Half of 9.', ['4.5'])],
  quiz=[('m', 'A line joining two points on a circle is a:', 'chord', ['radius', 'sector', 'diameter']), ('t', 'The diameter is twice the radius.', True)]),

 # ---------------------------------------------------------------- 5.1 Data handling
 ('5-1', 1): dict(
  beats=[('Data are facts or numbers collected to answer a question. We can collect data by observation, a questionnaire, an interview or by reading records. Data you collect yourself is primary data; data you get from a book or a website is secondary data. We record data in a tally chart: one stroke for each item and a bar across every group of five. The frequency is the count of each item.',
          'Collecting data', ['observation, questionnaire, interview', 'tally: ||||  = 5', 'frequency = the count', 'primary and secondary data'])],
  revs=[('ul', 'How do we collect and organise data?', ['Collect data by <b>observation</b>, <b>questionnaire</b> or <b>interview</b>.', 'Use <b>tally marks</b> in groups of five.', 'The <b>frequency</b> is the number of times an item occurs.'], False)],
  prac=[('How many items are shown by the tally marks 4 groups of five and 2 more? Type the number.', '22', '4 × 5 + 2.', ['22'])],
  quiz=[('m', 'The total of the frequencies equals:', 'the number of items collected', ['the highest value', 'the number of classes', 'zero']), ('t', 'A tally gate means five.', True)]),
 ('5-1', 3): dict(
  beats=[('For a bar graph we choose a scale so that the tallest bar fits on the paper. Bars have the same width, equal gaps between them, and both axes are labelled with a title. To read a bar graph, find the top of the bar and go across to the scale. Use the same scale for graphs that you want to compare.',
          'Drawing bar graphs', ['title and labels', 'bars the same width', 'equal gaps', 'choose a suitable scale'])],
  revs=[('ul', 'How do we draw bar graphs?', ['Choose a <b>scale</b> that fits the largest value.', 'Bars have equal <b>width</b> and equal <b>gaps</b>.', 'Give the graph a <b>title</b> and label both axes.'], False)],
  prac=[('The largest value is 38 and the graph paper has 10 squares up. A good scale is 1 square = how many units? Type a number.', '4', '10 × 4 = 40, enough for 38.', ['4'])],
  quiz=[('m', 'In a bar graph the bars should:', 'have equal widths', ['touch each other', 'have different widths', 'be drawn without a scale']), ('t', 'A bar graph needs a title.', True)]),
 ('5-1', 5): dict(
  beats=[('A line graph joins points to show change over time. A travel graph plots distance against time. A steep line means fast travel, a flat line means the traveller has stopped, and a line going down means coming back. Speed is the distance divided by the time for each part of the graph.',
          'Reading travel graphs', ['distance up, time across', 'steep line: fast', 'flat line: stopped', 'speed = distance ÷ time'])],
  revs=[('ul', 'How do we read travel graphs?', ['<b>Distance</b> is up the side and <b>time</b> along the bottom.', 'A <b>flat</b> line means no movement.', 'The <b>steeper</b> the line, the faster the speed.'], False)],
  prac=[('On a travel graph a cyclist is at 20 km at 1 hour and at 20 km at 1.5 hours. How many km did he travel in that half hour? Type the number.', '0', 'He did not move.', ['0'])],
  quiz=[('m', 'A horizontal line on a distance-time graph shows:', 'the traveller has stopped', ['maximum speed', 'travelling home', 'a mistake']), ('t', 'A steeper line means a higher speed.', True)]),
}

GLOSS = {
 '3-5': [('Average speed', 'The total distance divided by the total time.')],
 '3-7': [('VAT', 'Value Added Tax: a percentage of the price added by the government.')],
 '4-1': [('Complementary angles', 'Two angles that add up to 90°.'), ('Supplementary angles', 'Two angles that add up to 180°.')],
 '4-2': [('Chord', 'A straight line joining two points on a circle.'), ('Sector', 'A slice of a circle between two radii.')],
 '5-1': [('Tally', 'Marks used to count items, with a bar across every group of five.'), ('Frequency', 'The number of times an item occurs.')],
}
