from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; explicit task restriction',p,a,r,False,'Supplied English editorial material retained under the record-only instruction.',True)
ro('OM-SOL-1169','6.3.4.3','6.3.4.2','The canonical-element reference at the top of p449 prints 6.3.4.3. Record the printed locator and preserve the existing cross-reference under the explicit record-only instruction.')
i='OM-SOL-1175';decide(i,'confirmed printed omission',r'g a section of G on Y',r'g a section of u_*G_X on Y','The equivariance condition prints G for the local section acting on u_*K. The contracted-product formula on the same page uses u_*G_X as the acting sheaf, which also is the domain of the trace applied to g.',True,'Supply the acting direct-image sheaf in the same place.',True)
patch(i,'FR',451,r'(au sens fppf) de $G$ sur',r'(au sens fppf) de $\SGAReview{'+i+r'}{G}{u_{\ast}G_X}$ sur',expected=2)
patch(i,'EN',451,r'(in the fppf sense) of $G$ on',r'(in the fppf sense) of $\SGAReview{'+i+r'}{G}{u_{\ast}G_X}$ on',expected=1)
ro('OM-SOL-1176','6.3.20','6.3.21','The paragraph prints 6.3.20 for the trace functor just constructed in the proposition 6.3.21. The report is record-only and the supplied reference pair remains intact.')
ro('OM-SOL-1177',r'u_*K',r'f_*K','The lemma consistently uses f and f_n but prints u_*K in the section condition. Its displayed alpha has source f_*K. Retain the supplied record-only correction.')
