import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def corr(id,printed,adopted,reason):
 decide(id,'confirmed print misprint',printed,adopted,reason,True,'Match the French printed/corrected distinction in English.',True)
corr('OM-SOL-0863','constructible sur X','constructible et localement constant sur X','The scan omits local constancy from the hypothesis on F. The preceding theorem assumes it, and the corollary without it fails already for the identity morphism with a constructible sheaf that is not locally constant. Restore the missing hypothesis.')
patch('OM-SOL-0863','FR',214,'abélien de $\\LL$-torsion) constructible sur $X$.',r'abélien de $\LL$-torsion) constructible\SGAReview{OM-SOL-0863}{}{ et localement constant} sur $X$.')
patch('OM-SOL-0863','EN',214,'torsion) that is constructible on $X$.',r'torsion) that is constructible\SGAReview{OM-SOL-0863}{}{ and locally constant} on $X$.',1)
corr('OM-SOL-0864','g localement acyclique','f localement 0-acyclique','The scan names g, the generic-point inclusion, although the local-acyclicity hypothesis in the lemma is on f:X to Y. This is specifically the n=0 clause, so the corrected wording explicitly names local 0-acyclicity, as the existing English already does.')
patch('OM-SOL-0864','FR',216,r'$g$ localement acyclique',r'\SGAReview{OM-SOL-0864}{$g$ localement acyclique}{$f$ localement $0$-acyclique}')
patch('OM-SOL-0864','EN',216,'when $f$ is\nlocally $0$-acyclic',r'when \SGAReview{OM-SOL-0864}{$g$ is locally acyclic}{$f$ is locally $0$-acyclic}',1)
decide('OM-SOL-0865','record-only; existing editorial reading retained','X est normal','Y est normal','The scan prints X. The hypothesis of Lemma 2.4 is normality of Y, and the displayed comparison is G_Y to the pushforward from its generic point. The supplied record-only instruction protects this location; retain the existing French and English editorial treatment.',False,'Existing English Y is retained.',True)
corr('OM-SOL-0866','g est localement 0-acyclique','f est localement 0-acyclique','The scan names g in the hypothesis used for base change along f. The argument invokes local acyclicity of f, while g is the generic-point inclusion; replace the mistaken morphism name.')
patch('OM-SOL-0866','FR',217,r"l'hypothèse que $g$ est localement $0$-acyclique",r"l'hypothèse que $\SGAReview{OM-SOL-0866}{g}{f}$ est localement $0$-acyclique")
patch('OM-SOL-0866','EN',217,'the assumption that $f$ is locally',r'the assumption that $\SGAReview{OM-SOL-0866}{g}{f}$ is locally',1)
corr('OM-SOL-0867',r'R^qg_*(G_y)',r'R^qg_*(G_{y_1})','The scan drops the index 1 in the coefficient sheaf. The generic point was defined as y_1, the preceding direct-image formula uses G_{y_1}, and there is no new point y in this argument.')
patch('OM-SOL-0867','FR',217,r'R^{q}g_{\ast}(G_y)',r'R^{q}g_{\ast}(\SGAReview{OM-SOL-0867}{G_y}{G_{y_1}})')
patch('OM-SOL-0867','EN',217,r'$R^{q}g_{\ast}(G_{y_1})$ commutes',r'$R^{q}g_{\ast}(\SGAReview{OM-SOL-0867}{G_y}{G_{y_1}})$ commutes',1)
decide('OM-SOL-0868','record-only; protected reference pair retained','V 4','Existing V 4 / V 6 pair retained','The scan prints V 4. Preserve the supplied exact reference pair in this record-only location; record the printed reference without changing the existing target markup.',False,'Exact English reference pair retained.',True)
