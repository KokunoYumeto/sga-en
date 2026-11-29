"""Utilities for source-anchored, visually decided Tome 3 records.
Run with SGA4_SOURCE and SGA4_OUTPUT pointing to the extracted source and output trees.
No verdict is inferred by this module.
"""
from pathlib import Path
import os,json,csv,re,datetime
SRC=Path(os.environ.get('SGA4_SOURCE','source'))
OUT=Path(os.environ.get('SGA4_OUTPUT','SGA4_COMPLETION'))/'workstreams/t3'
OUT.mkdir(parents=True,exist_ok=True)
PAGES={int(p['page']):p for p in json.loads((SRC/'disputes/PAGES_FOR_APP_CHECK.json').read_text()) if p['tome']=='3'}
DPS={i['dp']:{**i,'page':p['page'],'expose':p['expose'],'image':p['image']} for p in PAGES.values() for i in p['items']}
M={r['id']:r for r in csv.DictReader((SRC/'misprints/MISPRINTS.tsv').open(),delimiter='\t') if r['tome']=='3'}
J={r['id']:r for r in csv.DictReader((SRC/'records_12nov/ONE_MODEL_MISPRINTS_JUDGED.tsv').open(),delimiter='\t')}
TEXT={l:(SRC/'masters'/f).read_text() for l,f in [('FR','SGA4_FR_master_annote.tex'),('EN','SGA4_EN_annotated_master.tex')]}
MARK={l:list(re.finditer(r'\\SGApageno\{3\}\{(\d+)\}' if l=='FR' else r'\\SGApage\{3\}\{[^}]+\}\{(\d+)\}',t)) for l,t in TEXT.items()}
def append(name,r):
 with (OUT/(name+'.jsonl')).open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
def decide(id,verdict,printed,adopted,reason,correction=False,en_effect='',apparatus=None):
 meta=DPS[id] if id.startswith('DP') else M[id] if id in M else {'page':int(id.split('-')[2]),'expose':PAGES[int(id.split('-')[2])]['expose'],'image':PAGES[int(id.split('-')[2])]['image'],'category':'noticed'}
 r=dict(id=id,item_id=meta.get('item_id',''),tome=3,expose=meta['expose'],page=int(meta['page']),image=meta['image'],category=meta.get('category','one-model report'),verdict=verdict,printed=printed,adopted=adopted,reason=reason,apparatus=bool(meta.get('apparatus',False)) if apparatus is None else apparatus,correction=correction,en_effect=en_effect)
 append('decisions',r)
 append('check_events',dict(statement_id=id,date=datetime.datetime.now(datetime.timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI, ChatGPT Pro mode), completion run, Tome 3 workstream',type='used and rechecked in this run',outcome=reason,image=r['image']))
 return r
def regions(language,page,prefix=600):
 marks=MARK[language]; t=TEXT[language]
 for k,m in enumerate(marks):
  if int(m.group(1))==int(page):
   en=marks[k+1].start() if k+1<len(marks) else min(len(t),m.start()+20000)
   if en-m.start()>20000:en=m.start()+15000
   yield max(0,m.start()-prefix),en

def patch(id,language,page,old,new,expected=None,prefix=600):
 t=TEXT[language]; found=[]
 for st,en in regions(language,page,prefix):
  p=st
  while True:
   p=t.find(old,p,en)
   if p<0:break
   found.append(p);p+=max(1,len(old))
 found=sorted(set(found))
 if expected is not None:assert len(found)==expected,(id,language,page,len(found),old)
 if not found:raise ValueError((id,language,page,'not found',old))
 for p in found:append('patches',dict(id=id,language=language,tome=3,page=int(page),start=p,end=p+len(old),old=old,new=new))
 print('PATCH',id,language,len(found))
def snippet(language,page,term,window=220):
 t=TEXT[language]
 for st,en in regions(language,page):
  p=t.find(term,st,en)
  if p>=0:print(language,page,repr(t[max(st,p-window):min(en,p+len(term)+window)]))
def batch(key):
 bs=json.loads((SRC/'disputes/DISPUTE_BATCHES.json').read_text())['batches'];b=next(x for x in bs if x['key']==key)
 for page in b['page_numbers']:
  p=PAGES[page];print('\nPAGE',page,p['image'])
  for i in p['items']:
   print(i['dp'],'APP' if i['apparatus'] else '',json.dumps(i['readings'],ensure_ascii=False))
  for id,m in M.items():
   if int(m['page'])==page and m['task'].startswith(('decide','apply')):
    j=J[id];print(id,m['task'],json.dumps({k:j[k] for k in ['reading','corrected_reading','place']},ensure_ascii=False))
