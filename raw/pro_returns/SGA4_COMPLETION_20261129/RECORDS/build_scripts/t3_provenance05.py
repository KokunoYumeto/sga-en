from t3_provenance_tools import *
# The source authority here is the original human source, not a later variant identifier.
decide('N-3-542-1','restore transmitted editorial addition','The printed clause has no rigidification hypothesis.','Restore the original human rigidification hypothesis in corrected French only.','The original 71766d9 text explicitly adds rigidification along Y-1. The supplied French master lost this clause although English retains its translation. Restore that prior transmission loss in corrected French, preserving the printed absence in diplomatic French.',False,'Preserve the corresponding original English addition; withdraw C756 deletion.',apparatus=True)
old='\net $K$ torseur sur $X_{2}$'
st,en=list(regions('FR',542))[1];pos=TEXT['FR'].find(old,st,en);assert pos>=0
append('patches',dict(id='N-3-542-1',language='FR',tome=3,page=542,start=pos,end=pos+len(old),old=old,new=' rigidifié le long de $Y_1$'+old))
evidence('N-3-542-1','original editorial addition; repaired transmission loss','Original XVIII source explicitly supplies the rigidification hypothesis. The restored clause is confined to corrected French; the print has no such clause.')
fix('OM-SOL-0699','The reference is genuinely blank in the scan and original source. Original Expose VI Definition 6.3 defines precisely the inductive-limit category of a fibered category, independently establishing the supplied target. The completed reference is our editorial restoration, not a recovered printed numeral.','Blank reference','VI, Definition 6.3')
review=r'\SGAReview{OM-SOL-0699}{\hspace{1cm}}{ \hyperref[VI.def6.3]{VI 6.3}.}'
for old in [r'définie dans\hspace{1cm}',r'définie dans \hyperref[VI.def6.3]{VI 6.3}.']:
 patch('OM-SOL-0699','FR',15,old,'définie dans'+review,1)
patch('OM-SOL-0699','EN',15,r'in \hyperref[VI.def6.3]{VI 6.3}. In particular','in'+review+' In particular',1)
amend('OM-SOL-0699',target_evidence={'source':'Orgogozo71766d9:06/06.tex','sha256':hashlib.sha256((SRC/'orgogozo_71766d9/06/06.tex').read_bytes()).hexdigest(),'locus':'VI, Definition 6.3','basis':'The definition explicitly names the inductive-limit category of a fibered category.'})
fix('DP0638','The already reviewed diagram closes the two functor parentheses separately and uses the ordinary tensor power. Restore these tokens in the French trace branch as well as the already patched xi label.',r'(R^{2b}v^!)(R^{2a}u^!)\mu_n^{\otimes c}',r'(R^{2b}v^!)(R^{2a}u^!)\mu_n^{\otimes c}',True)
patch('DP0638','FR',611,r'(R^{2b}v^{!}(R^{2a}u^{!})𝛍_{n}^{\boxtimes c})',r'(R^{2b}v^{!})(R^{2a}u^{!})𝛍_{n}^{\otimes c}',1)
amend('DP0638',en_effect='English already has the correct lower-right formula; the xi-label patches apply to both English diagram branches.')
amend('DP0624',apparatus=False)
amend('DP0594',verdict='equivalent macro rendering',correction=False,apparatus=False,reason=r'The original macros.tex defines \quaet as \quad\text{et}\quad. The French patch is an equivalent explicit rendering, not a transcription correction; the English patch translates the conjunction as and.',en_effect='Translate the conjunction as and; French rendering remains equivalent.')
# Exact original protections confirmed during the audit.
pairs={
 'DP0457':'Original pair has f as its first argument and F as its second; the scan agrees with the capital F, so preserve the pair and record its reversed diplomatic attribution.',
 'DP0458':'Original pair has inverse-image of V-prime as its first argument and V-prime as its second; the scan agrees with V-prime, so preserve the pair and record that attribution.',
 'DP0503':'The original pair has the longer adjunction and injectivity clause first and the short printed defective clause second. Both original arguments remain intact.',
 'DP0557':'The original final-arrow reference is a pair whose first argument is the printed-reference record and whose second argument is empty. Preserve both arguments, recording the two printed primes separately.',
 'OM-SOL-0929':'The original human pair replaces the two displayed Hom chains by the single justified chain.',
 'OM-SOL-0982':'The original human whole-diagram pair includes the corrected third overbar and its added arrows.',
 'OM-SOL-1105':'The original human pair moves the product direct-image subscript outside the product. Its exact corrected argument remains unchanged.',
 'OM-SOL-1203':'The original human pair at XVII 7.1.2 explicitly corrects the full three-functor composition.',
 'OM-SOL-1209':'The original human pair in XVII Construction 7.1.4 explicitly reverses the displayed direct-image composition.'}
