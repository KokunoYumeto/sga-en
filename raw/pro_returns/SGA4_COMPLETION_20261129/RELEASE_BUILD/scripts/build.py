r"""Release build of the SGA 4 completion readers (29 Nov 2026; Claude Opus 5.5 at effort high).
Our own driver, modelled on the run's build_scripts/build.py (not run): from the two masters in TEX_DIR (form 1),
writes the six readers by changing only the form switch, then for each reader: xelatex -no-pdf
-interaction=nonstopmode -halt-on-error -disable-write18, PASSES passes, then xdvipdfmx. At most JOBS at once.
Copies each PDF to PDF_DIR and the log to LOG_DIR; masters' PDFs are copies of their form-1 builds.
usage: build.py TEX_DIR WORK_DIR PDF_DIR LOG_DIR [--passes 3] [--jobs 2] [--only NAME ...]"""
import argparse, concurrent.futures, hashlib, json, shutil, subprocess, time, datetime
from pathlib import Path

P = argparse.ArgumentParser()
P.add_argument('tex', type=Path); P.add_argument('work', type=Path); P.add_argument('pdf', type=Path); P.add_argument('logs', type=Path)
P.add_argument('--passes', type=int, default=3); P.add_argument('--jobs', type=int, default=2)
P.add_argument('--only', nargs='*')
A = P.parse_args()
SW = {'FR': ('SGA4_FR_master_annote.tex', '\\providecommand\\SGAForm{1}',
             {'SGA4_FR_diplomatique': 0, 'SGA4_FR_corrige_apparat': 1, 'SGA4_FR_texte_de_lecture': 2}),
      'EN': ('SGA4_EN_annotated_master.tex', '\\providecommand{\\SGAform}{1}',
             {'SGA4_EN_diplomatic': 0, 'SGA4_EN_corrected_apparatus': 1, 'SGA4_EN_reading': 2})}
sha = lambda b: hashlib.sha256(b).hexdigest()
jobs = []
for lang, (master, line, forms) in SW.items():
    t = (A.tex / master).read_bytes().decode('utf-8')
    assert t.count(line) == 1, (master, t.count(line))
    for name, k in forms.items():
        r = t.replace(line, line.replace('{1}', '{%d}' % k))
        (A.tex / (name + '.tex')).write_bytes(r.encode('utf-8'))
        if not A.only or name in A.only:
            jobs.append(name)

def one(name):
    t0 = time.monotonic(); w = A.work / name; w.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(A.tex / (name + '.tex'), w / (name + '.tex'))
    row = {'reader': name, 'source_sha256': sha((w / (name + '.tex')).read_bytes()), 'passes': [],
           'started': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')}
    for n in range(1, A.passes + 1):
        with open(w / ('pass%d.stdout' % n), 'wb') as out:
            cp = subprocess.run(['xelatex', '-no-pdf', '-interaction=nonstopmode', '-halt-on-error',
                                 '-disable-write18', name + '.tex'], cwd=w, stdout=out, stderr=subprocess.STDOUT)
        row['passes'].append(cp.returncode)
        if cp.returncode:
            break
    else:
        cp = subprocess.run(['xdvipdfmx', '-o', name + '.pdf', name + '.xdv'], cwd=w, capture_output=True)
        (w / 'xdvipdfmx.out').write_bytes(cp.stdout + cp.stderr)
        row['xdvipdfmx'] = cp.returncode
        if cp.returncode == 0:
            shutil.copyfile(w / (name + '.pdf'), A.pdf / (name + '.pdf'))
            row['pdf_sha256'] = sha((A.pdf / (name + '.pdf')).read_bytes())
    if (w / (name + '.log')).exists():
        shutil.copyfile(w / (name + '.log'), A.logs / (name + '.log'))
    row['seconds'] = round(time.monotonic() - t0)
    (A.logs / (name + '.build.json')).write_text(json.dumps(row, indent=1), encoding='utf-8')
    print(json.dumps(row), flush=True)
    return row

for d in (A.work, A.pdf, A.logs):
    d.mkdir(parents=True, exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=A.jobs) as ex:
    res = list(ex.map(one, jobs))
for name, master in (('SGA4_FR_corrige_apparat', 'SGA4_FR_master_annote'), ('SGA4_EN_corrected_apparatus', 'SGA4_EN_annotated_master')):
    if (A.pdf / (name + '.pdf')).exists() and (A.tex / (name + '.tex')).read_bytes() == (A.tex / (master + '.tex')).read_bytes():
        shutil.copyfile(A.pdf / (name + '.pdf'), A.pdf / (master + '.pdf'))
print('DONE', all(r.get('pdf_sha256') for r in res))
