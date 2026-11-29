from t3_scan_records import *
def noticed(i,p):
 M[i]={'page':p,'expose':'XVIII','image':f'pages/t3/t3_pdf{p+5:03}.png','category':'noticed'}
noticed('N-3-564-1',564)
decide('OM-SOL-1294','misprint',r"\Tr_{g'}",r"\Tr_{g'_0}",'The scan omits the zero subscript. The preceding factorization and the displayed base-change diagram identify this trace with that of g-prime-zero. The original source has a plain corrected reading, not a protected paired reading.',True,'Replace the later English variant by the independently verified printed/corrected alternatives, together with the parallel h-trace correction.')
decide('N-3-564-1','misprint',r"\Tr_{h'}; h'",r"\Tr_{h'_0}; h'_0",'The trace sentence and the following base-change sentence both omit zero on h-prime. The displayed morphism from U to V is h-prime-zero, which is the morphism used in both constructions. These are plain text in the original source, without a protected paired reading.',True,'Preserve both omissions in the printed form and supply zero in the corrected form.')
for before,after in [(r"\Tr_{g'}",r"\Tr_{g'_0}"),(r"\Tr_{h'}",r"\Tr_{h'_0}")]:
 i='OM-SOL-1294' if 'g' in before else 'N-3-564-1'
 for old in [before,after]:
  patch(i,'FR',564,old,r'\SGAReview{'+i+'}{'+before+'}{'+after+'}',1)
for old in [r"de $h_{0}$ et $h'$",r"de $h_{0}$ et $h'_0$"]:
 patch('N-3-564-1','FR',564,old,r"de $h_{0}$ et $\SGAReview{N-3-564-1}{h'}{h'_0}$",1)
old=r"\SGAvar{and such that $\Tr_{h'}$ and $\Tr_{g'}$ are isomorphisms}{and such that $\Tr_{h'_0}$ and $\Tr_{g'_0}$ are isomorphisms}{EN-V01378}"
new=r"and such that $\SGAReview{N-3-564-1}{\Tr_{h'}}{\Tr_{h'_0}}$ and $\SGAReview{OM-SOL-1294}{\Tr_{g'}}{\Tr_{g'_0}}$ are isomorphisms"
patch('OM-SOL-1294','EN',564,old,new,1)
old=r"\SGAvar{Let $h_1$ and $h'_1$ be the morphisms deduced from $h_0$ and $h'$ by base change to $V$}{Let $h_{1}$ and $h'_{1}$ be the morphisms deduced from $h_{0}$ and $h'_0$"+'\n'+r"by base change to $V$}{EN-V01379}"
new=r"Let $h_1$ and $h'_1$ be the morphisms deduced from $h_0$ and $\SGAReview{N-3-564-1}{h'}{h'_0}$ by base change to $V$"
patch('N-3-564-1','EN',564,old,new,1)
decide('OM-SOL-1295','report rejected; print already correct',r'f_W=g_0h_0',r'f_W=g_0h_0','The scan has an uppercase W, matching the open subset W in the displayed diagram and the subscript on the upper-right direct image. The supplied masters already transcribe that uppercase letter.',False,'Retain the existing uppercase W.')
for i,b,a,r in [('OM-SOL-1296',r"Rf'",r"Rf'_{!}",'upper-left'),('OM-SOL-1297',r"Rh'_1",r"Rh'_{1!}",'lower-left')]:
 decide(i,'misprint',b+r'\ZZ/n(d)',a+r'\ZZ/n(d)','The '+r+' object of the first commutative diagram visibly omits the support sign. Its equality and the subsequent diagram require the proper-support direct image.',True,'Use paired alternatives for the same missing support sign.')
 for l in ['FR','EN']:
  for base in [b,a]:
   old=base+r'\ZZ/n(d) '+(r'\ar[rr]' if i.endswith('1296') else r'\ar[r]&')
   num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,564))
   if num:patch(i,l,564,old,r'\SGAReview{'+i+'}{'+b+'}{'+a+r'}\ZZ/n(d) '+(r'\ar[rr]' if i.endswith('1296') else r'\ar[r]&'),num)
decide('OM-SOL-1301','misprint',r'D(X,\mathcal A)',r'D(X,f^*\mathcal A)','Formula 3.1.5.1 omits the inverse image on the coefficient algebra. The bounded-below formula immediately above and Definition 3.1.6 below both show the required coefficient algebra on X.',True,'Restore the printed omission as the first alternative to the silently corrected English formula.')
for l in ['FR','EN']:
 for base in [r'D(X,\mathcal{A})',r'D(X,f^{\ast}\mathcal{A})']:
  old=r'D(S,\mathcal{A})\longrightarrow '+base
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,570))
  if num:patch('OM-SOL-1301',l,570,old,r'D(S,\mathcal{A})\longrightarrow \SGAReview{OM-SOL-1301}{D(X,\mathcal{A})}{D(X,f^{\ast}\mathcal{A})}',num)
noticed('N-3-570-1',570)
decide('N-3-570-1','misprint',r'\Hom_{K(X)}(K\prime,L\prime)',r"\Hom_{K(X)}(K',f^{!}_{\bigdot}L')",'The final term of the adjunction calculation omits the right-adjoint complex on L-prime. The term immediately before it and the second line of the displayed calculation identify the required complex. The original source contains this omission as plain text; the English pair is a later addition.',True,'Replace the later English pair with the independently verified printed/corrected alternatives.')
for base in [r"=\Hom_{K(X)}(K',L')",r"=\Hom_{K(X)}(K',f^{!}_{\bigdot}L')"]:
 patch('N-3-570-1','FR',570,base,r"=\SGAReview{N-3-570-1}{\Hom_{K(X)}(K',L')}{\Hom_{K(X)}(K',f^{!}_{\bigdot}L')}",1)
patch('N-3-570-1','EN',570,r"\SGAvar{=\Hom_{K(X)}(K',L')}{=\Hom_{K(X)}(K',f^{!}_{\bigdot}L')}{EN-V01913}",r"=\SGAReview{N-3-570-1}{\Hom_{K(X)}(K',L')}{\Hom_{K(X)}(K',f^{!}_{\bigdot}L')}",1)
