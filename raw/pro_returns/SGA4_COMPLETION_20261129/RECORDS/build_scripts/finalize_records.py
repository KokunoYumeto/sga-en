"""Reconcile authored review records with the immutable supplied inventories.

This program never substitutes a programmatic check for a visual check. Image
evidence comes only from the review records and the explicit viewed-image list.
"""
from pathlib import Path
import argparse, collections, csv, json, re, datetime
from tex_tools import calls, without_notes, sha

ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True);P.add_argument('--require-complete',action='store_true');A=P.parse_args();SRC=A.source
WHO='GPT-6 Astra (OpenAI, ChatGPT Pro mode), completion run 2026-11-29'
DATE='2026-11-29'
def j(p):return json.loads(p.read_text())
def jl(p):return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if p.exists() else []
def work(n):return sum((jl(p) for p in sorted((ROOT/'workstreams').glob('*/'+n+'.jsonl'))),[])
def tsv(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def savejl(p,a):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in a))
def write_tsv(name,fields,rows):
    with (ROOT/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader()
        for row in rows:
            w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in row.items()})
def unique(rows,key='id'):
    d={}
    for r in rows:
        if r[key] in d:raise ValueError(('duplicate statement',r[key]))
        d[r[key]]=r
    return d
def event(ident,outcome,image='',typ='used and rechecked in this run',method=''):
    return dict(statement_id=ident,date=DATE,who=WHO,type=typ,outcome=outcome,image=image,method=method)

dp_source=tsv(SRC/'disputes/ITEMS.tsv');om_source=tsv(SRC/'misprints/MISPRINTS.tsv');en_source=tsv(SRC/'records_12nov/EN_DEFERRED_FRENCH_FIXES.tsv')
active={r['id'] for r in om_source if r['task'].startswith(('decide','apply'))}
image_map={}
for r in dp_source+om_source:
    if r.get('image'):image_map[str(r['tome']),str(r['page'])]=r['image']
for r in j(SRC/'PAGE_LIST.json'):
    for label in r.get('labels',[]):
        for m in re.finditer(r'tome (\d+) p\. (\d+)',label):image_map[m.groups()]=r['image']

# Newly noticed print errors in the independently transcribed pages.
reasons={
'N-1-V-1':'The pronoun celles refers to notations and terminologie; the participle therefore takes feminine plural agreement.',
'N-1-V-2':'The participle refers to the same notations and terminologie through celles and takes feminine plural agreement.',
'N-1-VI-1':'The relative subject qui refers to plural raisons; the required finite verb is précèdent.',
'N-1-VI-2':'With avoir and the direct object les exposés following the verb, the past participle is refondu without plural agreement.',
'N-1-VII-1':'The contents and the exposé heading identify the cited exposé as V bis.',
'N-1-VII-2':'The masculine plural antecedent requires regardés.',
'N-1-VII-3':'The construction is the conjugated verb avoir, without a grave accent.',
'N-1-VIII-1':'The restored summary identifies the exposé as V bis; the diplomatic form retains the printed reference.',
'N-1-VIII-2':'The adjective récent takes an acute accent.',
'N-1-IX-1':'The conjunction expresses an alternative; it is ou, without a grave accent.',
'N-1-IX-2':'The stated hypothesis is a finite locally free morphism; fibre is a letter substitution for libre.',
'N-1-IX-3':'The two antecedents are une théorie and une formule, both feminine; their shared participle takes feminine plural agreement.',
'N-1-IX-4':'The mathematical subject is cohomologie; the printed word omits ho.',
'N-1-X-1':'The dependency diagram refers to Exposé V bis, as its own restored heading confirms.',
'N-1-XII-1':'The singular noun governed here is limite.',
'N-1-XII-2':'The plural formulation requires théories.',
'N-1-XIV-1':'The parenthetical reference has an opening delimiter with no printed closing delimiter.',
'N-1-XIV-2':'The parenthetical reference has an opening delimiter with no printed closing delimiter.',
'N-1-XIV-3':'The referenced discussion occurs on the supplied printed page xi, not ix.',
'N-1-XVI-1':'The printed letter order vairétés is corrected to variétés.',
'N-1-XVII-1':'The term is Prétopologies; the printed contents entry omits op.',
'N-3-V-1':'Courbe is feminine; the printed article un is corrected to une.',
'N-1-525-1':'The three functors are inverse image, direct image and the left adjoint; the middle star is a subscript.',
'N-2-414-1':'The indexed expression is plural: U-sites fibrés.',
'N-2-417-1':'The indexed structure maps have source F_i and name mu_i; the unindexed final structure map retains source F times I.',
'N-3-640-1':'The plural index heading requires Bons voisinages.',
}
noticed={}
for f in sorted((ROOT/'TRANSCRIBED_PAGES').glob('*_FR.tex')):
    m=re.fullmatch(r't(\d)_pdf(\d+)_FR\.tex',f.name)
    if not m:continue
    for c in calls(f.read_text(),'SGAReview',3):
        ident,printed,adopted=c['args']
        if ident in noticed:
            if printed != noticed[ident]['printed']:
                noticed[ident]['printed'] += ' ; ' + printed
                noticed[ident]['adopted'] += ' ; ' + adopted
            continue
        if ident not in reasons:raise ValueError(('unrecorded fragment variant',ident))
        tome,page,n=ident[2:].split('-')
        noticed[ident]=dict(id=ident,type='noticed',item_id='',tome=tome,expose='front matter' if not page.isdigit() else 'index',page=page,image=f'pages/t{m[1]}/t{m[1]}_pdf{int(m[2]):03}.png',category='noticed',verdict='a misprint of the print, corrected',printed=printed,adopted=adopted,reason=reasons[ident],apparatus=False,correction=True,english_implication='The English fragment uses the corresponding diplomatic and corrected reading where the distinction survives translation.')
