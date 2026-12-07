from pathlib import Path
import json,sys,os
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
web=root/'art/web';files=[]
for base,dirs,names in os.walk(web):
 dirs[:]=[d for d in dirs if d!='cut']
 for name in names:files.append((Path(base)/name).relative_to(web).as_posix())
(root/'app/asset-manifest.json').write_text(json.dumps(sorted(files),separators=(',',':')),encoding='utf-8')
print('Indexed '+str(len(files))+' runtime assets without preloading their image data')
