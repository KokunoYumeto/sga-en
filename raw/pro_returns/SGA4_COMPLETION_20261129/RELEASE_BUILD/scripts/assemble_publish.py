r"""Assemble the publication folders by RELEASE_PLAN.md (29 Nov 2026; Claude Opus 5.5 at effort high).
Writes into the two clones: raw/pro_returns/SGA4_COMPLETION_20261129/ (README from the plan's section 5, the readers,
in sga-en also RECORDS/ and RELEASE_BUILD/), and the release asset folders release_assets_{fr,en}/ with SHA256SUMS.txt.
usage: assemble_publish.py BUILD_DIR RETURN_DIR PUBLISH_DIR"""
import sys, shutil, hashlib, re, zipfile
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
B, R, P = (Path(a) for a in sys.argv[1:4])
NAME = 'SGA4_COMPLETION_20261129'
plan = (B / 'RELEASE_PLAN.md').read_text(encoding='utf-8')


def readme(head):
    i = plan.index(head); j = plan.index('\n### ', i + 1) if '\n### ' in plan[i + 1:] else len(plan)
    j = plan.find('\n## ', i + 1) if plan.find('\n### ', i + 1) < 0 else min(x for x in (plan.find('\n### ', i + 1), plan.find('\n## ', i + 1)) if x > 0)
    block = plan[i:j].split('\n')[1:]
    lines = [l[2:] if l.startswith('> ') else ('' if l == '>' else None) for l in block]
    lines = [l for l in lines if l is not None]
    text = '\n'.join(lines).strip() + '\n'
    return text


EN_README = readme('### sga-en, raw/pro_returns/')
FR_README = readme('### sga-fr, raw/pro_returns/')
HELD = {'NOTE_FOR_THE_EDITOR.md', 'records/EDITOR_TRANSCRIPTION_DIFFERENCES.tsv', 'records/EDITOR_NOTE_AUDIT.json',
        'records/editor_note_authored.json', 'scripts/build_editor_note.py'}
BUILD_FILES = ['NOTES.md', 'final/CHANGES_1_APPLIED.json', 'final/OVERFLOW_FIXES_APPLIED.json', 'logs/CHECKS_final.json',
               'logs/overfull_final.txt', 'logs/overfull_before_return_logs.txt', 'logs/nde_check_final_FR.txt',
               'logs/nde_check_final_EN.txt']
SCRIPT_SKIP = {'codex_threads.py', 'codex_threads2.py', 'private_patterns.txt'}
FORMS = {'FR': ['SGA4_FR_diplomatique', 'SGA4_FR_corrige_apparat', 'SGA4_FR_texte_de_lecture', 'SGA4_FR_master_annote'],
         'EN': ['SGA4_EN_diplomatic', 'SGA4_EN_corrected_apparatus', 'SGA4_EN_reading', 'SGA4_EN_annotated_master']}


def put(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, dst)


for lang, repo, text in (('FR', 'sga-fr', FR_README), ('EN', 'sga-en', EN_README)):
    raw = P / repo / 'raw' / 'pro_returns' / NAME
    if raw.exists():
        shutil.rmtree(raw)
    (raw).mkdir(parents=True)
    (raw / 'README.md').write_bytes(text.encode('utf-8'))
    for n in FORMS[lang]:
        for ext in ('.tex', '.pdf'):
            put(B / 'final' / ext[1:] / (n + ext), raw / lang / (n + ext))
    assets = P / ('release_assets_' + lang.lower())
    if assets.exists():
        shutil.rmtree(assets)
    assets.mkdir()
    for n in FORMS[lang][:3]:
        for ext in ('.pdf', '.tex'):
            put(B / 'final' / ext[1:] / (n + ext), assets / ('04_' + n + ext))
    if lang == 'EN':
        rec = raw / 'RECORDS'
        n_rec = 0
        for f in sorted(R.rglob('*')):
            if not f.is_file():
                continue
            rel = f.relative_to(R).as_posix()
            if rel.split('/')[0] in ('readers', 'masters') or rel in HELD:
                continue
            put(f, rec / rel); n_rec += 1
        rb = raw / 'RELEASE_BUILD'
        for rel in BUILD_FILES:
            put(B / rel, rb / rel)
        for f in sorted((B / 'scripts').iterdir()):
            if f.is_file() and f.name not in SCRIPT_SKIP and f.suffix in ('.py', '.json'):
                put(f, rb / 'scripts' / f.name)
        z = assets / '04_SGA4_COMPLETION_RECORDS.zip'
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zz:
            for f in sorted(list(rec.rglob('*')) + list(rb.rglob('*'))):
                if f.is_file():
                    zz.write(f, f.relative_to(raw).as_posix())
        print('EN records', n_rec, 'files; release-build', sum(1 for _ in rb.rglob('*') if _.is_file()))
    sums = ''.join('%s  %s\n' % (hashlib.sha256(f.read_bytes()).hexdigest(), f.name) for f in sorted(assets.iterdir()))
    (assets / 'SHA256SUMS.txt').write_bytes(sums.encode('utf-8'))
    head = '\n## Fichiers de cette version\n\n' if lang == 'FR' else '\n## Files in this release\n\n'
    lst = ''.join('- `%s`\n' % f.name for f in sorted(assets.iterdir()))
    (P / ('release_body_' + lang.lower() + '.md')).write_bytes((text + head + lst).encode('utf-8'))
    print(repo, 'raw files', sum(1 for _ in raw.rglob('*') if _.is_file()), 'assets', len(list(assets.iterdir())))
