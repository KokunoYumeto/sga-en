from t3_scan_records import *
for id,pr in [('DP0608',r'\GG_m(\mathfrak m), four vertices'),('DP0609',r'\Ext^1(u^*,\Id)'),('DP0610',r'\Ext^1(N_{X_1/X_2},\Id)')]:
 decide(id,'protected-editorial-notation',pr,'Existing editorial notation retained','The page image confirms the unindexed/unbarred print reading. The coordinated barred notation and indices already present are editorial additions and are preserved.',apparatus=True)
decide('OM-OPUS-0242','protected-editorial-notation','Unbarred f,u,X and unindexed modulus','Existing barred and indexed notation','The print is confirmed; the proposed clarification is already present as coordinated editorial notation.',apparatus=True)
decide('OM-SOL-1279','correct-print-misprint',r'\Ll on X_1',r'\Ll on \bar X_1','The norm in the next display acts on line bundles of the compactification, with rigidification on its boundary. The unbarred domain in the print is inconsistent.',True,'Apply the barred domain in both languages.')
patch('OM-SOL-1279','FR',542,r'$\Ll$ faisceau inversible sur $X_{1}$',r'$\Ll$ faisceau inversible sur $\SGAReview{OM-SOL-1279}{X_{1}}{\bar X_{1}}$',2)
patch('OM-SOL-1279','EN',542,r'$\Ll$ an invertible sheaf on $X_{1}$',r'$\Ll$ an invertible sheaf on $\SGAReview{OM-SOL-1279}{X_{1}}{\bar X_{1}}$',1)
decide('DP0611','editorial-note-absent-from-print','No note at this point','Independent note replacement handled by main note audit','The page image has no note after the representability assertion. No wording from the added note is carried into this record.',apparatus=True)
decide('DP0612','correct-print-misprint',r'p_*\GG_{m_Y}',r'(pi)_*\GG_{m_Y}','The image has p_* in prose, whereas the exact sequence above explicitly uses the composite pi for the sheaf on Y. Record the printed omission and retain the well-typed composite.',True,'Same variant in both languages.')
for l,n,word in [('FR',2,'sont'),('EN',1,'are')]:
 old=r'$(pi)_{\ast}\GG_{m_{Y}}$ '+word
 patch('DP0612',l,544,old,r'$\SGAReview{DP0612}{p_{\ast}}{(pi)_{\ast}}\GG_{m_{Y}}$ '+word,n)
decide('OM-SOL-1280','protected-existing-correction','section S','scheme S','The print says section; the corrected French branch and English variant already supply scheme. Preserve that editorial change.',apparatus=True)
decide('OM-SOL-1281','correct-print-misprint','S blank-product subscript k X; S blank-product subscript k Y','Fiber products S times_k X and S times_k Y','The image visibly omits the product signs. The modules and trivializations are on the base changes; retain the existing fiber products with explicit print variants.',True)
for l,n in [('FR',2),('EN',1)]:
 for x in ['X','Y']:
  old=r'\fprod{S}{'+x+r'}{k}'
  patch('OM-SOL-1281',l,544,old,r'\SGAReview{OM-SOL-1281}{S\,{}_{k}'+x+'}{'+old+'}',n)
decide('OM-SOL-1282','correct-print-misprint',r'\sheafPic^\tau_{\mathfrak m_{X/k}}',r'\sheafPic^\tau_{\mathfrak m,X/k}','In (1.6.4.1) the scan drops the separating comma and lowers X/k under the modulus. The definition above fixes the intended parameter tuple.',True)
for l,n in [('FR',2),('EN',1)]:
 old=r'{}_{n}\sheafPic^{\tau}_{\mathfrak{m},X/k}(k)'
 patch('OM-SOL-1282',l,544,old,r'\SGAReview{OM-SOL-1282}{{}_{n}\sheafPic^{\tau}_{\mathfrak{m}_{X/k}}(k)}{'+old+'}',n)
decide('DP0613','protected-reference','SGA 1 XII','Existing SGA 1 XIII 2.4 reference','The image confirms XII without a numbered proposition. Existing reference markup is protected; record the print discrepancy.',apparatus=True)
decide('OM-SOL-1284','correct-print-misprint','est caractéristique','est de caractéristique','The printed French omits the preposition de. This is a grammatical correction; the English already expresses the meaning.',True,'English wording already grammatical.')
patch('OM-SOL-1284','FR',546,'est caractéristique $p>0$','est \\SGAReview{OM-SOL-1284}{}{de }caractéristique $p>0$',2)
decide('OM-SOL-1285','protected-existing-correction',r"section s'_i of \bar X",r"section s'_i of \bar X_1",'The scan has the unlifted curve, whereas the section is over W(k). The corrected French branch already contains the subscript, which is preserved.',apparatus=True)
for id,pr,ad in [('OM-SOL-1286',r'R^1f_1',r'R^1f_{1*}'),('OM-SOL-1287',r"R^1f'_1",r"R^1f'_{1*}")]:
 decide(id,'correct-print-misprint',pr,ad,'The scan omits the direct-image star. These are higher direct-image sheaves, paired with the subsequent proper-support images.',True)
