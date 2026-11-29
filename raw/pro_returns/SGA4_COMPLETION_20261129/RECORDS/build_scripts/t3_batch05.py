from t3_scan_records import *
def fix(id,l,p,o,n,e=None,prefix=600):patch(id,l,p,o,n,expected=e,prefix=prefix)
def review(id,a,b):return r'\SGAReview{'+id+'}{'+a+'}{'+b+'}'
def d(id,printed,adopted,reason,cor=False,en='Corresponding English formula already has this reading.'):
 decide(id,'reading B' if not cor else 'neither: printed misprint corrected',printed,adopted,reason,cor,en_effect=en)
def om(id,printed,adopted,reason,en='The same printed/corrected distinction is represented in English.',verdict='a misprint of the print, corrected'):
 decide(id,verdict,printed,adopted,reason,True,en_effect=en)
for id,p,old in [('DP0484',117,r'p_{Y^{\ast}}(\bar{h}^{\ast}(\bar{F}))$ est injectif'),('DP0485',117,r'R^{i}p_{Y^{\ast}}'),('DP0486',118,r'\rightarrow p_{Y^{\ast}}'),('DP0487',118,r'R^{i}p_{Y^{\ast}}')]:
 d(id,r'p_{Y\ast}',r'p_{Y\ast}','The star is a subscript of the direct-image functor beside Y, not a superscript of Y.')
 fix(id,'FR',p,old,old.replace(r'Y^{\ast}',r'Y\ast'),2,prefix=0)
# Parentheses in formulas (3) and (4).
for id,power in [('OM-SOL-0770','i'),('OM-SOL-0771','n')]:
 om(id,'A cohomology expression lacking its final closing parenthesis','The same expression with balanced parentheses','There are three opening parentheses but only two closing parentheses in the named printed term'+('s.' if power=='i' else '.'),verdict='applied as accepted')
 terms=[r'H^{i}(Y,h^{\ast}(Rp_{\ast}(\bar{F}))',r'H^{i}(Y,Rp_{Y\ast}(\bar{h}^{\ast}(\bar{F}))'] if power=='i' else [r'H^n(Y,Rp_{Y\ast}(\bar{h}^{\ast}(\bar{F}))']
 for old in terms:
  fix(id,'FR',117,old,old+review(id,'',')'),2)
  fix(id,'EN',117,old+')',old+review(id,'',')'),1)
# DP0488 joins the two distinct loci reported under one id.
d('DP0488',r'p_Y^{\ast}; H^i(\bar Y,\bar h^{\ast}(p^{\ast}(F))',r'p_Y^{\ast}; H^i(\bar Y,\bar h^{\ast}(p^{\ast}(F)))','The first group has a raised inverse-image star; the second group lacks its outer closing parenthesis. Both reports concern real, separate features.',True,en='English already has the raised star; record its silently supplied final parenthesis as a correction.')
fix('DP0488','FR',118,r'p_Y\ast(h^{\ast}(F))',r'p_Y^{\ast}(h^{\ast}(F))',2)
old=r'\bar{h}^{\ast}(p^{\ast}(F)))'
fix('DP0488','FR',118,old,old[:-1]+review('DP0488','',')'),2)
fix('DP0488','EN',118,old,old[:-1]+review('DP0488','',')'),1)
om('OM-SOL-0772',r'H^{n+1}(\bar Y,p_{Y\ast}(h^{\ast}(F))',r'H^{n+1}(\bar Y,p_Y^{\ast}(h^{\ast}(F)))','The printed star is low and the outer parenthesis is absent. An object on Y is being pulled back to barred Y, so this is the inverse-image functor and the parenthesis must close.')
pr=r'H^{n+1}(\bar{Y},p_{Y\ast}(h^{\ast}(F))';co=r'H^{n+1}(\bar{Y},p_Y^{\ast}(h^{\ast}(F)))'
fix('OM-SOL-0772','FR',118,r'H^{n+1}(\bar{Y},p_{Y^{\ast}}(h^{\ast}(F))',review('OM-SOL-0772',pr,co),2)
fix('OM-SOL-0772','EN',118,co,review('OM-SOL-0772',pr,co),1)
om('OM-SOL-0773',r'\bar F\text{ sur }X',r'\bar F\text{ sur }\bar X','The clause prints X without a bar. The same barred sheaf is on barred X in the adjoining cases and is the input of p_*, requiring the barred source.')
fix('OM-SOL-0773','FR',118,r'ind-$\LL$-groupes $\bar{F}$ sur $X$',r'ind-$\LL$-groupes $\bar{F}$ sur $'+review('OM-SOL-0773','X',r'\bar{X}')+'$',2)
fix('OM-SOL-0773','EN',118,r'is an isomorphism (respectively, for every sheaf of ind-$\LL$-groups'+'\n'+r'$\bar{F}$ on $\bar{X}$',r'is an isomorphism (respectively, for every sheaf of ind-$\LL$-groups'+'\n'+r'$\bar{F}$ on $'+review('OM-SOL-0773','X',r'\bar{X}')+'$',1)
for id in ['DP0489','DP0490']:
 decide(id,'neither: complete formula retained across the page cut',r'h^{\ast}(R^1p_{\ast}(\bar F))\longrightarrow R^1p_{Y\ast}(\bar h^{\ast}(\bar F))',r'Complete formula, printed on page 121','Page 120 ends with the words changement de base; page 121 begins with the whole formula. The masters contain the full expression and no fragment is inserted; its exponent error is addressed by OM-SOL-0776.',en_effect='English already contains the complete formula across the marker.')
