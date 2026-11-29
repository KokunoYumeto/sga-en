"""Verify the final ZIP manifest and absence of unchanged supplied files."""
from pathlib import Path, PurePosixPath
import argparse, csv, hashlib, json, zipfile
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True);P.add_argument('--archive',type=Path,required=True);A=P.parse_args()
original={r['sha256']:r['path'] for r in csv.DictReader((A.source/'MANIFEST.tsv').open(),delimiter='\t')}
problems=[]
with zipfile.ZipFile(A.archive) as z:
    members=z.namelist()
    if len(members)!=len(set(members)):problems.append('Duplicate archive members')
    for name in members:
        p=PurePosixPath(name)
        if p.is_absolute() or '..' in p.parts or not name.startswith('SGA4_COMPLETION/'):problems.append('Invalid member path: '+name)
        if p.suffix.lower()=='.zip':problems.append('Nested archive: '+name)
        if name.startswith('SGA4_COMPLETION/pages/'):problems.append('Supplied scan path: '+name)
    bad=z.testzip()
    if bad:problems.append('CRC failure: '+bad)
    manifest=json.loads(z.read('SGA4_COMPLETION/records/SNAPSHOT_CONTENTS.json'))
    expected={'SGA4_COMPLETION/'+r['path'] for r in manifest['files']}|{'SGA4_COMPLETION/records/SNAPSHOT_CONTENTS.json'}
    if expected!=set(members):problems.append('Manifest member inventory does not match archive')
    for r in manifest['files']:
        data=z.read('SGA4_COMPLETION/'+r['path']);h=hashlib.sha256(data).hexdigest()
        if len(data)!=r['size'] or h!=r['sha256']:problems.append('Size/hash mismatch: '+r['path'])
        if h in original:problems.append('Unchanged supplied-file bytes: '+r['path']+' equals '+original[h])
    required=[]
    for stem in ['SGA4_FR_diplomatique','SGA4_FR_corrige_apparat','SGA4_FR_texte_de_lecture','SGA4_EN_diplomatic','SGA4_EN_corrected_apparatus','SGA4_EN_reading']:
        required.extend('readers/'+stem+suffix for suffix in ['.tex','.pdf'])
    for stem in ['SGA4_FR_master_annote','SGA4_EN_annotated_master']:
        required.extend('masters/'+stem+suffix for suffix in ['.tex','.pdf'])
    for name in required:
        if 'SGA4_COMPLETION/'+name not in members:problems.append('Required reader/master absent: '+name)
    reconciliation=json.loads(z.read('SGA4_COMPLETION/records/RECONCILIATION.json'))
    if not reconciliation['all_passed']:problems.append('Reconciliation is not complete')
    if not z.read('SGA4_COMPLETION/README.md').decode().startswith('GPT-6 Astra (OpenAI, ChatGPT Pro mode)\n'):problems.append('README opening credit missing')
report=dict(archive=A.archive.name,bytes=A.archive.stat().st_size,sha256=hashlib.sha256(A.archive.read_bytes()).hexdigest(),members=len(members),manifest_entries=len(manifest['files']),required_reader_master_files=len(required),reconciliation_checks_passed=reconciliation['passed'],passed=not problems,problems=problems)
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if not problems else 1)
