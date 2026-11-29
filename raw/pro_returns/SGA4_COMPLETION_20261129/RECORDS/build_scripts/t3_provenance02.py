from t3_provenance_tools import *
fix('OM-SOL-0815','The source of delta in the displayed twisted exact sequence is f-star C-alpha. Both the image statement and the constructibility argument must use that source.',r'f_*G^\alpha; f_*G',r'f_*C^\alpha; f_*C^\alpha')
for l in ['FR']:
 for b in [r"l'image de $f_{\ast}G^{\alpha}$",r"l'image de $f_{\ast}C^{\alpha}$"]:
  patch('OM-SOL-0815',l,150,b,r"l'image de $\SGAReview{OM-SOL-0815}{f_{\ast}G^{\alpha}}{f_{\ast}C^{\alpha}}$",1)
 for b in [r'Puisque $f_{\ast}G$',r'Puisque $f_{\ast}C$']:
  patch('OM-SOL-0815',l,150,b,r'Puisque $\SGAReview{OM-SOL-0815}{f_{\ast}G}{f_{\ast}C^{\alpha}}$',1)
patch('OM-SOL-0815','EN',150,r'\SGAvar{is the image of $f_{\ast}G^{\alpha}$ under $\delta$. Since $f_{\ast}G$ is constructible}{is the image of $f_{\ast}C^{\alpha}$ under $\delta$. Since $f_{\ast}C$ is constructible}{EN-V01213}',r'is the image of $\SGAReview{OM-SOL-0815}{f_{\ast}G^{\alpha}}{f_{\ast}C^{\alpha}}$ under $\delta$. Since $\SGAReview{OM-SOL-0815}{f_{\ast}G}{f_{\ast}C^{\alpha}}$ is constructible',1)
fix('OM-SOL-0952','The verified printed arrow s-B points right. The preceding prose defines s-B with target B and source B-to-the-first. Reverse only that arrow; the original human subscript/superscript pair remains untouched.',r'B\longrightarrow B_1',r'B\longleftarrow B^1')
for l in ['FR','EN']:
 patch('OM-SOL-0952',l,300,r'\ar[r]_{s_B}',r'\SGAReview{OM-SOL-0952}{\ar[r]_{s_B}}{\ar@{<-}[r]_{s_B}}',2)
evidence('OM-SOL-0952','unpaired arrow beside original paired index','The original pair changes only the index _1/^1. The arrow itself is unpaired and can be corrected independently.')
fix('N-3-306-1','The verified print reads f=fh. In the displayed factorization, h is followed by g, so their composite is gh. EN-V01770 is a later pair.',r'f=fh',r'f=gh')
both('N-3-306-1','FR',306,'f=fh','f=gh')
patch('N-3-306-1','EN',306,r'\SGAvar{f=fh}{f=gh}{EN-V01770}',r'\SGAReview{N-3-306-1}{f=fh}{f=gh}',1)
for i,c in [('OM-SOL-1026','b'),('OM-SOL-1027','c')]:
 fix(i,'The left prism is built from the K-one complex; the printed two on this tensor factor is inconsistent with the corresponding preceding cube. The original pairs affect other nodes.',r'L\otimes g^*K_2^'+c,r'L\otimes g^*K_1^'+c)
 for l in ['FR','EN']:both(i,l,336,r'L\otimes g^{\ast}K^{'+c+'}_2',r'L\otimes g^{\ast}K^{'+c+'}_1')