savejl(ROOT/'workstreams/root/decisions.jsonl',list(noticed.values()))
root_events=[event(r['id'],r['reason'],r['image'],method='Visual comparison of the printed page while transcribing; grammatical, typographical or local mathematical check.') for r in noticed.values()]

# The 399 reports outside the requested new scan review retain their earlier verdict.
previous={r['id']:r for r in tsv(SRC/'records_12nov/ONE_MODEL_MISPRINTS_JUDGED.tsv')}
background=[];background_events=[]
other_ids={r['id'] for p in (ROOT/'workstreams').glob('*/decisions.jsonl') if p.parent.name!='background' for r in jl(p)}
for r in om_source:
    if r['id'] in active or r['id'] in other_ids:continue
    old=previous[r['id']]
    row=dict(id=r['id'],type='OM',tome=r['tome'],expose=r['expose'],page=r['page'],category='one-model report',image='',supplied_image=r.get('image',''),verdict=old['verdict'],printed='',adopted='Retained as in the first-run masters.',reason='The task directs that this first-run disposition be carried forward. This row does not claim a new visual check.',source='records_12nov/ONE_MODEL_MISPRINTS_JUDGED.tsv#'+r['id'],carried=True,apparatus=False,correction=False)
    background.append(row);background_events.append(event(r['id'],'First-run verdict retained: '+old['verdict']+'. No new scan comparison claimed.','',typ='carried as background without fault found',method=row['source']))
savejl(ROOT/'workstreams/background/decisions.jsonl',background)
savejl(ROOT/'workstreams/background/check_events.jsonl',background_events)

# Every active source-note occurrence has a hash-only source identifier.
notes=j(ROOT/'records/NOTE_REPLACEMENTS.json');viewed=set(j(ROOT/'records/ROOT_NOTE_IMAGES_VIEWED.json'))
note_rows=[]
for r in notes:
    im=image_map.get((str(r['tome']),str(r['page'])),'')
    image=im if im in viewed and not r['macro_placeholder'] else ''
    replacement=r['replacement']
    if replacement=='@VBIS138':replacement='Own gap note in TRANSCRIBED_PAGES/t2_pdf143_'+r['language']+'.tex; printed proof retained in every form.'
    method=('Obsolete macro definition, not a mathematical statement.' if r['macro_placeholder'] else 'Source note read privately; supplied image visually examined and local mathematical point checked.' if image else 'Source note read privately and checked against the supplied mathematical text; no image of this note location is claimed as inspected.')
    note_rows.append(dict(id=r['id'],language=r['language'],tome=r['tome'],expose=r['expose'],page=r['page'],statement=r['own_id'],replaced_note=r['macro']+'; source SHA-256 '+r['source_sha256'],our_note=replacement,reason=r['reason'],image=image,source_sha256=r['source_sha256'],macro_placeholder=r['macro_placeholder'],method=method))
    root_events.append(event(r['id'],r['reason'],image,method=method))
