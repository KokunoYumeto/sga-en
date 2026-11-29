from t3_scan_records import *
decide('OM-SOL-1320','apparatus only; original bibliography markup protected','Verdier [1], second entry','Verdier [2], second entry','The scan repeats Verdier [1] for two distinct titles. The second title is therefore the intended second Verdier entry. The original human source uses distinct bibitem identifiers instead of these author-local printed numbers, and that bibliography markup is retained.',False,'Retain the existing distinct bibliography identifiers and record the duplicated printed number in the apparatus.',True)
decide('OM-SOL-1324','misprint',r'A[Y]/(f^{0}_{j})',r'A^{0}[Y]/(f^{0}_{j})','The normalization defining B-zero-j must be taken over A-zero. The preceding sentence explicitly identifies the reduced A-zero-algebra, and base change to A occurs only in the following sentence.',True,'Restore the printed missing superscript as the first alternative to the corrected English reading.')
for l in ['FR','EN']:
 for b in [r'A[Y]/(f^{0}_{j})',r'A^{0}[Y]/(f^{0}_{j})']:
  old='$'+b+'$. '+("L'anneau" if l=='FR' else 'The ring')
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,596))
  if num:patch('OM-SOL-1324',l,596,old,r'$\SGAReview{OM-SOL-1324}{A[Y]/(f^{0}_{j})}{A^{0}[Y]/(f^{0}_{j})}$. '+("L'anneau" if l=='FR' else 'The ring'),num)
decide('OM-OPUS-0249','misprint',"c'",'c','The scan has c-prime in the surjectivity sentence. The displayed morphism is labelled c, and the preceding sentence proves injectivity of that same c; no c-prime is defined.',True,'Restore c-prime as the printed alternative to the corrected English c.')
decide('OM-SOL-1325','duplicate report; correction applied under OM-OPUS-0249',"c'",'c','This report points to the same c-prime in the surjectivity sentence as OM-OPUS-0249. Its independently viewed print reading and correction are recorded once in the text.',False,'Covered by OM-OPUS-0249.')
for old in ["Pour démontrer que $c'$",'Pour démontrer que $c$']:
 num=sum(TEXT['FR'][s:e].count(old) for s,e in regions('FR',600))
 if num:patch('OM-OPUS-0249','FR',600,old,r"Pour démontrer que $\SGAReview{OM-OPUS-0249}{c'}{c}$",num)
patch('OM-OPUS-0249','EN',600,'To prove that\n$c$',r'To prove that'+'\n'+r"$\SGAReview{OM-OPUS-0249}{c'}{c}$",1)
