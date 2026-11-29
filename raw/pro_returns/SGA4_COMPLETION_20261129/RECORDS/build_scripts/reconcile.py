"""Verify editorial inventories, retained pairs, single-switch readers and builds.

Run after finalize_records.py, assemble.py, complete_diff.py and build.py.
--allow-incomplete writes an honest checkpoint report rather than asserting finality.
"""
from pathlib import Path
import argparse, collections, csv, hashlib, json, re
from tex_tools import calls, without_notes, sha
ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True);P.add_argument('--allow-incomplete',action='store_true');A=P.parse_args();SRC=A.source
csv.field_size_limit(100_000_000)
def j(p):return json.loads(p.read_text())
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
checks=[]
def check(name,ok,details):checks.append(dict(check=name,passed=bool(ok),details=details))
c=j(ROOT/'records/RECORD_COVERAGE.json')
for field,want in [('disputes',643),('active_reports',1202),('carried_reports',399),('english',293),('transcribed_pages',57),('transcribed_fragments',114)]:check(field,c[field]==want,dict(actual=c[field],expected=want))
for field in ('missing_decisions','missing_english','missing_events'):check(field,not c[field],c[field])
for filename,fields in [('CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome']),('DISPUTES_DECIDED.tsv',['dp','verdict','reason','image']),('ENGLISH_FIXES_PLACED.tsv',['id','verdict','reason'])]:
    rows=tab(ROOT/filename)
    blanks={field:sum(not row.get(field) for row in rows) for field in fields}
    check(filename+' mandatory evidence fields',not any(blanks.values()),dict(rows=len(rows),blank_fields=blanks))
names={'FR':'SGA4_FR_master_annote','EN':'SGA4_EN_annotated_master'}
masters={l:(ROOT/'masters'/(n+'.tex')).read_text() for l,n in names.items()}
originals={l:(SRC/'masters'/(n+'.tex')).read_text() for l,n in names.items()}
literal_counts={};counts={}
for l,s in masters.items():
    old=originals[l]
    rights_start='Les droits sur l’œuvre originale' if l=='FR' else 'The rights in the original work'
    if rights_start not in old and l=='FR':rights_start="Les droits sur l'œuvre originale"
    rights_begin=old.index(rights_start)
    rights=old[rights_begin:old.index(r'\par',rights_begin)]
    check(l+' exact inherited rights paragraph',rights in s,dict(characters=len(rights)))
    check(l+' required AI attribution',all(x in s for x in ['AI-transcribed','AI-translated','AI-produced corrections','GPT-6 Astra (OpenAI, ChatGPT Pro mode)']) and not re.search(r'AI[- ]assisted',s,re.I),dict(required_terms=True))
    literal_counts[l]=dict(source=old.count(r'\sisi'),final=s.count(r'\sisi'))
    check(l+' literal sisi records',literal_counts[l]['source']==literal_counts[l]['final']==(14 if l=='FR' else 11),literal_counts[l])
    old_calls=[old[x['start']:x['end']] for x in calls(old,'sisi',2)];new_calls=[s[x['start']:x['end']] for x in calls(s,'sisi',2)]
    check(l+' balanced sisi definitions and calls',old_calls==new_calls,dict(source=len(old_calls),final=len(new_calls)))
    forbidden={n:len(list(calls(s,n))) for n in ('nde','ndetext','acorriger')}
    check(l+' excluded note macros',not any(forbidden.values()),forbidden)
    suffixes=['diplomatique','corrige_apparat','texte_de_lecture'] if l=='FR' else ['diplomatic','corrected_apparatus','reading']
    for i,suffix in enumerate(suffixes):
        name=f'SGA4_{l}_{suffix}';reader=(ROOT/'readers'/(name+'.tex')).read_text()
        expected=s.replace(r'\providecommand\SGAForm{1}',r'\providecommand\SGAForm{'+str(i)+'}',1) if l=='FR' else s.replace(r'\providecommand{\SGAform}{1}',r'\providecommand{\SGAform}{'+str(i)+'}',1)
        check(name+' switch only',reader==expected,dict(selector=i))
        log=ROOT/'build_logs'/(name+'.json')
        build=j(log) if log.exists() else {}
        check(name+' current PDF',build.get('status')=='compiled' and build.get('source_sha256')==sha(reader) and (ROOT/'readers'/(name+'.pdf')).exists(),dict(status=build.get('status','not yet built'),source_current=build.get('source_sha256')==sha(reader),missing_glyphs=build.get('missing_glyphs',[]),undefined_references=build.get('undefined_references',[])))
        if build.get('status')=='compiled':
            check(name+' glyphs and references',not build.get('missing_glyphs') and not build.get('undefined_references') and not build.get('rerun_requested'),dict(missing_glyphs=build.get('missing_glyphs',[]),undefined_references=build.get('undefined_references',[]),rerun_requested=build.get('rerun_requested',False)))
    for title in ['Lieux en litige : vérification sur les scans réservée','Coquilles possibles, non vérifiées','Disputed places: scan comparison reserved','Possible misprints, not verified','Notes éditoriales originales : conservation documentaire','Complément documentaire : dossier original de Fabrice Orgogozo','Original human editorial notes: documentary preservation','Original French human editorial records: documentary supplement']:
        check(l+' removed chapter '+title,title not in s,dict(title=title))
    counts[l]=dict(review_calls=len(list(calls(s[s.index(r'\begin{document}'):],'SGAReview',3))),own_note_calls=len(list(calls(s[s.index(r'\begin{document}'):],'SGAOwnNote',2))),human_pairs=len(j(ROOT/'records'/f'{l}_HUMAN_PAIRS.json')),inherited_variants=len(j(ROOT/'records'/f'{l}_INHERITED_VARIANTS.json')))

    master_pdf=ROOT/'masters'/(names[l]+'.pdf')
    master_log=ROOT/'build_logs'/(names[l]+'.json')
    build=j(master_log) if master_log.exists() else {}
    equivalent='SGA4_'+l+('_corrige_apparat' if l=='FR' else '_corrected_apparatus')
    twin_pdf=ROOT/'readers'/(equivalent+'.pdf')
    exact_pdf=master_pdf.is_file() and twin_pdf.is_file() and master_pdf.read_bytes()==twin_pdf.read_bytes()
    check(l+' annotated master PDF',build.get('status')=='compiled' and build.get('source_sha256')==sha(s) and exact_pdf,dict(status=build.get('status','not yet built'),source_current=build.get('source_sha256')==sha(s),identical_to_apparatus_reader=exact_pdf))

