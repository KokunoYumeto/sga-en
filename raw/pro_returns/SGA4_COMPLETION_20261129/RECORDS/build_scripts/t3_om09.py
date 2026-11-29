import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def corr(id,printed,adopted,reason):
 decide(id,'confirmed print misprint',printed,adopted,reason,True,'Match the French printed/corrected distinction in English, retaining existing protected pairs.',True)
corr('OM-SOL-0846',r"f'_\alpha:\widetilde Y'_\alpha\to Y'_\alpha",r"f'_\alpha:\widetilde Y'\to Y'_\alpha",'The scan adds an alpha to the source. The preceding sentence writes Y tilde prime as the inverse limit of Y prime alpha, and f prime alpha is its canonical projection, so the source has no alpha.')
patch('OM-SOL-0846','FR',179,r"f'_{\alpha}:\widetilde{Y}'_{\alpha}\rightarrow Y'_{\alpha}",r"f'_{\alpha}:\SGAReview{OM-SOL-0846}{\widetilde{Y}'_{\alpha}}{\widetilde{Y}'}\rightarrow Y'_{\alpha}")
patch('OM-SOL-0846','EN',179,r"f'_{\alpha}:\widetilde{Y}'\rightarrow Y'_{\alpha}",r"f'_{\alpha}:\SGAReview{OM-SOL-0846}{\widetilde{Y}'_{\alpha}}{\widetilde{Y}'}\rightarrow Y'_{\alpha}",1)
decide('OM-SOL-0847','record-only; protected reference pair retained','XII 1.2 (v) et 1.6 (iii)','Existing reference pair retained','The scan prints XII 1.2 (v) and 1.6 (iii). The supplied exact English alternative points to IX 1.2 and 1.6; preserve it without independently claiming that the target texts were checked here.',False,'Existing paired English reading retained.',True)
corr('OM-SOL-0848',r"f'_{\alpha*}F",r"f'_{\alpha*}\widetilde F",'The final printed sentence drops the tilde from F. In this implication the sheaf is F tilde on Y tilde prime, and the preceding inverse/direct-image expression already uses F tilde; retain it under direct image.')
patch('OM-SOL-0848','FR',179,r"$f'_{\alpha}{}_{\ast}F$ sont",r"$f'_{\alpha}{}_{\ast}\SGAReview{OM-SOL-0848}{F}{\widetilde{F}}$ sont")
patch('OM-SOL-0848','EN',179,r"$f'_{\alpha}{}_{\ast}\widetilde{F}$ are",r"$f'_{\alpha}{}_{\ast}\SGAReview{OM-SOL-0848}{F}{\widetilde{F}}$ are",1)
corr('OM-SOL-0849','les énoncés (i) à (iii)','les énoncés (i) à (iv)','The scan says (i) through (iii), but its very next sentence varies both (iii) and (iv), and Definition 1.11 immediately above lists the four equivalent conditions. The range must include (iv).')
patch('OM-SOL-0849','FR',181,'varier les énoncés (i) à (iii)',r'varier les énoncés (i) à \SGAReview{OM-SOL-0849}{(iii)}{(iv)}')
patch('OM-SOL-0849','EN',181,'The statements (i) through (iii)',r'The statements (i) through \SGAReview{OM-SOL-0849}{(iii)}{(iv)}',1)
corr('OM-SOL-0851','X_zbar, g, Y, Y in the final fiber clause','X tilde_zbar, g tilde, Y tilde, Y tilde','The scan loses all four tildes in the final clause after introducing the strict-localization morphism. The local acyclicity criterion concerns the fibers of that strict-localization morphism; using the original morphism would discard the dependence on the chosen geometric point.')
old=r'''chaque fibre géométrique $X_{\bar{z}}$ de $g$,
relativement à un point géométrique $\bar{z}$ de $Y$ algébrique sur un
point $z$ de $Y$'''
new=old.replace('$X_{',r'$\widetilde{X}_{').replace('$g$',r'$\widetilde{g}$').replace('$Y$',r'$\widetilde{Y}$')
patch('OM-SOL-0851','FR',184,old,r'\SGAReview{OM-SOL-0851}{'+old+'}{'+new+'}')
old=r'''every geometric fiber $X_{\bar{z}}$ of $g$,
with respect to a geometric point $\bar{z}$ of $Y$ algebraic over a
point $z$ of $Y$'''
new=old.replace('$X_{',r'$\widetilde{X}_{').replace('$g$',r'$\widetilde{g}$').replace('$Y$',r'$\widetilde{Y}$')
patch('OM-SOL-0851','EN',184,old,r'\SGAReview{OM-SOL-0851}{'+old+'}{'+new+'}',1)
corr('OM-SOL-0853','Z=X-U','Z=Y-U','The scan gives X minus U, but U was chosen as an affine open of Y and Z prime is its inverse-image complement in Y prime. The complement Z is Y minus U.')
patch('OM-SOL-0853','FR',187,'$Z=X-U$',r'$Z=\SGAReview{OM-SOL-0853}{X}{Y}-U$')
patch('OM-SOL-0853','EN',187,'$Z=Y-U$',r'$Z=\SGAReview{OM-SOL-0853}{X}{Y}-U$',1)
corr('OM-SOL-0854',"Y'=X -> Z'; Y -> Z", "Y'=X <- Z'; Y <- Z",'Both right-hand horizontal arrows in the scan point from the ambient schemes to the closed subschemes. The preceding line defines j and j prime as inclusions in the reverse direction, so reverse both arrows; the resulting squares have the stated domains.')
old=r'''\xymatrix@C=2cm@R=1.5cm{
U'  \ar[r]^{i'} \ar[d]^{g_U}& Y' = X  \ar[r]^{j'} \ar[d]^{g} & Z'  \ar[d]^{g_Z}\\
U   \ar[r]^{i} & Y  \ar[r]^{j} & Z,
}'''
new=r'''\xymatrix@C=2cm@R=1.5cm{
U'  \ar[r]^{i'} \ar[d]^{g_U}& Y' = X  \ar[d]^{g} & Z'  \ar[l]_{j'} \ar[d]^{g_Z}\\
U   \ar[r]^{i} & Y & Z \ar[l]_{j},
}'''
patch('OM-SOL-0854','FR',187,old,r'\SGAReview{OM-SOL-0854}{'+old+'}{'+new+'}')
patch('OM-SOL-0854','EN',187,new,r'\SGAReview{OM-SOL-0854}{'+old+'}{'+new+'}',1)
