"""Detect long prose matches to excluded note arguments without exporting them.

Common phrases already present in the underlying book text are distinguished
from note-only prose. No matched phrase is written into the delivered report.
"""
from pathlib import Path
import argparse, collections, json, re
from tex_tools import calls, apply_spans, sha
ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True);A=P.parse_args();SRC=A.source
def words(s):
    s=s.replace(r'\textbackslash{}',chr(92)).replace(r'\allowbreak{}','').replace(r'\allowbreak','').replace(r'\{','{').replace(r'\}','}')
    s=re.sub(r'\\[A-Za-z]+',' ',s)
    return re.findall(r'[a-zà-ÿ]{2,}',s.lower())
def grams(w):return (tuple(w[i:i+12]) for i in range(len(w)-11))
source_notes={};book=set()
for lang,name in [('FR','SGA4_FR_master_annote'),('EN','SGA4_EN_annotated_master')]:
    s=(SRC/'masters'/(name+'.tex')).read_text();s=s[:s.index(r'\backmatter')]
    removals=[]
    for macro in ('nde','ndetext','acorriger'):
        for c in calls(s,macro):
            body=c['args'][0]
            if body.strip()=='#1':continue
            removals.append(dict(start=c['start'],end=c['end'],new=''))
            ident=lang+'-'+sha(body)
            for g in grams(words(body)):source_notes.setdefault(g,set()).add(ident)
    outer=[]
    for c in sorted(removals,key=lambda r:(r['start'],-r['end'])):
        if not outer or c['start']>=outer[-1]['end']:outer.append(c)
    book.update(grams(words(apply_spans(s,outer))))
results=[];unresolved=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file() or p.suffix not in ('.tex','.json','.jsonl','.tsv','.md','.py') or '__pycache__' in p.parts:continue
    matches=collections.Counter(g for g in grams(words(p.read_text())) if g in source_notes)
    if not matches:continue
    row=dict(file=str(p.relative_to(ROOT)),windows=[])
    for g,n in matches.items():
        shared=g in book
        detail=dict(window_sha256=sha(' '.join(g)),source_note_hashes=sorted(source_notes[g]),occurrences=n,also_in_underlying_book=shared)
        row['windows'].append(detail)
        if not shared:unresolved.append(dict(file=row['file'],**detail))
    results.append(row)
report=dict(method='Twelve consecutive normalized prose words, excluding TeX command names; note sources identified only by SHA-256. Matches independently present in the underlying book are reported separately.',note_only_prose_matches=len(unresolved),unresolved=unresolved,all_matches=results)
(ROOT/'records/NOTE_PROSE_AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(dict(files_with_shared_phrases=len(results),note_only_prose_matches=len(unresolved))))
if unresolved:raise SystemExit(1)