for id,note in pairs.items():evidence(id,'original human paired reading',note)
refs={
 'DP0497':'XIII.sec1: the numeral 1 is already wrapped as a cross-reference in the original.',
 'DP0553':'The original citation includes the protected page-number pair and its bibliographic target.',
 'DP0567':'XVII.subsec4.2: the original cross-reference omits the redundant exposé prefix.',
 'DP0568':'XVII.prop6.2.9: the original internal cross-reference is preserved.',
 'DP0573':'XVII.thm5.2.10: the original internal cross-reference is preserved.',
 'DP0580':'XVII.prop6.2.9: the original external reference differs from the printed 6.2.8.',
 'DP0597':'XVII.prop6.3.9: the original external reference includes the final .9 absent in print.',
 'OM-OPUS-0229':'XVIII.par1.3.1.1: retain the original well-formed parenthesized reference and its markup.',
 'DP0613':'The original literal SGA 1 XIII 2.4 reference is the human supplied citation; preserve it and record printed SGA 1 XII.',
 'DP0618':'XVIII.lemfond1.6.9: the original human reference differs from the printed 1.4.7.',
 'DP0620':'XVII.prop6.2.11: preserve the original human specification of the more general printed subsection reference.',
 'OM-SOL-0785':'XII.cor6.10: the original human source already contains this reference; preserve its target.',
 'OM-SOL-1045':'XVII.subsubsec5.1.4: the original human source already contains this reference; preserve its target.',
 'OM-SOL-1188':'XVII.par6.3.25.4: the original human source already contains this reference; preserve its target.',
 'OM-SOL-1224':'The original source in XVII Proposition 7.1.6 already encodes the affected reference as a human cross-reference.',
 'OM-SOL-1258':'XVIII.eq1.3.12.3: the original human source already contains this reference; preserve its target.',
 'OM-OPUS-0233':'XVIII.subsubsec1.4.6: the original human supplied reference is preserved.',
 'OM-SOL-1266':'XVIII.subsubsec1.4.6: the original human supplied reference is preserved.',
 'OM-SOL-1314':'XVIII.eq3.1.11.1: the original human source already contains this reference; preserve its target.',
 'OM-SOL-1316':'XVIII.eq3.1.11.1: the original human source already contains this reference; preserve its target.',
 'OM-SOL-1320':'Original XVIII bibliography uses two distinct Verdier bibitem identifiers; preserve that human bibliography markup.'}
for id,note in refs.items():evidence(id,'original human reference or citation',note)
for id in ['DP0566','DP0606','DP0607','DP0608','DP0609','DP0610','OM-OPUS-0241','OM-OPUS-0242','OM-SOL-1278']:
 evidence(id,'original editorial addition','The exact additional hypothesis, diagram definition, or coordinated barred/indexed notation is present in the original 71766d9 source; it is not inferred from a later variant identifier.')
# Explicit task restrictions remain independent reasons to withhold changes.
p=OUT/'decisions.jsonl';rows=[json.loads(s) for s in p.read_text().splitlines()]
for r in rows:
 id=r['id']; task=M.get(id,{}).get('task','')
 if 'record only' in task or 'record-only' in task:
  r.setdefault('protection_provenance',{'source':'misprints/MISPRINTS.tsv','sha256':hashlib.sha256((SRC/'misprints/MISPRINTS.tsv').read_bytes()).hexdigest(),'basis':'explicit task record-only restriction','finding':task})
 elif DPS.get(id,{}).get('apparatus'):
  r.setdefault('protection_provenance',{'source':'disputes/PAGES_FOR_APP_CHECK.json','sha256':hashlib.sha256((SRC/'disputes/PAGES_FOR_APP_CHECK.json').read_bytes()).hexdigest(),'basis':'explicit supplied APPARATUS restriction','finding':'The supplied item is expressly marked apparatus=true.'})
p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
