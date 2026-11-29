from t3_scan_records import *
import hashlib
def evidence(id,kind,note):
 p=OUT/'decisions.jsonl';rows=[json.loads(l) for l in p.read_text().splitlines()]
 r=next(r for r in rows if r['id']==id); ex=r['expose']; nums={'IX':9,'X':10,'XI':11,'XII':12,'XIII':13,'XIV':14,'XV':15,'XVI':16,'XVII':17,'XVIII':18,'XIX':19};n=nums[ex]
 src=SRC/'orgogozo_71766d9'/f'{n:02}/{n:02}.tex'
 r['protection_provenance']={'source':f'Orgogozo71766d9:{n:02}/{n:02}.tex','sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'basis':kind,'finding':note}
 p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
def amend(id,**kw):
 p=OUT/'decisions.jsonl';rows=[json.loads(l) for l in p.read_text().splitlines()]
 r=next(r for r in rows if r['id']==id)
 if 'verdict' in kw:r.setdefault('pre_audit_verdict',r['verdict'])
 r.update(kw)
 p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
 if 'reason' in kw:
  p=OUT/'check_events.jsonl';rows=[json.loads(l) for l in p.read_text().splitlines()]
  for e in rows:
   if e['statement_id']==id:e['outcome']=kw['reason']
  p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
def fix(id,why,printed=None,adopted=None,transcription=False):
 kw=dict(verdict='transcription repair' if transcription else 'misprint; corrected after provenance audit',reason=why+' The original source has no protected pair at this locus; the earlier protection classification was withdrawn.',correction=not transcription,apparatus=False,en_effect='Apply the verified reading in both languages, retaining printed/corrected alternatives for a print misprint.')
 if printed is not None:kw['printed']=printed
 if adopted is not None:kw['adopted']=adopted
 amend(id,**kw);evidence(id,'unpaired original text','No original paired-reading protection applies at the affected tokens.')
def both(id,lang,page,old,new,printed=None,corrected=None,prefix=600):
 replacement=r'\SGAReview{'+id+'}{'+(old if printed is None else printed)+'}{'+(new if corrected is None else corrected)+'}'
 total=0
 for s in dict.fromkeys([old,new]):
  count=sum(TEXT[lang][a:b].count(s) for a,b in regions(lang,page,prefix))
  if count:patch(id,lang,page,s,replacement,count,prefix);total+=count
 assert total,(id,lang,page,old)