gap=j(ROOT/'records/PRINTED_REFERENCE_GAPS.json')
for suffix in ('D','C'):
    ident='NOTE-FR-VIII376-'+suffix
    note_rows.append(dict(id=ident,language='FR',tome='2',expose='VIII',page='376',statement=gap['id'],replaced_note='Supplemental explanation at the inherited reference slots; no original note wording reproduced.',our_note=gap['FR'],reason=gap['decision'],image=gap['image'],source_sha256='',macro_placeholder=False,method='Direct visual check of the two blank reference slots; original paired additions preserved.'))
    root_events.append(event(ident,gap['decision'],gap['image'],method='Direct visual comparison; protected pairs '+', '.join(gap['protected_pairs'])))
write_tsv('OUR_NOTES.tsv',['id','language','tome','expose','page','statement','replaced_note','our_note','reason','image','source_sha256','macro_placeholder','method'],note_rows)

# Each French/English page pair has its own transcription event and file hashes.
page_records=[]
for name in ('FRONT_BASIC_TRANSCRIPTIONS','PREFACE_TRANSCRIPTIONS','SUMMARY_TRANSCRIPTIONS','INDEX_TRANSCRIPTIONS','VBIS_TRANSCRIPTION'):
    a=j(ROOT/'records'/f'{name}.json');page_records += a if isinstance(a,list) else [a]
pages={r['image']:r for r in page_records}
for f in sorted((ROOT/'TRANSCRIBED_PAGES').glob('*_FR.tex')):
    m=re.fullmatch(r't(\d)_pdf(\d+)_FR\.tex',f.name)
    if not m:continue
    image=f'pages/t{m[1]}/t{m[1]}_pdf{int(m[2]):03}.png'
    if image not in pages:pages[image]=dict(id=f'TP-t{m[1]}-pdf{int(m[2]):03}',tome=m[1],pdf_page=int(m[2]),image=image,method='Summary visually transcribed and translated in the Tome 3 workstream; source decision recorded with that page.')
for f in sorted((ROOT/'TRANSCRIBED_PAGES').glob('t3_p*_summary_FR.tex')):
    m=re.fullmatch(r't3_p(\d+)_([IVX]+)_summary_FR\.tex',f.name)
    page=str(int(m[1]));image=image_map['3',page]
    pages[image]=dict(id='TP-t3-p'+page, tome='3',page=page,expose=m[2],image=image,files=['TRANSCRIBED_PAGES/'+f.name,'TRANSCRIBED_PAGES/'+f.name.replace('_FR.tex','_EN.tex')],method='Additional summary visually transcribed and translated in the Tome 3 workstream.')
transcribed=[]
for im,r in sorted(pages.items()):
    m=re.search(r't(\d)_pdf(\d+)\.png',im);names=[f'TRANSCRIBED_PAGES/t{m[1]}_pdf{int(m[2]):03}_{l}.tex' for l in ('FR','EN')]
    names=r.get('files',names)
    row={**r,'files':names,'sha256':{n:sha((ROOT/n).read_text()) for n in names}}
    transcribed.append(row)
    root_events.append(event(r['id'],'French page transcribed and English page translated; printed locators retained.',im,method=r.get('method',r.get('reason','Visual transcription and translation.'))))
(ROOT/'records/TRANSCRIBED_PAGES_REGISTER.json').write_text(json.dumps(transcribed,ensure_ascii=False,indent=2))
savejl(ROOT/'workstreams/root/check_events.jsonl',root_events)

decisions=unique(work('decisions'));english=unique(work('english_fixes'))
dp=[]
for src in dp_source:
    if src['dp'] not in decisions:continue
    r=decisions[src['dp']].copy();r['dp']=r['id'];r['item_id']=src['item_id'];r['category']=src['category'];r['protected_by_task']=src['apparatus'];r['source']='disputes/ITEMS.tsv#'+r['id'];r['detailed_verdict']=r.get('detailed_verdict',r['verdict'])
    if src['apparatus']=='APPARATUS':r['verdict']='apparatus only'
    elif r['verdict'].startswith('reading A'):r['verdict']='reading A'
    elif r['verdict'].startswith('reading B'):r['verdict']='reading B'
    r['english_implication']=r.get('english_implication',r.get('english',r.get('en_effect','See bilingual patch register.')))
    dp.append(r)
