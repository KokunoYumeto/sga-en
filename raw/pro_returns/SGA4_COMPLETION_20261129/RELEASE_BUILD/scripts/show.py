r"""Print master lines A-K..B+K with numbers. usage: show.py MASTER A B [K]"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
S = open(sys.argv[1], encoding='utf-8').read().split('\n')
a, b = int(sys.argv[2]), int(sys.argv[3]); k = int(sys.argv[4]) if len(sys.argv) > 4 else 0
for i in range(max(1, a - k), min(len(S), b + k) + 1):
    print('%6d  %s' % (i, S[i - 1][:400]))
