import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
id='OM-SOL-0984'
decide(id,'confirmed print misprint','F cofibrée sur S','F fibrée sur S','The scan explicitly says cofibrée. This proposition glues the contravariant inverse-image functors p*,j* and the fibered categories introduced in 3.3.3; its result must be fibered, whereas the earlier direct-image construction was cofibered.',True,'Same cofibered/fibered correction in English.',True)
patch(id,'FR',318,'catégorie $F$ cofibrée sur $S$',r'catégorie $F$ \SGAReview{OM-SOL-0984}{cofibrée}{fibrée} sur $S$',2)
patch(id,'EN',318,'category $F$ cofibered over $S$',r'category $F$ \SGAReview{OM-SOL-0984}{cofibered}{fibered} over $S$',1)
ro('OM-SOL-0985','IV 15','Existing IV 15 / V 1 pair','The proof prints IV 15 after the assertion that inverse image preserves flat modules. Preserve the exact supplied reference pair; this check records the printed reading without independently rechecking the distant reference.')
ro('OM-SOL-0986','with P flat (4.1.2)','with P flat; existing reference-deletion pair','The scan includes the reference (4.1.2) after P plat. Preserve its supplied printed/deleted pair exactly.')
ro('OM-SOL-0988',r"Lf*:D^-(S) -> D^-(S')",r"Lf*:D^-(S') -> D^-(S)",'Formula (4.1.2.2) on the scan has the same direction as direct image. Inverse image for f:S -> S-prime goes from the target to the source. Preserve the exact paired prime insertions/deletions already present.')
ro('OM-SOL-0990','2.4.3','Existing 2.4.1 (respectively 2.4.3) alternative','The case (a) sentence prints only 2.4.3. Preserve the supplied exact reference expansion that distinguishes the two variances; no modification of that editorial pair is made.')