fix('OM-SOL-1058','The second map concerns L-one and the sheaf L on the source of g; the verified printed K is the wrong argument.',r'L_1\to g_*K',r'L_1\to g_*L')
both('OM-SOL-1058','FR',367,r'L_{1}\rightarrow g_{\ast}K',r'L_{1}\rightarrow g_{\ast}L')
patch('OM-SOL-1058','EN',367,r'\SGAvar{L_1\rightarrow g_{\ast}K}{L_1\rightarrow g_{\ast}L}{EN-V01777}',r'\SGAReview{OM-SOL-1058}{L_1\rightarrow g_{\ast}K}{L_1\rightarrow g_{\ast}L}',1)
fix('DP0556','The already viewed scan has j-shriek composed after the divided-power functor; j-shriek is not part of its ext subscript.',r'L\Gamma^n_{\ext}j_!',r'L\Gamma^n_{\ext}j_!',True)
patch('DP0556','FR',394,r'L\Gamma^{n}_{\ext j!}',r'L\Gamma^{n}_{\ext}j_{!}',1)
amend('DP0556',en_effect='English already has the correctly composed j-shriek; no English patch is needed.')
fix('OM-SOL-1099','The lower central pullback acts on the symmetric-power space. Its map is Sym-to-the-n of g-prime, not g-prime itself. Original human apparatus changes the neighboring left vertex only.',r"{g'}^*L\Gamma^n_{\ext}",r"\Sym^n_S(g')^*L\Gamma^n_{\ext}")
for l in ['FR','EN']:
 for n in ['n','{n}']:
  b=r"{g'}^{\ast}L\Gamma^"+n+r'_{\ext}'
  a=r"\Sym^"+n+r"_S(g')^{\ast}L\Gamma^"+n+r'_{\ext}'
  count=sum(TEXT[l][s:e].count(b) for s,e in regions(l,397,5000))
  if count:patch('OM-SOL-1099',l,397,b,r'\SGAReview{OM-SOL-1099}{'+b+'}{'+a+'}',count,5000)
fix('OM-SOL-1228','The first index p counts the Cech terms. Their derived direct image is indexed by q, as the abutment p+q requires.',r'R^p(fj_P)_!',r'R^q(fj_P)_!')
both('OM-SOL-1228','FR',475,r'R^{p}(fj_{P})_{!}',r'R^{q}(fj_{P})_{!}')
patch('OM-SOL-1228','EN',475,r'\SGAvar{R^{p}(fj_{P})_{!}'+'\n'+r'j^{\ast}_{P}(F)\Longrightarrow R^{p+q}f_{!}(F)}{R^{q}(fj_{P})_{!} j^{\ast}_{P}(F)\Longrightarrow R^{p+q}f_{!}(F)}{EN-V01248}',r'\SGAReview{OM-SOL-1228}{R^{p}(fj_{P})_{!}}{R^{q}(fj_{P})_{!}} j^{\ast}_{P}(F)\Longrightarrow R^{p+q}f_{!}(F)',1)
fix('OM-SOL-1232','The second pi in the lower-left term applies an inverse-image functor to g-prime-star K. The verified print omits its star.',r"\pi'^{p}_1(g'^*K)",r"\pi'^{p*}_1(g'^*K)")
for l in ['FR','EN']:both('OM-SOL-1232',l,477,r"\pi'^{p}_1 (g'^{\ast}(K^{\bigdot}))",r"\pi'^{p\ast}_1 (g'^{\ast}(K^{\bigdot}))")
# Both English diagram wrappers merely group smaller original pairs.
# Repair the independent transcription tokens while preserving those pairs.
for exp in ['L',r'\LL']:
 old=r'\overset{'+exp+r'}{\underset{\Aa}{\otimes}} L) \ar@{=}[d]'
 patch('C697','EN',370,old,old.replace(r'{\otimes}',r'{\boxtimes}'),1)
patch('C730','EN',477,r'(K^{\bigdot})) \ar[d]^{u^{pq}_1} \ar[r]&',r'(K^{\bigdot})) \ar[d]^{u^{pq}_1} \ar@{=>}[r]&',2)
p=OUT/'english_fixes.jsonl';rows=[json.loads(l) for l in p.read_text().splitlines()]
for r in rows:
 if r['id'] in ['C697','C730']:
  r['pre_audit_verdict']=r['verdict'];r['verdict']='apply transcription fix after provenance audit';r['apparatus']=False;r['patch_ids']=[r['id']]
  r['reason']='The previously viewed printed reading is applied to both English diagram branches. Inspection of original Orgogozo71766d9 XVII confirms that the affected token is outside the original paired corrections; the later whole-diagram wrapper does not protect it.'
p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
