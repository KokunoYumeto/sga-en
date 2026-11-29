r"""Turn overfull sites (SITES_<lang>.json from sites.py, line numbers of the current master) into exact replacements,
appended to site_fixes_<lang>.json (old, new, count, why). Displays: the display ending at the reported line is set
inside \adjustbox{max width=\displaywidth}{$\displaystyle ...$}, its \etiquette/\label/\tag kept outside the box;
align* -> aligned and eqnarray* -> an rcl array in display style, inside the fitted box (the same mathematics).
Paragraphs: \SGAparfix inserted at the start of a plain-text line of the paragraph (brace depth 0, outside math).
Sites listed in SKIP (line numbers) are left for hand fixes. usage: make_site_fixes.py LANG MASTER SITES_JSON [SKIP...]"""
import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
lang, master, sitesf = sys.argv[1], sys.argv[2], sys.argv[3]
skip = {int(x) for x in sys.argv[4:]}
T = open(master, encoding='utf-8').read()
L = T.split('\n')
starts = [0]
for m in re.finditer('\n', T):
    starts.append(m.end())
out = Path(__file__).parent / ('site_fixes_%s.json' % lang)
have = json.loads(out.read_text(encoding='utf-8')) if out.exists() else []
olds = {r['old'] for r in have}
KEEP = re.compile(r"\\(?:etiquette(?:\[[^\]]*\])?\{[^{}]*\}|label\{[^{}]*\}|tag\*?\{[^{}]*\}|notag|nonumber)")


def wrap(body, env=None):
    keep = ''.join(KEEP.findall(body))
    core = KEEP.sub('', body).strip()
    if env == 'align':
        core = '\\begin{aligned}' + core + '\\end{aligned}'
    elif env == 'eqnarray':
        core = '\\begin{array}{@{}>{\\displaystyle}r@{\\hspace{2\\arraycolsep}}>{\\displaystyle}c@{\\hspace{2\\arraycolsep}}>{\\displaystyle}l@{}}' + core + '\\end{array}'
    return '\\adjustbox{max width=\\displaywidth}{$\\displaystyle ' + core + '$}' + keep


def display_at(n):
    """(start, end, kind) offsets of the display or alignment whose closing delimiter is on line n (1-based)."""
    a, b = starts[n - 1], starts[n] if n < len(starts) else len(T)
    line = T[a:b]
    for close, op, kind in (('\\]', None, 'bracket'), ('$$', '$$', 'dollar'), ('\\end{align*}', '\\begin{align*}', 'align'),
                            ('\\end{eqnarray*}', '\\begin{eqnarray*}', 'eqnarray'), ('\\end{equation*}', '\\begin{equation*}', 'equation')):
        i = line.find(close)
        if i < 0:
            continue
        ce = a + i
        if kind == 'bracket':
            j = ce
            while True:
                j = T.rfind('\\[', 0, j)
                if j < 0 or T[j - 1] != '\\':
                    break
            return j, ce + 2, kind, 2
        j = T.rfind(op, 0, ce)
        return j, ce + len(close), kind, len(op)
    return None


new_rows = []
for s in json.load(open(sitesf, encoding='utf-8')):
    if s['a'] in skip or s['b'] in skip:
        continue
    if s['kind'] in ('det', 'ali'):
        d = display_at(s['b'] if s['kind'] == 'det' else s['b'] + 1) or display_at(s['b'])
        if not d:
            print('NO DISPLAY', s['a'], s['b']); continue
        j, e, kind, ol = d
        old = T[j:e]
        if '\\adjustbox' in old:
            continue
        if kind == 'bracket':
            new = '\\[' + wrap(old[2:-2]) + '\\]'
        elif kind == 'dollar':
            new = '$$' + wrap(old[2:-2]) + '$$'
        elif kind == 'align':
            new = '\\[' + wrap(old[len('\\begin{align*}'):-len('\\end{align*}')], 'align') + '\\]'
        elif kind == 'eqnarray':
            new = '\\[' + wrap(old[len('\\begin{eqnarray*}'):-len('\\end{eqnarray*}')], 'eqnarray') + '\\]'
        else:
            new = '\\begin{equation*}' + wrap(old[len('\\begin{equation*}'):-len('\\end{equation*}')]) + '\\end{equation*}'
        why = 'display %s ending at line %d, %.1fpt too wide (%s): fitted to the line width' % (kind, s['b'], s['max'], ','.join(sorted(s['widths'])))
    else:
        # a plain-text line of the paragraph at depth 0 outside math, scanning from the paragraph start
        depth, math, pick = 0, False, None
        for n in range(s['a'], s['b'] + 1):
            ln = L[n - 1]
            if n > s['a'] and depth == 0 and not math and re.match(r'[A-Za-zÀ-ÿ(]', ln) and pick is None:
                pick = n
            k = 0
            while k < len(ln):
                c = ln[k]
                if c == '\\':
                    k += 2; continue
                if c == '%':
                    break
                if c == '{': depth += 1
                elif c == '}': depth -= 1
                elif c == '$':
                    if ln[k:k + 2] == '$$':
                        k += 1
                    math = not math
                k += 1
        if pick is None:
            print('NO ANCHOR', s['a'], s['b'], s['src'][:120].replace('\n', ' / ')); continue
        ln = L[pick - 1]
        old = '\n' + ln + '\n'
        new = '\n\\SGAparfix ' + ln + '\n'
        why = 'paragraph at lines %d-%d, %.1fpt too wide (%s): \\SGAparfix' % (s['a'], s['b'], s['max'], ','.join(sorted(s['widths'])))
    if old in olds:
        continue
    c = T.count(old)
    olds.add(old)
    new_rows.append({'old': old, 'new': new, 'count': c, 'why': why, 'line': s['b']})
    print('%-9s c=%d %s' % (s['kind'], c, why))
json.dump(have + new_rows, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(new_rows), 'new fixes;', len(have) + len(new_rows), 'in', out.name)
