from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; protected editorial material retained',p,a,r,False,'Exact supplied English pair retained.',True)
def fix(i,p,o,n,r):
 decide(i,'confirmed printed misprint',o,n,r,True,'Apply the same mathematical correction in English.',True)
 for l,k in [('FR',2),('EN',1)]:patch(i,l,p,o,r'\SGAReview{'+i+'}{'+o+'}{'+n+'}',expected=k)
fix('OM-SOL-1029',337,"K'_{2}={f'}^{\\ast}L\\otimes g^{\\ast}K","K'_{2}={f'}^{\\ast}L\\otimes {g'}^{\\ast}K",'The scan has unprimed g in the definition of K-prime_2. The tensor product is on X-prime and requires g-prime-star K, as in the diagram below.')
ro('OM-SOL-1030',r'\varphi_K:L\overset{\LL}{\otimes}Lg^*K',r'\varphi_K:L\overset{\LL}{\otimes}\LL g^*Rf_*K','The scan omits Rf-star before K and uses plain L before the pullback. The protected human alternatives supply both required functor corrections.')
fix('OM-SOL-1031',339,"R^{q}f'_{\\ast}({f'}^{\\ast}L\\otimes g^{\\ast}K)","R^{q}f'_{\\ast}({f'}^{\\ast}L\\otimes {g'}^{\\ast}K)",'The first displayed target contains g-star K in print. Pullback of K from X to X-prime requires g-prime-star.')
i='OM-SOL-1033';decide(i,'confirmed printed misprint',r'\varphi^q\text{ is the filtered direct limit}',r'\varphi_s^q\text{ is the filtered direct limit}','The scan omits s in the sentence about the colimit of the maps for L_s,i. Those maps are the maps on the fiber at s, so their colimit is phi_s^q.',True,'Add the fiber subscript in the colimit sentence.',True)
patch(i,'FR',339,'La flèche $\\varphi^{q}$ est donc limite','La flèche $\\SGAReview{'+i+'}{\\varphi^{q}}{\\varphi^{q}_s}$ est donc limite',expected=2)
patch(i,'EN',339,'The morphism $\\varphi^{q}$ is therefore the direct','The morphism $\\SGAReview{'+i+'}{\\varphi^{q}}{\\varphi^{q}_s}$ is therefore the direct',expected=1)
ro('OM-SOL-1034',r'\varphi\text{ is an isomorphism}',r'\varphi^q\text{ is an isomorphism}','The final printed symbol has no q. The immediately preceding argument proves that the degree-q sheaf map is an isomorphism from its stalks; retain the supplied exponent pair.')
ro('OM-SOL-1036','(IV followed by a blank)','IV 11.3.1','The scan visibly leaves the reference after IV blank. The supplied completed cross-reference is protected and retained; the target scan was not rechecked for this record.')
