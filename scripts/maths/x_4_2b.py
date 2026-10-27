"""Extra Scale Drawing topic: field book, baseline and offsets, and the area of a surveyed field (after topic t8)."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mathmod import *

AFTER = 't8'
OUT = [('+', 'Record a survey in a field book and find the area of the field')]
K = 1.4; X0, YB = 120, 330          # 1 m = 1.4 px, baseline y
def px(m): return X0 + m * K
def field(items=True):
    up = [(0, 0), (120, 60), (240, 90), (360, 0)]; dn = [(0, 0), (180, 100), (360, 0)]
    o = [LN((px(0), YB), (px(360), YB), WH, width=6)]
    pts = [(px(a), YB - b * K) for a, b in up] + [(px(a), YB + b * K) for a, b in reversed(dn[1:-1])]
    o.append(PG(pts, BL))
    return o, up, dn

def notes():
    o, up, dn = field()
    d = board('Survey with a baseline', [
        B('To survey a field we walk along a straight baseline from X to Y. At points along it we measure offsets: short lines at right angles to the baseline, out to the boundary. Everything is written in a field book.', head('Baseline and offsets'), *o, *[LN((px(a), YB), (px(a), YB - b * K), OR) for a, b in up[1:3]], LN((px(180), YB), (px(180), YB + 100 * K), OR), W('X', px(0) - 30, YB + 6, s=44), W('Y', px(360) + 14, YB + 6, s=44), W('baseline', 330, YB + 36, s=34, c=Y), W('offsets', px(120) - 80, YB - 40, s=34, c=OR), clear=True),
        B('The field book has the distances along the baseline in the middle column. Offsets above the baseline go in the left column and offsets below go in the right column. We read it from X up to Y.', head('The field book'), TBL([['above', 'along XY', 'below'], ['', '360  Y', ''], ['90', '240', ''], ['', '180', '100'], ['60', '120', ''], ['', '0  X', '']], 280, 165, 240, 46, s=34, cws=[210, 240, 210]), clear=True),
        B('To find the area, divide the field into triangles and trapezia. Above the baseline: triangle X to 120: half times 120 times 60 is 3 600. Trapezium: half of 60 plus 90, times 120, is 9 000. Last triangle: half times 120 times 90 is 5 400.', head('Above the baseline'), steps(['triangle: ½ × 120 × 60 = 3 600', 'trapezium: ½ (60 + 90) × 120 = 9 000', 'triangle: ½ × 120 × 90 = 5 400', 'sum above = 18 000 m²'], 130, 215, dy=82, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Below the baseline there are two triangles, each with a base of 180 metres and a height of 100 metres: half times 180 times 100 is 9 000 each, so 18 000 square metres. The total area is 18 000 plus 18 000, which is 36 000 square metres.', head('Below, then the total'), steps(['2 triangles: 2 × (½ × 180 × 100)', '= 18 000 m²', 'total = 18 000 + 18 000 = 36 000 m²'], 130, 235, dy=100, s=48, colors=[BL, GR, Y]), clear=True),
        B('Land is measured in hectares. One hectare is 10 000 square metres. So 36 000 square metres divided by 10 000 is 3.6 hectares. To draw the map, choose a scale such as 1 centimetre to 40 metres, so the baseline of 360 metres is 9 centimetres.', head('Hectares and the map'), steps(['1 ha = 10 000 m²', '36 000 ÷ 10 000 = 3.6 ha', 'scale 1 cm : 40 m → XY = 9 cm'], 130, 235, dy=100, s=50, colors=[GY, GR, Y]), clear=True),
    ])
    return {'e1': [d]}

def practice():
    return {'e1': solve('Survey and area', [P_('Along a baseline an offset of 60 m is at 120 m from X. A triangle has base 120 m and height 60 m. Find its area (m²).', '3600', '½ × 120 × 60.', ['3 600']), P_('A trapezium has parallel sides 60 m and 90 m, 120 m apart. Find its area (m²).', '9000', '½ (60 + 90) × 120.', ['9 000']), P_('A field has area 36 000 m². Express this in hectares.', '3.6', '÷ 10 000.', ['3.6'], 'ha'), P_('A baseline of 360 m is drawn to a scale of 1 cm : 40 m. How many cm long is it?', '9', '360 ÷ 40.', ['9']), P_('How many square metres are in 1 hectare?', '10000', 'A square of side 100 m.', ['10 000'])])}

def revision():
    return ({'e1': [Q('How do we record a survey in a field book and find the area of the field?', OL('Mark a <b>baseline</b> XY and measure distances along it.', 'At each point measure the <b>offset</b>, at right angles to the baseline.', 'Record distances in the middle and offsets on the left and right of the <b>field book</b>.', 'Divide the field into <b>triangles and trapezia</b> and add their areas.', '<b>1 ha = 10 000 m²</b>.'), TB(['Shape', 'Area'], ['Triangle', '½ × base × height'], ['Trapezium', '½ (a + b) × h'], ['Field above the baseline', '3 600 + 9 000 + 5 400 = 18 000 m²'], ['Whole field', '36 000 m² = 3.6 ha']))]},
            {'e1': [('Convert 54 000 m² to hectares. (1 mark)', '5.4 ha.'), ('A triangle has base 180 m and height 100 m. Find its area. (2 marks)', '9 000 m².')]})

def quiz():
    T = OUT[0][1]
    return {'e1': [mcq(T, 'An offset is measured:', 'At right angles to the baseline', ['Along the baseline', 'At 45° to it', 'Anywhere']), mcq(T, '1 hectare is:', '10 000 m²', ['100 m²', '1 000 m²', '100 000 m²']), mcq(T, 'The area of a trapezium with parallel sides 60 and 90, 120 apart, is:', '9 000 m²', ['18 000 m²', '4 500 m²', '7 200 m²']), mcq(T, 'A field of 36 000 m² is:', '3.6 ha', ['36 ha', '0.36 ha', '360 ha']), tf(T, 'A field book records baseline distances and offsets.', True)]}