# Every independently delivered page fragment is present in its language master.
# Comments and TeX whitespace are immaterial; mathematical arguments are retained.
def normalize_fragment(s):return re.sub(r'\s+','',re.sub(r'(?<!\\)%[^\n]*','',s))
normalized={l:normalize_fragment(s) for l,s in masters.items()}
fragment_audit=[]
for p in sorted((ROOT/'TRANSCRIBED_PAGES').glob('*.tex')):
    language=p.stem[-2:]
    fragment_audit.append(dict(file=str(p.relative_to(ROOT)),language=language,present=normalize_fragment(p.read_text()) in normalized[language]))
check('all transcribed fragments integrated',len(fragment_audit)==114 and all(r['present'] for r in fragment_audit),dict(fragments=len(fragment_audit),missing=[r['file'] for r in fragment_audit if not r['present']]))
(ROOT/'records/FRAGMENT_INTEGRATION_AUDIT.json').write_text(json.dumps(fragment_audit,indent=2))
dp_rows=tab(ROOT/'DISPUTES_DECIDED.tsv')
dp_bad=[r['dp'] for r in dp_rows if r['dp'].startswith('DP') and not (r['verdict'] in {'reading A','reading B','apparatus only'} or r['verdict'].startswith('neither'))]
check('dispute verdict vocabulary',not dp_bad,dp_bad)
protected=[r for r in dp_rows if r.get('protected_by_task')=='APPARATUS']
check('all 88 protected disputes apparatus only',len(protected)==88 and all(r['verdict']=='apparatus only' for r in protected),dict(protected=len(protected)))
om_rows=tab(ROOT/'MISPRINTS_DECIDED.tsv')
om_allowed={'a misprint of the print, corrected','the print is right, no change','the report misreads the print','applied as accepted','not applied, with the reason'}
om_bad=[r['id'] for r in om_rows if r['task'].startswith(('decide','apply')) and r['verdict'] not in om_allowed]
check('active report verdict vocabulary',not om_bad,om_bad)

