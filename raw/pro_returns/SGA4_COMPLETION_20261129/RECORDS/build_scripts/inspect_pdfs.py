"""Inspect every final PDF for clipping, metadata privacy and review locations.

This geometric check supplements visual inspection and successful compilation;
it does not claim to check proofs or replace the recorded scan comparisons.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, re
import fitz

ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser()
P.add_argument('--render',type=Path,help='Private directory for selected page PNGs')
A=P.parse_args()
patterns={
    'Vbis_printed_proof':r'2:138',
    'VI_formula_1_28':r'2:193',
    'XVII_diagram_278':r'3:278',
    'tome_1_index':r'1:52[3-8]',
    'tome_2_index':r'2:41[3-8]',
    'tome_3_index':r'3:63[9]|3:640',
    'decision_apparatus':r'DP0001',
    'own_note_credit':r'after a note by F\. Orgogozo',
}
report=[]
for p in sorted(list((ROOT/'readers').glob('*.pdf'))+list((ROOT/'masters').glob('*.pdf'))):
    doc=fitz.open(p)
    row=dict(file=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),pages=len(doc),clipped_text_spans=[],metadata_privacy_matches=[],locations={},very_sparse_pages=[])
    metadata=json.dumps(doc.metadata,ensure_ascii=False)
    for kind,pattern in [('local path',r'(?<![A-Za-z0-9])/(?:workspace|home|tmp|mnt|usr|opt)/[A-Za-z0-9]'),('email',r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')]:
        if re.search(pattern,metadata):row['metadata_privacy_matches'].append(kind)
    for i,page in enumerate(doc):
        text=page.get_text()
        if len(text.strip())<180:row['very_sparse_pages'].append(dict(page=i+1,characters=len(text.strip())))
        for label,pattern in patterns.items():
            if re.search(pattern,text):row['locations'].setdefault(label,[]).append(i+1)
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    if not span['text'].strip():continue
                    x0,y0,x1,y1=span['bbox']
                    if x0 < -0.5 or y0 < -0.5 or x1 > page.rect.width+0.5 or y1 > page.rect.height+0.5:
                        row['clipped_text_spans'].append(dict(page=i+1,text=span['text'],bbox=span['bbox']))
    if A.render and p.parent.name=='readers':
        A.render.mkdir(parents=True,exist_ok=True)
        selected={1,2,3,len(doc)}
        for key in ('Vbis_printed_proof','VI_formula_1_28','XVII_diagram_278','tome_1_index','tome_2_index','tome_3_index','decision_apparatus'):
            values=row['locations'].get(key,[])
            if values:selected.add(values[0])
            if values and key=='Vbis_printed_proof':selected.add(min(values[0]+1,len(doc)))
        for n in sorted(selected):doc[n-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(A.render/(p.stem+'_'+str(n)+'.png'))
    report.append(row)
    print(json.dumps(dict(file=row['file'],pages=row['pages'],clipped_spans=len(row['clipped_text_spans']),metadata_privacy_matches=row['metadata_privacy_matches'])),flush=True)
out=dict(date=datetime.datetime.now(datetime.timezone.utc).isoformat(),method='PyMuPDF text-span bounding boxes against physical page bounds, PDF metadata privacy scan, and exact output hashes. Selected pages separately rendered for actual visual inspection.',pdfs=report)
(ROOT/'records/PDF_LAYOUT_AUDIT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
raise SystemExit(0 if len(report)==8 and all(not r['clipped_text_spans'] and not r['metadata_privacy_matches'] for r in report) else 1)