for l,n in [('FR',2),('EN',1)]:
 for id,s in [('OM-SOL-1286',''),('OM-SOL-1287',"'")]:
  old=r'R^{1}f'+s+r'_{1\ast}(\ZZ/n)'
  pr=r'R^{1}f'+s+r'_{1}(\ZZ/n)'
  patch(id,l,546,old,r'\SGAReview{'+id+'}{'+pr+'}{'+old+'}',n)
decide('OM-OPUS-0243','duplicate-confirmed','Missing stars on the first two R^1 images','See OM-SOL-1286 and OM-SOL-1287','Both missing stars are confirmed visually and corrected under their individual identifiers.',True)
for id,old,new in [('DP0614',r'\ar[d]^{f_v}',r'\ar[d]^{f_V}'),('DP0615',r'R^{1}f_{v!}\sheaf{\ZZ}/n',r'R^{1}f_{V!}\sheaf{\ZZ}/n')]:
 decide(id,'transcription-correction',new,new,'The scan uses capital V, matching the open neighborhood named in the statement.',False,'Repair matching mathematical transcription.')
 for l,n in [('FR',2),('EN',1)]:patch(id,l,548,old,new,n)
decide('DP0616','protected-reference','XVII 5.4.2.2 and 5.4.3.5','Existing reference markup','Only the first reference carries the exposé prefix in print. Preserve the protected cross-reference markup.',apparatus=True)
decide('DP0617','transcription-correction',r'(\ast\ast)_d',r'(\ast\ast)_d','The scan has two vertically crowded asterisks, distinguishing the stronger condition in part b from the single-star condition in part a.',False,'Repair condition label in both languages.')
patch('DP0617','FR',555,r'condition: $(\ast)_{d}$',r'condition: $(\ast\ast)_{d}$',2)
patch('DP0617','EN',555,r'condition $(\ast)_{d}$: there',r'condition $(\ast\ast)_{d}$: there',1)
decide('DP0618','protected-reference','1.4.7','Existing reference 1.6.9','The scan prints 1.4.7. The existing reference targets the fundamental lemma for curves and remains protected.',apparatus=True)
decide('DP0619','correct-print-misprint',r"Rg'_0\Tr_{h'_1}",r"R^{2d'}g'_{0!}\Tr_{h'_1}",'The print lacks both the support symbol and degree. Composition of the top-degree trace maps requires the displayed corrected degree and proper-support direct image.',True)
for l,n in [('FR',2),('EN',1)]:
 old=r"R^{2d'}g'_{0!}\Tr_{h'_{1}}"
 patch('DP0619',l,565,old,r"\SGAReview{DP0619}{Rg'_{0}\Tr_{h'_{1}}}{"+old+'}',n)
for id,pr in [('OM-SOL-1298',r'Rf_W'),('OM-SOL-1299',r'R^if_W')]:
 decide(id,'protected-existing-correction',pr,pr+' with !','The scan omits proper-support signs. The corrected French branch and English already supply them; preserve the existing editorial correction.',apparatus=True)
decide('DP0620','protected-reference','XVII 6.2','Existing reference XVII 6.2.11','The scan cites the subsection generally. This is not a demonstrated misprint; retain protected reference markup and record the broader print reading.',apparatus=True)
decide('OM-SOL-1302','correct-print-misprint',r'\Hom(K,L)',r'\Hhom(K,L)','The scan omits the underline in prose. Flasque components refer to the sheaf Hom complex, as in both neighboring displays.',True)
for l,n,lead in [('FR',2,'Le complexe '),('EN',1,'The complex ')]:
 old=lead+r'$\Hhom(K,L)$'
 patch('OM-SOL-1302',l,572,old,lead+r'$\SGAReview{OM-SOL-1302}{\Hom(K,L)}{\Hhom(K,L)}$',n)
decide('OM-SOL-1303','correct-print-misprint',r'\Hhom^\bullet on the right',r'\Hom^\bullet on the right','After evaluating the sheaf Hom complex on V the right side is a complex of groups. The following line uses un-underlined Hom for exactly these arguments.',True)
for l,n in [('FR',2),('EN',1)]:
 old=r'\Hhom^{\bigdot}(f^{\bigdot}_{V!}(k^{\ast}_{X}K),f^{\bigdot}_{V!}(k^{\ast}_{X}L))'
 patch('OM-SOL-1303',l,572,old,r'\SGAReview{OM-SOL-1303}{\Hhom^{\bigdot}}{\Hom^{\bigdot}}'+old[len(r'\Hhom^{\bigdot}'):],n)
