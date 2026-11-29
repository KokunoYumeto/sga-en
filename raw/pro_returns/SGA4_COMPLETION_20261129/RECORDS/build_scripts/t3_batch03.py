from t3_scan_records import *
def fix(id,l,p,o,n,e=None):patch(id,l,p,o,n,expected=e)
app=[
('DP0457',r"\bar V''=F(V'')",'The image has a capital F, while the immediately preceding map is f. Both existing editorial readings remain untouched; this entry identifies the printed capital.'),
('DP0458',r"U'=U\cap V'",'The printed intersection ends V prime, without an inverse-image operator. Record this reversed diplomatic attribution without changing the existing editorial readings.'),
('DP0459',r'H_0\text{ coupe }X\cap L','The X in the condition on H_0 has no overbar, although barred X occurs repeatedly above. Preserve the existing editorial correction record.'),
('DP0461',r'isomorphiquement sur $\PP^{n-1}$ est définie','The print runs directly from the projective-space symbol to est définie; it lacks the separately supplied projection clause.'),
('DP0462',r'Pour chaque $x\in U$','The printed paragraph begins with capital P. The existing lower/upper-case correction record is preserved.'),
('DP0463',r"D’après ([2] § 2, Satz 8) s’étend à un",'There is no eta prime subject between the citation and s’étend in the scan. Preserve the existing restitution record.'),
('DP0464',r'que $\eta$ est induite','The final e of induite is visible; the correction record’s initial reading does not reproduce the scan.'),
('DP0465',r'H^q(X_{\et},\ZZ/n)\longrightarrow H^q(X_{\cl},\ZZ/n)','Both denominators are n alone, with no second Z. The existing quotient correction records remain unchanged.'),
('DP0466','on doit donc démontrer le suivant','The word lemme is absent between le and suivant; the existing restitution remains in the apparatus.'),
('DP0467','pour la topologie étale, et on peut donc supposer','The conjunction et is visible after the comma. Preserve the existing correction record and give the actual printed phrase here.'),
('DP0468',r'F=\ZZ/n','The denominator contains n alone. Preserve the existing editorial quotient record.'),
('DP0470',r'\ZZ/n (five occurrences)','The constant sheaf and each of the four displayed quotient occurrences have denominator n alone. Preserve the existing editorial records.'),
('DP0471','GRAUERT H et','There is no full stop after H in the printed bibliography. Preserve the existing editorial punctuation record.')]
for id,printed,reason in app:decide(id,'apparatus only',printed,printed,reason,apparatus=True,en_effect='The corresponding English editorial reading record is preserved; the apparatus states the printed reading.')
decide('DP0460','reading B, doubtful',r'a_{i\nu}',r'a_{i\nu}','The handwritten nu sits low beside the typed i, but the same two coefficient indices are defined in the preceding hyperplane equation. Read the pair as i,nu, marking the uneven positioning as doubtful rather than introducing an indexed index.',en_effect='Restore the same two coefficient indices in English.')
for l in ['FR','EN']:fix('DP0460',l,70,r'a_{i_{\nu}}',r'a_{i\nu}',2 if l=='FR' else 1)
decide('OM-OPUS-0166','applied as accepted','de morphisme de X_cl est dit couvrant','de morphismes de X_cl est dite couvrante','The scan has singular morphisme and masculine dit couvrant with the feminine subject famille. The corrected text supplies plural morphismes and feminine agreement.',True,en_effect='English already reads a family of morphisms is said to be covering; its grammar is unchanged.')
fix('OM-OPUS-0166','FR',72,'de morphismes de $X_{\\cl}$ est\ndite \\emph{couvrante}',r'\SGAReview{OM-OPUS-0166}{de morphisme de $X_{\cl}$ est dit \emph{couvrant}}{de morphismes de $X_{\cl}$ est dite \emph{couvrante}}',2)
decide('OM-SOL-0732','applied as accepted','est dit couvrant','est dite couvrante','The printed adjective and participle disagree with famille. This is the same repair applied once under OM-OPUS-0166.',True,en_effect='No separate English change is needed.')
for id,printed,target in [('OM-SOL-0733','(IV [blank])','IV 4.9.1'),('OM-SOL-0734','([blank])','III 4.1')]:
 decide(id,'not applied: replacement reference is not established by the page',printed,printed,'The image contains an unfilled citation. It does not identify '+target+' as the intended target; preserve the blank with this apparatus explanation rather than assign an unsupported number.',en_effect='The English keeps the same unfilled citation and receives the same apparatus explanation.')
