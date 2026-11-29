r"""Checks on the final eight PDFs and their TeX (29 Nov 2026; Claude Opus 5.5 at effort high). Counted by script:
TeX errors, undefined references and citations, rerun requests, missing characters, overfull boxes beyond 2pt (and the
largest), our note marker in each PDF's text (absent from the diplomatic forms; French marker in French; English
marker absent from the French PDFs), pages; then the privacy patterns of scan_private.py over the TeX, the PDF text,
the PDF metadata and raw bytes, and every text file under the extra paths given.
usage: checks.py TEX_DIR PDF_DIR LOG_DIR TXT_DIR OUT_JSON [EXTRA_PATH ...]"""
import json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
TEX, PDF, LOG, TXT, OUT = (Path(a) for a in sys.argv[1:6])
EXTRA = [Path(a) for a in sys.argv[6:]]
TXT.mkdir(parents=True, exist_ok=True)
FORMS = {'SGA4_FR_diplomatique': ('FR', 0), 'SGA4_FR_corrige_apparat': ('FR', 1), 'SGA4_FR_texte_de_lecture': ('FR', 2),
         'SGA4_FR_master_annote': ('FR', 1), 'SGA4_EN_diplomatic': ('EN', 0), 'SGA4_EN_corrected_apparatus': ('EN', 1),
         'SGA4_EN_reading': ('EN', 2), 'SGA4_EN_annotated_master': ('EN', 1)}
LOGOF = {'SGA4_FR_master_annote': 'SGA4_FR_corrige_apparat', 'SGA4_EN_annotated_master': 'SGA4_EN_corrected_apparatus'}
# the personal patterns of scan_private.py, kept in a local file that is not published
_pp = Path(__file__).with_name('private_patterns.txt')
PRIV = re.compile(_pp.read_text(encoding='utf-8').strip() if _pp.exists() else r"[A-Za-z]:[\\/]+Users|/c/Users|AppData", re.I)
OVER = re.compile(r"Overfull \\[hv]box \((\d+(?:\.\d+)?)pt too (?:wide|high)\)")
EN_M, FR_M = 'after a note by F. Orgogozo', 'une note de F. Orgogozo'
res = {}
for name, (lang, form) in FORMS.items():
    r = {'lang': lang, 'form': form}
    log = (LOG / (LOGOF.get(name, name) + '.log')).read_text(encoding='utf-8', errors='replace')
    r['tex_errors'] = len(re.findall(r'^! ', log, re.M))
    r['undefined_refs'] = len(re.findall(r"(?:Reference|Citation) `[^']*' on page \d+ undefined", log)) + len(re.findall(r'There were undefined (?:references|citations)', log))
    r['rerun'] = bool(re.search(r'Rerun to get|Label\(s\) may have changed', log))
    r['missing_chars'] = len(re.findall(r'^Missing character', log, re.M))
    ws = [float(x) for x in OVER.findall(log)]
    r['overfull_all'] = len(ws); r['overfull_gt2pt'] = sum(1 for w in ws if w > 2.0); r['overfull_max_pt'] = max(ws, default=0.0)
    pdf = PDF / (name + '.pdf')
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    r['pages'] = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
    r['metadata'] = {k: v.strip() for k, v in re.findall(r'^(Title|Author|Subject|Keywords|Creator|Producer):(.*)$', info, re.M)}
    txt = TXT / (name + '.txt')
    subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), str(txt)], check=True)
    t = txt.read_text(encoding='utf-8', errors='replace')
    flat = re.sub(r'-\n', '', t); flat = re.sub(r'\s+', ' ', flat).replace('’', "'")
    r['marker_en'] = flat.count(EN_M); r['marker_fr'] = flat.count(FR_M)
    r['marker_fr_full'] = flat.count("(d'après une note de F. Orgogozo)")
    raw = pdf.read_bytes()
    r['priv_pdf_text'] = len(PRIV.findall(t)); r['priv_pdf_meta'] = len(PRIV.findall(info))
    r['priv_pdf_raw'] = len(re.findall(PRIV.pattern.encode('utf-8'), raw, re.I))
    tex = (TEX / (name + '.tex')).read_text(encoding='utf-8')
    r['priv_tex'] = len(PRIV.findall(tex))
    ok_marker = (r['marker_en'] == 0 and r['marker_fr'] == 0) if form == 0 else (r['marker_fr'] > 0 and r['marker_en'] == 0 if lang == 'FR' else r['marker_en'] > 0)
    r['marker_ok'] = ok_marker
    res[name] = r
    print('%-30s pp %5d err %d undef %d rerun %s miss %d over>2 %d (max %.2f, all %d) EN-marker %3d FR-marker %3d ok %s priv tex/text/meta/raw %d/%d/%d/%d' % (
        name, r['pages'], r['tex_errors'], r['undefined_refs'], r['rerun'], r['missing_chars'], r['overfull_gt2pt'], r['overfull_max_pt'],
        r['overfull_all'], r['marker_en'], r['marker_fr'], ok_marker, r['priv_tex'], r['priv_pdf_text'], r['priv_pdf_meta'], r['priv_pdf_raw']))
extra = {}
TEXTS = {'.tex', '.md', '.json', '.tsv', '.txt', '.csv', '.py', '.sty', '.cls', '.bib', '.log', '.yaml', '.yml'}
for root in EXTRA:
    files = [root] if root.is_file() else [p for p in root.rglob('*') if p.is_file()]
    for p in files:
        if p.suffix.lower() not in TEXTS:
            continue
        try:
            s = p.read_bytes().decode('utf-8')
        except UnicodeDecodeError:
            extra[str(p)] = 'not UTF-8'; continue
        ms = PRIV.findall(s)
        if ms:
            i = PRIV.search(s).start(); extra[str(p)] = '%d hits: %s' % (len(ms), s[max(0, i - 60):i + 80].replace('\n', ' '))
print('extra text files with privacy hits:', len(extra))
for k, v in sorted(extra.items())[:40]:
    print('   ', k, '::', v[:200])
json.dump({'pdfs': res, 'extra_privacy_hits': extra}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
