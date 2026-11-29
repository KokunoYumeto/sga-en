r"""Overflow fixes, build markup only (29 Nov 2026; Claude Opus 5.5 at effort high). Applies the edits listed in
FIXES (exact old -> new, each with its expected number of occurrences) to the stage-1 masters and writes the final
masters. Allowed markup only: \emergencystretch, a local \sloppy group around a listed paragraph, \allowbreak at
relations or commas inside long inline formulas, and fitting an overwide display or alignment to the line width
(adjustbox max width: a display that fits is never scaled). No word, symbol or order of anything printed changes;
check_text_same.py verifies that by comparing the masters with the markup removed.
usage: fix_overflow.py STAGE1_DIR OUT_DIR"""
import sys, json, hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
IN, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(Path(__file__).parent))
from fixes_list import FIXES      # {'FR': [(old, new, count, why), ...], 'EN': [...]}
log = {}
for lang, name in (('FR', 'SGA4_FR_master_annote.tex'), ('EN', 'SGA4_EN_annotated_master.tex')):
    b = (IN / name).read_bytes(); t = b.decode('utf-8'); rec = []
    for old, new, n, why in FIXES[lang]:
        c = t.count(old)
        if c != n:
            raise SystemExit(f'{lang}: expected {n}, found {c}: {old[:100]!r}')
        t = t.replace(old, new); rec.append({'old': old, 'new': new, 'count': n, 'why': why})
    nb = t.encode('utf-8'); (OUT / name).write_bytes(nb)
    log[name] = {'sha256_in': hashlib.sha256(b).hexdigest(), 'sha256_out': hashlib.sha256(nb).hexdigest(), 'fixes': rec}
    print(lang, len(rec), 'fixes applied')
(OUT / 'OVERFLOW_FIXES_APPLIED.json').write_bytes(json.dumps(log, ensure_ascii=False, indent=1).encode('utf-8'))
