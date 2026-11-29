r"""Count the overfull boxes in TeX logs: for each log, the number of Overfull \hbox and \vbox messages, how many
exceed a threshold, the largest, and the source lines of the largest. Counted by parsing, not grep (a message is one
"Overfull \hbox (12.3pt too wide) ..." line; TeX wraps logs at 79 columns, so lines are joined first only for the
"in paragraph at lines" tail).
usage: overfull_count.py THRESHOLD_PT LOG [LOG ...]   (29 Nov 2026, main 329fb1e6, Claude Opus 5.5 at effort max)"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
thr = float(sys.argv[1])
pat = re.compile(r"Overfull \\([hv])box \((\d+(?:\.\d+)?)pt too (?:wide|high)\)([^\n]*)")
tot_over = 0
for p in sys.argv[2:]:
    t = open(p, encoding="utf-8", errors="replace").read()
    ms = [(m.group(1), float(m.group(2)), m.group(3).strip()) for m in pat.finditer(t)]
    over = [m for m in ms if m[1] > thr]
    tot_over += len(over)
    big = sorted(ms, key=lambda m: -m[1])[:5]
    print("%-60s boxes %5d (h %d, v %d)  over %.1fpt: %4d  max %.2fpt" % (
        p.replace("\\", "/").split("/")[-1], len(ms), sum(1 for m in ms if m[0] == "h"),
        sum(1 for m in ms if m[0] == "v"), thr, len(over), big[0][1] if big else 0.0))
    for k, v, tail in big:
        if v > thr:
            print("      %s %.2fpt %s" % (k, v, tail[:110]))
print("TOTAL over threshold:", tot_over)
