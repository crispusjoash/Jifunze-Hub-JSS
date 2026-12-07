"""Render JSS picture contact sheets: python scripts/jss-contact-sheets.py <pairs.json> <outdir> [per_sheet=48]
pairs.json: list of {id, file (relative to art/web), line1, line2, line3}. Writes <outdir>/sheet-NNN.png and sheet-NNN.json (index)."""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
pairs = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]; per = int(sys.argv[3]) if len(sys.argv) > 3 else 48
os.makedirs(out, exist_ok=True)
COLS, CW, CH, TH = 8, 236, 262, 170
try: F = ImageFont.truetype('arial.ttf', 12); FB = ImageFont.truetype('arialbd.ttf', 12)
except Exception: F = FB = ImageFont.load_default()
def wrap(d, t, font, w, n):
    words, lines, cur = str(t).split(), [], ''
    for wd in words:
        if d.textlength((cur + ' ' + wd).strip(), font=font) <= w: cur = (cur + ' ' + wd).strip()
        else: lines.append(cur); cur = wd
    lines.append(cur); lines = [l for l in lines if l][:n]
    return lines
LO = int(sys.argv[4]) if len(sys.argv) > 4 else 0; HI = int(sys.argv[5]) if len(sys.argv) > 5 else 10**9   # optional sheet range (1-based, inclusive) so several processes can share the work
for si in range(0, len(pairs), per):
    if not (LO <= si // per + 1 <= HI): continue
    chunk = pairs[si:si + per]; rows = (len(chunk) + COLS - 1) // COLS
    sh = Image.new('RGB', (COLS * CW, rows * CH), 'white'); d = ImageDraw.Draw(sh)
    for i, p in enumerate(chunk):
        x, y = (i % COLS) * CW, (i // COLS) * CH
        d.rectangle([x + 1, y + 1, x + CW - 2, y + CH - 2], outline='#999')
        try:
            im = Image.open(os.path.join(R, 'art', 'web', p['file']));
            if im.format == 'SVG' or p['file'].endswith('.svg'): raise ValueError
            im.thumbnail((CW - 8, TH - 4), reducing_gap=2.0); im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); im = bg.convert('RGB')
            sh.paste(im, (x + (CW - im.width) // 2, y + 4 + (TH - 4 - im.height) // 2))
        except Exception: d.text((x + 10, y + 60), 'SVG/unreadable\n' + os.path.basename(p['file']), fill='red', font=F)
        d.rectangle([x + 2, y + 2, x + 30, y + 16], fill='#222'); d.text((x + 5, y + 3), str(si + i + 1), fill='white', font=FB)
        ty = y + TH + 2
        for ln in wrap(d, p['line1'], FB, CW - 8, 2): d.text((x + 4, ty), ln, fill='#b00', font=FB); ty += 13
        for ln in wrap(d, p['line2'], F, CW - 8, 2): d.text((x + 4, ty), ln, fill='#003', font=F); ty += 13
        for ln in wrap(d, p['line3'], F, CW - 8, 3): d.text((x + 4, ty), ln, fill='#333', font=F); ty += 13
    n = si // per + 1
    sh.save(os.path.join(out, f'sheet-{n:03d}.jpg'), quality=82)
    json.dump([dict(n=si + i + 1, **p) for i, p in enumerate(chunk)], open(os.path.join(out, f'sheet-{n:03d}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(pairs), 'pairs ->', (len(pairs) + per - 1) // per, 'sheets')
