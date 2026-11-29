"""Compile the six single-switch readers and the equivalent annotated masters.

Requires XeLaTeX, xdvipdfmx, and the packages named in the masters. Optional
--format and --font-map support a prepared TeX installation. Raw transient files
stay in --work; the deliverable receives PDFs and path-sanitized build records.
"""
from pathlib import Path
import argparse, concurrent.futures, datetime, hashlib, json, os, re, shutil, subprocess, time

ROOT = Path(__file__).resolve().parents[1]
P = argparse.ArgumentParser()
P.add_argument('--work', type=Path, required=True)
P.add_argument('--format')
P.add_argument('--font-map')
P.add_argument('--jobs', type=int, default=2)
P.add_argument('--passes', type=int, default=3)
P.add_argument('--readers', nargs='*')
ARGS = P.parse_args()
LOGS = ROOT / 'build_logs'
LOGS.mkdir(exist_ok=True)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def sanitize(s):
    for value in sorted({str(ROOT), str(ARGS.work), os.getcwd(),
                         str(Path(ARGS.format).parent) if ARGS.format else '',
                         str(Path(ARGS.font_map).parent) if ARGS.font_map else ''}, key=len, reverse=True):
        if value:
            s = s.replace(value, '[build directory]')
    # System package and font paths can occur in TeX diagnostics.
    s = re.sub(r'(?<![A-Za-z0-9])/(?:[A-Za-z0-9_.+~-]+/)+[A-Za-z0-9_.+~-]*', '[system file]', s)
    s = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', '[address omitted]', s)
    return s

def compile_one(src):
    start = time.monotonic()
    name = src.stem
    work = ARGS.work / name
    work.mkdir(parents=True, exist_ok=True)
    # A local immutable snapshot prevents an active assembly from changing a build.
    local = work / src.name
    shutil.copyfile(src, local)
    row = dict(reader=name, source='readers/' + src.name, source_sha256=digest(local),
               started=datetime.datetime.now(datetime.timezone.utc).isoformat(),
               engine='XeTeX / xdvipdfmx', passes=[], status='failed')
    for n in range(1, ARGS.passes + 1):
        cmd = ['xelatex']
        if ARGS.format:
            cmd.append('--fmt=' + ARGS.format)
        cmd += ['-no-pdf', '-interaction=nonstopmode', '-halt-on-error', local.name]
        with (work / ('pass' + str(n) + '.stdout')).open('w') as stream:
            cp = subprocess.run(cmd, cwd=work, stdout=stream, stderr=subprocess.STDOUT)
        raw = (work / ('pass' + str(n) + '.stdout')).read_text(errors='replace')
        (LOGS / (name + '.pass' + str(n) + '.txt')).write_text(sanitize(raw))
        row['passes'].append(dict(pass_number=n, return_code=cp.returncode))
        if cp.returncode:
            row['failure_stage'] = 'TeX pass ' + str(n)
            break
    else:
        cmd = ['xdvipdfmx']
        if ARGS.font_map:
            cmd += ['-f', ARGS.font_map]
        cmd += ['-o', name + '.pdf', name + '.xdv']
        cp = subprocess.run(cmd, cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (LOGS / (name + '.pdf_conversion.txt')).write_text(sanitize(cp.stdout.decode(errors='replace')))
        if cp.returncode:
            row['failure_stage'] = 'PDF conversion'
        else:
            shutil.copyfile(work / (name + '.pdf'), src.with_suffix('.pdf'))
            row.update(status='compiled', pdf='readers/' + name + '.pdf',
                       pdf_sha256=digest(src.with_suffix('.pdf')),
                       pdf_bytes=src.with_suffix('.pdf').stat().st_size)
    logfile = work / (name + '.log')
    if logfile.exists():
        log = logfile.read_text(errors='replace')
        (LOGS / (name + '.log.txt')).write_text(sanitize(log))
        row['missing_glyphs'] = re.findall(r'^Missing character:.*$', log, re.M)
        row['undefined_references'] = re.findall(r"(?:[Rr]eference|[Cc]itation) [`']([^`']+)'[^\n]*undefined", log)
        row['overfull_boxes'] = len(re.findall(r'Overfull \\[hv]box', log))
        row['rerun_requested'] = bool(re.search(r'Rerun to get|Label\(s\) may have changed', log))
    row['seconds'] = round(time.monotonic() - start, 2)
    (LOGS / (name + '.json')).write_text(json.dumps(row, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k:row.get(k) for k in ('reader','status','failure_stage','seconds')}, ensure_ascii=False), flush=True)
    return row

readers = sorted((ROOT / 'readers').glob('*.tex'))
if ARGS.readers:
    readers = [p for p in readers if p.stem in ARGS.readers]
with concurrent.futures.ThreadPoolExecutor(max_workers=ARGS.jobs) as pool:
    results = list(pool.map(compile_one, readers))

for lang, master, apparatus in [('FR','SGA4_FR_master_annote','SGA4_FR_corrige_apparat'),
                               ('EN','SGA4_EN_annotated_master','SGA4_EN_corrected_apparatus')]:
    tex = ROOT / 'masters' / (master + '.tex')
    twin = ROOT / 'readers' / (apparatus + '.tex')
    proof = LOGS / (apparatus + '.json')
    if proof.exists() and tex.exists() and twin.exists() and tex.read_bytes() == twin.read_bytes():
        row = json.loads(proof.read_text())
        if row.get('status') == 'compiled' and row.get('source_sha256') == digest(tex):
            shutil.copyfile(twin.with_suffix('.pdf'), tex.with_suffix('.pdf'))
            (LOGS / (master + '.json')).write_text(json.dumps(dict(master='masters/' + tex.name,
                source_sha256=digest(tex), status='compiled', equivalent_build='readers/' + twin.name,
                basis='Byte-identical TeX source at selector 1; identical PDF.',
                pdf_sha256=digest(tex.with_suffix('.pdf'))), indent=2) + '\n')
raise SystemExit(0 if all(r['status'] == 'compiled' for r in results) else 1)
