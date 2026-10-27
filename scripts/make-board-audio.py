"""Records the explanation of every board beat (the `say` text) in Adam's voice with Kokoro (kokoro-onnx, offline, free).
Clips are named by the FNV-1a hash of the raw `say` text, which the player (app/engine28.js) computes too, and listed in app/audio/math/manifest.json
with their length in seconds, so the drawing is fitted to the voice.  Resumable: clips that exist are skipped.
Run with the Kokoro venv:  tools/venv-kokoro/Scripts/python scripts/make-board-audio.py [module json ...] [--count]
(about 7x slower than real time on an older CPU: a module with 40 beats takes about an hour.)"""
import glob, html, json, os, re, sys, time
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(R, 'app', 'audio', 'math'); MD = os.path.join(R, 'content', 'grade9', 'mathematics')
VOICE, SPEED = 'am_adam', 1.0

def fnv(t):
    h = 0x811c9dc5
    for b in t.encode('utf-8'): h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return format(h, '08x')
def spoken(say):
    s = html.unescape(re.sub(r'<[^>]+>', '', say))
    for a, b in (('−', ' minus '), ('×', ' times '), ('÷', ' divided by '), ('°C', ' degrees Celsius'), ('°', ' degrees'), ('=', ' equals '), ('≤', ' is less than or equal to '), ('≥', ' is greater than or equal to '), ('<', ' is less than '), ('>', ' is greater than '), ('KES', 'Kenya shillings')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()
def beats(files):
    seen = {}
    for f in files:
        m = json.load(open(f, encoding='utf-8'))
        for t in m['topics']:
            for it in t['items']:
                if it['type'] != 'lesson': continue
                for p in it['pages']:
                    if p.get('type') == 'board':
                        for b in p['beats']:
                            if b.get('say'): seen[fnv(b['say'])] = spoken(b['say'])
    return seen

if __name__ == '__main__':
    files = [os.path.join(MD, os.path.basename(a)) for a in sys.argv[1:] if not a.startswith('--')] or sorted(f for f in glob.glob(os.path.join(MD, '[0-9]-*.json')))
    T = beats(files)
    if '--count' in sys.argv: print(len(T), 'clips,', sum(len(v) for v in T.values()), 'characters'); sys.exit()
    import onnxruntime as ort, lameenc
    from kokoro_onnx import Kokoro
    so = ort.SessionOptions(); so.intra_op_num_threads = 4; so.inter_op_num_threads = 1
    k = Kokoro.from_session(ort.InferenceSession(os.path.join(R, 'tools', 'kokoro', 'kokoro-v1.0.int8.onnx'), sess_options=so, providers=['CPUExecutionProvider']), os.path.join(R, 'tools', 'kokoro', 'voices-v1.0.bin'))
    os.makedirs(OUT, exist_ok=True); mp = os.path.join(OUT, 'manifest.json'); man = json.load(open(mp)) if os.path.exists(mp) else {}
    todo = [(h, t) for h, t in T.items() if h not in man or not os.path.exists(os.path.join(OUT, man[h]['f']))]; print('to record', len(todo), 'of', len(T), flush=True); t0 = time.time()
    for n, (h, text) in enumerate(todo, 1):
        a, sr = k.create(text, voice=VOICE, speed=SPEED, lang='en-us'); pcm = (np.clip(a, -1, 1) * 32767).astype('<i2').tobytes()
        enc = lameenc.Encoder(); enc.set_bit_rate(48); enc.set_in_sample_rate(sr); enc.set_channels(1); enc.set_quality(2)
        open(os.path.join(OUT, h + '.mp3'), 'wb').write(enc.encode(pcm) + enc.flush()); man[h] = {'f': h + '.mp3', 'd': round(len(a) / sr, 2)}
        json.dump(man, open(mp, 'w'), indent=0); print(n, '/', len(todo), f'{time.time() - t0:.0f}s', f'{len(a) / sr:.1f}s of audio', flush=True)
    print('done', len(man))
