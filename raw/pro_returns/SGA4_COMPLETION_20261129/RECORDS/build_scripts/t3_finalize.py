"""Reconcile durable labels and presentation metadata; no new scan decisions."""
from t3_scan_records import *
from collections import Counter
import hashlib
def read(name):return [json.loads(s) for s in (OUT/(name+'.jsonl')).read_text().splitlines()]
def save(name,rows):(OUT/(name+'.jsonl')).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
def primes(s):
 saved=[]
 def protect(m):saved.append(m.group(0));return f'@@PRIME{len(saved)-1}@@'
 s=re.sub(r'\^\{(?:\\prime)+\}',protect,s).replace(r'\prime',"'")
 for i,x in enumerate(saved):s=s.replace(f'@@PRIME{i}@@',x)
 return s.replace(r'\u2032','′').replace(r'\u2019','’')
rows=read('decisions');mapping={x['id']:x for x in json.loads((OUT/'dp_verdict_mapping.json').read_text())['mappings']}
for r in rows:
 for k in ['printed','adopted','reason','en_effect']:
  if isinstance(r.get(k),str):r[k]=primes(r[k])
 if r['id'] in mapping:
  r.setdefault('detailed_verdict',r['verdict']);r['verdict']=mapping[r['id']]['verdict'];r['normalization_basis']=mapping[r['id']]['normalization_basis']
 if r['id']=='OM-OPUS-0151':r['correction']=False
 # Protection and the existence of an apparatus entry are distinct properties.
 basis=r.get('protection_provenance',{}).get('basis','')
 r['protected_material']=bool(basis and basis!='unpaired original text')
save('decisions',rows)
patches=read('patches')
for r in patches:
 if r['id']=='OM-SOL-1018':
  prefix="v' &: ";a=r['old'][len(prefix):]
  b=a.replace('L\\overset',"{f'}^{\\ast}L\\overset",1).replace('\nL\\otimes',"\n{f'}^{\\ast}L\\otimes",1)
  r['new']=prefix+r'\SGAReview{OM-SOL-1018}{'+a+'}{'+b+'}'
save('patches',patches)
english=read('english_fixes')
for r in english:
 r.setdefault('apparatus',False)
 r['printed']=primes(r['printed'])
 if r['id']=='C666':
  r['verdict']='already grammatical'
  r['reason']='The printed references share parentheses. English has balanced nested parentheses with the first reference parenthesized and the second coordinated; it does not have an unmatched extra parenthesis. No edit is needed.'
 for id in ['A114','A116']:
  if r['id']==id:
   r['verdict']='already correct'
   r['reason']=r['reason'].replace('Both branches of the English whole-diagram pair already have the correct exponent and are preserved.','Both current English diagram branches already have the correct exponent; no patch is needed.').replace('Both protected English diagram branches already contain it.','Both current English diagram branches already contain it; no patch is needed.')
save('english_fixes',english)
byid={r['id']:r for r in rows+english}
events=read('check_events')
for r in events:
 if r['statement_id'] in byid:r['outcome']=byid[r['statement_id']]['reason']
save('check_events',events)
