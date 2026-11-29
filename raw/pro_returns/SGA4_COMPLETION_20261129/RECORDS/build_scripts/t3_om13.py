import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):
 decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-0883','CD I 1.10','Existing CD I 1.10 / I 1.1.0 pair retained','The scan prints I 1.10. The exact supplied reference pair is retained; this page check establishes the printed reading, without independently checking the external reference target.')
ro('OM-SOL-0884','CD I 1.1','Existing CD I 1.1 / II 2.1.1 pair retained','The first line of the scan prints I 1.1. Preserve the exact supplied reference pair in this record-only location; no independent verification of the external alternative is asserted.')
ro('OM-SOL-0885',"l'univers fini", "l'univers fixé",'The scan prints fini. The notation concerns a universe fixed for the large site, so the existing finite/fixed alternative expresses the intended sense; retain the exact supplied pair.')
ro('OM-SOL-0886','0 = X in the upper row','0 -> X in the upper row','The scan shows a double equality line between the second zero and X. The cone construction requires the zero morphism to X, not an identification of X with zero. The supplied protected whole-diagram pair already makes this correction and is retained.')
