import json, sys
sys.stdout.reconfigure(encoding='utf-8')
lang, master = sys.argv[1], sys.argv[2]
T = open(master, encoding='utf-8').read()
for r in json.load(open('scripts/site_fixes_%s.json' % lang, encoding='utf-8')):
    i = T.find(r['new'])
    print('==', r['why'][:90]); print('   BEFORE:', T[max(0, i - 220):i].replace('\n', ' ')[-220:])
