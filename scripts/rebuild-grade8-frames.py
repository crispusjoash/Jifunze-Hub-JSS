"""Re-export Grade 8 frame assets from stored lesson boards, without rebuilding lessons."""
import json
import re
from pathlib import Path
from mathdraw import frames
from PIL import Image, ImageChops
ROOT = Path(__file__).resolve().parents[1]
CUT = ROOT / 'art/web/cut'

def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values(): yield from walk(child)
    elif isinstance(value, list):
        for child in value: yield from walk(child)

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--grades', nargs='+', type=int, choices=[7, 8, 9], default=[8])
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--resume-after', type=float, default=0)
    parser.add_argument('--files-from', help='Restrict exports to module paths in a board-text repair report')
    args = parser.parse_args()
    grades = args.grades
    repaired = json.loads(Path(args.files_from).read_text(encoding='utf-8'))['pages'] if args.files_from else None
    selected = {entry['file'] for entry in repaired} if repaired is not None else None
    selected_pages = {(entry['file'],entry['topic'],entry['page']) for entry in repaired} if repaired is not None else None
    done, missing, edge = {}, [], []
    for file in sorted(p for grade in grades for p in (ROOT / f'content/grade{grade}').glob('*/*.json')):
        if selected is not None and file.relative_to(ROOT).as_posix() not in selected: continue
        module = json.loads(file.read_text(encoding='utf-8-sig'))
        nodes = list(walk(module))
        boards = [v for v in nodes if v.get('type') == 'board' and v.get('beats')]
        if selected_pages is not None:
            permitted = {id(p) for t in module.get('topics',[]) for item in t['items'] for p in item.get('pages',[]) if (file.relative_to(ROOT).as_posix(),t['id'],p.get('title')) in selected_pages}
            boards = [p for p in boards if id(p) in permitted]
        candidates = {}
        for node in nodes:
            if node.get('k') != 'fig': continue
            for image in node.get('imgs', []):
                match = re.match(r'^((?:fb[789]_|g[789]m_|g[789]x_|tools_g[789]).*)_(\d+)$', image.get('img', ''))
                if match and image.get('d'):
                    candidates.setdefault(match[1], {})[int(match[2])] = image['d']
        for prefix, says in candidates.items():
            board = next((b for b in boards if len(b['beats']) == max(says) + 1 and
                          all(b['beats'][i].get('say') == say for i, say in says.items())), None)
            if board: done.setdefault(prefix, board)
            elif selected_pages is None: missing.append(prefix)
        for topic in module.get('topics', []):
            pages = [p for item in topic.get('items', []) for p in item.get('pages', [])]
            cards = {p['title']: p for p in pages if p.get('type') == 'npad' and not p.get('work')}
            works = {int(m[1]): p['work'].get('diagram') for p in pages
                     if p.get('work') for m in [re.match(r'Worked example (\d+)', p.get('title', ''))] if m}
            for board in pages:
                if board.get('type') != 'board' or not board.get('beats'): continue
                if selected_pages is not None and id(board) not in permitted: continue
                card = cards.get(board['title'], {})
                match = re.match(r'Drawing example (\d+):', board['title'])
                ref = works.get(int(match[1])) if match else next((s['pic'] for s in reversed(card.get('steps', [])) if s.get('pic')), None)
                if ref and re.match(r'^(?:fb[789]_|g[789]m_|g[789]x_|tools_g[789])', ref):
                    done.setdefault(re.sub(r'_\d+$', '', ref), board)
    from concurrent.futures import ThreadPoolExecutor, as_completed
    import hashlib
    cache_path = ROOT / 'test_screenshots/jss-notes/frame-cache.json'
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    try: cached = json.loads(cache_path.read_text())
    except (OSError, ValueError): cached = {}
    exporter = hashlib.sha256(Path(__file__).with_name('mathdraw.py').read_text(encoding='utf-8').encode()).hexdigest()
    def export(item):
        prefix, board = item
        token = hashlib.sha256((exporter + json.dumps(board, sort_keys=True)).encode()).hexdigest()
        paths = [CUT / (prefix + '_' + str(i) + '.png') for i in range(len(board['beats']))]
        reusable = cached.get(prefix) == token or (args.resume_after and all(p.exists() and p.stat().st_mtime >= args.resume_after for p in paths))
        if reusable:
            try:
                for path in paths:
                    with Image.open(path) as image: image.verify()
            except (OSError, ValueError): reusable = False
        if not reusable: frames(board, prefix, str(CUT))
        touched = []
        for path in paths:
            with Image.open(path) as image:
                diff = ImageChops.difference(image.convert('RGB'), Image.new('RGB', image.size, 'white'))
                bounds = diff.getbbox()
                if bounds and (bounds[0] < 3 or bounds[1] < 3 or bounds[2] > image.width - 3 or bounds[3] > image.height - 3): touched.append(path.stem)
        return prefix, token, len(paths), touched, bool(reusable)
    count = reused = completed = 0
    print(f'Checking {len(done)} JSS image sets with {args.jobs} workers', flush=True)
    with ThreadPoolExecutor(max_workers=max(1, min(8, args.jobs))) as pool:
        tasks = [pool.submit(export, item) for item in done.items()]
        for future in as_completed(tasks):
            prefix, token, number, touched, skipped = future.result()
            count += number; edge.extend(touched); reused += skipped; completed += 1
            if not touched: cached[prefix] = token
            if completed % 25 == 0:
                cache_path.write_text(json.dumps(cached), encoding='utf-8')
                print(f'Checked {completed}/{len(done)} sets ({count} images; {reused} reused)', flush=True)
    cache_path.write_text(json.dumps(cached), encoding='utf-8')
    report = {'sets': len(done), 'images': count, 'reusedSets': reused, 'unmatched': sorted(set(missing) - done.keys()), 'inkAtEdge': edge}
    output = ROOT / ('test_screenshots/jss-notes/frame-rebuild-' + '-'.join(map(str, grades)) + '.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report), flush=True)
    if report['unmatched'] or edge: raise SystemExit(1)

if __name__ == '__main__': main()
