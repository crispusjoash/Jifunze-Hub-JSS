"""Index local curriculum designs against the registered JSS module maps.

This is a source-location check, not a semantic or language certification.
Absent literal matches are review candidates; no lesson is changed here.
"""
from pathlib import Path
import hashlib
import json
import re
import unicodedata
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path('C:/Users/JOASH/Downloads')
DESIGNS = {
 'agriculture-nutrition': ['GRADE-7-AGRICULTURE-NUTRITION.pdf', 'GRADE-8-AGRICULTURE-NUTRITION.pdf', 'GRADE-9-AGRICULTURE-NUTRITION-1.pdf'],
 'arabic': [f'Arabic-Grade-{g}-Design-Formatted-April-2024.pdf' for g in (7,8,9)],
 'christian-religious-education': ['GRADE.7.CRE_.pdf', 'CRE-Grade-8-Design-Formatted-April-2024.pdf', 'GRADE.9.CRE_.pdf'],
 'creative-arts-sports': ['GRADE 7 CREATIVE ARTS & SPORTS.pdf', 'GRADE 8 CREATIVE ARTS & SPORTS.pdf', 'Grade-9-Creative-Arts-and-Sports-Curriculum-Design.pdf'],
 'english': ['GRADE.7.ENGLISH.pdf', 'English-Grade-8-Design-Formatted-April-2024.pdf', 'GRADE.9.ENGLISH.pdf'],
 'french': [f'French-Grade-{g}-Design-Formatted-April-2024.pdf' for g in (7,8,9)],
 'german': ['German-Grade-7-Design-Formatted-April-2024.doc.pdf', 'German-Grade-8-Formatted-April-2024.pdf', 'German-Grade-9-Design-Formatted-April-2024.pdf'],
 'hindu-religious-education': [f'Hindu-Religious-Education-Grade-{g}-Design-Formatted-April-2024.pdf' for g in (7,8,9)],
 'integrated-science': ['GRADE.7.INTEGRATED.SCIENCE.pdf', 'Integrated-Science-Grade-8-Design-Formatted-April-2024.pdf', 'Grade-9-Integrated-Science-Curriculum-Design.pdf'],
 'islamic-religious-education': ['GRADE.7.IRE_.pdf', 'Islamic-Religious-Education-Grade-8-Formatted-12.3.2024.pdf', 'GRADE.9.IRE_.edit_.pdf'],
 'kiswahili': ['Kiswahili-Grade-7-.pdf', 'Kiswahili-Grade-8-.pdf', 'Kiswahili-Grade-9.pdf'],
 'mandarin': ['Mandarin-Grade-7-Design-Formatted-April-2024.pdf', 'Mandarin-Grade-8-Design-Formatted-April-2024.pdf', 'Mandarin-Grade-9-Formatted-April-2024.pdf'],
 'mathematics': ['GRADE.7.MATHEMATICS.pdf', 'Mathematics-Grade-8-Design-Formatted-April-2024.pdf', 'GRADE.9.MATHEMATICS.pdf'],
 'pre-technical': ['GRADE-7-PRE-TECHNICAL-STUDIES.pdf', 'GRADE-8-PRE-TECHNICAL-STUDIES.pdf', str(ROOT/'references/KICD-G9-PreTechnical-July2024.pdf')],
 'social-studies': ['Social-Studies-Grade-7-Formatted-April-2024.pdf', 'Social-Studies-Grade-8-Formatted-April-2024.pdf', 'Social-Studies-Grade-9-Design-Formatted-April-2024.pdf'],
}

def normal(text):
 return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', text)).casefold().strip()

records = []
for grade in (7,8,9):
 for subject, names in DESIGNS.items():
  source = Path(names[grade-7])
  if not source.is_absolute(): source = DOWNLOADS/source
  folder = 'creative-arts' if grade==9 and subject=='creative-arts-sports' else subject
  map_file = ROOT/f'content/grade{grade}/{folder}/curriculum-map.json'
  entry = {'grade':grade, 'subject':subject, 'source':str(source), 'map':str(map_file), 'modules':[], 'review':[]}
  records.append(entry)
  if not source.exists():
   entry['review'].append('Source PDF not found'); continue
  if not map_file.exists():
   entry['review'].append('Registered map not found'); continue
  curriculum = json.loads(map_file.read_text(encoding='utf8'))
  entry['mapSourceNote'] = curriculum.get('source')
  evidence = ROOT/'test_screenshots/curriculum-evidence'
  evidence.mkdir(parents=True,exist_ok=True)
  cache = evidence/f'grade{grade}-{subject}-design-text.json'
  try:
   if cache.exists() and cache.stat().st_mtime_ns>=source.stat().st_mtime_ns:
    pages = json.loads(cache.read_text(encoding='utf8'))
   else:
    with pymupdf.open(source) as pdf:
     pages = [page.get_text() for page in pdf]
  except Exception as exc:
   entry['review'].append('PDF extraction failed: '+str(exc)); continue
  entry['pages'] = len(pages)
  entry['sourceSha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
  cache.write_text(json.dumps(pages,ensure_ascii=False),encoding='utf8')
  entry['lowTextPages'] = [i+1 for i,p in enumerate(pages) if len(normal(p))<40]
  entry['lowTextPagesNote'] = 'May include blank/cover/illustration pages; visual review is needed before calling a page unreadable.'
  text = '\n'.join(pages)
  source_ids = set(re.findall(r'(?m)^\s*(\d{1,2}\.\d{1,2})(?!\d|\.\d)', text))
  registered = set()
  for strand in curriculum['strands']:
   for module in strand['subStrands']:
    key = str(module['id']); registered.add(key)
    pattern = re.compile(r'(?<![\d.])'+r'\s*\.\s*'.join(re.escape(k) for k in key.split('.'))+r'(?!\d|\.\d)')
    hits = [i+1 for i,p in enumerate(pages) if pattern.search(p)]
    title_hits = [i+1 for i,p in enumerate(pages) if normal(module['title']) in normal(p)]
    entry['modules'].append({'id':key,'title':module['title'],'file':module['file'],'identifierPages':hits,'literalTitlePages':title_hits})
    if not hits: entry['review'].append('No literal identifier match: '+key+' '+module['title'])
  entry['sourceLineIdentifiersNotRegistered'] = sorted(source_ids-registered)
  entry['identifierNote'] = 'Identifier hits can include contents lists or numeric examples. They locate evidence, not proof of complete outcome coverage. Extra line identifiers can also be examples or assessment numbers.'
  print(grade,subject,len(entry['modules']),'modules;',len(entry['review']),'review flags',flush=True)

result = {'scope':'45 registered Grade 7-9 subject maps and local design PDFs','subjectCount':len(records),'moduleCount':sum(len(r['modules']) for r in records),'literalIdentifierMatches':sum(bool(m['identifierPages']) for r in records for m in r['modules']),'reviewCount':sum(len(r['review']) for r in records),'subjects':records,'limitation':'Literal matching does not validate lesson accuracy, all design outcomes, images, or native-language grammar. No content was changed.'}
output = ROOT/'docs/JSS-DESIGN-SOURCE-INDEX-2026-11-26.json'
output.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='subjects'},ensure_ascii=True),flush=True)
