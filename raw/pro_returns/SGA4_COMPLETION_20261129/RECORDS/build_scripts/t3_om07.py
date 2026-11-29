import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):
 decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Existing paired English reading retained.',True)
def corr(id,printed,adopted,reason):
 decide(id,'confirmed print misprint',printed,adopted,reason,True,'Use the same printed/corrected distinction in English.',True)
ro('OM-SOL-0832','2.2','3.2','The scan prints 2.2. The immediately preceding Corollary 3.2 is the affine cohomological-dimension bound used for X minus Y in the displayed exact-sequence argument. Preserve the supplied exact reference pair.')
ro('OM-SOL-0833','IV 3.7.1','Existing IV 3.7.1 / V 6.5.4 pair retained','The scan prints IV 3.7.1 for the closed-support exact sequence. This record-only item already has a protected reference alternative; no replacement of that pair is made.')
ro('OM-SOL-0834','empty parentheses after suite spectrale','Existing blank / V 6.4.3 pair retained','The scan leaves the spectral-sequence reference blank. The supplied exact blank/reference pair is retained, with the printed omission documented here.')
corr('OM-SOL-0835',"F' induced on X", "F' induced on X'",'The scan prints X without a prime. F prime is the pullback along the just-defined strict localization X prime to X and occurs immediately as a coefficient sheaf in H^q(X prime,F prime). The target of induction must be X prime.')
patch('OM-SOL-0835','FR',161,"le faisceau induit de $F$ sur $X$,",r"le faisceau induit de $F$ sur $\SGAReview{OM-SOL-0835}{X}{X'}$,")
patch('OM-SOL-0835','EN',161,"the sheaf induced by $F$ on $X'$,",r"the sheaf induced by $F$ on $\SGAReview{OM-SOL-0835}{X}{X'}$,",1)
corr('OM-SOL-0836','Y de caractéristique nulle',"Y' de caractéristique nulle",'The final sentence of Remark 3.6 prints unprimed Y, while the local noetherian scheme throughout that remark is Y prime. Supply the missing prime consistently in both languages.')
patch('OM-SOL-0836','FR',162,"lorsqu'on suppose de plus $Y$ de caractéristique nulle.",r"lorsqu'on suppose de plus $\SGAReview{OM-SOL-0836}{Y}{Y'}$ de caractéristique nulle.")
patch('OM-SOL-0836','EN',162,'assumption that $Y$ has characteristic zero.',r"assumption that $\SGAReview{OM-SOL-0836}{Y}{Y'}$ has characteristic zero.",1)
ro('OM-SOL-0837','IX 2.3 (ii)','Existing IX 2.3 (ii) / IX 2.3 pair retained','The scan includes (ii). Preserve the exact supplied reference and its alternative, documenting the printed subdivision without editing protected markup.')
corr('OM-SOL-0838',r'd(R^1f_*F)\leq1',r'd(R^1f_*F)\leq0','The scan gives 1, but the immediately preceding sentence shows R^1 f_* F is supported on the finite closed subset Z. Its support therefore has dimension at most zero; this is also the d minus q bound needed for d=1 and q=1.')
patch('OM-SOL-0838','FR',163,r'd(R^{1}f_{\ast}F)\leq 1',r'd(R^{1}f_{\ast}F)\leq \SGAReview{OM-SOL-0838}{1}{0}')
patch('OM-SOL-0838','EN',163,r'd(R^{1}f_{\ast}F)\leq1',r'd(R^{1}f_{\ast}F)\leq\SGAReview{OM-SOL-0838}{1}{0}',1)
corr('OM-SOL-0839','f est le morphisme structural',"f' est le morphisme structural",'Lemma 4.2 prints f, while its reduction concerns the strict-localization morphism f prime from X prime to Y prime in Corollary 3.4. The structural morphism of affine one-space over Y prime is f prime.')
patch('OM-SOL-0839','FR',163,r'sur $Y\prime$, et où $f$ est le morphisme structural.'.replace('Y\\prime',"Y'"),r"sur $Y'$, et où $\SGAReview{OM-SOL-0839}{f}{f'}$ est le morphisme structural.")
patch('OM-SOL-0839','EN',163,"one-space over $Y'$ and $f$ is the structural morphism.",r"one-space over $Y'$ and $\SGAReview{OM-SOL-0839}{f}{f'}$ is the structural morphism.",1)
