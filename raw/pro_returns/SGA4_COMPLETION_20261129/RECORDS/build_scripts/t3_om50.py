from t3_scan_records import *
decide('OM-SOL-1258','record-only; original cross-reference','(1.3.12.3)','(1.3.12.4)','The final paragraph visibly cites 1.3.12.3, but its asserted biadditivity concerns the two-variable pairing in 1.3.12.4 immediately above. Original source 71766d9, Expose XVIII, already uses the protected cross-reference to 1.3.12.3; retain it and record the intended target.',False,'Preserve the corresponding English cross-reference.',True)
for i,sym,other in [('OM-SOL-1259','Ll','Mm'),('OM-SOL-1260','Mm','Ll')]:
 printed='\\'+sym+'^{\\otimes\\deg(\\'+other+')}'
 adopted='\\'+sym+'_0^{\\otimes\\deg(\\'+other+')}'
 decide(i,'misprint',printed,adopted,'The right side of the displayed formula has no subscript zero, although its left side pulls back the corresponding zero-subscript line bundle from the base. The tensor power on the base must retain that subscript.',True,'English silently has subscript zero; retain both the printed and corrected readings.')
 for l,old in [('FR',printed),('FR',adopted),('EN',adopted)]:patch(i,l,516,old,'\\SGAReview{'+i+'}{'+printed+'}{'+adopted+'}',1,1300)
decide('OM-OPUS-0231','misprint',r'\Oo_D\mathop{\otimes}^{\LL}\Oo_E=\Oo',r'\Oo_D\mathop{\otimes}^{\LL}\Oo_E=0','The right-hand glyph has the curved internal stroke of the structure-sheaf O used nearby, whereas the later vanishing formula has a plain zero. Disjoint supports force the derived tensor product to vanish. Both masters silently have zero; preserve both readings explicitly.',True,'Pair the printed structure-sheaf glyph and the zero in English.')
for l,n in [('FR',2),('EN',1)]:patch('OM-OPUS-0231',l,517,r'\Oo_{D}\displaystyle{\mathop{\otimes}^{\LL}}\Oo_{E}=0',r'\Oo_{D}\displaystyle{\mathop{\otimes}^{\LL}}\Oo_{E}=\SGAReview{OM-OPUS-0231}{\Oo}{0}',n)
