"""Assemble the two complete, single-switch masters from the supplied sources.

Usage: python build_scripts/assemble.py --source SOURCE_DIRECTORY
All source readings are input data; omitted editorial note prose is never exported.
"""
from pathlib import Path
import argparse, csv, json, re, hashlib, datetime
from tex_tools import calls, group, apply_spans, sha, text_tex, code_tex, without_notes

ROOT=Path(__file__).resolve().parents[1]
P=argparse.ArgumentParser();P.add_argument('--source',type=Path,required=True)
ARGS=P.parse_args();SRC=ARGS.source
NAMES={'FR':'SGA4_FR_master_annote','EN':'SGA4_EN_annotated_master'}
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
CHANGES={'FR':[],'EN':[]};AUDIT=[]

def readj(p):return json.loads(p.read_text())
def readjl(p):return [json.loads(s) for s in p.read_text().splitlines() if s.strip()] if p.exists() else []
def loadwork(name):return sum((readjl(p) for p in sorted((ROOT/'workstreams').glob('*/'+name+'.jsonl'))),[])
def record(l,ident,old,new,page='',place='',sensitive=False):
    CHANGES[l].append(dict(id=ident,page=str(page),place=place,before=('[removed restricted editorial material; SHA-256 '+sha(old)+']') if sensitive else without_notes(old),after=without_notes(new),source=ident,before_sha256=sha(old),after_sha256=sha(new)))

def replace(l,s,start,end,new,ident,page='',place='',sensitive=False):
    record(l,ident,s[start:end],new,page,place,sensitive)
    return s[:start]+new+s[end:]

def drop_definitions(s):
    spans=[]
    pat=r'(?:\\long\s*)?\\def\\(?:nde|ndemark|ndetext|acorriger)\b[^\{\n]*'
    for m in re.finditer(pat,s):
        try:a,e=group(s,m.end());spans.append(dict(start=m.start(),end=e,new=''))
        except ValueError:pass
    for m in re.finditer(r'\\(?:newcommand|renewcommand|providecommand)\{\\(?:nde|ndemark|ndetext|acorriger)\}(?:\[[^\]]*\])?',s):
        try:a,e=group(s,m.end());spans.append(dict(start=m.start(),end=e,new=''))
        except ValueError:pass
    chosen=[]
    for c in sorted(spans,key=lambda x:(x['start'],-x['end'])):
        if not chosen or c['start']>=chosen[-1]['end']:chosen.append(c)
    return apply_spans(s,chosen)

def notes(l,s):
    replacements=[r for r in readj(ROOT/'records/NOTE_REPLACEMENTS.json') if r['language']==l and not r['macro_placeholder']]
    keyed={r['source_sha256']:r for r in replacements}
    start=s.index(r'\begin{document}');pre=s[:start];body=s[start:]
    spans=[]
    for macro in ('nde','ndetext','acorriger'):
        for c in calls(body,macro):
            value=c['args'][0];h=sha(value)
            if value.strip()=='#1':continue
            if h not in keyed:raise ValueError(('unmapped editorial note',l,h,body[c['start']-40:c['start']]))
            r=keyed[h];v=r['replacement'];anchors=''.join(re.findall(r'\\(?:label|etiquette(?:\[[^\]]*\])?)\{[^}]*\}',value))
            if v in ('none','@VBIS138'):new=anchors
            elif r['expose']=='IV' and str(r['page'])=='465':new=r'\emph{['+v+']}'
            else:new=r'\SGAOwnNote{'+r['own_id']+'}{'+v+anchors+'}'
            spans.append({**c,'new':new,'id':r['id']})
            record(l,r['id'],body[c['start']:c['end']],new,r['page'],r['expose']+'; '+macro,True)
    chosen=[]
    for c in sorted(spans,key=lambda x:(x['start'],-x['end'])):
        if not chosen or c['start']>=chosen[-1]['end']:chosen.append(c)
    body=apply_spans(body,chosen)
    if l=='EN':body=apply_spans(body,[{**c,'new':c['args'][0]} for c in calls(body,'SGAArchiveOnly')])
    body=re.sub(r'\\ndemark\b','',body)
    body=re.sub(r'\\addtocounter\{cnote\}\{[^}]*\}','',body)
    s=drop_definitions(pre+body)
    # Editorial-reference anchors survive when a mathematical cross-reference uses them.
    s=re.sub(r'\\providecommand\{\\nderef\}\[1\]\{[^\n]*\}',r'\\providecommand{\\nderef}[1]{\\ref{#1}}',s)
    return s

