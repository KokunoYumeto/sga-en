r"""Write a copy of a TeX file with every \nde{..}, \ndetext{..} and \acorriger{..}{..} removed (balanced braces), so it
can serve as the print's text for nde_wording_check.py. usage: strip_nde.py IN OUT"""
import re, sys
MAC = {'nde': 1, 'ndetext': 1, 'acorriger': 2}
t = open(sys.argv[1], encoding='utf-8').read()
out, last, n = [], 0, 0
for m in re.finditer(r'\\(nde|ndetext|acorriger)(?![A-Za-z])', t):
    if m.start() < last:
        continue
    i = m.end(); k = 0
    for _ in range(MAC[m.group(1)]):
        while i < len(t) and t[i] in ' \t\n':
            i += 1
        if i >= len(t) or t[i] != '{':
            break
        d, j = 0, i
        while j < len(t):
            c = t[j]
            if c == '\\':
                j += 2; continue
            if c == '{': d += 1
            elif c == '}':
                d -= 1
                if d == 0: break
            j += 1
        i = j + 1; k += 1
    if k:
        out.append(t[last:m.start()]); last = i; n += 1
out.append(t[last:])
open(sys.argv[2], 'w', encoding='utf-8').write(''.join(out))
print('removed', n, 'note commands')
