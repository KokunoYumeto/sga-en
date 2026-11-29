from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; explicit task restriction',p,a,r,False,'Supplied English editorial material retained under the record-only instruction.',True)
ro('OM-SOL-1218',r'R^+\bar u_{f_1+};\ L^+\bar r^+;\ \pi_1^{p+}',r'R^+\bar u_{f_1*};\ L^+\bar r^*;\ \pi_1^{p*}','The plus signs are visible in the p471 chain and in spectral sequence 7.1.9.2 on p474. These positions denote direct or inverse image, as the adjoining formulas show. Both pages were viewed; retain the explicit record-only stars.')
ro('OM-SOL-1219','(7.1.4.3)','(7.1.4.1.3)','The scan cites 7.1.4.3 after un diagramme. The supplied target is the earlier pseudo-compactification diagram; preserve the explicitly record-only reference. Its target page was not newly inspected for this item.')
ro('OM-SOL-1220','(7.1.4.4)','(7.1.4.2.1)','The scan prints 7.1.4.4 after du type. The supplied target is the diagram used for the composition construction; preserve the explicitly record-only reference. Its target page was not newly inspected for this item.')
decide('OM-OPUS-0215','accept; duplicate of OM-SOL-1222',r'Rf_!\circ Rg_!',r'R^+f_!\circ R^+g_!','The proof repeats the isomorphism displayed above but omits both plus superscripts on its target. The correction is applied once under OM-SOL-1222.',False,'Covered by the paired English correction OM-SOL-1222.')
decide('OM-SOL-1222','misprint',r'Rf_!\circ Rg_!',r'R^+f_!\circ R^+g_!','Both target plus superscripts are absent in the proof sentence, although the isomorphism at the top of the same page displays them. Restore the visible printed reading in the diplomatic form and the bounded-below functors in the corrected form.',True,'Both superscripts were silently present in English; pair the print and corrected targets.')
for l,tail,n in [('FR','$ est compatible',2),('EN','$ is compatible',1)]:
 old=r'R^{+}f_{!}\circ R^{+}g_{!}'+tail
 new=r'\SGAReview{OM-SOL-1222}{Rf_{!}\circ Rg_{!}}{R^{+}f_{!}\circ R^{+}g_{!}}'+tail
 patch('OM-SOL-1222',l,473,old,new,n)
decide('OM-SOL-1223','misprint',r'T_3 (second row, left vertex)',r'T_6 (second row, left vertex)','The scan repeats T_3 in the first and second rows for two distinct intermediate compactifications. The six auxiliary vertices otherwise use T_1 through T_5; naming the remaining second-row vertex T_6 removes the collision without changing any map.',True,'Use the same paired diagram vertex in English.')
for l,n in [('FR',2),('EN',1)]:
 a,b=next(regions(l,473));t=TEXT[l];start=t.index(r'\xymatrix{',t.index(r'\etiquette[7.1.6.1]',a,b),b);end=t.index(r'}}\leqno',start,b)+1
 old=t[start:end]; new=old.replace(r'& T_3 \ar[rd]  & T_2',r'& T_6 \ar[rd]  & T_2');assert old!=new
 patch('OM-SOL-1223',l,473,old,r'\SGAReview{OM-SOL-1223}{'+old+'}{'+new+'}',n)
decide('OM-SOL-1224','record-only; original cross-reference','(7.1.4.4)','(7.1.4.2.1)','The final sentence visibly cites 7.1.4.4. The original source 71766d9, Expose XVII, Proposition 7.1.6 already encodes it as a human cross-reference, so retain that markup and record the supplied diagram target. The target page was not newly inspected for this item.',False,'Keep the corresponding English cross-reference.',True)
ro('OM-SOL-1225',r'L^+\bar u_{p_1}^{+}(K^{\bigdot})',r'L^+\bar u_{\pi_1}^{*}(K^{\bigdot})','The scan uses p_1 and a plus exponent in the final parenthesis, while the construction names its proper map pi_1. The supplied pair corrects the exponent but leaves the p_1 name. Record the complete intended expression without changing the explicitly protected place.')
