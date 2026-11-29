from t3_scan_records import *
decide('OM-SOL-1269','misprint',r'\ch^{\flat}(\Ss)',r'\Ch^{\flat}(\Ss)','The scan starts the category name with a lowercase c. The paragraph defines a category of Picard stacks, distinct from the lowercase ch functor just used above; the supplied adjacent continuation consistently names that category Ch. Both masters already have the capitalized name.',True,'Pair the lowercase printed name with the category name already used in English.')
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-1269',l,528,r'\Ch^{\flat}(\Ss)',r'\SGAReview{OM-SOL-1269}{\ch^{\flat}(\Ss)}{\Ch^{\flat}(\Ss)}',n)
decide('OM-OPUS-0236','misprint',r'\tau_{\leq1}R\Hhom(\tau_{<0}Rf_{2*}\GG_m[1],G)',r'\tau_{\leq1}R\Hhom(\tau_{\leq0}Rf_{2*}\GG_m[1],G)','The lower left inner truncation has a strict less-than sign, unlike the inner truncation in the upper left vertex. The vertical arrow changes f_1 to f_2 and must retain the same truncation; the outer bound remains at most 1. Pair only the inner strict versus nonstrict bound.',True,'The English diagram silently has the nonstrict bound; preserve both versions.')
for l,n in [('FR',2),('EN',1)]:
 a,b=next(regions(l,535));t=TEXT[l];s=t.index(r'\xymatrix@R=1.75cm{',t.index(r'\etiquette[1.5.3.6]',a,b),b);e=t.index('}}\\leqno',s,b)+1
 old=t[s:e];printed=old.replace(r'\tau_{\leq 0} Rf_{2\ast}',r'\tau_{<0} Rf_{2\ast}');assert printed!=old
 patch('OM-OPUS-0236',l,535,old,r'\SGAReview{OM-OPUS-0236}{'+printed+'}{'+old+'}',n)
decide('OM-SOL-1271','misprint',r"R'f_*G",r'R^1f_*G','The central term of the exact sequence has a raised prime, shorter than the numeral 1 in the preceding Ext and R^1 terms. The sequence computes first cohomology and requires exponent 1. Both masters silently have that exponent.',True,'Expose the printed prime and corrected exponent in English.')
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-1271',l,535,r'R^1f_{\ast}G\longrightarrow',r"\SGAReview{OM-SOL-1271}{R'f_{\ast}G}{R^1f_{\ast}G}\longrightarrow",n)
decide('OM-OPUS-0237','misprint',r"m'_1=m_i\otimes1",r"m'_i=m_i\otimes1",'The scan has numeral 1 on the primed section while the right-hand section has index i. The following formula is indexed by i throughout, so the new section must carry the same variable index. Both masters silently use i.',True,'Pair the printed numeral and corrected index in English.')
for l,n in [('FR',2),('EN',1)]:patch('OM-OPUS-0237',l,539,r"m'_{i}=m_{i}\otimes 1",r"\SGAReview{OM-OPUS-0237}{m'_{1}}{m'_{i}}=m_{i}\otimes 1",n)
decide('OM-OPUS-0239','misprint',r'\Ll|f^{-1}(U)\text{ in (II)}',r'\Ll|\bar f^{-1}(U)\text{ in (II)}','The first paragraph of p539 has no bar over f in the restriction. The sections are those of a line bundle on the compactification bar X, so the inverse image must use its structure map bar f. Both masters silently supply the bar at this place.',True,'Pair the unbarred printed restriction with the barred English expression.')
for l,n,tail in [('FR',2,'telle que les'),('EN',1,'such that the')]:
 old=r'$\Ll|\bar{f}^{-1}(U)$ '+tail+'\ntriples'
 new=r'$\Ll|\SGAReview{OM-OPUS-0239}{f}{\bar{f}}^{-1}(U)$ '+tail+'\ntriples'
 patch('OM-OPUS-0239',l,539,old,new,n)
