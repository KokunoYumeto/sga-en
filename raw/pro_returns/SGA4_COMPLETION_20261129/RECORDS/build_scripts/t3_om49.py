from t3_scan_records import *
decide('OM-OPUS-0226','misprint','(i) proper-base-change argument, followed by (ii) Zariski-cohomology argument','(ii) proper-base-change argument, followed by (i) Zariski-cohomology argument','The printed proof paragraphs have the opposite case numbers to their subjects: the list assigns quasi-coherent modules to (i) and etale torsion to (ii). The masters silently reorder the arguments. Preserve the printed order and pair just the two erroneous numbers; all cross-reference tokens remain identical.',True,'Restore the printed paragraph order in English and pair the two case numbers.')
for l,n in [('FR',2),('EN',1)]:
 a,b=next(regions(l,500));t=TEXT[l]
 head='Dans le cas (i),' if l=='FR' else 'In case (i),'
 endhead=r'\subsection'
 s=t.index(head,a,b);e=t.index(endhead,s,b)
 old=t[s:e];paras=old.strip().split('\n\n');assert len(paras)==2
 z,proper=paras
 if l=='FR':
  proper=proper.replace('Dans le cas (ii),',r'Dans le cas (\SGAReview{OM-SOL-1250}{i}{ii}),',1)
  z=z.replace('Dans le cas (i),',r'Dans le cas (\SGAReview{OM-SOL-1251}{ii}{i}),',1)
 else:
  proper=proper.replace('In case (ii),',r'In case (\SGAReview{OM-SOL-1250}{i}{ii}),',1)
  z=z.replace('In case (i),',r'In case (\SGAReview{OM-SOL-1251}{ii}{i}),',1)
 patch('OM-OPUS-0226',l,500,old,proper+'\n\n'+z+'\n\n',n)
for i,p,a,r in [('OM-SOL-1250','(i)','(ii)','The proper-base-change argument applies to the etale torsion case, numbered (ii) in the same-page list.'),('OM-SOL-1251','(ii)','(i)','The Zariski-cohomology argument applies to the quasi-coherent case, numbered (i) in the same-page list.')]:
 decide(i,'misprint; applied with OM-OPUS-0226',p,a,'The printed numeral is '+p+'. '+r+' Its paired correction is included in the common paragraph-order patch.',True,'Applied in the English paragraph pair under OM-OPUS-0226.')
decide('OM-OPUS-0227','misprint','No relation sign before the final line',r'\simeq','The final line begins directly with the first torsor summand. It continues a chain obtained by rewriting the canonical torsor isomorphism 1.3.3.3. Supply the isomorphism relation, retaining its absence in the diplomatic form.',True,'Replace the silently supplied equals sign by a paired absent/isomorphic sign in English.')
for l,n in [('FR',2),('EN',1)]:patch('OM-OPUS-0227',l,503,r'= p^{\ast}_{12}\langle \Ll_{1},K]',r'\SGAReview{OM-OPUS-0227}{}{\simeq} p^{\ast}_{12}\langle \Ll_{1},K]',n)
decide('OM-SOL-1254','accept omission; use isomorphism as in OM-OPUS-0227','No relation sign before the final line',r'\simeq','The scan confirms the missing relation sign. Because the expressions are torsors and the preceding displayed relation is a canonical isomorphism, adopt the isomorphism sign rather than literal equality. Applied once under OM-OPUS-0227.',False,'Covered by OM-OPUS-0227.')
decide('OM-SOL-1256','misprint',r'\Ll\text{ on }X\text{ in the second bullet}',r'\Ll\text{ on }Y\text{ in the second bullet}','The second bullet visibly places the invertible sheaf on X, but its formula immediately pulls it back along u:X to Y. It must therefore be on Y. The first bullet correctly has X and is left as printed in French.',True,'Pair X/Y in the second bullet; also repair the independent first-bullet English mistranscription recorded as N-3-508-1.')
patch('OM-SOL-1256','FR',508,'Pour $\\Ll$ faisceau inversible sur $X$ et $K$ un\n$G_{X}$-torseur','Pour $\\Ll$ faisceau inversible sur $\\SGAReview{OM-SOL-1256}{X}{Y}$ et $K$ un\n$G_{X}$-torseur',2)
patch('OM-SOL-1256','EN',508,'For $\\Ll$ an invertible sheaf on $X$ and $K$ a\n$G_{X}$-torsor','For $\\Ll$ an invertible sheaf on $\\SGAReview{OM-SOL-1256}{X}{Y}$ and $K$ a\n$G_{X}$-torsor',1)
M['N-3-508-1']={'page':508,'expose':'XVIII','image':'pages/t3/t3_pdf513.png','category':'noticed'}
decide('N-3-508-1','transcription fix in English','First bullet: invertible sheaf on X','First bullet: invertible sheaf on X','The scan and French both place the first-bullet invertible sheaf on X; English alone gives Y. Its norm from X to Y in the following formula confirms the source. Restore X in every English form.',True,'Ordinary English replacement Y to X, distinct from the printed second-bullet misprint.')
patch('N-3-508-1','EN',508,'For $\\Ll$ an invertible sheaf on $Y$ and $K$ a\n$G_{Y}$-torsor','For $\\Ll$ an invertible sheaf on $X$ and $K$ a\n$G_{Y}$-torsor',1)
