from t3_scan_records import *
b=r'Rg_{\ast} Rf^{!}\xrightarrow{\sim} Rf^{!}Rg_{\ast}'
a=r"Rg'_{\ast} R{f'}^{!}\xrightarrow{\sim} Rf^{!}Rg_{\ast}"
decide('OM-SOL-1313','misprint',b,a,'The enlarged scan confirms that both functors on the left lack primes. The displayed Cartesian square and the base-change isomorphism require the two primed functors there. This is plain text in the original source.',True,'Retain the unprimed printed expression as the first alternative to the already corrected English expression.')
for l in ['FR','EN']:
 for old in [b,a]:
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,577))
  if num:patch('OM-SOL-1313',l,577,old,r'\SGAReview{OM-SOL-1313}{'+b+'}{'+a+'}',num)
for i in ['OM-SOL-1314','OM-SOL-1316']:
 decide(i,'apparatus only; original human reference protected','(3.1.11.1)','(3.1.16.1)','The scan prints 3.1.11.1, while the described objects are defined in 3.1.16.1 on the inspected p579. Original Orgogozo71766d9 reference markup at this exact locus is preserved unchanged, including its target; the discrepancy is recorded in the apparatus.',False,'Preserve existing English reference markup; record the print discrepancy in the apparatus.',True)
b=r'ℋ^{n}(K^{!}L)_{x}';a=r'ℋ^{p+q}(RK^{!}L)_{x}'
decide('OM-SOL-1315','misprint',b,a,'Formula 3.1.17.2 visibly omits R in the abutment. Statement (i) immediately above identifies the derived functor RK-shriek; the total cohomological degree is p+q. The original source has ordinary text here.',True,'Restore the printed abutment as the first alternative to the corrected English expression.')
for l in ['FR','EN']:
 for old in [b,a]:
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,580))
  if num:patch('OM-SOL-1315',l,580,old,r'\SGAReview{OM-SOL-1315}{'+b+'}{'+a+'}',num)
M['N-3-580-1']={'page':580,'expose':'XVIII','image':'pages/t3/t3_pdf585.png','category':'noticed'}
decide('N-3-580-1','misprint','K(W)','K(U)','The same spectral-sequence term visibly uses W although the filtered colimit ranges over U and no W is introduced. Statement (i) and the construction use K(U). There is no paired reading in the original source.',True,'Replace the later English variant by the verified alternatives.')
for old in ['K(W)','K(U)']:
 patch('N-3-580-1','FR',580,r'\Ext^{p}(ℋ^{-q}('+old+r'),L)',r'\Ext^{p}(ℋ^{-q}(\SGAReview{N-3-580-1}{K(W)}{K(U)}),L)',1)
patch('N-3-580-1','EN',580,r'\SGAvar{\Ext^{p}(ℋ^{-q}(K(W)),L)}{\Ext^{p}(ℋ^{-q}(K(U)),L)}{EN-V01917}',r'\Ext^{p}(ℋ^{-q}(\SGAReview{N-3-580-1}{K(W)}{K(U)}),L)',1)