def vbis(l,s):
    f=(ROOT/'TRANSCRIBED_PAGES'/('t2_pdf143_'+l+'.tex')).read_text()
    if l=='FR':
        lead="Or pour toute flèche $\\iota:i\\to j$ de $\\Delta^+_{n+1[p]}$, on a un diagramme commutatif à lignes exactes :\n"
        # First replace the later branch, so earlier offsets stay valid.
        for marker in reversed(list(re.finditer(r'\\SGApageno\{2\}\{138\}',s))):
            p=marker.start();end=s.find(r'\begin{enonce*}{LEMME 3.3.4.1}',p)
            if end<0:raise ValueError('V bis lemma boundary')
            begin=s.rfind('Or pour toute flèche',max(0,p-2000),p)
            if begin<0:begin=p
            s=replace(l,s,begin,end,lead+f+'\n','FR-ED91-Vbis138',138,'Vbis Lemma 3.3.3.3 to Proposition 3.3.4',True)
    else:
        targets=[c for c in calls(s,'SGAvar',3) if c['args'][2]=='EN-V00001']
        if len(targets)!=1:raise ValueError(('V bis English variant',len(targets)))
        c=targets[0];end=s.find(r'\begin{enonce*}{LEMMA 3.3.4.1}',c['end'])
        if end<0:raise ValueError('English V bis lemma boundary')
        lead="Now, for every arrow $\\iota:i\\to j$ of $\\Delta^+_{n+1[p]}$, we have a commutative diagram with exact rows:\n"
        s=replace(l,s,c['start'],end,lead+f+'\n','FR-ED91-Vbis138',138,'Vbis Lemma 3.3.3.3 to Proposition 3.3.4',True)
    return s

