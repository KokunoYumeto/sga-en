r"""Is any of F. Orgogozo's editorial-note wording (his \nde, \ndetext, \acorriger arguments in the 12 Nov 2026
masters) in the SGA 4 completion's final TeX files? Runs of N words of his notes that also occur in the master's own
text outside his notes (the print, which his notes may quote) are set aside; every remaining run found in a final file
is reported, joined into passages.
usage: nde_wording_check.py N MASTER_12NOV [MASTER_12NOV ...] -- FINAL_TEX [FINAL_TEX ...]
(29 Nov 2026, main 329fb1e6, Claude Opus 5.5 at effort max)"""
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
N = int(sys.argv[1])
cuts = [i for i, a in enumerate(sys.argv) if a == "--"]
BASES = None
if len(cuts) == 2:
    # N NOTE_FILES -- BASE_FILES -- FINALS: the notes from the first group only (its own text is not the print: the
    # 12 Nov masters carry the notes again in documentary chapters), the print's text from the second
    MASTERS, BASES, FINALS = sys.argv[2:cuts[0]], sys.argv[cuts[0] + 1:cuts[1]], sys.argv[cuts[1] + 1:]
else:
    MASTERS, FINALS = sys.argv[2:cuts[0]], sys.argv[cuts[0] + 1:]
MACROS = {"nde": 1, "ndetext": 1, "acorriger": 2}


def groups(t, i, k):
    """k balanced brace groups starting at t[i] (spaces allowed between); returns (list of inner texts, end)."""
    out = []
    for _ in range(k):
        while i < len(t) and t[i] in " \t\n":
            i += 1
        if i >= len(t) or t[i] != "{":
            break
        d, j = 0, i
        while j < len(t):
            c = t[j]
            if c == "\\":
                j += 2
                continue
            if c == "{":
                d += 1
            elif c == "}":
                d -= 1
                if d == 0:
                    break
            j += 1
        out.append(t[i + 1:j])
        i = j + 1
    return out, i


def strip_comments(t):
    return re.sub(r"(?<!\\)%[^\n]*", "", t)


def split_notes(t):
    notes, base, last = [], [], 0
    for m in re.finditer(r"\\(nde|ndetext|acorriger)(?![A-Za-z])", t):
        if m.start() < last:
            continue
        gs, end = groups(t, m.end(), MACROS[m.group(1)])
        if not gs:
            continue
        base.append(t[last:m.start()])
        notes.append(" ".join(gs))
        last = end
    base.append(t[last:])
    return notes, "".join(base)


def words(t):
    t = re.sub(r"\\[A-Za-z]+\*?", " ", t)
    t = re.sub(r"\\.", " ", t)
    t = unicodedata.normalize("NFC", t).lower()
    return re.findall(r"[^\W_]+", t)


def shingles(ws):
    return {tuple(ws[i:i + N]) for i in range(len(ws) - N + 1)}


his, base_sh = set(), set()
n_notes = 0
for p in MASTERS:
    t = strip_comments(open(p, encoding="utf-8").read())
    notes, base = split_notes(t)
    n_notes += len(notes)
    for x in notes:
        his |= shingles(words(x))
    if BASES is None:
        base_sh |= shingles(words(base))
for p in BASES or []:
    base_sh |= shingles(words(strip_comments(open(p, encoding="utf-8").read())))
only = his - base_sh
print("his notes read:", n_notes, "| runs of", N, "words:", len(his), "| not in the print's text:", len(only))
total = 0
for p in FINALS:
    ws = words(strip_comments(open(p, encoding="utf-8").read()))
    hits = [i for i in range(len(ws) - N + 1) if tuple(ws[i:i + N]) in only]
    total += len(hits)
    passages, start, prev = [], None, None
    for i in hits:
        if start is None:
            start = prev = i
        elif i <= prev + N:
            prev = i
        else:
            passages.append((start, prev))
            start = prev = i
    if start is not None:
        passages.append((start, prev))
    print("%-45s runs %5d  passages %4d" % (p.replace("\\", "/").split("/")[-1], len(hits), len(passages)))
    passages.sort(key=lambda ab: -(ab[1] - ab[0]))
    print("      longest passages (words):", [b - a + N for a, b in passages[:15]])
    for a, b in passages[:12]:
        print("      [%d words] %s" % (b - a + N, " ".join(ws[a:b + N])[:300]))
print("TOTAL runs of his wording in the finals:", total)
