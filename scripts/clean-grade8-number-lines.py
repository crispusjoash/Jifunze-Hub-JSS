"""Remove generic number-line fallbacks from existing Grade 8 maths content.

Specific example diagrams and explicit number-line drawing operations are preserved.
Run after older content builds as well; applying this cleanup twice is harmless.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts' / 'maths'))
import carddia

FALLBACKS = {'g8c_numberline_282bb859', 'g8c_numberline_db4c44a4'}


def clean(node):
    if isinstance(node, list):
        # Pictures and board-image operations are visual units; remove the whole unit.
        node[:] = [v for v in node if not (isinstance(v, dict) and
                    (v.get('src') in FALLBACKS or
                     (v.get('img') in FALLBACKS and set(v) <= {'img', 'label', 'x', 'y', 'w', 'h'})))]
        for value in node:
            clean(value)
    elif isinstance(node, dict):
        for key in list(node):
            if key in ('diagram', 'pic', 'img', 'src') and isinstance(node[key], str) and node[key] in FALLBACKS:
                del node[key]
            else:
                clean(node[key])


def main():
    neutral = carddia.make(('numberline', dict(lo=-8, hi=8)), 8)
    for path in sorted((ROOT / 'content' / 'grade8' / 'mathematics').glob('*.json')):
        module = json.loads(path.read_text(encoding='utf-8-sig'))
        before = json.dumps(module, ensure_ascii=False)
        if path.name == '1-1-integers.json':
            for topic in module['topics'][1:4]:
                for item in topic['items']:
                    if item.get('id') != 'nc':
                        continue
                    for page in item.get('pages', []):
                        if page.get('type') == 'npad' and not page.get('work'):
                            for pic in page.get('pics', []):
                                if pic.get('img') == 'g8c_numberline_282bb859':
                                    pic['img'] = neutral
        clean(module)
        if json.dumps(module, ensure_ascii=False) != before:
            path.write_text(json.dumps(module, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
            print('Cleaned', path.name)


if __name__ == '__main__':
    main()
