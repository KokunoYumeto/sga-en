"""Package all current authored work, excluding transient compiler products.

The operator calls this only at the requested 45-minute intervals or for the
final archive. Earlier archives are never included or overwritten.
"""
from pathlib import Path
import argparse, zipfile, json, hashlib, datetime
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--name',required=True);p.add_argument('--destination',type=Path,required=True);a=p.parse_args()
target=a.destination/a.name
if target.exists():raise SystemExit('Refusing to overwrite an archive')
files=[f for f in sorted(ROOT.rglob('*')) if f.is_file() and f.name!='SNAPSHOT_CONTENTS.json' and '__pycache__' not in f.parts and f.suffix not in ('.pyc','.zip','.aux','.toc','.out','.synctex.gz')]
manifest=[]
for f in files:manifest.append(dict(path=str(f.relative_to(ROOT)),size=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(ROOT/'records/SNAPSHOT_CONTENTS.json').write_text(json.dumps(dict(created=datetime.datetime.now(datetime.timezone.utc).isoformat(),archive=a.name,files=manifest,self_entry='records/SNAPSHOT_CONTENTS.json is included but not self-hashed.'),ensure_ascii=False,indent=2))
with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in files:z.write(f,str(Path('SGA4_COMPLETION')/f.relative_to(ROOT)))
    z.write(ROOT/'records/SNAPSHOT_CONTENTS.json','SGA4_COMPLETION/records/SNAPSHOT_CONTENTS.json')
print(json.dumps(dict(name=target.name,size=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),files=len(files)+1)))