def front(l,s):
    a=s.index(r'\frontmatter'); b=s.index(r'\mainmatter')
    old=s[a:b]
    # Keep every inherited credit and the rights paragraph, replacing obsolete claims.
    credits=old
    credits=credits.replace('12 novembre 2026','29 novembre 2026',1).replace('12 November 2026','29 November 2026',1)
    credits=credits.replace('La présente construction est due à GPT-6 Astra (OpenAI, ChatGPT Pro mode), le 12 novembre 2026.', 'La présente construction est due à GPT-6 Astra (OpenAI, ChatGPT Pro mode), le 29 novembre 2026.')
    credits=credits.replace('This construction is by GPT-6 Astra (OpenAI, ChatGPT Pro mode), 12 November 2026.', 'This construction is by GPT-6 Astra (OpenAI, ChatGPT Pro mode), 29 November 2026.')
    credits=credits.replace('This build is credited to GPT-6 Astra (OpenAI, ChatGPT Pro mode), 12 November 2026.', 'This build is credited to GPT-6 Astra (OpenAI, ChatGPT Pro mode), 29 November 2026.')
    # Keep the complete credits and rights together; avoid a lone CC0 URL page.
    credits=credits.replace(r'\begingroup\small',r'\begingroup\small\setlength{\medskipamount}{3pt plus 1pt minus 1pt}',1)
    if l=='FR':
        credits=credits.replace('Ses corrections consignées par la commande sisi et ses notes N.D.E. sont un travail éditorial humain et lui restent attribuées.',"Ses paires de lectures et ses ajouts éditoriaux restent crédités à son édition. Ses notes éditoriales ne sont pas reproduites. Les notes marquées « (after a note by F. Orgogozo) » reformulent ses observations dans nos propres termes.")
        credits=credits.replace('Le contrôle des scans du 11 novembre 2026 a été effectué par Claude Opus 5.5 et GPT-6.1 Sol.','Le contrôle des scans du 11 novembre 2026 a été effectué par Claude Opus 5.5, effort high, et GPT-6.1 Sol, reasoning effort max. Le premier assemblage est dû à GPT-6 Astra, le 12 novembre 2026; la présente vérification est due à GPT-6 Astra (OpenAI, ChatGPT Pro mode), le 29 novembre 2026.')
        p=credits.index(r'\chapter*{Préface des lecteurs}')
        credits=credits[:p]+r'''\chapter*{Préface des lecteurs}
Les numéros marginaux donnent le tome et le folio de l'édition imprimée de 1972--1973. Les trois formes proviennent du même maître annoté : SGAForm vaut 0 pour la forme diplomatique, 1 pour le texte corrigé avec apparat et 2 pour le texte de lecture.
Les lieux signalés ont été comparés aux images fournies. La forme diplomatique conserve les lectures imprimées; les corrections motivées sont portées dans les deux autres formes. Les références et les paires de lectures de l'édition Orgogozo restent attribuées à cette édition. Ses notes éditoriales ne sont reproduites dans aucune forme. Nos propres notes, y compris dans le texte de lecture, sont des notes de bas de page; celles qui reprennent une observation de cet éditeur portent la mention « (after a note by F. Orgogozo) ».
Les pages liminaires, sommaires et index ont été AI-transcribed et, pour la version anglaise, AI-translated. Leurs renvois conservent la pagination originale. Le passage de V bis, p. 138, reproduit la démonstration imprimée dans les trois formes; une note distincte précise la lacune. L'apparat indique la source de chaque décision et signale explicitement les lectures douteuses.
\tableofcontents
'''
    else:
        credits=credits.replace('His recorded sisi corrections and N.D.E. notes are human editorial work and retain that attribution.',"His paired readings and editorial additions retain their attribution. His editorial notes are not reproduced. Notes marked \"(after a note by F. Orgogozo)\" restate his observations in our own words.")
        credits=credits.replace('Claude Opus 5.5 and GPT-6.1 Sol performed the scan check of 11 November 2026.','Claude Opus 5.5, effort high, and GPT-6.1 Sol, reasoning effort max, performed the scan check of 11 November 2026. GPT-6 Astra assembled the first readers on 12 November 2026; GPT-6 Astra (OpenAI, ChatGPT Pro mode) performed the present verification on 29 November 2026.')
        p=credits.index(r'\chapter*{About the three forms}')
        credits=credits[:p]+r'''\chapter*{About the three forms}
The marginal numbers identify the tome and printed folio of the 1972--1973 edition. All three forms are generated from this annotated master: SGAform is 0 for the diplomatic form, 1 for the corrected form with apparatus, and 2 for the reading text.
The reported places have been compared with the supplied images. The diplomatic form retains the printed readings; justified corrections appear in both corrected forms. Orgogozo's editorial references and paired readings retain their attribution. His editorial notes are not reproduced in any form. Our own notes appear as footnotes, including in the reading text; those based on his observations end with ``(after a note by F. Orgogozo)''.
The original front matter, summaries and indexes are AI-transcribed and AI-translated; their references retain the original pagination. V bis, p. 138 reproduces the printed argument in every form, with a separate note identifying the gap. The apparatus identifies the source of each decision and expressly marks doubtful readings.
\tableofcontents
'''
    f='\n'.join((ROOT/'TRANSCRIBED_PAGES'/f't1_pdf{i:03}_{l}.tex').read_text() for i in range(1,20))
    s=replace(l,s,a,b,credits+'\n'+f+'\n','FR-ED94-frontmatter', 'I–XIX','Original tome 1 front matter and new edition preface',True)
    return s