om('OM-SOL-0776',r'R^1\text{ on both sides, followed by }i=0,1',r'R^i\text{ on both sides}','The exponent is the numeral 1, but the very same line requires bijectivity for i=0,1. Use the variable i in the corrected expression.')
old=r'$h^{\ast}(R^1p_{\ast}(\bar{F}))\rightarrow'+'\n'+r'R^1p_{Y^{\ast}}(\bar{h}^{\ast}(\bar{F}))$'
pr=r'h^{\ast}(R^1p_{\ast}(\bar{F}))\rightarrow R^1p_{Y\ast}(\bar{h}^{\ast}(\bar{F}))';co=pr.replace('R^1','R^i')
fix('OM-SOL-0776','FR',121,old,'$'+review('OM-SOL-0776',pr,co)+'$',2)
oldEN=r'h^{\ast}(R^ip_{\ast}(\bar{F}))\longrightarrow'+'\n'+r'R^ip_{Y\ast}(\bar{h}^{\ast}(\bar{F}))'
fix('OM-SOL-0776','EN',121,oldEN,review('OM-SOL-0776',pr.replace(r'\rightarrow',r'\longrightarrow'),co.replace(r'\rightarrow',r'\longrightarrow')),1)
for id,power in [('OM-SOL-0777',r'\circ'),('OM-SOL-0778','1')]:
 om(id,'A cohomology expression lacking its outer closing parenthesis','The same expression with its outer parenthesis closed','The printed argument contains one fewer closing parenthesis than the number of openings.',verdict='applied as accepted')