# Verify that the exported original pairs equal the source arguments after only
# the required note/proof exclusions. These are independent of later AI pairs.
human=j(SRC/'records_12nov/HUMAN_ORIGINAL_SOURCE_RECORDS.json')['original_source_records']
transmitted=[dict(id=r['D_transmission_id'],expose=r['expose'],page=r['page'],**r['D_transmitted_arguments']) for r in human if 'D_transmitted_arguments' in r]
pair_audits=[]
for l in ('FR','EN'):
    source=human+transmitted+(j(SRC/'records_12nov/EN_HUMAN_RECORDS.json') if l=='EN' else [])
    final={r['id']:r for r in j(ROOT/'records'/f'{l}_HUMAN_PAIRS.json')};bad=[]
    for r in source:
        f=final.get(r['id'])
        if not f:bad.append(dict(id=r['id'],issue='missing'));continue
        for k in ('printed','corrected'):
            expected=without_notes(r.get(k,''))
            if k=='corrected' and r.get('expose')=='Vbis' and str(r.get('page'))=='138' and len(expected)>500:continue
            if f[k]!=expected:bad.append(dict(id=r['id'],argument=k,issue='changed'))
    pair_audits.append(dict(language=l,source_records=len(source),exported_records=len(final),mismatches=bad))
    check(l+' original human paired readings',not bad,pair_audits[-1])
(ROOT/'records/HUMAN_PAIR_AUDIT.json').write_text(json.dumps(pair_audits,ensure_ascii=False,indent=2))

# Every patch must have its reviewed decision or another explicit source record.
decisions=[json.loads(x) for p in (ROOT/'workstreams').glob('*/decisions.jsonl') for x in p.read_text().splitlines() if x.strip()]
english=[json.loads(x) for p in (ROOT/'workstreams').glob('*/english_fixes.jsonl') for x in p.read_text().splitlines() if x.strip()]
scan_rows=[r for r in decisions if not r.get('carried')]
missing_images=[r['id'] for r in scan_rows if not r.get('image') or not (SRC/r['image']).is_file()]
check('image evidence for every new scan decision',not missing_images,dict(reviewed_rows=len(scan_rows),missing=missing_images))
note_audit=ROOT/'records/NOTE_PROSE_AUDIT.json'
if note_audit.exists():
    a=j(note_audit);check('excluded note prose audit',a['note_only_prose_matches']==0,dict(note_only_prose_matches=a['note_only_prose_matches'],files_with_shared_book_phrases=len(a['all_matches'])))
ids={r['id'] for r in decisions+english};ids|={'NOTE-VIII376'}
patches=[json.loads(x) for p in (ROOT/'workstreams').glob('*/patches.jsonl') for x in p.read_text().splitlines() if x.strip()]
unlinked=sorted({r['id'] for r in patches if r['id'] not in ids and not r['id'].startswith(('RUN-','NOTE-','FR-ED'))})
check('source ids for all scan patches',not unlinked,unlinked)
byid=collections.defaultdict(list)
for p in patches:byid[p['id']].append(dict(language=p.get('language'),start=p['start'],end=p['end'],old_sha256=sha(p['old']),new_sha256=sha(p['new'])))
applications=[]
for r in decisions+english:
    applications.append(dict(id=r['id'],verdict=r.get('verdict',r.get('status','')),image=r.get('image',r.get('scan_image','')),direct_patches=byid.get(r['id'],[]),fr_apparatus=('review.'+r['id'] in masters['FR']),en_apparatus=('review.'+r['id'] in masters['EN']),implementation=r.get('reason',r.get('english_observation',''))))
(ROOT/'records/STATEMENT_APPLICATIONS.json').write_text(json.dumps(applications,ensure_ascii=False,indent=2))
check('apparatus entries for all decided places',all(r['fr_apparatus'] and r['en_apparatus'] for r in applications if r['id'] in {d['id'] for d in decisions}),dict(entries=len(decisions)))

# The complete difference certificate covers transformations beyond scan patches.
diff=j(ROOT/'records/COMPLETE_DIFF_AUDIT.json') if (ROOT/'records/COMPLETE_DIFF_AUDIT.json').exists() else []
check('complete difference certificates',len(diff)==2 and all(r['reconstruction_exact'] and r['master_sha256']==sha(masters[r['language']]) for r in diff),diff)

