"""Record and verify every source-to-final-master character difference.

The original before-text of any hunk intersecting excluded editorial material
is represented only by its SHA-256. The supplied source plus the recorded
after-text still reconstructs the final master exactly.
"""
from pathlib import Path
import argparse, bisect, csv, json, re, subprocess
from tex_tools import calls, sha, apply_spans
ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True);A=P.parse_args();SRC=A.source
csv.field_size_limit(100_000_000)
names={'FR':'SGA4_FR_master_annote','EN':'SGA4_EN_annotated_master'}
patches=[json.loads(line) for p in (ROOT/'workstreams').glob('*/patches.jsonl') for line in p.read_text().splitlines() if line.strip()]
notes=json.loads((ROOT/'records/NOTE_REPLACEMENTS.json').read_text())
audits=[]
for lang,name in names.items():
    old=(SRC/'masters'/(name+'.tex')).read_text();new=(ROOT/'masters'/(name+'.tex')).read_text()
    back=old.index(r'\backmatter');restricted=[(back,len(old))]
    for macro in ('nde','ndetext','acorriger'):
        restricted += [(c['start'],c['end']) for c in calls(old[:back],macro)]
    if lang=='FR':
        for m in re.finditer(r'\\SGApageno\{2\}\{138\}',old[:back]):
            start=old.rfind('Or pour toute flèche',max(0,m.start()-2000),m.start());end=old.find(r'\begin{enonce*}{LEMME 3.3.4.1}',m.start())
            restricted.append((start if start>=0 else m.start(),end))
        markers=[(m.start(),m.group(1)+':'+m.group(2)) for m in re.finditer(r'\\SGApageno\{([^}]+)\}\{([^}]+)\}',old[:back])]
    else:
        for c in calls(old[:back],'SGAvar',3):
            if c['args'][2]=='EN-V00001':restricted.append((c['start'],old.find(r'\begin{enonce*}{LEMMA 3.3.4.1}',c['end'])))
        markers=[(m.start(),m.group(1)+':'+m.group(2)+':'+m.group(3)) for m in re.finditer(r'\\SGApage\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}',old[:back])]
    positions=[p for p,_ in markers]
    a=old.splitlines(keepends=True);b=new.splitlines(keepends=True)
    ao=[0];bo=[0]
    for line in a:ao.append(ao[-1]+len(line))
    for line in b:bo.append(bo[-1]+len(line))
    rows=[];spans=[]
    cp=subprocess.run(['git','diff','--no-index','--unified=0','--no-color','--text','--no-ext-diff',str(SRC/'masters'/(name+'.tex')),str(ROOT/'masters'/(name+'.tex'))],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if cp.returncode not in (0,1):raise RuntimeError('Diff engine failed')
    headers=re.findall(rb'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',cp.stdout,re.M)
    for oi,oc,ni,nc in headers:
        oc=int(oc) if oc else 1;nc=int(nc) if nc else 1
        i1=int(oi)-(1 if oc else 0);i2=i1+oc;j1=int(ni)-(1 if nc else 0);j2=j1+nc
        start,end=ao[i1],ao[i2];after=''.join(b[j1:j2]);before=old[start:end]
        sensitive=any(start<q and end>p for p,q in restricted) or bool(re.search(r'(?:[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|/(?:workspace|tmp|home|mnt|usr)/)',before))
        ids={r['id'] for r in patches if r.get('language')==lang and (r['start']<end and r['end']>start or start<=r['start']<=end and r['start']==r['end'])}
        ids|={r['id'] for r in notes if r['language']==lang and start<r['end'] and end>r['start']}
        ids|=set(re.findall(r'\\SGA(?:Review|OwnNote)\{([^}]+)\}',after))
        if end>back:ids.add('RUN-apparatus-rebuild')
        if not ids:ids.add('RUN-008-full-difference-audit')
        index=bisect.bisect_right(positions,start)-1;page=markers[index][1] if index>=0 else 'front matter'
        ident=f'DIFF-{lang}-{len(rows)+1:05}'
        rows.append(dict(id=ident,page=page,place=f'Original characters {start}–{end}; final characters {bo[j1]}–{bo[j2]}',before='[Restricted or private source text omitted; SHA-256 '+sha(before)+']' if sensitive else before,after=after,source='; '.join(sorted(ids)),before_sha256=sha(before),after_sha256=sha(after),record_kind='complete source-to-final difference',source_start=start,source_end=end,target_start=bo[j1],target_end=bo[j2],sensitive_before=sensitive))
        spans.append(dict(start=start,end=end,old_sha256=sha(before),new=after,id=ident))
    rebuilt=apply_spans(old,spans);assert rebuilt==new
    path=ROOT/f'CHANGES_{lang}.tsv';logical=[r for r in csv.DictReader(path.open(),delimiter='\t') if not r['id'].startswith('DIFF-')]
    fields=['id','page','place','before','after','source','before_sha256','after_sha256','record_kind','source_start','source_end','target_start','target_end','sensitive_before']
    with path.open('w') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader()
        for r in logical:r['record_kind']='logical editorial operation';w.writerow(r)
        w.writerows(rows)
    audit=dict(language=lang,source_sha256=sha(old),master_sha256=sha(new),reconstructed_sha256=sha(rebuilt),source_characters=len(old),master_characters=len(new),logical_operations=len(logical),complete_diff_hunks=len(rows),restricted_before_hunks=sum(r['sensitive_before'] for r in rows),reconstruction_exact=True)
    audits.append(audit);print(json.dumps(audit))
(ROOT/'records/COMPLETE_DIFF_AUDIT.json').write_text(json.dumps(audits,indent=2))