def insert_pages(l,s):
    # Summary fragments replace the inherited heading, keeping all labels and counters.
    summaries={'V':(2,[6]),'Vbis':(2,[88]),'VI':(2,[168,169]),'VII':(2,[346]),'VIII':(2,[371]),'XVI':(3,[211]),'XVII':(3,[255,256])}
    exfile={'V':'05','Vbis':'05bis','VI':'06','VII':'07','VIII':'08','IX':'09','XVI':'16','XVII':'17'}
    for ex,(t,ps) in summaries.items():
        if l=='FR':
            a=s.index('% BEGIN EXPOSE '+ex+'\n');n=s.find('% BEGIN EXPOSE ',a+1);b=n if n>=0 else len(s)
        else:
            marker='/'+exfile[ex]+'/'+exfile[ex]+'_English.tex'
            a=s.index(marker);b=s.find('% END INCLUDED',a)
            # The first END INCLUDED closes a fragment; both headings precede it.
        chunk=s[a:b];spans=[]
        for c in re.finditer(r'\\chapter(?:\[[^\]]*\])?\{',chunk):
            title,e=group(chunk,c.end()-1);cc=chunk.find(r'\begin{center}',e);ce=chunk.find(r'\end{center}',cc)+len(r'\end{center}')
            if cc<0 or ce<0:raise ValueError(('summary heading',l,ex))
            labels=chunk[e:cc]
            f='\n'.join((ROOT/'TRANSCRIBED_PAGES'/f't{t}_pdf{p:03}_{l}.tex').read_text() for p in ps)
            spans.append(dict(start=c.start(),end=ce,new=f+labels,id='FR-ED94-summary-'+ex))
            record(l,'FR-ED94-summary-'+ex,chunk[c.start():ce],f+labels,','.join(map(str,ps)),ex)
        if len(spans)!=(2 if l=='FR' else 1):raise ValueError(('summary headings count',l,ex,len(spans)))
        s=s[:a]+apply_spans(chunk,spans)+s[b:]
    # Index and succeeding tome front matter sit between exposés, outside FR branches.
    for ex,t,indexpages,frontpages in [('V',1,range(536,542),range(1,6)),('IX',2,range(418,424),range(1,6))]:
        if l=='FR':
            a=s.index('% BEGIN EXPOSE '+ex+'\n');a=s.rfind(r'\cleardoublepage',0,a)
        else:
            a=s.index('/'+exfile[ex]+'/'+exfile[ex]+'_English.tex');a=s.rfind(r'\makeatletter',0,a)
        f='\n'.join((ROOT/'TRANSCRIBED_PAGES'/f't{t}_pdf{p:03}_{l}.tex').read_text() for p in indexpages)
        f+='\n'+'\n'.join((ROOT/'TRANSCRIBED_PAGES'/f't{t+1}_pdf{p:03}_{l}.tex').read_text() for p in frontpages)
        s=replace(l,s,a,a,f+'\n','FR-ED94-tome-boundary',str(t),'Index and next tome front matter')
    f='\n'.join((ROOT/'TRANSCRIBED_PAGES'/f't3_pdf{p:03}_{l}.tex').read_text() for p in (644,645))
    s+='\n'+f+'\n';record(l,'FR-ED94-index3','',f,'639–640','Tome 3 indexes')
    return s

def layout(l,s):
    """Two observed English overflow repairs; no mathematical reading changes."""
    if l!='EN':return s
    for c in calls(s,'SGAvar',3):
        if c['args'][2]=='EN-V01608':
            a,b=c['start']-1,c['end']+1
            if s[a]=='$' and s[b-1]=='$':
                s=replace(l,s,a,b,'\\[\n'+s[c['start']:c['end']]+'\n\\]','RUN-011-layout',193,'VI 1.28: display the unchanged long formula')
            break
    marks=''.join(r'\SGAvariantmark{EN-V'+str(i).zfill(5)+'}' for i in range(511,517))
    needle=marks+'$}\n\\]'
    if needle in s:
        a=s.index(needle);new='$}\n\\]\n'+r'\ifSGAapparatus\par\noindent\hfill '+marks+r'\par\fi'
        s=replace(l,s,a,a+len(needle),new,'RUN-011-layout',278,'XVII: keep all six apparatus links below the unchanged diagram')
    return s

