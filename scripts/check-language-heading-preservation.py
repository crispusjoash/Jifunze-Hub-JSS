"""Verify the heading-only repair against the saved pre-correction lesson sources."""
import copy,json,sys
from pathlib import Path
from language_alignment import align_generated_headings
root=Path(__file__).resolve().parents[1]
out=root/'test_screenshots/o'
evidence=json.loads((out/'language-heading-fix-2026-11-27.json').read_text(encoding='utf8'))
backup=out/'before-language-heading-fix-2026-11-27'
issues=[]
for change in evidence['changes']:
 relative=change['file']
 old=json.loads((backup/relative).read_text(encoding='utf8'))
 current=json.loads((root/relative).read_text(encoding='utf8'))
 expected=copy.deepcopy(old)
 edits=align_generated_headings(expected)
 if edits != change['edits']:issues.append([relative,'Repair differs from recorded edits'])
 if current != expected:issues.append([relative,'Unexpected lesson-content change'])
 if align_generated_headings(copy.deepcopy(current)):issues.append([relative,'Repair is not idempotent'])
print(json.dumps(dict(modules=len(evidence['changes']),headings=evidence['headings'],issues=issues,status='FAIL' if issues else 'PASS'),indent=2))
sys.exit(bool(issues))
