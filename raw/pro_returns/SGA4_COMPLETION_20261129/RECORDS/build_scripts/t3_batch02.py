from t3_scan_records import *

def fix(id,l,p,o,n,e=None):return patch(id,l,p,o,n,expected=e)

def summary(p,ex,id,fr,en):
 for lang,txt in [('FR',fr),('EN',en)]:
  fragment='% AI-transcribed from the printed page.' if lang=='FR' else '% AI-translated from the AI transcription of the printed page.'
  fragment+='\n\\noindent\\textbf{'+('Sommaire' if lang=='FR' else 'Contents')+'}\\par\n\\begin{enumerate}\n'+''.join('\\item '+x+'\n' for x in txt)+'\\end{enumerate}\n\n'
  path=OUT.parent.parent/'TRANSCRIBED_PAGES'/f't3_p{p:03}_{ex}_summary_{lang}.tex';path.write_text(fragment)
  old='\\setcounter{pageoriginal}{'+str(p-1)+'}'
  fix(id,lang,p,old,fragment+old,2 if lang=='FR' else 1)

frX=['Introduction','Résultats auxiliaires pour un corps',"Corps des fractions d'un anneau strictement local",r'Dimension cohomologique : cas $\ell$ inversible dans $\Oo_X$',r'Dimension cohomologique : cas $\ell=p$.',r'Dimension cohomologique pour un préschéma de type fini sur $\Spec\ZZ$.']
enX=['Introduction','Auxiliary results for a field','Fraction field of a strictly local ring',r'Cohomological dimension: the case where $\ell$ is invertible in $\Oo_X$',r'Cohomological dimension: the case $\ell=p$.',r'Cohomological dimension for a prescheme of finite type over $\Spec\ZZ$.']
decide('DP0442','reading A','Sommaire, six entries',frX,'The page prints the heading and all six entries; the second says pour un corps whereas the later section heading says sur un corps.',en_effect='Insert translated contents in all English forms.')
summary(43,'X','DP0442',frX,enX)
decide('DP0443','reading B','par M. ARTIN','par M. Artin','The word par appears immediately before the author name.',en_effect='Restore by before the author name.')
for l,n in [('FR','par M. Artin'),('EN','by M. Artin')]:fix('DP0443',l,43,'M. Artin\n\\end{center}',n+'\n\\end{center}',2 if l=='FR' else 1)
decide('N-3-43-1','neither: the print reads premiers résultats','premiers résultats','premiers résultats','The title visibly has plural premiers; the corrected French branch accidentally has premier.',en_effect='English first results already agrees.')
fix('N-3-43-1','FR',43,'Dimension cohomologique : premier résultats','Dimension cohomologique : premiers résultats',1)
for id,p in [('DP0444',45),('DP0445',46)]:
 decide(id,'apparatus only','CG II 2.2','CG II 2.2','The printed citation is external CG II 2.2. The existing internal hyperlink remains unchanged; this entry records the print.',apparatus=True,en_effect='Same external printed citation; preserve the existing hyperlink.')
decide('OM-SOL-0718','the report misreads the print',r'H=G(\bar{k}/k\prime)',r'H=G(\bar{k}/k\prime)','The short accent over k is compatible with the overbar, unlike the visibly wavy tilde over the real-closed subfield later on the same page. The open subgroup also uses the same algebraic closure as G; retain the bar reading, doubtful as to the degraded accent.',en_effect='English already has the retained bar reading.')
decide('OM-OPUS-0158','applied as accepted','du oomplété','du complété','The first letter of oomplété is visibly o; completion is the construction stated by the lemma. Correct the spelling in the corrected forms.',True,en_effect='The English completion already conveys the corrected sense; no distinct English misspelling is introduced.')
fix('OM-OPUS-0158','FR',46,'complété $\\widehat{R}$',r'\SGAReview{OM-OPUS-0158}{oomplété}{complété} $\widehat{R}$',2)
for id,old in [('DP0446',"H^{1}(H',𝛍_l)"),('DP0448','H^{1}(H,𝛍_l)')]:
 decide(id,'reading B',old.replace('_l',r'_{\ell}'),old.replace('_l',r'_{\ell}'),'The subscript is the looped handwritten ell used throughout the page, not a straight Latin l.',en_effect='Restore ell in both English diagram alternatives.')
 for l in ['FR','EN']:fix(id,l,49,old,old.replace('_l',r'_{\ell}'),2)
decide('DP0447','reading B',r'H^{n+1}(\bar G,\mu_\ell)',r'\mu_\ell','The right vertex has the same looped ell subscript as the two left vertices. The group correction apparatus is preserved.',en_effect='Restore ell in both alternatives without changing the group correction.')
for l in ['FR','EN']:
 for group in [r'\bar{G}','G']:
  old='H^{n+1}('+group+',𝛍_l)';fix('DP0447',l,49,old,old.replace('_l',r'_{\ell}'),1)
