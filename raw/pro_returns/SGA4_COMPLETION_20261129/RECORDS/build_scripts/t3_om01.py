from t3_scan_records import *
decide('OM-SOL-0685','correct-print-misprint','quaternion algebra over Z','quaternion algebra over Q','The image has Z. The endomorphism ring is a maximal Z-order in the rational quaternion algebra; the ambient algebra is over Q. The subsequent tensor product A tensor_Z R correctly keeps Z.',True)
patch('OM-SOL-0685','FR',2,'quaternions définie sur\n$\\ZZ$','quaternions définie sur\n$\\SGAReview{OM-SOL-0685}{\\ZZ}{\\QQ}$',2)
patch('OM-SOL-0685','EN',2,'algebra over $\\ZZ$','algebra over $\\SGAReview{OM-SOL-0685}{\\ZZ}{\\QQ}$',1)
for id,pr,ad in [('OM-OPUS-0150',"R^q u_*F prime on T",'R^q u_*F on T prime'),('OM-SOL-0687',"R^qu_*F'",'R^qu_*F'),('OM-SOL-0688','on T','on T prime')]:
 decide(id,'protected-existing-correction',pr,ad,'The image confirms the wrong prime placement. The direct image takes F on T to the target topos T prime; existing corrected branches already implement this.',apparatus=True)
decide('OM-OPUS-0151','duplicate-confirmed','Sentence ends after consequence of','See OM-SOL-0689','The image confirms the unfinished sentence. Retain it in every body form; see the independent apparatus explanation under OM-SOL-0689.',False,apparatus=True)
decide('OM-SOL-0689','retain-printed-lacuna-with-independent-explanation','La deuxième assertion est une conséquence de','Retain the unfinished printed sentence; independent explanation in apparatus only','The print really stops at de. The displayed claim in 1.2(iii) is precisely commutation of cohomology with the indicated filtered colimit. Our independent explanation belongs only in the apparatus; the unfinished printed sentence remains in every body form.',False,'Retain the unfinished sentence; independent explanation only in apparatus.',apparatus=True)
for id,pr,ad,why in [
 ('OM-SOL-0690',r'a(u dot P)',r'a(u dot P prime)','The inverse-image argument is the presheaf P prime; the existing correction supplies the prime.'),
 ('OM-SOL-0694','G times_S G','G times_X G','All sheaves and the represented diagonal relation are over X; the existing correction supplies X.'),
 ('OM-SOL-0696',"ell=(N',J)","ell=(J,N')",'The ordered pairs were defined with J first; the existing correction agrees.'),
 ('OM-SOL-0697','group subsheaf F_J','group subsheaf F_J bar','The image separates the set subsheaf from the generated group subsheaf; the existing corrected branch names the latter with a bar.'),
 ('OM-SOL-0699','Blank reference after définie dans','Existing VI 6.3 reference','The scan has a blank; the supplied reference is already protected editorial markup.'),
 ('OM-OPUS-0155','Union of T_i is X, twice','Union of T_i is Y, twice','The image confirms both X occurrences; these are images in the target Y, and the corrected branch already repairs both.'),
 ('OM-SOL-0700','Y_i constructible in X','Y_i constructible in Y','The statement partitions Y; its corrected branch already repairs the ambient scheme.'),
 ('OM-SOL-0701','Union of T_i is X','Union of T_i is Y','The image confirms X; the images T_i cover the target Y by surjectivity, as already corrected.'),
 ('OM-SOL-0702','X is a finite union of T_i','Y is a finite union of T_i','The image confirms X; the same target Y is used in the corrected branch.')]:
 decide(id,'protected-existing-correction',pr,ad,why+' The print was visually checked; preserve the existing editorial change.',apparatus=True)
decide('OM-SOL-0695','correct-print-misprint',r"\ell=(H',J)",r"\ell=(J,H')",'The pair was defined earlier on the same page as (J,H prime). The later reversal is a genuine indexing slip.',True)
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-0695',l,13,r"\ell=(H',J)",r"\ell=\SGAReview{OM-SOL-0695}{(H',J)}{(J,H')}",n)
decide('OM-SOL-0704','correct-print-misprint','f=gh','f=hg','The displayed factorization has g_i followed by h_i. With the usual right-to-left composition convention, the composite is hg.',True)
patch('OM-SOL-0704','FR',16,'est de la forme $gh$','est de la forme $\\SGAReview{OM-SOL-0704}{gh}{hg}$',2)
patch('OM-SOL-0704','EN',16,'form\n$gh$','form\n$\\SGAReview{OM-SOL-0704}{gh}{hg}$',1)
decide('OM-SOL-0706','retain-print-reading','c(F_Q)=c(F_P)','c(F_Q)=c(F_P)','The scan clearly has c. In this cardinality argument c is a transparent abbreviation for cardinality; replacing it by card is an explanatory normalization, not a demonstrated misprint. Retain the printed notation.')
decide('OM-SOL-0707','correct-print-misprint','every sheaf of sets, unnamed','every sheaf F of sets','The conclusion uses F but the quantified sheaf in (i) has no name in print. Supplying F removes the unbound notation.',True)
patch('OM-SOL-0707','FR',23,"et tout faisceau d'ensembles",r"et tout faisceau\SGAReview{OM-SOL-0707}{}{ $F$} d'ensembles",2)
patch('OM-SOL-0707','EN',23,'and every constructible sheaf of sets',r'and every constructible sheaf\SGAReview{OM-SOL-0707}{}{ $F$} of sets',1)
decide('OM-SOL-0708','correct-print-misprint',r'C_{bar Z_i}',r'C_{i bar Z_i}','The constant sheaf is indexed by C_i throughout the paragraph and on the right side of this equality. Its missing i on the left is a print omission.',True)
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-0708',l,24,r'C_{\bar{Z}_i}',r'\SGAReview{OM-SOL-0708}{C_{\bar{Z}_i}}{C_{i\bar{Z}_i}}',n)
decide('OM-SOL-0712','reject-report','mu_n','mu_n','The image reads n, as do both masters. The proposed m-to-n correction is based on a mistaken reading; no change is needed.')
decide('OM-SOL-0713','correct-print-misprint',r"d'",'d','The last composite in (5.3 prime) is induced on cohomology by the multiplication-by-d composite in (5.3). No distinct d prime is defined; the adjacent proper-support version also has d.',True)
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-0713',l,38,r"\ar@/_2pc/[rr]_{d'}",r"\ar@/_2pc/[rr]_{\SGAReview{OM-SOL-0713}{d'}{d}}",n)
decide('OM-SOL-0714','correct-print-misprint','g becomes constant','G becomes constant','The locally constant sheaf being trivialized is G. Lowercase g denotes the covering group, which is already fixed.',True)
patch('OM-SOL-0714','FR',39,'tel que $g$ devienne constant',r'tel que $\SGAReview{OM-SOL-0714}{g}{G}$ devienne constant',2)
patch('OM-SOL-0714','EN',39,'such that $g$ becomes constant',r'such that $\SGAReview{OM-SOL-0714}{g}{G}$ becomes constant',1)
