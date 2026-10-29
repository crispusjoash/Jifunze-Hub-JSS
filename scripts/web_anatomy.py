"""Replaces the code-drawn anatomy pictures (art/web/cut/ld_<key>.png and their step pictures) with labelled diagrams from Wikimedia Commons
(sources kept in art/web/sources/organ-source/, credits in art/anatomy-sources.json).  SVGs are rendered with Electron (scripts/render-svg.js),
put on white, trimmed and written at most 1600 px wide (a very tall image is split into two columns).  The 'Step n' pictures become the same diagram revealed top to bottom.
The human-body diagram comes from an editable template whose placeholder texts are replaced here (English and Kiswahili).
Run:  python scripts/web_anatomy.py"""
import os, re, json, shutil, subprocess, tempfile
from PIL import Image, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..'))
SRC = os.path.join(R, 'art', 'web', 'sources', 'organ-source'); CUT = os.path.join(R, 'art', 'web', 'cut')
PLAN = json.load(open(os.path.join(R, 'art', 'pic-plan-linedraw.json'), encoding='utf-8'))['drawings']
ELECTRON = os.path.normpath(os.path.join(R, '..', 'ict-learning-rebuild', 'node_modules', '.bin', 'electron.cmd'))
W = os.path.join(tempfile.gettempdir(), 'anat'); IN = os.path.join(W, 'in'); OUT = os.path.join(W, 'out')
# drawing key -> source file in organ-source
USE = {'heart': 'Diagram of the human heart.svg', 'blood_vessels': 'Heart diagram-en.svg', 'brain': 'Brain anatomy.svg', 'circulation': 'Circulatory System en.svg',
       'digestive': 'Digestive system diagram en.svg', 'ear': 'Anatomy of the Human Ear.svg', 'eye': 'Schematic_diagram_of_the_human_eye_en.svg',
       'female_repro': 'Basic Female Reproductive System (English).svg', 'male_repro': 'Male_internal_reproductive_organs.svg', 'lungs': 'Respiratory system complete en.svg',
       'skeleton': 'Human_skeleton_front_en.svg', 'tooth': 'Human_tooth_diagram-en.svg', 'kidney': 'Blausen_0592_KidneyAnatomy_01.png',
       'skin': 'Anatomy_The_Skin_-_NCI_Visuals_Online.jpg', 'human_body': 'BODY_en', 'human_body_sw': 'BODY_sw'}
BODY = {  # template id -> (English label, English function, Kiswahili label, Kiswahili function)
 'text2277': ('Brain', 'controls the body', 'Ubongo', 'huongoza mwili'), 'text2289': ('Lungs', 'gas exchange', 'Mapafu', 'kupumua'),
 'text2301': ('Urinary bladder', 'stores urine', 'Kibofu', 'huhifadhi mkojo'), 'text2221': ('Lymph nodes', 'filter germs', 'Tezi za limfu', 'huchuja vijidudu'),
 'text2240': ('Pancreas', 'makes insulin', 'Kongosho', 'hutoa insulini'), 'text2404': ('Spleen', 'filters blood', 'Bandama', 'huchuja damu'),
 'text2431': ('Bone marrow', 'makes blood cells', 'Uboho', 'hutengeneza damu'), 'text2463': ('Blood vessels', 'carry blood', 'Mishipa ya damu', 'hubeba damu'),
 'text3474': ('Stomach', 'digests food', 'Tumbo', 'husaga chakula'), 'text2283': ('Heart', 'pumps blood', 'Moyo', 'husukuma damu'),
 'text2295': ('Intestines', 'absorb nutrients', 'Utumbo', 'hufyonza virutubisho'), 'text2255': ('Liver', 'processes nutrients', 'Ini', 'husindika virutubisho'),
 'text2268': ('Kidneys', 'filter blood', 'Figo', 'huchuja damu'), 'text2296': ('Skeleton', 'supports the body', 'Mifupa', 'hushikilia mwili'),
 'text2326': ('Muscles', 'move the body', 'Misuli', 'husogeza mwili'), 'text2380': ('Pharynx', 'throat', 'Koromeo', 'koo'),
 'text2447': ('Gallbladder', 'stores bile', 'Kibofu cha nyongo', 'huhifadhi nyongo')}
TITLE = ('Human body: main organs', 'Mwili: viungo vikuu')
def body_svg(sw):
    s = open(os.path.join(SRC, 'Male_template_with_organs.svg'), encoding='utf-8').read()
    def fix(m):
        tid, block = m.group(1), m.group(0)
        if tid == 'text2313': return ''
        if tid == 'text2317': return re.sub(r'(<tspan[^>]*>)[^<]*(</tspan>)', lambda mm: mm.group(1) + TITLE[1 if sw else 0] + mm.group(2), block, count=1)
        if tid in BODY:
            a = BODY[tid]; n = [0]
            def t(mm):
                n[0] += 1; return mm.group(1) + ((a[2] if sw else a[0]) if n[0] == 1 else '- ' + (a[3] if sw else a[1])) + mm.group(2)
            return re.sub(r'(<tspan[^>]*>)[^<]*(</tspan>)', t, block)
        return block
    s = re.sub(r'<text[^>]*id="(text\d+)"[^>]*>.*?</text>', fix, s, flags=re.S)
    return s.replace('width="1363" height="1211"', 'width="1363" height="1290" viewBox="0 0 1363 1290"', 1)
def finish(im):
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg.convert('RGB')
    bb = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    if bb: p = 24; im = im.crop((max(0, bb[0] - p), max(0, bb[1] - p), min(im.width, bb[2] + p), min(im.height, bb[3] + p)))
    if im.height > 1.6 * im.width:      # very tall (skeleton): two columns side by side so the labels stay readable on a card
        h = (im.height + 1) // 2; a = im.crop((0, 0, im.width, h)); b = im.crop((0, h, im.width, im.height))
        im = Image.new('RGB', (im.width * 2 + 40, h), 'white'); im.paste(a, (0, 0)); im.paste(b, (a.width + 40, 0))
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    return im
def reveal(im, k, n):
    h = round(im.height * k / (n + 1)); out = Image.new('RGB', im.size, 'white'); out.paste(im.crop((0, 0, im.width, h)), (0, 0)); return out
def main():
    shutil.rmtree(W, ignore_errors=True); os.makedirs(IN); os.makedirs(OUT)
    names = {}
    for k, f in USE.items():
        if f.startswith('BODY_'):
            open(os.path.join(IN, k + '.svg'), 'w', encoding='utf-8').write(body_svg(f.endswith('sw'))); names[k] = k + '.png'
        elif f.lower().endswith('.svg'):
            shutil.copy(os.path.join(SRC, f), os.path.join(IN, k + '.svg')); names[k] = k + '.png'
        else:
            names[k] = os.path.join(SRC, f)
    subprocess.run([ELECTRON, os.path.join(HERE, 'render-svg.js'), IN, OUT], check=True, timeout=900, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
    for k, n in names.items():
        p = n if os.path.isabs(n) else os.path.join(OUT, n)
        im = finish(Image.open(p)); base = k[:-3] if k.endswith('_sw') else k; suf = '_sw' if k.endswith('_sw') else ''
        im.save(os.path.join(CUT, 'ld_%s%s.png' % (base, suf)), optimize=True)
        steps = PLAN[base]['steps']
        for i in range(1, steps + 1): reveal(im, i, steps).save(os.path.join(CUT, 'ld_%s_s%d%s.png' % (base, i, suf)), optimize=True)
        print('ok', k, im.size)
if __name__ == '__main__': main()
