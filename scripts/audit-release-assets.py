"""Inventory active JSS content and verify local assets without changing lessons.

This checks reachability/integrity, not whether an illustration teaches the right
concept. Keep locations for human review instead of claiming semantic certainty.
"""
import argparse
import collections
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def run(verify_images=False):
    report = {'modules': 0, 'pages': 0, 'pageTypes': {}, 'references': 0,
              'uniqueAssets': 0, 'issues': [], 'unclassifiedReferences': [],
              'assets': {}, 'scope': 'Active Grade 7-9 modules and app HTML/CSS links'}
    issue = report['issues'].append
    source = (ROOT / 'app/assets.js').read_text(encoding='utf-8')
    maps = {}
    for name in ['chars', 'scenes', 'icons', 'pics', 'props']:
        body = re.search(r'const\s+' + name + r'\s*=\s*\{(.*?)\};', source, re.S).group(1)
        maps[name] = {(a or b): c for a, b, c in re.findall(r"(?:'([^']+)'|(\w+))\s*:\s*'([^']+)'", body)}
    refs = collections.defaultdict(list)
    types = collections.Counter()
    cut_names = {p.stem for p in (ROOT / 'art/web/cut').glob('*.png')}

    def ref(value, location, field):
        if not isinstance(value, str) or not value:
            return
        report['references'] += 1
        if value.startswith(('data:', 'https:', 'http:')):
            issue({'kind': 'nonlocal-content-image', 'value': value, 'location': location})
            return
        if value.startswith(('icon:', 'pic:')):
            key = value.split(':', 1)[1]
            relative = maps['icons'].get(key)
            relative = 'icons/' + relative if relative else maps['pics'].get(key)
            if not relative:
                issue({'kind': 'unresolved-image-alias', 'value': value, 'location': location})
                return
        elif value.startswith('char:'):
            bits = value.split(':')
            char, pose = bits[1], bits[2] if len(bits) > 2 else 'wave'
            relative = ('characters/' + char + '-' + pose + '.png') if char in ('baraka', 'zuri', 'amani') and pose in ('wave', 'point', 'think') else maps['chars'].get(char)
            if not relative:
                issue({'kind': 'unknown-character', 'value': value, 'location': location})
                return
        elif re.fullmatch(r'[\w.-]+', value):
            relative = 'cut/' + value + '.png'
        else:
            report['unclassifiedReferences'].append({'value': value, 'location': location, 'field': field})
            return
        refs['art/web/' + relative].append({'location': location, 'field': field, 'value': value})

    def walk(value, location):
        if isinstance(value, dict):
            for key, val in value.items():
                loc = location + '/' + key
                if key in ('img', 'pic') or key == 'src' and value.get('o') == 'im':
                    ref(val, loc, key)
                # A string diagram key can also name a vector renderer. Only
                # classify it as a bitmap if it is an actual cut-out key.
                elif key == 'diagram' and isinstance(val, str):
                    if val in cut_names:
                        ref(val, loc, key)
                walk(val, loc)
        elif isinstance(value, list):
            for i, item in enumerate(value):
                walk(item, location + '/' + str(i))

    for file in sorted((ROOT / 'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')):
        if file.parent.name.startswith('_'):
            continue  # Reference/archived modules are not in the learner catalogue.
        location = file.relative_to(ROOT).as_posix()
        try:
            module = json.loads(file.read_text(encoding='utf-8'))
        except (ValueError, UnicodeError) as exc:
            issue({'kind': 'invalid-json', 'location': location, 'error': str(exc)})
            continue
        report['modules'] += 1
        if report['modules'] % 100 == 0:
            print('Content modules:', report['modules'], flush=True)
        walk(module, location)
        for ti, topic in enumerate(module.get('topics', [])):
            for ii, item in enumerate(topic.get('items', [])):
                for pi, page in enumerate(item.get('pages', [])):
                    report['pages'] += 1
                    types[page.get('type', '<missing>')] += 1
                    if not page.get('type'):
                        issue({'kind': 'missing-page-type', 'location': f'{location}/topics/{ti}/items/{ii}/pages/{pi}'})

    # Verify entry-point resource links and stylesheet images/fonts, including
    # exact path spelling needed on case-sensitive Android asset systems.
    for file in sorted((ROOT / 'app').rglob('*')):
        if file.suffix not in ('.html', '.css'):
            continue
        text = file.read_text(encoding='utf-8')
        links = re.findall(r'''(?:src|href)\s*=\s*["']([^"']+)["']''', text) if file.suffix == '.html' else re.findall(r'''url\(\s*["']?([^\s"')]+)''', text)
        for link in links:
            parsed = urlsplit(link)
            if parsed.scheme or parsed.netloc or not parsed.path or '${' in link:
                continue
            target = (file.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(ROOT):
                issue({'kind': 'resource-outside-app', 'location': file.relative_to(ROOT).as_posix(), 'value': link})
                continue
            refs[target.relative_to(ROOT).as_posix()].append({'location': file.relative_to(ROOT).as_posix(), 'value': link, 'field': 'resource'})

    cache = {}
    def exact_case(relative):
        parent = ROOT
        for part in Path(relative).parts:
            key = str(parent)
            if key not in cache:
                cache[key] = {p.name for p in parent.iterdir()}
            if part not in cache[key]:
                return False
            parent /= part
        return True

    if verify_images:
        from PIL import Image
    for asset_index, (relative, locations) in enumerate(refs.items()):
        if asset_index and asset_index % 1000 == 0:
            print('Assets verified:', asset_index, '/', len(refs), flush=True)
        file = ROOT / relative
        detail = {'uses': len(locations), 'locations': locations}
        report['assets'][relative] = detail
        if not file.is_file():
            issue({'kind': 'missing-local-asset', 'asset': relative, 'uses': len(locations), 'locations': locations})
            continue
        if not exact_case(relative):
            issue({'kind': 'asset-path-case', 'asset': relative, 'locations': locations})
        detail['bytes'] = file.stat().st_size
        if verify_images and file.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp', '.gif'):
            try:
                with Image.open(file) as image:
                    detail['size'] = list(image.size)
                    if min(image.size) < 8:
                        issue({'kind': 'tiny-content-image', 'asset': relative, 'size': list(image.size)})
                    image.verify()
            except Exception as exc:
                issue({'kind': 'corrupt-image', 'asset': relative, 'error': str(exc), 'locations': locations})
    report['pageTypes'] = dict(types)
    report['uniqueAssets'] = len(refs)
    report['issueCounts'] = dict(collections.Counter(i['kind'] for i in report['issues']))
    report['imageIntegrityChecked'] = verify_images
    report['status'] = 'REVIEW' if report['issues'] or report['unclassifiedReferences'] else 'PASS'
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify-images', action='store_true')
    args = parser.parse_args()
    result = run(args.verify_images)
    output = ROOT / 'test_screenshots/release-audit/assets.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=True, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k not in ('assets', 'issues', 'unclassifiedReferences')}, indent=2))
    print('Unclassified references:', len(result['unclassifiedReferences']))
    print(output)
