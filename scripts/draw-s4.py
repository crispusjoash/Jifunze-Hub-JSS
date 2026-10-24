"""Draws the Strand 4 tool icons and the locality-problems scene as SVG (flat purple-outline style) into art/web, plus the hotspot file.
Used because the Codex image batch timed out; replace with generated art later by pointing assets.js at the .png files."""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
W = os.path.join(R, 'art', 'web')
OL, ST = '#24113D', 5
def svg(body, vb='0 0 200 200'): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" stroke="{OL}" stroke-width="{ST}" stroke-linejoin="round" stroke-linecap="round">{body}</svg>'
def w(path, s): os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8').write(s)
STEEL, STEEL2, RED, GOLD, WOOD, WOOD2, BLK = '#C9CED8', '#9AA3B5', '#D9483B', '#E8A42B', '#C98A4B', '#A9703A', '#2B2B33'
I = {}
I['pliers'] = svg(f'<path d="M92 20 L84 100 L60 112 L72 36 Z" fill="{STEEL}"/><path d="M108 20 L116 100 L140 112 L128 36 Z" fill="{STEEL}"/><path d="M84 100 L116 100 L128 120 L72 120 Z" fill="{STEEL2}"/><circle cx="100" cy="110" r="7" fill="{GOLD}"/><path d="M72 120 L40 184 Q50 192 62 186 L100 130 Z" fill="{RED}"/><path d="M128 120 L160 184 Q150 192 138 186 L100 130 Z" fill="{RED}"/>')
I['g-clamp'] = svg(f'<path d="M50 40 H150 V70 H80 V150 H150 V180 H50 Z" fill="{STEEL}"/><rect x="118" y="60" width="16" height="96" fill="{STEEL2}"/><rect x="104" y="150" width="44" height="14" rx="4" fill="{STEEL}"/><rect x="82" y="22" width="86" height="14" rx="7" fill="{BLK}"/><rect x="118" y="32" width="14" height="30" fill="{STEEL2}"/>')
I['tongs'] = svg(f'<path d="M96 24 L60 176" fill="none" stroke-width="16"/><path d="M104 24 L140 176" fill="none" stroke-width="16"/><path d="M96 24 L60 176" fill="none" stroke="{STEEL}" stroke-width="8"/><path d="M104 24 L140 176" fill="none" stroke="{STEEL}" stroke-width="8"/><circle cx="100" cy="30" r="12" fill="{GOLD}"/><rect x="44" y="164" width="30" height="16" rx="6" fill="{STEEL2}"/><rect x="126" y="164" width="30" height="16" rx="6" fill="{STEEL2}"/>')
I['clip'] = svg(f'<rect x="30" y="90" width="90" height="70" rx="4" fill="#FFF4DE"/><path d="M40 80 H110 V120 H40 Z" fill="{BLK}"/><path d="M52 80 V40 Q75 20 98 40 V80" fill="none" stroke="{STEEL2}" stroke-width="8"/><rect x="130" y="50" width="22" height="100" rx="8" fill="{WOOD}"/><path d="M130 100 H152" /><circle cx="141" cy="68" r="5" fill="{WOOD2}"/>')
I['bench-vice'] = svg(f'<rect x="20" y="150" width="160" height="30" rx="4" fill="{WOOD}"/><rect x="50" y="70" width="90" height="70" rx="6" fill="{STEEL2}"/><rect x="40" y="52" width="34" height="46" rx="4" fill="{STEEL}"/><rect x="100" y="52" width="40" height="46" rx="4" fill="{STEEL}"/><path d="M140 110 H178" stroke-width="10"/><circle cx="182" cy="110" r="8" fill="{RED}"/>')
I['hammer'] = svg(f'<rect x="92" y="70" width="18" height="118" rx="7" fill="{WOOD}"/><path d="M40 50 Q50 28 90 28 H150 V68 H90 Q56 68 40 50 Z" fill="{STEEL}"/><rect x="146" y="26" width="24" height="44" rx="5" fill="{STEEL2}"/>')
I['screwdriver'] = svg(f'<rect x="36" y="20" width="26" height="60" rx="10" fill="{GOLD}"/><rect x="45" y="78" width="8" height="90" fill="{STEEL}"/><path d="M43 168 L55 168 L55 182 L43 182 Z" fill="{STEEL2}"/><rect x="128" y="20" width="26" height="60" rx="10" fill="{RED}"/><rect x="137" y="78" width="8" height="90" fill="{STEEL}"/><path d="M133 168 L149 168 L141 184 Z" fill="{STEEL2}"/>')
I['spanner'] = svg(f'<g transform="rotate(-40 100 100)"><rect x="82" y="50" width="36" height="100" fill="{STEEL}"/><path d="M62 50 V26 H84 V44 H116 V26 H138 V50 Q138 62 120 62 H80 Q62 62 62 50 Z" fill="{STEEL}"/><circle cx="100" cy="164" r="26" fill="{STEEL}"/><path d="M100 150 L112 157 V171 L100 178 L88 171 V157 Z" fill="#FFF4DE"/></g>')
I['punch'] = svg(f'<path d="M52 20 H78 V40 L72 160 L65 188 L58 160 L52 40 Z" fill="{STEEL}"/><rect x="48" y="56" width="34" height="26" fill="{STEEL2}"/><path d="M122 20 H148 V40 L142 160 L135 188 L128 160 L122 40 Z" fill="{STEEL}"/><rect x="118" y="100" width="34" height="14" fill="{GOLD}"/>')
I['mallet'] = svg(f'<rect x="92" y="90" width="16" height="100" rx="6" fill="{WOOD2}"/><rect x="40" y="30" width="120" height="66" rx="22" fill="{WOOD}"/><path d="M62 34 V92 M138 34 V92" fill="none"/>')
I['toolbox'] = svg(f'<rect x="28" y="70" width="144" height="100" rx="8" fill="{RED}"/><rect x="28" y="70" width="144" height="26" fill="#B5352A"/><path d="M72 70 V46 Q72 38 80 38 H120 Q128 38 128 46 V70" fill="none" stroke-width="9"/><rect x="88" y="90" width="24" height="22" rx="4" fill="{GOLD}"/>')
for k, s in I.items(): w(os.path.join(W, 'icons', k + '.svg'), s)