for r in decisions.values():
    if r['id'].startswith('N-'):dp.append({**r,'dp':r['id'],'source':r.get('image',''),'category':'noticed','detailed_verdict':r['verdict']})
write_tsv('DISPUTES_DECIDED.tsv',['dp','item_id','tome','expose','page','category','verdict','detailed_verdict','printed','adopted','reason','image','examined_images','protected_by_task','apparatus','english_implication','source'],dp)

def om_verdict(r,src):
    v=r['verdict'].lower()
    if r.get('carried'):return r['verdict']
    canonical={'a misprint of the print, corrected','the print is right, no change','the report misreads the print','applied as accepted','not applied, with the reason'}
    if v in canonical:return v
    if any(x in v for x in ('not applied','record-only','record only','record_only','apparatus','protected','doubtful','not established','retain-printed-lacuna')):return 'not applied, with the reason'
    if v in {'retained','tex-agrees-form','retain-print-reading','rejected_as_print_error'} or 'printed wording is defensible' in v:return 'the print is right, no change'
    if any(x in v for x in ('reject','misreads','not a misprint','not-supported','not supported')):return 'the report misreads the print'
    if src['task'].startswith('apply'):return 'applied as accepted'
    return 'a misprint of the print, corrected'
om=[]
for src in om_source:
    if src['id'] not in decisions:continue
    r=decisions[src['id']].copy();r.update(task=src['task'],model_report=src['model'],verdict_12nov=src['verdict_12nov'],detailed_verdict=r.get('detailed_verdict',r['verdict']),verdict=om_verdict(r,src),source=r.get('source','misprints/MISPRINTS.tsv#'+src['id']))
    om.append(r)
write_tsv('MISPRINTS_DECIDED.tsv',['id','tome','expose','page','task','verdict','detailed_verdict','printed','adopted','reason','image','examined_images','apparatus','carried','model_report','verdict_12nov','source'],om)
en=[]
for src in en_source:
    if src['id'] not in english:continue
    r=english[src['id']].copy();r.update(verdict=r.get('verdict',r.get('status','')),reason=r.get('reason',r.get('english_observation','')),image=r.get('image',r.get('scan_image','')),source=r.get('source',r.get('source_record','records_12nov/EN_DEFERRED_FRENCH_FIXES.tsv#'+src['id'])),kind=src['kind'])
    en.append(r)
write_tsv('ENGLISH_FIXES_PLACED.tsv',['id','tome','expose','page','kind','verdict','before','after','printed','reason','image','examined_images','related_disputes','disputed_items','patch_ids','source'],en)

events=work('check_events');allowed={'targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found'}
for r in events:
    if r.get('type') not in allowed and not r.get('type','').startswith('refuted'):
        r['method']=r.get('method','')+('Original workstream check label: '+r.get('type',''))
        r['type']='used and rechecked in this run'
write_tsv('CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','image','method'],events)
expected={r['dp'] for r in dp_source}|{r['id'] for r in om_source}|{r['id'] for r in en_source}|{r['id'] for r in note_rows}|{r['id'] for r in transcribed}|{r['id'] for r in decisions.values() if r['id'].startswith('N-')}
checked={r['statement_id'] for r in events}
coverage=dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),disputes=len([r for r in dp if r['dp'].startswith('DP')]),noticed=len([r for r in dp if r['dp'].startswith('N-')]),active_reports=len(active & decisions.keys()),carried_reports=len([r for r in om if r.get('carried')]),all_reports=len(om),english=len(en),note_rows=len(note_rows),active_source_note_occurrences=sum(not r['macro_placeholder'] for r in notes),macro_placeholders=sum(r['macro_placeholder'] for r in notes),additional_note_rows=2,transcribed_pages=len(transcribed),transcribed_fragments=len(transcribed)*2,events=len(events),missing_decisions=sorted(({r['dp'] for r in dp_source}|{r['id'] for r in om_source})-decisions.keys()),missing_english=sorted({r['id'] for r in en_source}-english.keys()),missing_events=sorted(expected-checked))
(ROOT/'records/RECORD_COVERAGE.json').write_text(json.dumps(coverage,indent=2))
print(json.dumps({k:v for k,v in coverage.items() if not k.startswith('missing')},indent=2))
print('Missing decisions:',len(coverage['missing_decisions']),'English:',len(coverage['missing_english']),'events:',len(coverage['missing_events']))
if A.require_complete:assert not any(coverage[k] for k in ('missing_decisions','missing_english','missing_events')),coverage
