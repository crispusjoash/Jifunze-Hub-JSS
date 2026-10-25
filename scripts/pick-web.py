"""Downloads chosen web-search candidates (tools/<dir>/list.json) into art/sourced-cut/<key>.jpg and records their source addresses in art/web-sources.json.
Usage: python scripts/pick-web.py web2:6=nail web2:15=mallet web1:6=plank ...   (in-house use; the log lets any picture be replaced later)"""
import json, os, sys, urllib.request, io
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(R, 'art', 'sourced-cut'); os.makedirs(OUT, exist_ok=True)
LOG = os.path.join(R, 'art', 'web-sources.json'); log = json.load(open(LOG, encoding='utf-8')) if os.path.exists(LOG) else {}
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
for a in sys.argv[1:]:
    src, key = a.split('='); d, n = src.split(':'); L = json.load(open(os.path.join(R, 'tools', d, 'list.json'), encoding='utf-8')); e = next(x for x in L if x['n'] == int(n))
    try:
        data = urllib.request.urlopen(urllib.request.Request(e['url'], headers={'User-Agent': UA}), timeout=40).read(); im = Image.open(io.BytesIO(data))
        if im.mode in ('RGBA', 'LA', 'P'):   # keep real transparency if the file has it, else flatten on white for the cutout tool
            im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); alpha = im.split()[3].getextrema()[0] < 250
        else: alpha = False
        (bg if im.mode == 'RGBA' else im.convert('RGB')).save(os.path.join(OUT, key + '.jpg'), quality=92)
        log[key] = {'url': e['url'], 'page': e.get('page'), 'query': e['q'], 'had_transparency': alpha}; print('ok', key, im.size, 'alpha' if alpha else '')
    except Exception as ex: print('FAIL', key, ex)
json.dump(log, open(LOG, 'w', encoding='utf-8'), indent=1)
