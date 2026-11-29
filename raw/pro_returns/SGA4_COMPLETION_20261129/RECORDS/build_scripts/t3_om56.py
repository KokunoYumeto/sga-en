from t3_scan_records import *
b=r'H^{0}(V,R\Hom(Rf_{!}K,L))\simeq \Hhom(k^{\ast}Rf_{!}K,k^{\ast}L)'
a=r'H^{0}(V,R\Hhom(Rf_{!}K,L))\simeq \Hom(k^{\ast}Rf_{!}K,k^{\ast}L)'
decide('OM-SOL-1304','misprint',b,a,'In formula 3.1.10.2 the scan shows an ordinary Hom inside cohomology and an underlined Hom as the final term. The sheaf Hom is required inside cohomology and the global Hom group outside it. Both are plain unpaired text in the original source.',True,'Replace the later English pair with the verified alternatives for the two Hom symbols.')
for old in [b,a]:patch('OM-SOL-1304','FR',573,old,r'\SGAReview{OM-SOL-1304}{'+b+'}{'+a+'}',1)
old=r'\SGAvar{H^{0}(V,R\Hom(Rf_{!}K,L))\simeq'+'\n '+r'\Hhom(k^{\ast}Rf_{!}K,k^{\ast}L)}{'+a+'}{EN-V01276}'
patch('OM-SOL-1304','EN',573,old,r'\SGAReview{OM-SOL-1304}{'+b+'}{'+a+'}',1)
M['N-3-573-1']={'page':573,'expose':'XVIII','image':'pages/t3/t3_pdf578.png','category':'noticed'}
decide('N-3-573-1','misprint','V=X','V=S','The sentence after 3.1.10.2 visibly has V=X. Here V is an object of the etale site of S, and the global adjunction is recovered by taking V=S. The original source has no protected pair.',True,'Replace the later English variant with the verified alternatives.')
for old in ['V=X','V=S']:patch('N-3-573-1','FR',573,'Pour $'+old+'$',r'Pour $\SGAReview{N-3-573-1}{V=X}{V=S}$',1)
patch('N-3-573-1','EN',573,r'\SGAvar{V=X}{V=S}{EN-V01914}',r'\SGAReview{N-3-573-1}{V=X}{V=S}',1)
rows=[
 ('OM-SOL-1305',r'Rf^{!}_Vk^{\ast}_XL',r'Rf^{!}_Vk^{\ast}L','The lower-left node pulls back L from S, so k-star, rather than k-X-star, is required.'),
 ('OM-SOL-1306',r'\Hom(Rf_!k^{\ast}K,k^{\ast}L)',r'\Hom(Rf_{V!}k^{\ast}_XK,k^{\ast}L)','The lower-right node must use the base-changed direct image f-V and the pullback k-X of K; the displayed localization identity on the preceding page fixes both.'),
 ('OM-SOL-1307',r'(f^{\ast}\mathcal{A},\mathcal{B})',r'(g^{\ast}\mathcal{A},\mathcal{B})','The coefficient bimodule is on S-prime; the displayed square identifies g as the map from S-prime to S.'),
 ('OM-SOL-1308',r'Rf^{!}Rg_{\ast}R\Hom_{\mathcal{B}}(M,L)',r'Rf^{!}Rg_{\ast}R\Hhom_{\mathcal{B}}(M,L)','The target is a complex of sheaves, so its Hom must be the sheaf Hom, as in the underived formula 3.1.11.3 immediately above.'),
 ('OM-SOL-1311',r"f'^{\ast}M\otimes_{\Aa}g'^{\ast}K",r"f'^{\ast}M\otimes^{L}_{\Aa}g'^{\ast}K",'The lower-left node visibly omits L from the tensor product. The adjacent adjunction and the other two bottom nodes use the derived tensor product.')]
for i,b,a,why in rows:
 decide(i,'misprint',b,a,why+' The original source has no paired reading at this locus.',True,'Carry the same printed/corrected alternatives into English; later diagram variants do not create an original-human protection.')
 for l in ['FR','EN']:
  for old in [b,a]:
   num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,574))
   if num:patch(i,l,574,old,r'\SGAReview{'+i+'}{'+b+'}{'+a+'}',num)
