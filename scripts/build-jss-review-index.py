"""Index JSS modules for the local visual review gallery."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
files = [p for p in sorted((ROOT / 'content').glob('grade[789]/*/[0-9]*-[0-9]*.json')) if not p.parent.name.startswith('_')]
entries = [{'grade': int(p.parent.parent.name[-1]), 'folder': p.parent.name, 'file': p.name} for p in files]
version = max([p.stat().st_mtime_ns for p in files] + [(ROOT / ('app/'+name)).stat().st_mtime_ns for name in ['engine30.js','anatomy-data.js','anatomy-diagrams.js','maths-tools.js','maths-tools.css','maths-tool-core.js','fx82-calculator.js','maths-tables.json','jss-notes.js','jss-note-visuals.js','pretech-art.js','pretech-strand1.js','pretech-strand1.css','walkthrough-diagrams.js','lesson-models.js','lesson-models.css','model-walkthrough.js','topic-workspace.js','guided-practice.js','guided-practice.css','topic-workspace.css','silent-notes.css','silent-notes.js','card-fit.js','card-fit.css','teaching-structures.js','teaching-structures.css','model-walkthrough.css','jss-image-review.js']])
version=max(version,*[(ROOT/'app'/name).stat().st_mtime_ns for name in ['answer-delivery.js','direct-answers.js','guided-practice.js','jss-interactions.js','silent-notes.js','model-walkthrough.js','engine18.js']])
(ROOT / 'app/jss-review-index.json').write_text(json.dumps({'version': str(version), 'entries': entries}, separators=(',', ':')), encoding='utf-8')
print(f'Indexed {len(entries)} JSS modules')
