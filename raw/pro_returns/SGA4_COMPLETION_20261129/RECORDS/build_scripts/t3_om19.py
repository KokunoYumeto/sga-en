import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
for id in ['OM-OPUS-0191','OM-SOL-0954']:
 ro(id,'5.3','Existing 5.3 / 6.1 reference pair','The introduction prints 5.3 in the reference for proper direct images of sheaves on schemes. Preserve the supplied exact reference pair; this record verifies the visible reading.')
ro('OM-SOL-0956','Q × P × Z','(Q ×_S P) ×_S Z','The top diagram vertex omits both base subscripts on the scan. The sentence immediately below identifies the target as the iterated fiber product over S. Retain the protected whole-diagram pair which supplies those bases.')
M['N-3-306-1']={'page':306,'expose':'XVII','image':'pages/t3/t3_pdf311.png','category':'noticed'}
ro('N-3-306-1','f=fh','f=gh','The scan visibly reads f=fh after the diagram. The successive arrows are X ->[h] Y ->[g] Z, so their composite is gh. This was not an assigned report, but both supplied masters already preserve the printed/corrected distinction; retain their exact existing readings.')
ro('OM-SOL-0957','j quasi-fini séparé',"j' quasi-fini séparé",'The scan omits the prime here although the factorization just introduced is f=pj-prime, and the next sentence factors j-prime. Preserve the exact supplied prime insertion pair.')
ro('OM-SOL-0958','unlabelled Z -> Y','Z ->[g] Y','The vertical arrow Z to Y in (3.2.5.2) is unlabelled on the scan. The compactification is of the pair (f,g); retain the existing whole-diagram label correction.')
ro('OM-SOL-0959','unheaded oblique segment labelled g-bar','arrow g-bar toward Y','The g-bar oblique segment in (3.2.5.2) has no arrowhead on the scan. It represents the proper morphism toward Y. Retain the exact supplied whole-diagram pair.')
ro('OM-SOL-0960',"h,h',h'' on the top horizontal row", "k,k',k'' on the top horizontal row",'The three horizontal immersions in (3.2.5.3) are printed with h labels, colliding with the vertical h and its barred proper extensions. Preserve the supplied whole-diagram pair using k labels for the immersions.')
for id,pos,sub in [('OM-SOL-0961','first','i'),('OM-SOL-0962','second','3'),('OM-SOL-0963','third','3'),('OM-SOL-0964','fourth','i')]:
 ro(id,'(3.2.4.2)_'+sub,'(3.2.5.2)_'+sub,'The '+pos+' reference in Proposition 3.2.6(iii) visibly prints 3.2.4.2. The pair-compactification diagram above is numbered 3.2.5.2. Preserve the exact supplied reference pair.')
