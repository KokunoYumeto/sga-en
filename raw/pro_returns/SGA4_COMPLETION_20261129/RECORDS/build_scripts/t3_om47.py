from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; explicit task restriction',p,a,r,False,'Supplied English editorial material retained under the record-only instruction.',True)
for i in ['OM-OPUS-0218','OM-SOL-1238']:
 ro(i,'7.2.3','7.3.3','The reference after grace a prints 7.2.3. The supplied correction points to the immediately preceding construction lemma; preserve the explicit record-only reference. This is the same place reported by both models.')
for i in ['OM-OPUS-0219','OM-SOL-1239']:
 ro(i,'7.2.4','7.3.4','The reference after En vertu de prints 7.2.4. Exercise 7.3.4 is visible above and gives the comparison of the truncated and full simple complexes used here. Preserve the record-only cross-reference; the two reports concern the same place.')
ro('OM-SOL-1237','VI b (2.3.2.2), Remarque','V bis (2.3.2.2), Remarque','The scan visibly prints VI b. Preserve the supplied record-only reference to V bis; its target is not newly inspected here.')
ro('OM-OPUS-0220','nicht additiver','nicht-additiver','The title in the scan separates nicht and additiver by a space. Preserve the supplied hyphenated bibliographical reading under the explicit record-only instruction.')
decide('OM-SOL-1240','misprint','Calculus of fraction and homotopy theory','Calculus of fractions and homotopy theory','The scan gives singular fraction in the title. The same Gabriel and Zisman work is cited with plural fractions in the supplied original source 71766d9, Expose IV bibliography, entry 2; this independently confirms the missing final s. The human bibitem markup is unchanged.',True,'The English title already silently has Fractions; expose the singular printed form and plural corrected form without changing title capitalization or citation markup.')
patch('OM-SOL-1240','FR',480,'Calculus of fraction and homotopy','Calculus of \\SGAReview{OM-SOL-1240}{fraction}{fractions} and homotopy',2)
patch('OM-SOL-1240','EN',480,'Calculus of Fractions and Homotopy','Calculus of \\SGAReview{OM-SOL-1240}{Fraction}{Fractions} and Homotopy',1)
