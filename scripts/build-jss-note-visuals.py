"""Compile JSS note image evidence and audit existing mathematical diagrams.

No lesson content is rewritten. Images without a scene-level match are omitted by
grade8-notes.js. Re-run after changing the picture plans or JSS content.
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts' / 'maths'))
import carddia


def plain(value):
    return html.unescape(re.sub('<[^>]+>', ' ', value or ''))

def work_question(page):
    body=page['steps'][0]['t'].split('<p class="wk-go">')[0]
    return plain(re.sub(r'<i\b[^>]*>.*?</i>', '', body, count=1, flags=re.S))


def fingerprint(value):
    result = 2166136261
    encoded = value.encode('utf-16-le')
    for i in range(0, len(encoded), 2):
        result = ((result ^ int.from_bytes(encoded[i:i + 2], 'little')) * 16777619) & 0xffffffff
    return f'{result:08x}'


def page_key(folder, module, page):
    return fingerprint('|'.join([str(module['_reviewGrade']), folder, module['id'], page['title'], page.get('work', {}).get('diagram', ''),
                                  '\x1e'.join(s['t'] for s in page.get('steps', []))]))


def fits_numbers(spec, content):
    if not spec:
        return False
    text = re.sub(r'(?<=\d)[ \u00a0](?=\d{3}(?:\D|$))', '', content)
    values = {abs(float(v)) for v in re.findall(r'-?\d+(?:\.\d+)?', text.replace('−', '-'))}
    if spec[0] == 'fractionbar':
        num, den = spec[1].get('num', 3), spec[1].get('den', 4)
        normalized = re.sub(r'\\f\{([^|}]+)\|([^}]+)\}', r'\1/\2', text)
        if not re.search(r'(?<![\d/])' + re.escape(str(num)) + r'\s*/\s*' + re.escape(str(den)) + r'(?![\d/])', normalized):
            return False
    if spec[0] == 'numberline':
        signed = {float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', text.replace('−', '-'))}
        for point in spec[1].get('points', []) + spec[1].get('rays', []):
            if isinstance(point[0], (int, float)) and float(point[0]) not in signed: return False
    for key in ('r', 'w', 'h', 'l', 'b', 'd', 'side', 'num', 'den', 'base', 'theta'):
        value = spec[1].get(key)
        if isinstance(value, (int, float)) and abs(value) not in values:
            return False
    return True


def main():
    plans = [json.loads((ROOT / 'art' / name).read_text(encoding='utf-8')) for name in
             ['pic-plan.json', 'pic-plan-g7.json', 'pic-plan-g8.json', 'pic-plan-diagrams.json']]
    pics, words, patterns = {}, {}, {}
    for plan in plans:
        pics.update(plan.get('pics', {})); words.update(plan.get('kw', {})); patterns.update(plan.get('rx', {}))
    lined = json.loads((ROOT / 'art/pic-plan-linedraw.json').read_text(encoding='utf-8'))['drawings']
    data = {'assets': {}, 'pages': {}, 'deny': {k: v for plan in plans for k, v in plan.get('deny', {}).items()}, 'workByQuestion': {}, 'progressScopes': {}}
    audit = {'grades': [7, 8, 9], 'pages': 0, 'subjects': {}, 'missing': [], 'diagramChanges': []}
    labels, refs, progress_identities, progress_units = {}, set(), set(), {}
    for file in sorted((ROOT / 'content').glob('grade[789]/*/*.json')):
        grade = int(file.parent.parent.name[-1])
        if file.parent.name.startswith('_'):
            continue
        module = json.loads(file.read_text(encoding='utf-8-sig'))
        if not isinstance(module, dict) or not module.get('topics'):
            continue
        match = re.match(r'\d+-\d+', file.name)
        if not match: continue
        mid = match.group(0)
        # openModule assigns sub from the actual curriculum map; many raw
        # JSON modules intentionally do not contain that runtime property.
        if file.parent not in progress_units:
            catalogue=json.loads((file.parent/'curriculum-map.json').read_text(encoding='utf-8-sig'))
            progress_units[file.parent]={unit.get('file'):str(unit['id'])for strand in catalogue['strands']for unit in strand['subStrands']if unit.get('file')}
        identity = f'grade{grade}/{file.parent.name}:' + progress_units[file.parent].get(file.name, mid.replace('-', '.'))
        if identity in progress_identities: raise ValueError('Duplicate progress identity: ' + identity)
        progress_identities.add(identity)
        owners = data['progressScopes'].setdefault(module['id'], [])
        if identity in owners: raise ValueError('Duplicate progress identity: ' + identity)
        owners.append(identity)
        module['_reviewGrade'] = grade
        for ti, topic in enumerate(module.get('topics', []), 1):
            for item in topic.get('items', []):
                for page in item.get('pages', []):
                    def collect_images(value):
                        if isinstance(value, dict):
                            for k, v in value.items():
                                if k in ('img', 'src', 'pic', 'diagram') and isinstance(v, str): refs.add(v)
                                elif isinstance(v, (list, dict)): collect_images(v)
                        elif isinstance(value, list):
                            for v in value: collect_images(v)
                    collect_images(page)
                    if page.get('type') != 'npad':
                        continue
                    audit['pages'] += 1
                    audit['subjects'][file.parent.name] = audit['subjects'].get(file.parent.name, 0) + 1
                    rule = {'context': f'g{grade}:{file.parent.name}:{mid}:{topic["id"]}', 'trusted': []}
                    for picture in page.get('pics', []):
                        ref = picture['img']; refs.add(ref)
                        if picture.get('label'): labels.setdefault(ref, set()).add(picture['label'])
                    for step in page.get('steps', []):
                        if step.get('pic'): refs.add(step['pic'])
                    diagram = page.get('work', {}).get('diagram')
                    if diagram:
                        refs.add(diagram); rule['work'] = diagram
                        if re.match(r'g[789]c_', diagram):
                            question = work_question(page)
                            work = page['work']
                            spec = carddia.example_spec(grade, mid, ti, question, plain(work['answer']), topic['title'],
                                                       [plain(s['line']) for s in work['steps']])
                            if spec and fits_numbers(spec, question + ' ' + plain(work['answer']) + ' ' + ' '.join(plain(s['line']) for s in work['steps'])):
                                expected = 'g%dc_%s_%s' % (grade, spec[0], hashlib.md5(json.dumps(list(spec), sort_keys=True, default=list).encode()).hexdigest()[:8])
                                if (ROOT / 'art/web/cut' / (expected + '.png')).exists():
                                    rule['work'] = expected; refs.add(expected)
                                else:
                                    rule['work'] = None
                            else:
                                rule['work'] = None
                            if rule['work'] != diagram:
                                audit['diagramChanges'].append({'file': file.relative_to(ROOT).as_posix(), 'page': page['title'],
                                                               'old': diagram, 'replacement': rule['work'], 'reason': 'Match diagram to the example measurements; otherwise show the actual working'})
                        question = work_question(page)
                        if page.get('guidedPractice'): rule['work'] = None
                        qkey = str(grade) + '|' + file.parent.name + '|' + module['id'] + '|' + re.sub(r'\s+', '', question).lower()
                        data['workByQuestion'][qkey] = rule['work']
                    for picture in page.get('pics', []):
                        ref = picture['img']
                        if re.match(r'g[789]c_', ref):
                            spec = carddia.topic_spec(grade, mid, ti, topic['title']) if file.parent.name == 'mathematics' else None
                            if spec and fits_numbers(spec, ' '.join(plain(s['t']) for s in page['steps'])):
                                expected = 'g%dc_%s_%s' % (grade, spec[0], hashlib.md5(json.dumps(list(spec), sort_keys=True, default=list).encode()).hexdigest()[:8])
                                if ref == expected: rule['trusted'].append(ref)
                    data['pages'][page_key(file.parent.name, module, page)] = rule
    stop = set('the a an and or to of in on for with from it is are be this that image picture diagram draw drawing written labelled part use using work safe help learn group'.split())
    for ref in sorted(refs):
        if ref.startswith('char:'):
            continue
        key = ref[2:] if ref.startswith('x_') else ref
        info = pics.get(key, {})
        terms = set(re.findall(r'[^\W\d_]{3,}', ' '.join([words.get(key, ''), info.get('label', ''), info.get('label_sw', ''), *labels.get(ref, [])]).lower())) - stop
        entry = {'terms': sorted(terms), 'label': info.get('label', ''), 'labels': sorted(set([info.get('label', ''), info.get('label_sw', ''), *labels.get(ref, [])]) - {''})}
        if ref.startswith('ld_'):
            bare = re.sub(r'_s\d+|_sw$', '', ref[3:]); drawing = lined.get(bare, {})
            entry['pattern'] = drawing.get('rx_sw') if ref.endswith('_sw') else drawing.get('rx')
            entry['label'] = drawing.get('sw_title') if ref.endswith('_sw') else drawing.get('title', '')
        elif key in patterns:
            entry['pattern'] = patterns[key]
        if ':' not in ref:
            entry['exists'] = (ROOT / 'art/web/cut' / (ref + '.png')).exists()
            if not entry['exists']: audit['missing'].append(ref)
        data['assets'][ref] = entry
    # These pictures depict specific objects, not every action associated with a broad keyword.
    for ref, terms in {
        'x_apple': ['apple', 'apples', 'tufaha'],
        'x_crown': ['crown', 'crowns', 'taji'],
        'x_fireext': ['extinguisher', 'extinguishers', 'extinguishing', 'kizima', 'kuzima'],
        'x_saw': ['saw', 'saws', 'sawing', 'msumeno', 'misumeno'],
        'x_terrace': ['terrace', 'terraces', 'terracing', 'matuta'],
        'x_trough': ['trough', 'troughs', 'waterer', 'waterers'],
        'x_stethoscope': ['stethoscope', 'stethoscopes', 'doctor', 'doctors', 'medical'],
        'x_battery': ['battery', 'batteries', 'electrical', 'electricity', 'circuit', 'voltage', 'betri'],
        'x_spray': ['spray', 'spraying', 'sprayer', 'pesticide', 'pesticides', 'herbicide', 'kunyunyizia'],
        'x_punct': ['punctuation', 'comma', 'commas', 'colon', 'semicolon', 'apostrophe', 'question mark', 'full stop', 'nukta', 'uakifishaji'],
    }.items():
        if ref in data['assets']: data['assets'][ref]['terms'] = terms
    for ref, entry in data['assets'].items():
        if ref.startswith('ld_terrace'):
            entry['pattern'] = r'\b(?:terrac\w*|matuta)\b'
            entry['terms'] = ['terrace', 'terraces', 'terracing', 'matuta']
    skill_terms = {
        'greet': 'greet greeting greetings salamu greet formal informal', 'reading': 'read reading soma kusoma text passage',
        'readdetail': 'read reading details detail text passage soma kusoma', 'dialogue': 'dialogue conversation speak speaking mazungumzo mahojiano',
        'writing': 'write writing compose kuandika andika paragraph', 'flashcards': 'words word vocabulary phrase phrases maneno msamiati learn',
        'cloze': 'gap gaps fill cloze blank blanks jaza', 'listening': 'listen listening sikiliza kusikiliza',
        'pronounce': 'pronounce pronunciation say speak speaking matamshi',
    }
    for suffix, terms in skill_terms.items():
        ref = 'x_k_' + suffix
        if ref in data['assets']: data['assets'][ref]['terms'] = terms.split(); data['assets'][ref]['skill'] = True
    release_review = json.loads((ROOT / 'art/release-picture-review.json').read_text(encoding='utf-8'))
    for key, spec in release_review.get('topics', {}).items():
        data['deny'][key] = list(dict.fromkeys(data['deny'].get(key, []) + spec.get('ban', []) + list(spec.get('swap', {}))))
    for ref, pattern in release_review.get('requiredContext', {}).items():
        if ref in data['assets']: data['assets'][ref]['requiredContext'] = pattern
    target = ROOT / 'app/jss-note-visuals.js'
    target.write_text('// Generated by scripts/build-jss-note-visuals.py. Grades 7, 8 and 9.\nwindow.ictlJssVisuals = window.ictlGrade8Visuals = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    output = ROOT / 'test_screenshots/jss-notes'; output.mkdir(parents=True, exist_ok=True)
    (output / 'source-visual-audit.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'pages': audit['pages'], 'subjects': len(audit['subjects']), 'missingImages': len(audit['missing']), 'diagramCorrections': len(audit['diagramChanges'])}))


if __name__ == '__main__':
    main()
