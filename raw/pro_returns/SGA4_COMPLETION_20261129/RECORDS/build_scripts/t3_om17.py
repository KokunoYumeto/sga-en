import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
id='OM-SOL-0933'
old=r'\Hom_{\Aa_{2},f}(X,Y)';new=r'\Hom_{\Aa_{2},f}(F(X),F(Y))'
decide(id,'confirmed print misprint',old,new,'The final displayed target on the scan still uses X,Y. They are objects of Aa_1; the functor induces morphisms in Aa_2 between F(X),F(Y). Correct both arguments.',True,'Same typed target correction in English.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,286,old,r'\SGAReview{'+id+'}{'+old+'}{'+new+'}',n)
ro('OM-SOL-0934','CD 1.1','Existing CD 1.1 / I 1.1.1 pair','The scan prints CD 1.1. Retain the exact supplied citation pair; the page check establishes the printed reading and does not claim to verify the external reference.')
for id in ['OM-OPUS-0188','OM-SOL-0937']:
 ro(id,r"et soit (f^*Y',f^*Y).",r"(f^*Y',f^*Y,X'') a distinguished triangle in Aa_x",'The printed sentence stops after a pair of objects, without specifying the third vertex or its distinguished triangle. The diagram immediately below supplies X-double-prime; preserve the already supplied explanatory completion and its printed alternative exactly.')
ro('OM-SOL-0938','Two sides absent from the central triangle','Existing whole-diagram pair with both central arrows restored','The central f*Y-prime to f*Y and f*Y to f*Y-double-prime sides are not drawn on the scan. The protected whole-diagram alternative restores the intended triangle; retain it exactly.')
id='OM-SOL-0941';old=r"\Aa'(S^{-1})\longrightarrow";new=r"\Aa'({S'}^{-1})\longrightarrow"
decide(id,'confirmed print misprint',r"\Aa'(S^{-1})",r"\Aa'({S'}^{-1})",'The source of (2.3.1) prints S without a prime. The preceding sentence defines S-prime as the inverse image system in Aa-prime and explicitly factors through Aa-prime(S-prime inverse). Correct this source only; the independent protected right-hand reading remains untouched.',True,'Correct the unprotected left source; preserve the existing right-side editorial pair exactly.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,293,old,r'\SGAReview{'+id+r"}{\Aa'(S^{-1})}{\Aa'({S'}^{-1})}\longrightarrow",n)