MACROS=r'''
% Completion run: one selector controls every textual variant.
\usepackage{longtable,array,tikz}
\usetikzlibrary{arrows.meta}
\newcommand\SGAReviewMark[1]{\ifnum\SGASelect=1\relax\ifmmode{}^{\scriptscriptstyle\text{\hyperlink{review.#1}{\dagger}}}\else\textsuperscript{\hyperlink{review.#1}{\tiny\dagger}}\fi\fi}
\ifnum\SGASelect=0\relax
\long\def\SGAReview#1#2#3{#2}
\else
\long\def\SGAReview#1#2#3{#3}
\fi
\long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}}
\newcommand\SGATranscribedHeading[3]{\chapter{#2}\begin{center}#3\end{center}}
\newcommand\SGATranscribedMarker[3]{\par\noindent{\footnotesize\textit{#1:#3}}\par\smallskip}
\newcommand\SGAOriginalPage[2]{\clearpage\markboth{SGA 4 — tome #1}{SGA 4 — tome #1}\gdef\SGAexposehead{SGA 4 — tome #1}\noindent{\footnotesize\textit{#1:#2}}\par\smallskip}
\newcommand\SGAPrintedNote[2]{\begingroup\renewcommand\thefootnote{#1}\footnote{#2}\endgroup}
\newcommand\SGAPrintedNoteText[2]{\begingroup\renewcommand\thefootnote{#1}\footnotetext{#2}\endgroup}
\newenvironment{SGAContents}{\begingroup\small\setlength\LTleft{0pt}\setlength\LTright{0pt}\begin{longtable}{@{}p{.09\textwidth}p{.79\textwidth}r@{}}}{\end{longtable}\endgroup}
\newcommand\SGACT[3]{#1&#2&#3\\}
\newenvironment{SGAIndex}{\begingroup\small\setlength\LTleft{0pt}\setlength\LTright{0pt}\begin{longtable}{@{}p{.64\textwidth}p{.31\textwidth}@{}}}{\end{longtable}\endgroup}
\newcommand\SGAIndexEntry[2]{#1&#2\\[2pt]}
'''

