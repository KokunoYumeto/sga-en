from t3_scan_records import *
def review(id,a,b):return r'\SGAReview{'+id+'}{'+a+'}{'+b+'}'
def fix(id,l,p,o,n,e=None,prefix=600):patch(id,l,p,o,n,expected=e,prefix=prefix)
def app(id,pr,reason):decide(id,'apparatus only',pr,'Existing protected apparatus retained',reason,apparatus=True,en_effect='The corresponding English apparatus is preserved; the print reading is documented.')
def om(id,pr,co,reason,en='The same print/corrected distinction is represented in English.'):
 decide(id,'a misprint of the print, corrected',pr,co,reason,True,en_effect=en)
app('DP0497','dimension 1; le cas … étant triviale','The numeral 1 is a dimension, although the source wraps it in a section hyperlink. The link is protected. The independently reported agreement error triviale is also present and is corrected separately beside it.')
fix('DP0497','FR',140,'étant triviale grâce', 'étant '+review('DP0497','triviale','trivial')+' grâce',2)
om('OM-SOL-0802','diagramme correspondant de schémas','diagramme correspondant de catégories','Every vertex is an étale category Et(Z), Et(X), Et(Z_0), or Et(X_0), and the arrows are discussed as equivalences or fully faithful functors.')
fix('OM-SOL-0802','FR',140,r'\SGApageno{3}{140} de schémas',r'\SGApageno{3}{140} de '+review('OM-SOL-0802','schémas','catégories'),2)
fix('OM-SOL-0802','EN',140,'diagram of categories','diagram of '+review('OM-SOL-0802','schemes','categories'),1)
for id in ['DP0498','DP0499']:
 decide(id,'reading B' if id=='DP0498' else 'reading A',r'Y=V(\underline K), J\cap\underline K=0',r'Y=V(\Kk), J\cap\Kk=0','Both strokes are visibly below K. Under the edition’s underlined-script convention these are script ideal-sheaf symbols, not overbars. The duplicate report is discharged by the same two replacements.',en_effect='The English ideal-sheaf notation is normalized to the same script K.')
fix('DP0498','FR',141,r'\bar{K}',r'\Kk',4)
fix('DP0498','EN',141,r'\mathfrak K',r'\Kk',2)
decide('OM-OPUS-0182','not a misprint of the print','morphisme','morphisme','A magnified scan of the cited line clearly reads morphisme. The earlier report transposed its letters incorrectly; the correct masters are retained.',en_effect='English morphism is already correct.')
om('OM-SOL-0803','Modules quasi-cohérents sur X','Modules quasi-cohérents sur Z','The gluing description concerns the scheme Z that is the union of its two closed subschemes X and Y; the analogous modules therefore live on Z.')
fix('OM-SOL-0803','FR',141,'Modules quasi-cohérents\nsur $X$','Modules quasi-cohérents\nsur $'+review('OM-SOL-0803','X','Z')+'$',2)
fix('OM-SOL-0803','EN',141,'modules on $Z$','modules on $'+review('OM-SOL-0803','X','Z')+'$',1)
app('DP0500','XII 8.6 … 5.1 (iii)','The scan has no second XII before 5.1 (iii). The source’s explicit external reference is protected and retained.')
for id,p in [('DP0501',145),('DP0502',168)]:
 decide(id,'reading A','par M. ARTIN','par M. Artin / by M. Artin','The author attribution visibly includes par; both masters omit its lexical content.',en_effect='Restore by in English.')
 fix(id,'FR',p,'\nM. Artin ','\npar M. Artin ',2,prefix=1700)
 fix(id,'EN',p,'\nM. Artin\n','\nby M. Artin\n',1,prefix=1700)
om('OM-SOL-0843','acyclicité locale de f … implique que f est acyclique','acyclicité locale de g … implique que g est acyclique','The opening of the paragraph defines g:X→Y and gives its acyclicity condition; f has no definition here. Both occurrences of f belong to that same morphism.',en='The pre-existing bilingual variant already carries the corrected g reading; the French diplomatic branch receives the explicit print/correction distinction.')
# Existing corrected variants already contain g; preserve their tracking structures.
fix('OM-SOL-0843','FR',168,'acyclicité locale de $f$','acyclicité locale de $'+review('OM-SOL-0843','f','g')+'$',1)
fix('OM-SOL-0843','FR',168,'implique que $f$ est acyclique','implique que $'+review('OM-SOL-0843','f','g')+'$ est acyclique',1)
app('DP0503',r"D’après (i), on a f_*(F)→g_*g^*f^*F).",'The print has the short, defective clause, with a raised last star and an unmatched closing parenthesis. The source’s longer adjunction and injectivity/bijectivity clause belongs to protected editorial apparatus and is preserved.')
decide('DP0504','reading A','VIII 5.6. D’après','VIII 5.6. D’après','A full stop after the reference ends the sentence. Restoring it outside the hyperlink leaves the protected reference unchanged.',en_effect='English already has the full stop.')
fix('DP0504','FR',171,r'\hyperrefext[VIII][VIII.cor5.6]{5.6}'+"\nD'après",r'\hyperrefext[VIII][VIII.cor5.6]{5.6}'+".\nD'après",2)
app('OM-SOL-0844',r'f_*(F)→g_*g^*f^*F).','The last functor should be f_* on a sheaf over Y′, and the final parenthesis is unmatched; these defects are covered by the existing protected rewrite. Record only, without changing that apparatus.')
app('DP0505','donc le faisceau associé est nul, i.e. (ii) ⇒ (i)','The scan omits the source’s range 1≤q≤n. That insertion is an existing protected variant and is retained.')
app('DP0506',r"Soit f′:X′→X le morphisme.",'The print contains no following specification of the base change before On a. The expanded description belongs to protected apparatus and is retained.')
om('OM-SOL-0845',r'H^0(Y′,(R^1g′_*)g^*F)',r'H^0(Y′,(R^1g′_*)g′^*F)','The displayed sequence is on the base-changed spaces X′ and Y′; its other terms and the immediately preceding Leray sequence use g′. The final inverse-image functor therefore also needs the prime.')
for l,e in [('FR',2),('EN',1)]:
 old=r"H^{0}(Y',(R^{1}{g'}_{\ast}){g'}^{\ast}F)"
 new=r"H^{0}(Y',(R^{1}{g'}_{\ast})"+review('OM-SOL-0845',r'g^{\ast}',r"{g'}^{\ast}")+r'F)'
 fix('OM-SOL-0845',l,174,old,new,e)
app('DP0507','ind LL-groupes','The printed text has a space and no first hyphen. The editorial hyphenation lies in protected apparatus and does not change the mathematical expression.')
app('DP0508','XII 4.1, 4.2','The scan prints the exposé numeral once for the paired reference. Existing explicit external-reference macros are protected and retained.')
