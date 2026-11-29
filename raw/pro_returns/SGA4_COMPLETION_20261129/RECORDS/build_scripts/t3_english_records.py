"""Record source-verified deferred English decisions without altering masters."""
from t3_scan_records import *
E={r['id']:r for r in csv.DictReader((SRC/'records_12nov/EN_DEFERRED_FRENCH_FIXES.tsv').open(),delimiter='\t') if r['expose'] in ['IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX']}
def eng(id,printed,verdict,reason,patch_ids=(),apparatus=False):
 r=E[id];page=int(r['page']);image=f'pages/t3/t3_pdf{page+5:03}.png'
 append('english_fixes',dict(id=id,tome=3,expose=r['expose'],page=page,image=image,kind=r['kind'],before=r['before'],after=r['after'],printed=printed,verdict=verdict,reason=reason,patch_ids=list(patch_ids),status='resolved after direct scan and bilingual source comparison',apparatus=apparatus))
 append('check_events',dict(statement_id=id,date=datetime.datetime.now(datetime.timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI, ChatGPT Pro mode), completion run, Tome 3 workstream',type='used and rechecked in this run',outcome=reason,image=image))
 print('EN',id,verdict)
