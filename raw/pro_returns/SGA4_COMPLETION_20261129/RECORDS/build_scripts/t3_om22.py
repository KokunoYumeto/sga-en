import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-0991',r"\tau''_< f_*(K^*)",r"\tau''_{<n} f_*(K^*)",'The right-hand truncation in the first displayed equality visibly lacks n. The left-hand side and the sentence fixing n supply its bound. Preserve the exact existing insertion pair.')
ro('OM-SOL-0992',r'\tau^*',r"\tau''",'The explanatory clause prints a superscript star, while the operators in the preceding equality are double-prime truncations in the second differential. Retain the supplied star/double-prime pair.')
ro('OM-SOL-0993','2.4.3','Existing 2.4.1 (respectively 2.4.3) alternative','The concluding sentence of the resolution argument prints only 2.4.3. Retain the exact supplied reference expansion for the two variances.')
for id,place in [('OM-SOL-0994','paragraph after the square'),('OM-SOL-0995','opening of Proposition 4.1.5'),('OM-SOL-0996','opening paragraph on p324')]:
 ro(id,'2.1.2','2.1.3','The '+place+' prints 2.1.2. The construction of the base-change morphism is Proposition 2.1.3, reviewed above. Retain the exact supplied reference pair.')
ro('OM-SOL-0997',r'\Mod_d(S,\Aa^op)',r'Left Aa^op-modules (or equivalently right Aa-modules)','The first tensor-product factor is printed with the right-module subscript d and the opposite ring simultaneously. The required side is left over the opposite ring. The supplied pair instead removes the redundant side subscripts under the default module convention; preserve that exact editorial choice, not the report’s alternative spelling.')
ro('OM-SOL-0998',"a complex K-prime, with flat components vanishing for i<-n", "a bounded complex K-prime, with flat components vanishing for i<-n",'The scan already includes the vanishing condition i<-n, but does not say bounded. Preserve the supplied pair inserting bounded; do not duplicate the vanishing condition or describe it as missing from print.')