def apparatus(l):
    selector=r'\SGAForm' if l=='FR' else r'\SGAform'
    result=['\n'+r'\backmatter'+(r'\SGAmaintextfalse' if l=='FR' else '')+r'\raggedright\sloppy\emergencystretch=4em',r'\ifnum'+selector+r'=1\relax',r'\chapter*{'+('Décisions de la vérification sur scans' if l=='FR' else 'Decisions from the scan comparison')+'}']
    decisions=loadwork('decisions')
    for typ,title in [('DP','Lieux en litige : décisions' if l=='FR' else 'Disputed places: decisions'),('OM','Rapports de coquilles : décisions' if l=='FR' else 'Misprint reports: decisions')]:
        rows=[r for r in decisions if r.get('id','').startswith(typ)]
        result += [r'\section*{'+title+'}',text_tex(str(len({r['id'] for r in rows})))+(' lieux décidés. Les lectures, raisons et sources figurent ci-dessous et dans les fichiers TSV.' if l=='FR' else ' places decided. Readings, reasons and sources appear below and in the TSV files.')]
        if typ=='DP':
            result.append('La lecture A désigne le rapport Opus; la lecture B, le rapport Sol. Les 88 lieux désignés APPARATUS conservent les ajouts éditoriaux protégés; la lecture imprimée est consignée dans l’apparat.' if l=='FR' else 'Reading A denotes the Opus report; reading B denotes the Sol report. The 88 places designated APPARATUS retain the protected editorial additions; the printed reading is recorded in the apparatus.')
        else:
            fresh=sum(not r.get('carried') for r in rows);carried=len(rows)-fresh
            result.append((f'{fresh} rapports ont été vérifiés sur les images dans cette exécution; les {carried} autres conservent le verdict du premier assemblage, sans nouvelle comparaison visuelle revendiquée.') if l=='FR' else (f'{fresh} reports were checked against the images in this run; the other {carried} retain the first-run verdict, without a new visual comparison being claimed.'))
    result+=[r'\chapter*{'+('Apparat des décisions de 2026' if l=='FR' else 'Apparatus of the 2026 decisions')+'}']
    for r in decisions:
        ident=r.get('id','');page=r.get('page','');ex=r.get('expose','')
        result += [r'\par\medskip\noindent\hypertarget{review.'+ident+r'}{}\hypertarget{'+ident+r'}{}\textbf{'+text_tex(ident+' — '+str(ex)+', p. '+str(page))+'} '+code_tex(r.get('verdict',r.get('status','')))+r'\par',code_tex(r.get('reason',r.get('english_observation','')))+r'\par']
        for key,label in [('printed','Print'),('adopted','Adopted')]:
            if r.get(key):result.append(r'\noindent\textit{'+label+':} '+code_tex(without_notes(str(r[key])))+r'\par')
        result.append(r'\noindent\textit{Source:} '+code_tex(r.get('image') or r.get('source') or 'Decision register: '+ident)+r'\par')
    if l=='EN':
        result.append(r'\chapter*{Dispositions of the deferred English fixes}')
        for r in loadwork('english_fixes'):
            ident=r['id'];result += [r'\par\medskip\noindent\hypertarget{review.'+ident+r'}{}\textbf{'+text_tex(ident+' — '+str(r.get('expose',''))+', p. '+str(r.get('page','')))+'} '+code_tex(r.get('verdict',r.get('status','')))+r'\par',code_tex(r.get('reason',r.get('english_observation','')))+r'\par']
            for key in ('before','after','printed'):
                if r.get(key):result.append(r'\textit{'+key+':} '+code_tex(without_notes(str(r[key])))+r'\par')
            result.append(r'\textit{Source:} '+code_tex(r.get('image') or r.get('scan_image') or '; '.join(r.get('examined_images',[])))+'; '+code_tex(r.get('source_record') or r.get('source') or 'records_12nov/EN_DEFERRED_FRENCH_FIXES.tsv#'+ident)+r'\par')
    result.append(r'\chapter*{'+('Variantes héritées, avec sources' if l=='FR' else 'Inherited variants, with sources')+'}')
    result.append('Ces paires documentent les lectures héritées du 12 novembre. Une décision de la vérification du 29 novembre au même lieu précise la lecture actuelle; les paires humaines protégées restent attribuées à leur source.' if l=='FR' else 'These pairs document the readings inherited from 12 November. A decision from the 29 November comparison at the same place specifies the current reading; protected human pairs retain their source attribution.')
    variants=readj(SRC/'records_12nov'/f'{l}_VARIANTS.json')
    exported=[]
    for r in variants:
        if r['id']=='FRV-18-0087':
            exported.append(dict(id=r['id'],disposition='Variant entirely within an excluded editorial note',source_sha256=sha(r.get('printed','')+r.get('corrected',''))));continue
        if r['id'] in ('EN-V00001','FRV-05bis-0115') or (r.get('expose')=='Vbis' and str(r.get('page'))=='138' and ('cosq' in r.get('corrected','') or len(r.get('corrected',''))>700)):
            rr={k:v for k,v in r.items() if k not in ('printed','corrected')};rr['disposition']='Printed proof restored; inherited substitute excluded';rr['excluded_source_sha256']=sha(r.get('corrected',''));exported.append(rr);continue
        rr={k:v for k,v in r.items() if k not in ('printed','corrected')}
        for k in ('printed','corrected'):rr[k]=without_notes(r.get(k,''))
        exported.append(rr)
        if not rr['printed'].strip() and not rr['corrected'].strip():continue
        ident=r['id'];anchor='sgav.' if l=='FR' else 'app:'
        result += [r'\par\medskip\noindent\hypertarget{'+anchor+ident+r'}{}\textbf{'+text_tex(ident+' — '+str(r.get('expose',''))+', p. '+str(r.get('page','')))+'}'+r'\par']
        for k in ('printed','corrected'):result.append(r'\noindent\textit{'+k+':} '+code_tex(rr[k])+r'\par')
        result.append(r'\noindent\textit{Source:} '+code_tex(r.get('source',''))+r'\par')
    (ROOT/'records'/f'{l}_INHERITED_VARIANTS.json').write_text(json.dumps(exported,ensure_ascii=False,indent=2))
    result.append(r'\fi')
    # Human paired readings stay in diplomatic and apparatus forms.
    result += [r'\ifnum'+selector+r'=2\relax\else',r'\chapter*{'+('Paires de lectures de l’édition Orgogozo' if l=='FR' else 'Paired readings of the Orgogozo edition')+'}',r'Fabrice Orgogozo, édition LaTeX, état 71766d9. Les notes éditoriales sont exclues.' if l=='FR' else r'Fabrice Orgogozo, LaTeX edition, snapshot 71766d9. Editorial notes are excluded.']
    human=readj(SRC/'records_12nov/HUMAN_ORIGINAL_SOURCE_RECORDS.json')['original_source_records']
    transmitted=[dict(id=r['D_transmission_id'],expose=r['expose'],page=r['page'],source='D transmission of '+r['id'],**r['D_transmitted_arguments']) for r in human if 'D_transmitted_arguments' in r]
    human=human+transmitted
    if l=='EN':human=readj(SRC/'records_12nov/EN_HUMAN_RECORDS.json')+human
    exported=[]
    for r in human:
        ident=r['id'];rr={k:r[k] for k in ('id','expose','page','source','D_transmission_id','D_arguments_exact') if k in r}
        rr.update(printed=without_notes(r.get('printed','')),corrected=without_notes(r.get('corrected','')),credit='Fabrice Orgogozo edition, snapshot 71766d9')
        if not rr['printed'].strip() and not rr['corrected'].strip():rr['disposition']='note-only record excluded';exported.append(rr);continue
        if r.get('expose')=='Vbis' and str(r.get('page'))=='138' and len(rr['corrected'])>500:
            rr['corrected']='[Substituted proof excluded; printed proof restored in the body.]';rr['excluded_source_sha256']=sha(r.get('corrected',''))
        exported.append(rr)
        alias=r'\hypertarget{app:'+r['D_transmission_id']+'}{}' if r.get('D_transmission_id') and all(r.get('D_arguments_exact',[])) else ''
        result += [r'\par\medskip\noindent\hypertarget{app:'+ident+r'}{}'+alias+r'\textbf{'+text_tex(ident+' — '+str(r.get('expose',''))+', p. '+str(r.get('page','')))+'}'+r'\par']
        for k in ('printed','corrected'):result.append(r'\noindent\textit{'+k+':} '+code_tex(rr[k])+r'\par')
        if r.get('D_transmission_id'):result.append(r'\noindent Source: '+text_tex(r['D_transmission_id'])+r'\par')
    (ROOT/'records'/f'{l}_HUMAN_PAIRS.json').write_text(json.dumps(exported,ensure_ascii=False,indent=2))
    result.append(r'\fi')
    # References supplied by the human editor are retained even where their notes vanish.
    result += [r'\ifnum'+selector+r'=0\relax',r'\chapter*{'+('Références éditoriales conservées' if l=='FR' else 'Retained editorial references')+'}',r'\begin{thebibliography}{99}']
    if l=='FR':
        for r in readj(SRC/'records_12nov/ORGOGOZO_EDITORIAL_REFERENCES_FR.json'):result.append(r'\bibitem{'+r['global_key']+'} '+r['text'])
    else:
        for r in readj(SRC/'records_12nov/EN_EDITORIAL_REFERENCE_RECORDS.json'):result.append(r['entry'])
    result += [r'\end{thebibliography}',r'\fi',r'\end{document}']
    return '\n'.join(result)+'\n'