decide('OM-OPUS-0160','not applied: apparatus only',r'H^{n+1}(\bar G,\mu_\ell)',r'H^{n+1}(\bar G,\mu_\ell)','The right vertex visibly bears a bar over G. This confirms the recorded printed reading; retain the existing correction to G as the editor’s apparatus.',apparatus=True,en_effect='Preserve both existing diagram alternatives.')
decide('DP0449','reading B',r'\varepsilon',r'\varepsilon','The prose and diagram show the same curled epsilon; use the same TeX glyph for both occurrences.',en_effect='Keep the arrow name consistent in English.')
fix('DP0449','FR',49,r'la flèche $\epsilon$',r'la flèche $\varepsilon$',2)
fix('DP0449','EN',49,r'the arrow $\epsilon$',r'the arrow $\varepsilon$',1)
decide('DP0450','reading B',r'x\in\mathfrak r_A',r'x\in\mathfrak r_A','The handwritten ideal symbol has one upright and a short right shoulder, not the multiple strokes of m; retain the printed r notation.',en_effect='Restore the same ideal notation in English.')
for l in ['FR','EN']:fix('DP0450',l,50,'𝔪_A',r'\mathfrak{r}_A',2 if l=='FR' else 1)
decide('N-3-50-1','neither: the print retains the non-zero-divisor condition',"un élément qui n'est pas diviseur de zéro", "un élément qui n'est pas diviseur de zéro",'The scan includes this condition after x in r_A. Its omission from the corrected branch would allow x=0 and invalidate the ensuing dimension drop.',en_effect='Retain be a non-zero-divisor in all English forms.')
fix('N-3-50-1','FR',50,'$.\nAlors $\\dim A/(x)',"$ un élément qui n'est pas diviseur de zéro.\nAlors $\\dim A/(x)",1)
fix('N-3-50-1','EN',50,r'\SGAvar{ be a non-zero-divisor}{}{EN-V00311}',' be a non-zero-divisor',1)
decide('DP0451','neither: the print reads Phi, doubtful',r'\Phi',r'\varphi','The degraded glyph after déduit de is capital-shaped, with an upper and lower stroke; it differs from the clear descending lowercase varphi in the definition. Keep Phi diplomatically, marked doubtful, and use varphi in the corrected form because the affine-scheme map is induced by the previously defined vector-space map.',True,en_effect='Distinguish the induced scheme map Phi from the vector-space map varphi in English as well.')
fix('DP0451','FR',59,r'déduit de $\Phi$',r'déduit de $\SGAReview{DP0451}{\Phi}{\varphi}$',2)
fix('DP0451','EN',59,r'from $\Phi$ is therefore',r'from $\SGAReview{DP0451}{\Phi}{\varphi}$ is therefore',1)
decide('DP0452','neither: retain Phi, doubtful',r'\Phi (possibly with a separate lower stroke)',r'\Phi','The final glyph has a faint short lower stroke also compatible with the foot of capital Phi. The page does not securely distinguish an underline; retain Phi and record the possible underline in the apparatus.',en_effect='English retains Phi; the doubt is recorded rather than silently inventing a new symbol.')
decide('N-3-59-1','neither: the print reads epsilon(v)',r'\epsilon(v)',r'\epsilon(v)','The displayed semilinearity expression visibly has lowercase v inside the final parentheses; the English translation alone has uppercase V.',en_effect='Correct epsilon(V) to epsilon(v) in all English forms.')
fix('N-3-59-1','EN',59,r'r^p\epsilon(V)',r'r^p\epsilon(v)',1)
decide('DP0453','apparatus only','au-dessus du point','au-dessus du point','The printed contraction is clearly du. Preserve the existing correction record and report that its diplomatic de does not match this scan.',apparatus=True,en_effect='English over the point already translates the printed phrase; no edit.')
for id,printed in [('OM-OPUS-0163','cohomologique de groupes profinis'),('OM-OPUS-0164','Théorie des Faisceaux, Paris (1958).')]:
 decide(id,'not applied: apparatus only',printed,printed,'The bibliography prints exactly this abbreviated wording. Preserve the existing editorial correction; the scan alone does not establish the external publication’s full title.',apparatus=True,en_effect='Preserve the existing bibliographic correction record.')
frXI=['Introduction','Existence de sections hyperplanes assez générales','Construction des bons voisinages','Le théorème de comparaison.']
enXI=['Introduction','Existence of sufficiently general hyperplane sections','Construction of good neighborhoods','The comparison theorem.']
decide('DP0454','neither: both reports identify omissions','par M. ARTIN; Sommaire with four entries','par M. Artin; restored Sommaire','The author line includes par, and a four-entry contents list follows it. Both reported omissions are present in the image.',en_effect='Restore by and translate the contents list.')
for l in ['FR','EN']:
 old='M. Artin \n\\end{center}' if l=='FR' else 'M. Artin\n\\end{center}'
 fix('DP0454',l,64,old,('par ' if l=='FR' else 'by ')+old,2 if l=='FR' else 1)
summary(64,'XI','DP0454',frXI,enXI)
decide('DP0455','reading B','Sommaire, four entries',frXI,'The four entries are legible and restored once with DP0454; this report names the same omission.',en_effect='The shared translated contents insertion also resolves this report.')
decide('DP0456','neither: page cut already joins the word','paramé- / trisés','paramétrisés','Page 65 ends paramé- and page 66 begins trisés. The masters already join the complete word across the page marker; no fragment is inserted.',en_effect='The English parametrized likewise continues correctly across the page marker.')
