from t3_scan_records import *
import json,re
def fix(id,l,p,o,n,e=None):patch(id,l,p,o,n,expected=e)
def tiny(id,l,p,old,new):
 existing=[json.loads(x) for x in (OUT/'patches.jsonl').read_text().splitlines() if x.strip()]
 used=[(r['start'],r['end']) for r in existing if r['language']==l]
 seen=set()
 for a,b in regions(l,p,0):
  for m in re.finditer(re.escape(old),TEXT[l][a:b]):
   s,e=a+m.start(),a+m.end()
   if s in seen or any(s<y and e>x for x,y in used):continue
   seen.add(s);append('patches',dict(id=id,language=l,tome=3,page=p,start=s,end=e,old=old,new=new))
 print('TINY',id,l,len(seen))
for id,pr,why in [('DP0475','Sous les conditions de (5.2)','The parenthesized reference has no X numeral; it refers to the preceding corollary in this exposé. The protected external hyperlink remains unchanged.'),('DP0477','cf. th. 3.1 dans M. Artin','The note identifies 3.1 as a theorem of Artin’s cited paper. Preserve the existing hyperlink and record the external printed reference.'),('DP0480','IX 1.2 (v), 1.6 (iii)','The exposé numeral appears only once before the pair. Preserve both existing reference macros.')]:decide(id,'apparatus only',pr,pr,why,apparatus=True,en_effect='Preserve corresponding English reference markup and record the printed citation.')
decide('OM-OPUS-0171','applied as accepted','Nous alons démontrer','Nous allons démontrer','The scan has one l in alons. Both French branches already have the corrected spelling; make its diplomatic distinction explicit.',True,en_effect='English shall prove already gives the intended sense.')
fix('OM-OPUS-0171','FR',93,'Nous allons démontrer',r'Nous \SGAReview{OM-OPUS-0171}{alons}{allons} démontrer',2)
decide('OM-SOL-0750','a misprint of the print, corrected','F=S_X','F=T_X','The first line prints S_X, but the very next line names the constant value T and the following sentence identifies sections with maps into T. The letter is therefore T in the corrected form.',True,en_effect='English already silently uses T; retain S in its diplomatic form and T in corrected forms.')
fix('OM-SOL-0750','FR',93,'F=S_X',r'F=\SGAReview{OM-SOL-0750}{S}{T}_X',2)
fix('OM-SOL-0750','EN',93,'F=T_X',r'F=\SGAReview{OM-SOL-0750}{S}{T}_X',1)
decide('OM-SOL-0751','a misprint of the print, corrected',r'\pi_{\circ}(X)\longrightarrow\pi_{\circ}(X_{\circ})',r'\pi_{\circ}(X_{\circ})\longrightarrow\pi_{\circ}(X)','The corollary reverses the direction printed in the preceding paragraph. The inclusion X_0 into X induces the forward map from components of X_0 to components of X.',True,en_effect='Keep the English’s already correct direction in corrected forms and record the reversed print diplomatically.')
fix('OM-SOL-0751','FR',93,r'\Pi_{\circ}(X)\rightarrow'+'\n'+r'\Pi_{\circ}(X_{\circ})',r'\SGAReview{OM-SOL-0751}{\pi_{\circ}(X)\rightarrow\pi_{\circ}(X_{\circ})}{\pi_{\circ}(X_{\circ})\rightarrow\pi_{\circ}(X)}',2)
fix('OM-SOL-0751','EN',93,'$$\n'+r'\Pi_{\circ}(X_{\circ})\longrightarrow\Pi_{\circ}(X)'+'\n$$','$$\n'+r'\SGAReview{OM-SOL-0751}{\pi_{\circ}(X)\longrightarrow\pi_{\circ}(X_{\circ})}{\pi_{\circ}(X_{\circ})\longrightarrow\pi_{\circ}(X)}'+'\n$$',1)
for id,p in [('DP0476',93),('DP0478',104),('DP0479',105)]:
 decide(id,'reading B' if p==93 else 'reading A',r'\pi',r'\pi','The printed component/fundamental-group symbol is lowercase pi, with short descenders, consistently at every occurrence on this page. This is a transcription repair, not a change of mathematical notation.',en_effect='Use lowercase pi at corresponding English occurrences.')
 for l in ['FR','EN']:tiny(id,l,p,r'\Pi',r'\pi')
decide('OM-SOL-0752','applied as accepted','depuis ces lignes ont été écrites','depuis que ces lignes ont été écrites','The scan omits que after depuis before a finite clause; the corrected French supplies the conjunction.',True,en_effect='The English since these lines were written already expresses the corrected construction.')
fix('OM-SOL-0752','FR',95,'depuis ces\n  lignes',r'\SGAReview{OM-SOL-0752}{depuis}{depuis que} ces'+'\n  lignes',2)
decide('OM-SOL-0762','a misprint of the print, corrected',r'G_{X_i\prime}',r'G_{i X_i\prime}','The prose on page 109 suppresses the index on the finite groups; the product printed at the top of page 110 explicitly uses G_i on X_i prime. Correct the introduction to match the indexed family.',True,en_effect='Index the family of constant groups in corrected English; preserve the printed introduction diplomatically.')
fix('OM-SOL-0762','FR',109,"$G_{X'_i}$",r"$\SGAReview{OM-SOL-0762}{G_{X'_i}}{G_{i X'_i}}$",2)
fix('OM-SOL-0762','EN',109,"$G_{X'_i}$ on",r"$\SGAReview{OM-SOL-0762}{G_{X'_i}}{G_{i X'_i}}$ on",1)
decide('DP0481','reading B',r'p_{i_{\ast}}',r'p_{i_{\ast}}','The star is below the baseline beside the subscript i. The top product on the same page confirms direct image, not inverse image.',en_effect='English already has p_{i ast}; no star-position change is needed.')
fix('DP0481','FR',110,r'p_{i^{\ast}}',r'p_{i_{\ast}}',2)
decide('N-3-110-1','neither: the print reads the indexed family G_i',r'p_{i\ast}(G_{i X_i\prime})',r'p_{i\ast}(G_{i X_i\prime})','Both the initial product and the prose product on page 110 show G with subscript i in addition to the base X_i prime. The English had dropped this group index.',en_effect='Restore the group index in both English product occurrences.')
fix('N-3-110-1','EN',110,"p_{i\\ast}(G_{X'_i})","p_{i\\ast}(G_{i X'_i})",2)
decide('DP0482','reading A',r'\LL=∅',r'\LL=∅','The sign is a slashed oval, the empty set, not a morphism phi. The printed relation is equality.',en_effect='Restore the empty-set character; a separate noticed record fixes the English relation.')
fix('DP0482','FR',112,r'\LL=\phi',r'\LL=∅',2)
fix('DP0482','EN',112,r'\phi','∅',1)
decide('N-3-112-1','neither: the print has equality',r'\LL=∅',r'\LL=∅','The print has an equals sign, with no slash, between the prime set and the empty set. The English alone introduced a non-equality.',en_effect='Correct neq to = in every English form.')
fix('N-3-112-1','EN',112,r'\LL\neq',r'\LL=',1)
decide('DP0483','reading B','p_Y','p_Y','The subscript is uppercase Y, matching the codomain Y in the same phrase.',en_effect='English already has uppercase p_Y.')
fix('DP0483','FR',113,'p_y:','p_Y:',2)
