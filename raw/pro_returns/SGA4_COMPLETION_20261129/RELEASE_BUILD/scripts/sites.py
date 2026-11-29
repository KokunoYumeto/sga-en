r"""Collect the overfull \hbox sites beyond THR pt from the three form logs of one language and map them to the master.
Each reader differs from its master only on the switch line, so line numbers are the master's.
For each site: kind (display: the enclosing display environment; alignment; paragraph), the master line span, and the
widths per form. Writes SITES_<lang>.json.  usage: sites.py THR MASTER OUT_JSON LOG [LOG ...]"""
import re, sys, json
sys.stdout.reconfigure(encoding='utf-8')
thr, master, out = float(sys.argv[1]), sys.argv[2], sys.argv[3]
logs = sys.argv[4:]
S = open(master, encoding='utf-8').read().split('\n')
pat = re.compile(r"Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\) (?:in paragraph at lines (\d+)--(\d+)|detected at line (\d+)|in alignment at lines (\d+)--(\d+))")
sites = {}
for lg in logs:
    form = lg.replace('\\', '/').split('/')[-1].rsplit('.', 1)[0]
    t = open(lg, encoding='utf-8', errors='replace').read()
    for m in pat.finditer(t):
        w = float(m.group(1))
        if w <= thr:
            continue
        if m.group(2):
            key = ('par', int(m.group(2)), int(m.group(3)))
        elif m.group(4):
            key = ('det', int(m.group(4)), int(m.group(4)))
        else:
            key = ('ali', int(m.group(5)), int(m.group(6)))
        sites.setdefault(key, {})
        sites[key][form] = max(w, sites[key].get(form, 0))
rows = []
for (k, a, b), ws in sorted(sites.items(), key=lambda x: (x[0][1], x[0][0])):
    seg = '\n'.join(S[a - 1:b])
    rows.append({'kind': k, 'a': a, 'b': b, 'widths': ws, 'max': max(ws.values()), 'src': seg[:600]})
json.dump(rows, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(out.split('/')[-1], 'sites', len(rows), Counter(r['kind'] for r in rows), 'per form', Counter(f for r in rows for f in r['widths']))
