from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; protected editorial material retained',p,a,r,False,'Exact supplied English markup retained.',True)
i='OM-SOL-1037';decide(i,'confirmed printed misprint','nuls en dehors de U','nuls en dehors de V','The scan prints U. The vanishing has just been proved on F=Y−V, so the two complexes on Y vanish outside V.',True,'Retain the already-correct V with an explicit printed-U/corrected-V distinction.',True)
patch(i,'FR',344,'nuls en dehors de $U$','nuls en dehors de $\\SGAReview{'+i+'}{U}{V}$',expected=2)
patch(i,'EN',344,'zero outside $V$','zero outside $\\SGAReview{'+i+'}{U}{V}$',expected=1)
ro('OM-SOL-1040','5.1.4','5.1.8','The scan ends Variant 5.1.11 with reference 5.1.4. The preceding paragraph identifies 5.1.8 as the theorem whose variants are being formulated; retain the supplied paired reference.')
ro('OM-SOL-1044',r'R^1f_{2*}(i_{2!}G)\to R^1f_{1*}(i_{1!}G)',r'R^1\bar f_{2*}(i_{2!}G)\to R^1\bar f_{1*}(i_{1!}G)','Both maps adjacent to beta lack bars in the scan, unlike the following direct image. The supplied two bar-insertion pairs are retained.')
ro('OM-SOL-1045','5.1.4','5.1.8','The scan ends Variant 5.1.14 with 5.1.4. The referenced three transitivity conditions belong to the theorem 5.1.8 identified in the preceding discussion; the existing cross-reference markup is protected, so the correction is recorded only.')
ro('OM-SOL-1046','Variante 5.1.5','Variante 5.1.15','The scan omits the first digit 1 in the final heading, following Variant 5.1.14. The protected numbering pair and existing label are retained.')
