r"""Pages (1-based) of a pdftotext output (form feeds between pages) whose text contains a string (whitespace and
hyphenation at line ends ignored). usage: findpage.py TXT "string" ["string" ...]"""
import re, sys
sys.stdout.reconfigure(encoding='utf-8')
pages = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\f')
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'-\n', '', s)).replace('’', "'")
P = [norm(p) for p in pages]
for q in sys.argv[2:]:
    qq = norm(q)
    print(repr(q[:50]), [i + 1 for i, p in enumerate(P) if qq in p][:12])
