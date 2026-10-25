"""Prepare sourced (free-licence) pictures for the app: copy SVGs, and give photos the Jifunze Hub look
(square crop, purple/amber colour grade, soft rounded frame) so they sit comfortably next to the cartoon art.
Reads art/sourced, writes art/web/sourced and art/web/photos. Originals are never modified."""
import os, shutil
from PIL import Image, ImageEnhance, ImageOps, ImageDraw, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC, WEB = os.path.join(ROOT, 'art', 'sourced'), os.path.join(ROOT, 'art', 'web')
os.makedirs(os.path.join(WEB, 'sourced'), exist_ok=True); os.makedirs(os.path.join(WEB, 'photos'), exist_ok=True)
for f in os.listdir(SRC):
    if f.lower().endswith('.svg'): shutil.copy2(os.path.join(SRC, f), os.path.join(WEB, 'sourced', f))

PURPLE, AMBER, CREAM = (36, 17, 61), (232, 164, 43), (255, 244, 222)

def grade(im, size=520, strength=0.38, radius=48, crop=None):
    im = ImageOps.exif_transpose(im).convert('RGB')
    if crop:  # (centre x, centre y, side) in source pixels, chosen by eye so the subject is framed and logos are left out
        cx, cy, side = crop; l, t = max(0, min(im.width - side, cx - side // 2)), max(0, min(im.height - side, cy - side // 2)); im = im.crop((l, t, l + side, t + side))
    else:
        s = min(im.size); l, t = (im.width - s) // 2, (im.height - s) // 2; im = im.crop((l, t, l + s, t + s))
    im = im.resize((size, size), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.85)).enhance(1.12)
    duo = ImageOps.colorize(ImageOps.grayscale(im), black=PURPLE, white=CREAM, mid=AMBER)  # purple -> amber -> cream tone map
    im = Image.blend(im, duo, strength)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius, fill=255)
    out = im.convert('RGBA'); out.putalpha(mask)
    border = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(border).rounded_rectangle([3, 3, size - 4, size - 4], radius - 3, outline=AMBER + (255,), width=6)
    return Image.alpha_composite(out, border)

def grade_plain(im, maxw=820, strength=0.22, radius=26):
    """Keep the whole picture (no square crop), light brand colour grade, rounded corners, amber border."""
    im = ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((maxw, maxw))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(0.9)).enhance(1.08)
    duo = ImageOps.colorize(ImageOps.grayscale(im), black=PURPLE, white=CREAM, mid=AMBER); im = Image.blend(im, duo, strength)
    w, h = im.size; mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=255)
    out = im.convert('RGBA'); out.putalpha(mask); border = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(border).rounded_rectangle([2, 2, w - 3, h - 3], radius - 2, outline=AMBER + (255,), width=5)
    return Image.alpha_composite(out, border)

PHOTOS = {  # file prefix -> (output name, crop centre/side in source px)
    'Kerosene-lamp-01': ('kerosene-lamp.png', None), 'Kenyan_farmer_with_a_biogas_lamp': ('farmer-biogas.png', None),
    'Pressurized_water_fire': ('extinguisher-water.png', 'plain'), 'Fire_extinguisher_ajm': ('extinguisher-co2.png', 'plain'),
    'Claw-hammer': ('t-hammer.png', 'plain'), 'Screwdriver_-_Self': ('t-screwdriver.png', 'plain'), '-Kneeling_Carpenter': ('t-carpenter.png', 'plain'), 'US_Navy_071006': ('t-roof.png', 'plain'), 'Late_20th_century_Matador': ('t-spanner.png', 'plain'), 'Mallet_(AM': ('t-mallet.png', 'plain'), 'Centre_Punch': ('t-punch.png', 'plain'), 'Toolbox_(499': ('t-toolbox.png', 'plain'),
    'Step-ladder': ('p-stepladder.png', 'plain'), 'Workshop_stool': ('p-stool.png', 'plain'), 'Photo-CarBattery': ('p-battery.png', 'plain'), 'Timber_cutter': ('p-log.png', 'plain'), 'Ryde_Pier': ('p-planks.png', 'plain'), 'Weatherworn': ('p-grain.png', 'plain'), 'NEA_recycling': ('p-bins.png', 'plain'), 'Compost_pile': ('p-compost.png', 'plain'), 'Four_compost': ('p-compost4.png', 'plain'), 'Trash_in_kampala': ('p-trash.png', 'plain'), 'PINZE': ('p-pliers.png', 'plain'), 'Charade': ('p-clamp.png', 'plain'), 'Old_vice': ('p-vice.png', 'plain'), 'Tongs_steel': ('p-tongs.png', 'plain'), 'Office_stainless': ('p-clip.png', 'plain'), 'Pots_and_pans': ('p-market.png', 'plain'), 'Wings_to_Fly': ('p-student.png', 'plain'), 'Shoe_rack_outside': ('p-shoerack.png', 'plain'), 
    'Connecting_Classrooms': ('tabichi.png', (2350, 1500, 2400)), '2018_London_Marathon_Eliud_Kipchoge': ('kipchoge.png', (3270, 1150, 1900)),
}
for f in os.listdir(SRC):
    if f.lower().endswith(('.jpg', '.jpeg')):
        key = next((k for k in PHOTOS if f.startswith(k)), None)
        name, crop = PHOTOS[key] if key else (os.path.splitext(f)[0].lower() + '.png', None)
        im0 = Image.open(os.path.join(SRC, f)); out = grade_plain(im0) if crop == 'plain' else grade(im0, crop=crop)
        out.save(os.path.join(WEB, 'photos', name), optimize=True); print('photo', f, '->', name)
print('prepared sourced images')
