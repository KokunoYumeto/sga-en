r"""Check that every overflow fix is markup only: for each recorded replacement (OVERFLOW_FIXES_APPLIED.json), the old
and the new text, with the allowed markup and all whitespace removed, are the same character string. Removed: the
\SGAparfix command, \allowbreak, the adjustbox wrapper and its \displaystyle, the display delimiters and environment
names (\[ \] $$ align* aligned eqnarray* and the array preamble that replaces eqnarray*), and labels (moved outside the
box). The global preamble block is reported separately. usage: check_text_same.py OVERFLOW_FIXES_APPLIED.json"""
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
D = json.load(open(sys.argv[1], encoding='utf-8'))
ARR = '\\begin{array}{@{}>{\\displaystyle}r@{\\hspace{2\\arraycolsep}}>{\\displaystyle}c@{\\hspace{2\\arraycolsep}}>{\\displaystyle}l@{}}'
DROP = ['\\SGAparfix', '\\allowbreak{}', '\\allowbreak', '\\adjustbox{max width=\\displaywidth}{$\\displaystyle', ARR, '\\end{array}$}',
        '\\end{aligned}$}', '\\begin{aligned}', '\\begin{align*}', '\\end{align*}', '\\begin{eqnarray*}', '\\end{eqnarray*}',
        '\\begin{equation*}', '\\end{equation*}', '\\[', '\\]', '$$']
LAB = re.compile(r"\\(?:etiquette(?:\[[^\]]*\])?\{[^{}]*\}|label\{[^{}]*\}|tag\*?\{[^{}]*\}|notag|nonumber)")


def norm(s):
    s = LAB.sub('', s)
    for d in DROP:
        s = s.replace(d, '')
    s = s.replace('$}', '')          # the adjustbox closing brace after a display body
    return re.sub(r'\s+', '', s)


bad = 0
for name, rec in D.items():
    n = 0
    for f in rec['fixes']:
        if f['why'].startswith('global block'):
            print(name, 'global block (preamble only):', f['why']); continue
        n += 1
        if norm(f['old']) != norm(f['new']):
            bad += 1
            print('DIFFERS', name, f['why']); print('  old', norm(f['old'])[:300]); print('  new', norm(f['new'])[:300])
    print(name, n, 'site fixes checked')
print('text differences:', bad)