# ---- locality-problems scene (1672 x 941); six problems along the lower half
Wd, Ht = 1672, 941
X = [0.09, 0.27, 0.43, 0.60, 0.77, 0.92]
def at(i, body): return f'<g transform="translate({X[i] * Wd:.0f} {0.80 * Ht:.0f})">{body}</g>'
litter = ''.join(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="6" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, ww, hh, c, r in [(-90, -20, 40, 26, '#4FA3D9', 20), (-30, 0, 34, 22, '#E8A42B', -30), (20, -30, 44, 28, '#7BC86C', 15), (60, 10, 30, 30, '#D9483B', 40), (-60, 30, 36, 20, '#FFF4DE', -10), (0, -60, 30, 40, '#9AA3B5', 60)])
bench = f'<rect x="-110" y="-70" width="220" height="26" fill="{WOOD}"/><rect x="-110" y="-40" width="80" height="22" fill="{WOOD}" /><rect x="50" y="-40" width="60" height="22" fill="{WOOD}"/><rect x="-100" y="-20" width="22" height="80" fill="{WOOD2}"/><rect x="80" y="-20" width="22" height="80" fill="{WOOD2}"/><path d="M-30 -40 L-10 -10 L20 -34" fill="none" stroke-dasharray="1 12"/>'
shoes = ''.join(f'<path d="M{x} {y} q0 -34 36 -34 h34 q22 0 22 24 v10 z" fill="{c}"/>' for x, y, c in [(-110, 20, '#2B2B33'), (-30, 10, '#D9483B'), (30, 30, '#4FA3D9'), (-70, 52, '#E8A42B'), (-10, 62, '#7BC86C')])
fence = f'<rect x="-120" y="-30" width="20" height="100" fill="{WOOD}" transform="rotate(-12 -110 70)"/><rect x="-60" y="-50" width="20" height="120" fill="{WOOD}"/><rect x="40" y="-20" width="20" height="90" fill="{WOOD}" transform="rotate(15 50 70)"/><rect x="-125" y="-10" width="190" height="14" fill="{WOOD2}" transform="rotate(-8 -125 0)"/><path d="M-120 30 H-30" stroke-dasharray="14 18"/><g fill="#5FAE4E"><circle cx="100" cy="50" r="18"/><circle cx="135" cy="58" r="14"/></g>'
tools = f'<g transform="rotate(-8)"><rect x="-120" y="30" width="190" height="12" rx="5" fill="{WOOD}"/><path d="M60 22 H100 L90 52 H64 Z" fill="{STEEL}"/></g><g transform="rotate(10)"><rect x="-90" y="-10" width="170" height="12" rx="5" fill="{WOOD}"/><path d="M-110 -26 H-70 V6 H-110 Z" fill="{STEEL}"/></g>'
papers = ''.join(f'<rect x="{x}" y="{y}" width="46" height="60" fill="#FFF4DE" transform="rotate({r} {x} {y})"/>' for x, y, r in [(-100, -20, 20), (-30, 20, -25), (30, -30, 35), (70, 30, -10), (-60, 50, 5)])
body = [litter, bench, shoes, fence, tools, papers]
extra = f'<rect x="1450" y="180" width="200" height="320" fill="#FFF4DE"/><rect x="1450" y="180" width="200" height="320" fill="none"/>'
scene = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wd} {Ht}" stroke="{OL}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE3F5"/><stop offset="1" stop-color="#FFF4DE"/></linearGradient></defs>
<rect width="{Wd}" height="{Ht}" fill="url(#sk)" stroke="none"/>
<circle cx="1500" cy="130" r="70" fill="#FFD36B" stroke="none"/>
<path d="M0 420 Q250 330 520 410 T1100 400 T1672 380 V560 H0 Z" fill="#8FCB7A" stroke="none"/>
<g><rect x="120" y="160" width="620" height="270" fill="#FFF4DE"/><path d="M90 160 L430 60 L770 160 Z" fill="#8E5CC7"/><rect x="190" y="230" width="90" height="110" fill="#6FB7E6"/><rect x="330" y="230" width="90" height="110" fill="#6FB7E6"/><rect x="480" y="260" width="110" height="170" fill="{WOOD}"/><rect x="620" y="230" width="90" height="110" fill="#6FB7E6"/></g>
<g stroke="none"><rect x="900" y="250" width="30" height="180" fill="{WOOD2}"/><circle cx="915" cy="220" r="80" fill="#5FAE4E"/><circle cx="860" cy="260" r="55" fill="#6FBF5C"/><circle cx="975" cy="265" r="55" fill="#6FBF5C"/></g>
<rect x="0" y="560" width="{Wd}" height="{Ht - 560}" fill="#E8C98B" stroke="none"/><path d="M0 560 H{Wd}" fill="none"/>
{''.join(at(i, b) for i, b in enumerate(body))}
<rect x="1250" y="470" width="400" height="14" fill="none" stroke="none"/>
</svg>'''
w(os.path.join(W, 'scenes', 'locality-problems.svg'), scene)
labels = ['Litter with no bin', 'Broken bench', 'Shoes with no rack', 'Broken fence', 'Tools on the ground', 'Notices with no board']
hz = [{'label': l, 'nx': X[i], 'ny': 0.80, 'nr': 0.075} for i, l in enumerate(labels)]
json.dump({'image': 'art/web/scenes/locality-problems.svg', 'size': [Wd, Ht], 'hazards': hz}, open(os.path.join(R, 'art', 'locality-problems.hotspots.json'), 'w'), indent=2)
print('drew', len(I), 'icons and the locality scene')
