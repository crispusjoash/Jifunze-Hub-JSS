"""Makes narration clips with Piper (offline, free) for every notes point and explore part in the Grade 9 modules.
Clips are named by the same FNV-1a hash the app computes from the spoken text, listed in app/audio/manifest.json.
Run with the venv python: tools/venv/Scripts/python scripts/make-audio.py [--count]   (resumable: existing clips are skipped)"""
import glob, html, json, os, re, sys, wave, time
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(R, 'app', 'audio')
def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()
def fnv(t):
    h = 0x811c9dc5
    for b in t.encode('utf-8'): h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return format(h, '08x')
def texts():
    seen = {}
    for f in sorted(glob.glob(os.path.join(R, 'content', 'grade9', 'pre-technical', '[0-9]-*.json'))):
        m = json.load(open(f, encoding='utf-8'))
        for t in m['topics']:
            for it in t['items']:
                if it['type'] != 'lesson': continue
                for p in it['pages']:
                    if p.get('type') == 'notes':
                        for b in p['bullets']: seen[fnv(plain(b))] = plain(b)
                    if p.get('type') == 'action':
                        for st in p['steps']: seen[fnv(plain(st))] = plain(st)
                    if p.get('type') == 'explore':
                        for pt in p['parts']: x = plain(pt['label'] + '. ' + plain(pt['text'])); seen[fnv(x)] = x
    return seen
T = texts()
if '--count' in sys.argv: print(len(T), 'clips,', sum(len(v) for v in T.values()), 'characters'); sys.exit()
import lameenc
from piper import PiperVoice
v = PiperVoice.load(os.path.join(R, 'tools', 'voices', 'en_GB-alan-medium.onnx'))
os.makedirs(OUT, exist_ok=True); mp = os.path.join(OUT, 'manifest.json')
man = json.load(open(mp)) if os.path.exists(mp) else {}
todo = [(k, t) for k, t in T.items() if not os.path.exists(os.path.join(OUT, k + '.mp3'))]; print('to make', len(todo), flush=True); t0 = time.time()
for n, (k, t) in enumerate(todo, 1):
    chunks = list(v.synthesize(t)); pcm = b''.join(c.audio_int16_bytes for c in chunks); rate = chunks[0].sample_rate
    enc = lameenc.Encoder(); enc.set_bit_rate(40); enc.set_in_sample_rate(rate); enc.set_channels(1); enc.set_quality(2)
    open(os.path.join(OUT, k + '.mp3'), 'wb').write(enc.encode(pcm) + enc.flush()); man[k] = k + '.mp3'
    if n % 25 == 0 or n == len(todo): json.dump(man, open(mp, 'w')); print(n, '/', len(todo), f'{time.time() - t0:.0f}s', flush=True)
json.dump({k: man[k] for k in T if k in man}, open(mp, 'w')); print('done', len(man))
