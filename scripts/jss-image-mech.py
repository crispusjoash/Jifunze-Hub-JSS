import csv,collections,os
R=list(csv.DictReader(open('docs/JSS-IMAGE-AUDIT-RAW.csv',encoding='utf-8-sig')))
u=[x for x in R if not x['resolved'] and x['kind']!='drawing-object']
print('missing',len(u),collections.Counter(x['key'] for x in u))
files={x['resolved']:int(x['bytes']) for x in R if x['resolved']}
print(sorted(files.items(),key=lambda a:-a[1])[:12])
print('>600KB',sum(1 for v in files.values() if v>600000),'>300KB',sum(1 for v in files.values() if v>300000),'unique',len(files),'MB',round(sum(files.values())/1e6))
allf=set()
for root,_,fs in os.walk('art/web'):
    for f in fs: allf.add(os.path.relpath(os.path.join(root,f),'art/web').replace(os.sep,'/'))
unused=[f for f in allf if f not in files and f.startswith('cut/')]
print('cut unused',len(unused), round(sum(os.path.getsize('art/web/'+f) for f in unused)/1e6),'MB')
