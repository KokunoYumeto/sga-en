"""Record scan decisions and exact source-coordinate patches for Tome 2."""
from pathlib import Path
import json,csv,re,datetime
ROOT=Path(__file__).resolve().parents[3]
SRC=ROOT/'source'; OUT=Path(__file__).resolve().parent
PAGES=json.loads((SRC/'disputes/PAGES_FOR_APP_CHECK.json').read_text())
DPS={i['dp']:dict(i,tome=p['tome'],expose=p['expose'],page=p['page'],image=p['image']) for p in PAGES for i in p['items']}
OMS={r['id']:r for r in csv.DictReader((SRC/'misprints/MISPRINTS.tsv').open(),delimiter='\t')}
JUDGED={r['id']:r for r in csv.DictReader((SRC/'records_12nov/ONE_MODEL_MISPRINTS_JUDGED.tsv').open(),delimiter='\t')}
TEXT={l:(SRC/'masters'/f).read_text() for l,f in [('FR','SGA4_FR_master_annote.tex'),('EN','SGA4_EN_annotated_master.tex')]}
REGIONS={}
for l,t in TEXT.items():
    pat=r'\\SGApageno\{(\d+)\}\{(\d+)\}' if l=='FR' else r'\\SGApage\{(\d+)\}\{([^}]+)\}\{(\d+)\}'
    matches=list(re.finditer(pat,t)); rows=[]
    for j,m in enumerate(matches):
        rows.append((m.group(1),int(m.group(2) if l=='FR' else m.group(3)),m.start(),matches[j+1].start() if j+1<len(matches) else len(t)))
    REGIONS[l]=rows

def append(name,o):
    with (OUT/name).open('a') as f:f.write(json.dumps(o,ensure_ascii=False)+'\n')

def decide(id,verdict,printed,adopted,reason,apparatus=None,correction=None,english='No semantic change to the English text is required.'):
    src=DPS.get(id) or OMS.get(id)
    assert src and str(src['tome'])=='2'
    old=[json.loads(x)['id'] for x in (OUT/'decisions.jsonl').read_text().splitlines()] if (OUT/'decisions.jsonl').exists() else []
    if id in old: return
    o={k:src[k] for k in ['tome','expose','page','image']};o.update(id=id,type='DP' if id.startswith('DP') else 'OM',verdict=verdict,printed=printed,adopted=adopted,reason=reason,apparatus=src.get('apparatus',False) if apparatus is None else apparatus,correction=correction,english=english)
    if id.startswith('DP'):o.update(item_id=src['item_id'],category=src['category'])
    append('decisions.jsonl',o)
    append('check_events.jsonl',dict(statement_id=id,date=datetime.datetime.now(datetime.timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI, ChatGPT Pro mode), completion run 2026-11-29',type='used and rechecked in this run',outcome=reason,image=src['image']))

def patch(id,lang,page,old,new,expected=None,branch=None,strict=False):
    assert old!=new and old
    regions=[r for r in REGIONS[lang] if r[0]=='2' and r[1]==int(page)]
    if branch is not None:regions=[regions[branch]]
    matches=[]
    for _,_,s,e in regions:
        base=s if strict else max(0,s-700); sub=TEXT[lang][base:e if strict else e+250]
        for m in re.finditer(re.escape(old),sub):matches.append((base+m.start(),base+m.end()))
    matches=sorted(set(matches))
    if expected is not None:assert len(matches)==expected,(id,lang,page,len(matches),expected,old)
    assert matches,(id,lang,page,old)
    existing=[json.loads(x) for x in (OUT/'patches.jsonl').read_text().splitlines()] if (OUT/'patches.jsonl').exists() else []
    for s,e in matches:
        if any(p['language']==lang and p['start']==s and p['end']==e and p['old']==old and p['new']==new for p in existing): continue
        assert not any(p['language']==lang and not(e<=p['start'] or s>=p['end']) for p in existing),(id,'overlap')
        append('patches.jsonl',dict(id=id,language=lang,tome='2',page=str(page),start=s,end=e,old=old,new=new))
    return len(matches)

def show(page,lang='FR',limit=30000):
    for _,_,s,e in [r for r in REGIONS[lang] if r[0]=='2' and r[1]==int(page)]:
        print(lang,s,e,TEXT[lang][s-120:e+200][:limit])

def packet(pages):
    for page in pages:
        print('\nPAGE',page)
        for p in PAGES:
            if p['tome']=='2' and p['page']==page:
                for d in p['items']:print(json.dumps(d,ensure_ascii=False))
        for id,r in OMS.items():
            if r['tome']=='2' and int(r['page'])==page and r['task'].split()[0] in ['decide','apply']:
                print(json.dumps(dict(r,details=JUDGED[id]),ensure_ascii=False))
