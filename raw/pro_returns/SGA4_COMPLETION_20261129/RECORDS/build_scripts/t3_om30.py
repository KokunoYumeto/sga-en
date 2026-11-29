from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; protected editorial material retained',p,a,r,False,'Exact supplied English markup retained.',True)
i='OM-SOL-1072';o=r"m\longmapsto (\gamma^{n'}m\otimes \gamma^{n''}m)_{n'+n''=n}";n=r"m=m'+m''\longmapsto (\gamma^{n'}m'\otimes \gamma^{n''}m'')_{n'+n''=n}"
decide(i,'confirmed printed misprint',o,n,'The scan applies both divided powers to unqualified m. In the direct-sum decomposition the two entries are its projections m-prime and m-double-prime, giving the two tensor factors of the following isomorphism.',True,'Add the two components of m in the corresponding English formula.',True)
for l,k in [('FR',2),('EN',1)]:patch(i,l,375,o,r'\SGAReview{'+i+'}{'+o+'}{'+n+'}',expected=k)
ro('OM-SOL-1073','Roby III 4','Roby III 9 p.262','The scan cites III 4. The supplied corrected locator is retained; the external source itself was not inspected in this check.')
i='OM-SOL-1074';decide(i,'confirmed printed misprint',"M' plat","M'' plat",'The conclusion visibly has a single prime on M. The filtered splitting result stated on p372 assumes the quotient M-double-prime flat. Both masters already use the double prime silently; mark the print/corrected distinction.',True,'Retain the correct quotient hypothesis with the explicit printed alternative.',True)
patch(i,'FR',375,"donc aussi pour $M''$ plat","donc aussi pour $\\SGAReview{"+i+"}{M'}{M''}$ plat",expected=2)
patch(i,'EN',375,"and hence also when $M''$ is flat","and hence also when $\\SGAReview{"+i+"}{M'}{M''}$ is flat",expected=1)
ro('OM-SOL-1075','Roby III 3 p.262','Roby III 8 p.262','The scan cites III 3 pg.262 for extension of scalars. The exact supplied bibliographic pair is retained; no external-source verification is claimed.')
ro('OM-SOL-1076','Dold–Puppe 4.2.3 p.233','Dold–Puppe 4.23 p.233','The scan has the extra dot in 4.2.3, unlike the earlier 4.18 numbering on the same page. The protected citation pair removes it; the external target was not inspected.')
ro('OM-SOL-1077',r'K^{\ge0}(\Aa)\text{ included in }\Aa',r'K^{\ge0}(\Aa)\text{ included in }K(\Aa)','The scan gives Aa as the inclusion target. The truncation functor immediately preceding it has source K(Aa), which supplies the target of its adjoint inclusion. Retain the existing pair.')