decide('OM-SOL-0735','a misprint of the print, corrected','Avec les notations de (i)','Avec les notations de (ii)','Part (ii), immediately above on page 74, introduces F on X_cl and its direct image, exactly the notation used by (iii); part (i) states a categorical equivalence without naming F.',True,en_effect='Change the same item reference in the corrected English forms.')
for l in ['FR','EN']:fix('OM-SOL-0735',l,75,r'{\rm(i)},',r'\SGAReview{OM-SOL-0735}{{\rm(i)}}{{\rm(ii)}},',2 if l=='FR' else 1)
decide('DP0469','reading A',r'R^qj_{\cl\!\ast}F=0',r'R^qj_{\cl\!\ast}F=0','The first direct-image symbol has a visible cl subscript, matching the two subsequent j symbols in the same sentence.',en_effect='Restore cl in the English formula as well.')
for l in ['FR','EN']:fix('DP0469',l,76,r'R^q{j}_{\ast}F=0',r'R^q{j}_{\cl\!\ast}F=0',2 if l=='FR' else 1)
decide('OM-SOL-0736','applied as accepted','soit nul','soit nulle','The scan ends the clause with masculine nul although its subject is l’image. Correct feminine agreement.',True,en_effect='English zero already has no gender agreement change.')
fix('OM-SOL-0736','FR',76,r"$H^q(S'_{\cl},G)$ soit nul.",r"$H^q(S'_{\cl},G)$ soit \SGAReview{OM-SOL-0736}{nul}{nulle}.",2)
decide('OM-SOL-0737','a misprint of the print, corrected',r'q\geq1',r'q>1','The exact sequence uses cohomology in degrees q and q−1. The induction kills positive-degree classes, so its use here requires q−1>0; degree one needs the separate torsor argument.',True,en_effect='Use the strict inequality in corrected English as well.')
for l in ['FR','EN']:
 old=(r'Lorsque $q\geq 1$' if l=='FR' else r'When $q\geq 1$')
 fix('OM-SOL-0737',l,76,old,old.replace(r'q\geq 1',r'\SGAReview{OM-SOL-0737}{q\geq 1}{q>1}'),2 if l=='FR' else 1)
decide('DP0472','reading A','Math. Ann.','Math. Ann.','The mark after Math is a full stop, not the comma in both master branches.',en_effect='Correct punctuation in both English bibliography alternatives.')
for l in ['FR','EN']:fix('DP0472',l,78,'Math, Ann.','Math. Ann.',2)
decide('OM-SOL-0738','not applied: external pagination not established by the page','p. 1–12 (1956)','p. 1–12 (1956)','The printed final number is clearly 12. The scan supplies no independent basis for replacing it with 42; retain the printed pagination and record the unverified alternative as rejected for this edition.',en_effect='The English bibliography keeps the same printed interval.')
decide('DP0473','reading B','par M. ARTIN','par M. Artin','The author line visibly begins par.',en_effect='Restore by in English.')
fix('DP0473','FR',79,'M. Artin \n\\end{center}','par M. Artin \n\\end{center}',2)
fix('DP0473','EN',79,'M. Artin\n\\end{center}','by M. Artin\n\\end{center}',1)
decide('DP0474','reading A',r'\pi_1',r'\pi_1','The footnote shows the short-legged lowercase pi used for the fundamental group, not capital Pi.',en_effect='Restore lowercase pi in the English footnote.')
for l in ['FR','EN']:fix('DP0474',l,80,r'$\Pi_1$',r'$\pi_1$',2 if l=='FR' else 1)
