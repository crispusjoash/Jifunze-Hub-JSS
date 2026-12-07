from pathlib import Path
import json,shutil
root=Path(__file__).resolve().parents[1]
stage=(root/'platforms/android-build/www').resolve()
public=(root/'platforms/android-build/android/app/src/main/assets/public').resolve()
assert stage.is_relative_to(root) and public.is_relative_to(root) and stage.is_dir()
shutil.copytree(stage,public,dirs_exist_ok=True)
index=json.loads((stage/'app/cut-formats.js').read_text(encoding='utf-8').split('=',1)[1].strip().rstrip(';'))
for value in index.values():
 webp=(public/'art/web/cut'/value).resolve();png=webp.with_suffix('.png')
 assert webp.is_relative_to(public) and png.is_relative_to(public) and webp.exists()
 if png.exists():png.unlink()
print('Synchronized the self-contained Android web assets')
