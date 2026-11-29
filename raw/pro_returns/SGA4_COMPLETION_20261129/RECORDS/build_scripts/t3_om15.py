import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
id='OM-SOL-0898'
decide(id,'confirmed print misprint',r'X\in\Aa',r'X\in\Aa_i','The category subscript is absent on the scan. The two arguments contracted by c lie in the same input category Aa_i=Aa_j, as stated immediately above; the output category Aa is not their domain.',True,'Restore printed/corrected distinction; English had silently supplied i.',True)
patch(id,'FR',267,r'X\in \Aa$ d\'un' if False else r"X\in \Aa$ d'un",r"\SGAReview{OM-SOL-0898}{X\in \Aa}{X\in \Aa_i}$ d'un",2)
patch(id,'EN',267,r'every $X\in \Aa_i$',r'every $\SGAReview{OM-SOL-0898}{X\in \Aa}{X\in \Aa_i}$',1)
ro('OM-SOL-0903','1.1.4','1.1.14','The scan prints 1.1.4. The proposition immediately above is 1.1.14 and supplies the cohomological assertion about truncation; retain the supplied exact reference pair.')
ro('OM-SOL-0907',r"Delta' ->[s_1] Delta''_1, component s",r"Delta' ->[s] Delta''_0, component s_X",'The opening line visibly has s_1, Delta-double-prime subscript 1, and component s. The existing protected refinement distinguishes the triangle morphism from its component; retain it exactly.')
ro('OM-SOL-0908',"diagram (3): f, f, w'", "diagram (3): f_1, f_1, w''",'Both horizontal arrows on the scan are f and the right vertical is w-prime. The surrounding construction uses f_1 into the double-primed triangle; the existing protected whole-diagram pair gives the coherent labels and is retained.')
ro('OM-SOL-0909',r"tw''f=tfw",r"t_X w'' f_1=t_X f_1 w",'The scan omits the component indices and subscripts on f in this equality. The protected supplied pair uses t_X consistently for the X-component; retain that pair rather than replacing it by the report’s t_0 notation.')
ro('OM-SOL-0910','Sf=Sg','sf=sg','The scan has uppercase S in both products, although the morphism just defined is lowercase s and S denotes the multiplicative system. Retain the exact existing pair.')
ro('OM-SOL-0911','an arrow in S','an arrow in S_i or S_1','The scan uses unindexed S for arrows whose sources belong to the respective input categories. The supplied protected pair distinguishes their multiplicative systems and is retained.')
ro('OM-SOL-0912',r"Hom'Y,X''[1])",r"Hom(Y,X''[-1])",'The left edge of the printed diagram is clipped, but the X-double-prime [1] term is visible. Exactness of the triangle Hom sequence requires the preceding term with shift [-1]. Preserve the existing whole-diagram pair, including its repaired opening punctuation.')
ro('OM-SOL-0913',r"Hom(Y,RF(A'',A_i)[1])",r"Hom(Y,RF(A''_1,A_i)[-1])",'The visible lower-left term has A-double-prime without subscript 1 and a positive [1] shift. It must match the preceding term of the triangle Hom sequence. The protected whole-diagram pair already supplies the subscript and negative shift; retain it.')
