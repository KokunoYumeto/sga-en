r"""For a TeX log and its source: every overfull box beyond a threshold, with the source lines it names, sorted by width;
prints the first K with a short excerpt of the source and a guess of its kind (display, tabular/array, diagram, URL or
texttt, plain text). usage: overfull_sites.py THRESHOLD K LOG SOURCE_TEX   (29 Nov 2026, main 329fb1e6)"""
import collections
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
thr, K, log, src = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
t = open(log, encoding="utf-8", errors="replace").read()
S = open(src, encoding="utf-8").read().split("\n")
pat = re.compile(r"Overfull \\([hv])box \((\d+(?:\.\d+)?)pt too (?:wide|high)\) "
                 r"(?:in paragraph at lines (\d+)--(\d+)|detected at line (\d+)|in alignment at lines (\d+)--(\d+)|"
                 r"has occurred while \\output is active)")
rows = []
for m in pat.finditer(t):
    w = float(m.group(2))
    if w <= thr:
        continue
    a = m.group(3) or m.group(5) or m.group(6)
    b = m.group(4) or m.group(5) or m.group(7)
    rows.append((w, m.group(1), int(a) if a else 0, int(b) if b else 0))


def kind(seg):
    if re.search(r"\\begin\{(tikzcd|xy|diagram)\}|\\xymatrix|\\diagram|\\SelectTips|\\ar\[", seg):
        return "diagram"
    if re.search(r"\\begin\{(array|tabular|matrix|pmatrix|cases)\}", seg):
        return "array/tabular"
    if re.search(r"\\\[|\\begin\{(equation|align|gather|multline|eqnarray)|\$\$", seg):
        return "display"
    if re.search(r"\\url|\\texttt|https?://|\\allowbreak\{\}", seg):
        return "url/texttt/record"
    if re.search(r"\\hbox|\\makebox|\\mbox", seg):
        return "box"
    return "text"


c = collections.Counter()
for w, hv, a, b in rows:
    seg = "\n".join(S[max(0, a - 1):b]) if a else ""
    c[kind(seg)] += 1
print("beyond %.1fpt: %d; by kind: %s" % (thr, len(rows), dict(c)))
for w, hv, a, b in sorted(rows, reverse=True)[:K]:
    seg = "\n".join(S[max(0, a - 1):b]) if a else ""
    print("%7.2fpt %s lines %d-%d [%s] %s" % (w, hv, a, b, kind(seg), seg.replace("\n", " | ")[:260]))