def main():
    patches=loadwork('patches')
    (ROOT/'masters').mkdir(exist_ok=True);(ROOT/'readers').mkdir(exist_ok=True)
    for l,name in NAMES.items():
        original=(SRC/'masters'/(name+'.tex')).read_text();end=original.index(r'\backmatter');s=original[:end]
        ps=[r for r in patches if r.get('language')==l and r['end']<=end]
        # Identical overlaps arise when a dispute and a one-model report share a place.
        unique={}
        for r in ps:
            key=(r['start'],r['end'])
            if key in unique and unique[key]['new']!=r['new']:raise ValueError(('conflicting same-span patches',l,unique[key]['id'],r['id']))
            unique[key]=r
        ps=list(unique.values())
        for r in ps:record(l,r['id'],original[r['start']:r['end']],r['new'],r.get('page',''),'scan decision')
        s=apply_spans(s,ps)
        s=vbis(l,s);s=notes(l,s);s=front(l,s);s=insert_pages(l,s);s=layout(l,s)
        s=s.replace(r'\setmainfont[Ligatures=TeX]{Linux Libertine O}',r'\IfFontExistsTF{Linux Libertine O}{\setmainfont[Ligatures=TeX]{Linux Libertine O}}{\setmainfont{Latin Modern Roman}}') if l=='EN' else s
        s=s.replace(r'{\setmainfont{Latin Modern Roman}}',r'{\IfFontExistsTF{Linux Libertine G}{\setmainfont[Ligatures=TeX]{Linux Libertine G}}{\setmainfont{Latin Modern Roman}}}')
        s=s.replace(r'\setmathfont{XITS Math}',r'\IfFontExistsTF{XITS Math}{\setmathfont{XITS Math}}{\setmathfont{Latin Modern Math}}') if l=='EN' else s
        p=s.index(r'\begin{document}')
        macro=MACROS.replace('\\SGASelect','\\SGAForm' if l=='FR' else '\\SGAform')
        s=replace(l,s,p,p,macro,'RUN-form-macros',place='preamble')
        if l=='FR':s=s.replace('{#1?}','{#1}')
        else:s=re.sub(r'\\expandafter\\def\\csname SGAdispute[^\n]*','',s)
        # Old file-inclusion comments and input search paths are no longer relevant.
        s=re.sub(r'^.*% (?:BEGIN|END) INCLUDED[^\n]*\n','',s,flags=re.M)
        s=re.sub(r'\\def\\input@path\{\{[^\n]*\}\}','',s)
        s=re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}','[address omitted]',s)
        back=apparatus(l);record(l,'RUN-apparatus-rebuild',original[end:],back,place='back matter',sensitive=True)
        s+=back
        (ROOT/'masters'/(name+'.tex')).write_text(s)
        AUDIT.append(dict(language=l,source_sha256=sha(original),master_sha256=sha(s),scan_patches=len(ps),changes=len(CHANGES[l])))
        with (ROOT/f'CHANGES_{l}.tsv').open('w') as f:
            w=csv.DictWriter(f,fieldnames=['id','page','place','before','after','source','before_sha256','after_sha256'],delimiter='\t');w.writeheader();w.writerows(CHANGES[l])
        suffixes=['diplomatique','corrige_apparat','texte_de_lecture'] if l=='FR' else ['diplomatic','corrected_apparatus','reading']
        for n,suffix in enumerate(suffixes):
            reader=s.replace(r'\providecommand\SGAForm{1}',r'\providecommand\SGAForm{'+str(n)+'}',1) if l=='FR' else s.replace(r'\providecommand{\SGAform}{1}',r'\providecommand{\SGAform}{'+str(n)+'}',1)
            (ROOT/'readers'/f'SGA4_{l}_{suffix}.tex').write_text(reader)
    (ROOT/'records/ASSEMBLY_AUDIT.json').write_text(json.dumps(dict(date=NOW,masters=AUDIT),indent=2))
    print(json.dumps(AUDIT,indent=2))

if __name__=='__main__':main()