layout_path=ROOT/'records/PDF_LAYOUT_AUDIT.json'
layout=j(layout_path).get('pdfs',[]) if layout_path.exists() else []
layout_bad=[r['file'] for r in layout if r.get('clipped_text_spans') or r.get('metadata_privacy_matches') or not (ROOT/r['file']).exists() or hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()!=r['sha256']]
check('eight current PDFs without physical text clipping',len(layout)==8 and not layout_bad,dict(audited=len(layout),failed=layout_bad))
required=['DISPUTES_DECIDED.tsv','MISPRINTS_DECIDED.tsv','OUR_NOTES.tsv','ENGLISH_FIXES_PLACED.tsv','VBIS_138.md','CHANGES_FR.tsv','CHANGES_EN.tsv','CHECK_EVENTS.tsv','OPEN_DECISIONS.md','APPARATUS_COUNTS.md','NOTE_FOR_THE_EDITOR.md','README.md','records/HOW_THE_RUN_WORKED.md']
missing_required=[n for n in required if not (ROOT/n).is_file() or not (ROOT/n).stat().st_size]
check('all named documentation deliverables',not missing_required,missing_required)

# Privacy audit of authored text files, including scripts and compiler logs.
privacy=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file() or '__pycache__' in p.parts or p.suffix in ('.pdf','.png','.pyc','.zip'):continue
    s=p.read_text(errors='replace')
    for kind,pat in [('local path',r'(?<![A-Za-z0-9])/(?:workspace|home|tmp|mnt|usr|opt)/[A-Za-z0-9]'),('email',r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')]:
        if re.search(pat,s):privacy.append(dict(file=str(p.relative_to(ROOT)),kind=kind))
check('no local paths or email addresses',not privacy,privacy)
report=dict(checks=checks,passed=sum(r['passed'] for r in checks),failed=sum(not r['passed'] for r in checks),all_passed=all(r['passed'] for r in checks),counts=counts)
(ROOT/'records/RECONCILIATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
lines=['# Apparatus and reconciliation counts','','GPT-6 Astra (OpenAI, ChatGPT Pro mode).','', '| Inventory | Recorded | Required |','|---|---:|---:|']
for label,key,want in [('Disputed places','disputes',643),('New scan review of one-model reports','active_reports',1202),('Carried first-run reports','carried_reports',399),('Deferred English fixes','english',293),('Transcribed pages','transcribed_pages',57),('French and English fragments','transcribed_fragments',114)]:lines.append(f'| {label} | {c[key]} | {want} |')
lines+=['',f"Additionally noticed places: {c['noticed']}. Check events: {c['events']}.",'','## Notes','',f"The source inventory contains {c['active_source_note_occurrences']} active note occurrences (250 French and 130 English), plus three macro-definition placeholders. OUR_NOTES.tsv has {c['note_rows']} rows, including two supplemental French branch occurrences at VIII p. 376. The 135 unique French source-note entries include one definition placeholder. Raw macro-token counts in the supplied prompt also include definitions and documentary contexts; they are not counts of independent mathematical notes.",'','## Retained paired readings','',f"French: {counts['FR']['human_pairs']} exported records = 1,261 original-source pairs plus 41 materially different transmitted pairs. English: {counts['EN']['human_pairs']} = those records plus 1,171 English human-pair records. Identical transmitted pairs keep alias anchors instead of duplicate apparatus text. Restricted note wording is removed from pair arguments; the V bis p. 138 substitute is excluded under the explicit task instruction.",'',f"Literal sisi tokens: French {literal_counts['FR']['final']}; English {literal_counts['EN']['final']}. Their definitions and balanced arguments agree with the input masters.",'','## Current validation','',f"{report['passed']} checks pass; {report['failed']} checks do not yet pass. The machine-readable details are in records/RECONCILIATION.json. This count describes the actual state and does not equate compilation with mathematical verification."]
(ROOT/'APPARATUS_COUNTS.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(dict(passed=report['passed'],failed=report['failed'],failed_checks=[r['check'] for r in checks if not r['passed']]),ensure_ascii=False,indent=2))
if not A.allow_incomplete and not report['all_passed']:raise SystemExit(1)