old=r'H^{\circ}(Y,R^1'+'\n'+r'p_{Y^{\ast}}(\bar{h}^{\ast}(\bar{F}))';pr=old.replace(r'Y^{\ast}',r'Y\ast')
fix('OM-SOL-0777','FR',121,old,pr+review('OM-SOL-0777','',')'),2)
oldEN=r'H^{\circ}(Y,R^1p_{Y\ast}(\bar{h}^{\ast}(\bar{F})))'
fix('OM-SOL-0777','EN',121,oldEN,oldEN[:-1]+review('OM-SOL-0777','',')'),1)
old=r'H^1(Y,p_{Y^{\ast}}(\bar{h}^{\ast}(\bar{F}))';pr=old.replace(r'Y^{\ast}',r'Y\ast')
fix('OM-SOL-0778','FR',121,old,pr+review('OM-SOL-0778','',')'),2)
oldEN=r'H^1(Y,p_{Y\ast}(\bar{h}^{\ast}(\bar{G})))'
fix('OM-SOL-0778','EN',121,oldEN,review('OM-SOL-0778',pr,oldEN),1)
om('OM-SOL-0779','l’hypothèse … faites','l’hypothèse … faite','The participle refers to the singular hypothesis, not to the plural homomorphisms inside its complement.',en='The English translation has no corresponding agreement distinction.',verdict='applied as accepted')
fix('OM-SOL-0779','FR',121,'de changement de base faites ici','de changement de base '+review('OM-SOL-0779','faites','faite')+' ici',2)
om('OM-SOL-0780','(et à fortiori H^0(… ) par','(et à fortiori H^0(… )) par','The prose parenthesis opened before et is not closed before par. Supply its closing delimiter in the corrected forms.',verdict='applied as accepted')
old=r'$H^{\circ}(X,R^1p_{\ast}(\bar{F}))$ par'
fix('OM-SOL-0780','FR',121,old,old.replace('$ par','$'+review('OM-SOL-0780','',')')+' par'),2)
oldEN=r'$H^{\circ}(X,R^1p_{\ast}(\bar{F}))$) by'
fix('OM-SOL-0780','EN',121,oldEN,oldEN.replace('$) by','$'+review('OM-SOL-0780','',')')+' by'),1)
# Missing Rp_* and parenthesis in the same central term, changed once.
d('DP0491',r'\RR\Gamma_Y(h^{\ast}(Rp_{\ast}(\bar F))',r'\RR\Gamma_Y(h^{\ast}(Rp_{\ast}(\bar F)))','The middle term visibly includes Rp_* inside h^*. Restore that omitted functor in both French branches; OM-SOL-0782 supplies the missing outer delimiter in corrected forms.',en='English already contains Rp_*; its diplomatic delimiter is recorded with OM-SOL-0782.')
om('OM-SOL-0782','The central derived-global-section term has two closing parentheses','The central term has three closing parentheses','The scan leaves the outer derived-global-section argument unclosed.',verdict='applied as accepted')
pr=r'\RR\Gamma_Y(h^{\ast}(Rp_{\ast}(\bar{F}))';co=pr+review('OM-SOL-0782','',')')
fix('DP0491','FR',122,r'\RR\Gamma_Y(h^{\ast}(\bar{F}))',co,2)
fix('OM-SOL-0782','EN',122,pr+')',co,1)
om('OM-SOL-0781',r'h^{\ast}(\bar F)',r'\bar h^{\ast}(\bar F)','The parenthetical explanation omits the bar on h, although the complex and the following injective resolution both use barred h. The sheaf lives on barred X, so barred h is required.')
fix('OM-SOL-0781','FR',122,r'$h^{\ast}(\bar{F})$) dans',r'$'+review('OM-SOL-0781',r'h^{\ast}(\bar{F})',r'\bar{h}^{\ast}(\bar{F})')+r'$) dans',2)
fix('OM-SOL-0781','EN',122,r'$\bar{h}^{\ast}(\bar{F})$) to',r'$'+review('OM-SOL-0781',r'h^{\ast}(\bar{F})',r'\bar{h}^{\ast}(\bar{F})')+r'$) to',1)
om('OM-SOL-0783','The final derived-global-section term lacks one closing parenthesis','The final term has balanced parentheses','The outer argument remains unclosed in print, as in the middle term.',verdict='applied as accepted')
old=r'\RR\Gamma_Y(Rp_{Y^{\ast}}(\bar{h}^{\ast}(\bar{F}))';pr=old.replace(r'Y^{\ast}',r'Y\ast')
fix('OM-SOL-0783','FR',122,old,pr+review('OM-SOL-0783','',')'),2)
fix('OM-SOL-0783','EN',122,pr+')',pr+review('OM-SOL-0783','',')'),1)
decide('N-3-122-1','neither: the print has a subscript direct-image star',r'p_{Y\ast}',r'p_{Y\ast}','The star in the final base-change expression is low beside Y. The French master incorrectly nests it as a superscript of Y; the same repair in the composite term accompanies OM-SOL-0783.',en_effect='English already uses the subscript direct-image star.')
fix('N-3-122-1','FR',122,r'\RR p_{Y^{\ast}}',r'\RR p_{Y\ast}',2)
d('DP0492','premier l (glyph resembles 1)',r'premier $\ell$','The typewritten vertical glyph is ambiguous between l and 1; the surrounding quotient coefficients use the prime ell. Adopt ell, doubtful as a literal glyph reading.',en='English already names the prime ell.')
fix('DP0492','FR',130,'tout nombre premier 1',r'tout nombre premier $\ell$',2)
d('DP0493',r'(\Sch)/S\longrightarrow(\Ens)',r'(\Sch)/S\longrightarrow(\Ens)','The arrow is plainly present between the two category names.',en='English already has the functor arrow.')
fix('DP0493','FR',132,r'$(\Sch)/S(\Ens)$',r'$(\Sch)/S\longrightarrow(\Ens)$',2)
d('DP0494','par M. ARTIN','par M. Artin','The word par precedes the author name.',en='Restore by before the English author name.')
fix('DP0494','FR',132,'M. Artin \n\\end{center}','par M. Artin \n\\end{center}',2)
fix('DP0494','EN',132,'M. Artin\n\\end{center}','by M. Artin\n\\end{center}',1)
d('DP0495',r'E\otimes_{\Oo_S}\Oo_{S\prime}',r'E\otimes_{\Oo_S}\Oo_{S\prime}','The tensor base is the structural sheaf O with the same sheaf notation as the neighboring factors, rather than an unrelated plain O.',en='English already has the structural-sheaf macro.')
fix('DP0495','FR',133,r'E\otimes_{O_S}',r'E\otimes_{\Oo_S}',2)
decide('DP0496','neither: the print has uppercase X at both endpoints',r'k[X_{\circ},\ldots,X_N]',r'k[X_{\circ},\ldots,X_N]','The enlarged scan shows the same capital X shape at the first and last variables, taller than the lowercase x in the preceding polynomial ring. The proposal to treat the last x as already lowercase misreads the image.',en_effect='The printed capital endpoints are retained in the English diplomatic reading through OM-SOL-0801.')
om('OM-SOL-0801',r'k[X_{\circ},\ldots,X_N]',r'k[x_{\circ},\ldots,x_N]','The reduction of the homogeneous ideal from A to its residue field uses the coordinates x_0,…,x_N named in the preceding line. Correct the inconsistent capitals at both endpoints, documenting the full printed reading.')
pr=r'k[X_{\circ},\ldots,X_N]';co=r'k[x_{\circ},\ldots,x_N]'
fix('OM-SOL-0801','FR',139,pr,review('OM-SOL-0801',pr,co),2)
fix('OM-SOL-0801','EN',139,co,review('OM-SOL-0801',pr,co),1)
