from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; protected editorial material retained',p,a,r,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-1079',r'B^{b,\ge0}(A)',r'C^{b,\ge0}(A)','The opening line prints B, but the following lemma names the same bounded flat complexes as objects of C. The supplied category-letter pair is retained.')
ro('OM-SOL-1081',r'H^i_\alpha:K^i_\alpha\to L^i_{\beta(\alpha)}',r'H^i_\alpha:K^i_\alpha\to L^{i-1}_{\beta(\alpha)}','The scan has degree i on both sides of the homotopy component. The identity f=dH+Hd requires H to lower cohomological degree by one; retain the protected exponent pair.')
decide('OM-OPUS-0201','confirmed; duplicate of OM-SOL-1082 and OM-SOL-1083',r'\Sym_S(X)\text{ twice}',r'\Sym^k_S(X)\text{ twice}','Both occurrences in 5.5.7.1 omit the superscript k in the scan, although the preceding paragraph and the k-tuple description fix the degree. The two individual reports carry the patches.',False,'Handled by OM-SOL-1082 and OM-SOL-1083.',True)
for i,where in [('OM-SOL-1082','first'),('OM-SOL-1083','second')]:
 decide(i,'confirmed printed misprint',r'\Sym_S(X)',r'\Sym^k_S(X)',f'The {where} occurrence in 5.5.7.1 visibly omits k. The points are represented by k-tuples, so the symmetric power is of degree k.',True,'Make the silently supplied k explicit as a print/corrected alternative.',True)
 if where=='first':
  patch(i,'FR',383,r'$\Sym_{S}(X)$ à',r'$\SGAReview{'+i+r'}{\Sym_{S}(X)}{\Sym^{k}_{S}(X)}$ à',expected=2)
  patch(i,'EN',383,r'A point $x$ of $\Sym^k_S(X)$',r'A point $x$ of $\SGAReview{'+i+r'}{\Sym_S(X)}{\Sym^k_S(X)}$',expected=1)
 else:
  patch(i,'FR',383,r'point géométrique de $\Sym_{S}(X)$.',r'point géométrique de $\SGAReview{'+i+r'}{\Sym_{S}(X)}{\Sym^{k}_{S}(X)}$.',expected=2)
  patch(i,'EN',383,r'a geometric point of $\Sym^k_S(X)$.',r'a geometric point of $\SGAReview{'+i+r'}{\Sym_S(X)}{\Sym^k_S(X)}$.',expected=1)
i='OM-SOL-1084';decide(i,'confirmed printed misprint',r'\Aa_S',r'\Aa_s','The ring subscript is upper-case S in the scan. These are tensor products of stalks at geometric points over s, so their common coefficient ring is the stalk Aa_s.',True,'Use the geometric stalk index s in corrected English.',True)
patch(i,'FR',383,r'pris sur $\Aa_{S}$',r'pris sur $\SGAReview{'+i+r'}{\Aa_{S}}{\Aa_s}$',expected=2)
patch(i,'EN',383,r'taken over $\Aa_S$',r'taken over $\SGAReview{'+i+r'}{\Aa_S}{\Aa_s}$',expected=1)
i='OM-SOL-1085';decide(i,'confirmed printed misprint',r'n_i-i_\alpha',r'n_\alpha-i_\alpha','The displayed exponent in the second tensor product has n_i rather than n_alpha. Each tensor factor belongs to the point y_alpha and must use its own multiplicity n_alpha.',True,'Use the same multiplicity index alpha in the English formula.',True)
patch(i,'FR',386,r'\Gamma^{n_{i}-i_{\alpha}}',r'\Gamma^{\SGAReview{'+i+r'}{n_i-i_{\alpha}}{n_{\alpha}-i_{\alpha}}}',expected=2)
patch(i,'EN',386,r'\Gamma^{n_i-i_\alpha}',r'\Gamma^{\SGAReview{'+i+r'}{n_i-i_\alpha}{n_\alpha-i_\alpha}}',expected=1)
ro('OM-SOL-1086','5.5.2.6.2','5.5.2.6.1','The scan points to the filtered associated-graded formula .2; the split direct-sum isomorphism invoked here is .1, inspected on p375. Retain the protected reference pair.')
ro('OM-SOL-1087',r'\underset n\simeq',r'\simeq','An isolated n is visibly placed below the adjunction isomorphism. It is not part of the Hom adjunction and is removed by the supplied human pair, retained here.')
