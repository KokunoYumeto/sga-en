import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-0965',r'\rho','p','The scan names the projection rho and subsequently writes the compactification using p. Preserve the existing rho/p pair exactly.')
id='OM-SOL-0966';old=r'\fprod{\bar{Y}_1}{\bar{Y}_2}{S}';new=r'\fprod{\bar{Y}_1}{\bar{Y}_2}{X}'
decide(id,'confirmed print misprint',old,new,'The base subscript printed under the product is S. The two compactifications are over X, and their common refinement must use the fiber product over X so that the two maps to X agree.',True,'Same product-base correction in English.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,309,old,r'\SGAReview{'+id+'}{'+old+'}{'+new+'}',n)
for id,pos,sub in [('OM-SOL-0967','first domination','1'),('OM-SOL-0968','second domination','2'),('OM-SOL-0969','source morphism','1'),('OM-SOL-0970','target morphism','2')]:
 ro(id,'(3.2.4.1)_'+sub,'(3.2.5.1)_'+sub,'The '+pos+' reference prints 3.2.4.1. The single-morphism compactification diagram is 3.2.5.1, as the opening line of this proof also states. Preserve the exact existing reference pair.')
ro('OM-SOL-0971','(3.2.4.2)_i','(3.2.5.2)_i','The reference in proof (iii) prints 3.2.4.2. It concerns the pair-compactification diagram 3.2.5.2. Preserve the supplied reference pair.')
ro('OM-SOL-0975','(3.2.4.2)_i','(3.2.5.2)_i','The displayed reference in the independence argument prints 3.2.4.2. It denotes the pair-compactifications introduced as 3.2.5.2. Preserve the exact supplied reference pair.')
ro('OM-SOL-0976','Upper two triangles unnumbered; only (3),(4),(5) appear','Existing diagram with upper labels (1),(2)','The scan shows labels only for the two outer quadrilaterals and central hexagon; the two top triangles lack numbers. The subsequent proof uses (1),(2). Preserve the supplied whole-diagram pair which adds these labels.')
ro('OM-SOL-0978','commutativity of (i)','commutativity of (1)','The text prints lowercase i in parentheses while discussing the first upper triangle, followed by (3),(5),(2). Preserve the existing i/1 pair.')
ro('OM-SOL-0981','(3.2.4.3)','(3.2.5.3)','The cocycle paragraph prints 3.2.4.3 for the triple-compactification diagram, which was numbered 3.2.5.3. Preserve the exact reference pair.')
ro('OM-SOL-0982','h with two overbars in the lower-right vertex','h with three overbars in the lower-right vertex','The scan has two overbars over h at the final vertex. In the triple compactification, following k-double-prime requires the third proper extension of h. The supplied protected whole-diagram alternative already uses three bars; retain it without alteration.')
