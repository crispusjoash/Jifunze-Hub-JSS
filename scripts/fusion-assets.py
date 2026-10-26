"""Copies Fusion ICT's own game graphics (exported with JPEXS into E:\\JifunzeHub\\tools\\ffdec\\gx) into app/fusion/<game>/<name>.png,
trimmed to their content. In-house use. Sprites use their last frame unless a frame is given. Rerun after a fresh export."""
import os, glob
from PIL import Image
GX = r'E:\JifunzeHub\tools\ffdec\gx'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app', 'fusion')
def sprite(swf, n, frame=None):
    fr = glob.glob(os.path.join(GX, swf, 'sprites', 'DefineSprite_%d' % n, '*.png'))
    fr.sort(key=lambda x: int(os.path.basename(x)[:-4]))
    return fr[frame - 1] if frame else fr[-1]
shape = lambda swf, n: os.path.join(GX, swf, 'shapes', '%d.png' % n)
image = lambda swf, n: os.path.join(GX, swf, 'images', '%s.png' % n)
H, B, T, M = 'm1s17', 'm2s30', 'm3s17', 'm4s12'
PACK = {
 'hang': {'palm': shape(H, 57), 'boat': shape(H, 952), 'sail': shape(H, 1698), 'happy': shape(H, 541), 'cheer': shape(H, 802), 'worried': shape(H, 800), 'umbrella': shape(H, 788),
          'nervous': shape(H, 1647), 'panic': shape(H, 1564), 'shark': shape(H, 243), 'sharkfar': shape(H, 241), 'sharkeat': shape(H, 217), 'croc': shape(H, 389), 'bird': shape(H, 404),
          'binoculars': shape(H, 186), 'drop': shape(H, 617), 'splash': shape(H, 266), 'falling': shape(H, 1668)},
 'buzz': {'wall': sprite(B, 4), 'numbers': sprite(B, 34), 'host': sprite(B, 621), 'buzzer': sprite(B, 155), 'buzzer2': sprite(B, 483), 'burst': sprite(B, 512), 'tick': sprite(B, 639), 'cross': sprite(B, 656),
          'flag': sprite(B, 505), 'p1': sprite(B, 300), 'p2': sprite(B, 291), 'p3': sprite(B, 481), 'p4': sprite(B, 298), 'p5': sprite(B, 294), 'p6': sprite(B, 289), 'p7': sprite(B, 137), 'p8': sprite(B, 474),
          'p9': sprite(B, 312), 'p10': sprite(B, 453)},
 'mil': {'stage': image(M, 96), 'bokeh': image(M, 148), 'play': sprite(M, 42), 'audience': sprite(M, 22, 1), 'half': sprite(M, 16, 1), 'phone': sprite(M, 19, 1),
         'audience_used': sprite(M, 22), 'half_used': sprite(M, 16), 'phone_used': sprite(M, 19), 'orb': sprite(M, 11), 'ring': sprite(M, 5)},
 'tree': {'island1': image(T, 652), 'island2': image(T, 686), 'island3': image(T, 647), 'island4': image(T, 33), 'tree1': image(T, '1_library.resources.engineElements.Tree2'), 'tree2': image(T, 512),
          'tree3': image(T, 573), 'tree4': image(T, 560), 'tree5': image(T, 518), 'tree6': image(T, 593), 'palm': image(T, 520), 'pine': image(T, 479), 'bush1': image(T, 525), 'bush2': image(T, 489),
          'cloud1': image(T, 468), 'cloud2': image(T, 399), 'cloud3': image(T, 411), 'cloud4': image(T, 402), 'city1': image(T, 365), 'city2': image(T, 371), 'flower': image(T, 542), 'grass': image(T, 527)},
}
n = 0
for game, items in PACK.items():
    os.makedirs(os.path.join(OUT, game), exist_ok=True)
    for name, src in items.items():
        im = Image.open(src).convert('RGBA'); box = im.getchannel('A').getbbox()
        if box: im = im.crop(box)
        if max(im.size) > 900: im.thumbnail((900, 900))
        im.save(os.path.join(OUT, game, name + '.png'), optimize=True); n += 1
print('fusion game graphics copied:', n)
