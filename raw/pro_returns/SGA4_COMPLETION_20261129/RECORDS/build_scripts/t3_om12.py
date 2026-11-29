import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def corr(id,printed,adopted,reason):
 decide(id,'confirmed print misprint',printed,adopted,reason,True,'Match the French printed/corrected distinction in English.',True)
corr('OM-SOL-0869','point de X au-dessus de S','point de X au-dessus de s bar','The scan prints the scheme S where a corresponding geometric point is required. The preceding choice is s bar and the following strict-localization morphism uses the corresponding pair x bar, s bar; replace S with s bar.')
patch('OM-SOL-0869','FR',220,r'point géométrique de $X$ au-dessus de $S$',r'point géométrique de $X$ au-dessus de $\SGAReview{OM-SOL-0869}{S}{\bar{s}}$')
patch('OM-SOL-0869','EN',220,r'geometric point of $X$ lying over $\bar{s}$',r'geometric point of $X$ lying over $\SGAReview{OM-SOL-0869}{S}{\bar{s}}$',1)
corr('OM-SOL-0872','q in all three cohomological degrees','1 in all three cohomological degrees','The scan uses q in all three terms. The corollary and proof concern R^1 of an arbitrary finite group sheaf; the invoked covering equivalence identifies its H^1 torsors, while higher nonabelian cohomology has not been defined here. Replace the three degrees consistently by 1.')
old=r'''(R^{q}j_{\ast}g^{\ast}F)_{\bar{x}}=H^{q}(\widetilde{U},G_{\widetilde{U}})\simeq
H^{q}(\widetilde{X},G_{\widetilde{X}})'''
new=old.replace('^{q}','^{1}')
for lang in ['FR','EN']:patch('OM-SOL-0872',lang,224,old,r'\SGAReview{OM-SOL-0872}{'+old+'}{'+new+'}')
decide('OM-SOL-0875','record-only; protected paired notation retained',r'\RR^p f_* j_* and \RR^p f_*','Existing double-stroke R / R pairs retained','The final scanned equality uses a visibly double-stroked R, unlike the preceding derived-functor R symbols. Both occurrences are already represented by protected paired notation in English; retain it and document the print.',False,'Both exact English R pairs retained.',True)
decide('OM-SOL-0876','record-only; protected reference pair retained','XII 4.1.2','Existing XII 4.1.2 / XII 4.2 pair retained','The scan prints XII 4.1.2. Preserve the exact supplied reference pair and document this printed reading; no new target verification is claimed.',False,'Exact English reference pair retained.',True)
corr('OM-SOL-0879','Godement, P.','Godement, R.','The scan plainly prints P. The same cited work appears in the supplied Exposé X bibliography [6] as Godement, R.; restore the author initial R while retaining the printed initial in diplomatic forms.')
patch('OM-SOL-0879','FR',249,r'Godement,\SGApageno{3}{249} P.',r'Godement,\SGApageno{3}{249} \SGAReview{OM-SOL-0879}{P.}{R.}')
patch('OM-SOL-0879','EN',249,r'Godement,\SGApage{3}{XVI}{249} P.',r'Godement,\SGApage{3}{XVI}{249} \SGAReview{OM-SOL-0879}{P.}{R.}',1)
