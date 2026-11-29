r"""Bracketed insertions and our marker in the masters (exploration). usage: find_inserts.py MASTER..."""
import re, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    c = collections.Counter(m.group(0)[:90] for m in re.finditer(r'\\(?:emph|textit)\{\[[^\]]*', t))
    print(f.split('/')[-1], 'emph/textit-bracket:', sum(c.values()))
    for k, n in c.most_common(15):
        print('   ', n, k)
    lines = t.split('\n')
    for i, l in enumerate(lines, 1):
        if 'Orgogozo' in l and 'SGAOwnNote' not in l and i > 800:
            print('  Orgogozo mention line', i, l[:200])
