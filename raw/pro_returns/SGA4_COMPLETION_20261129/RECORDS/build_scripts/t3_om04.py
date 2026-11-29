from t3_scan_records import *
def ro(id,printed,adopted,reason):
 decide(id,'apparatus only: print verified',printed,adopted,reason,False,'Protected editorial material retained.',True)
def corr(id,printed,adopted,reason):
 decide(id,'correct-print-misprint',printed,adopted,reason,True,'Apply where no protected pair already supplies the correction.')
corr('OM-SOL-0756','n=1','n=-1','Print has 1. The induction then begins at n>=0, so its vacuous initial degree is -1; English already has the protected paired correction.')
patch('OM-SOL-0756','FR',99,'est triviale si $n=1$',r'est triviale si $\SGAReview{OM-SOL-0756}{n=1}{n=-1}$',expected=1)
ro('OM-SOL-0806','IX 2.9 (iii)','Existing reference retained','The scan explicitly prints (iii). The constructible-subobject reference would require (ii), already used in English; the existing reference markup is retained.')
ro('OM-SOL-0807','IX 2.14','Existing reference retained','The scan prints IX 2.14 for finite products. English already cites IX 2.6 (ibis); this is a protected reference and no retargeting is made.')
corr('OM-SOL-0808',r'C(S)=\pi_0(X_{\bar S})',r'C(s)=\pi_0(X_{\bar s})','Both occurrences of S in the printed formula are capital. C measures the connected components of a geometric fiber at s; both masters silently have the corrected lowercase variables, which are now marked.')
patch('OM-SOL-0808','FR',147,r'C(s)=\pi_0(X_{\bar{s}})',r'\SGAReview{OM-SOL-0808}{C(S)=\pi_0(X_{\bar{S}})}{C(s)=\pi_0(X_{\bar{s}})}',expected=2)
patch('OM-SOL-0808','EN',147,r'C(s)=\pi_0(X_{\bar s})',r'\SGAReview{OM-SOL-0808}{C(S)=\pi_0(X_{\bar S})}{C(s)=\pi_0(X_{\bar s})}',expected=1)
ro('OM-SOL-0809','Alors il est également vrai pour [sentence stops]','Existing editorial material retained','The printed statement ends after pour, and page 148 begins the proof; f is genuinely missing. This report is record-only, so the existing French and English editorial treatment is left intact.')
ro('OM-SOL-0810','IX 2.15 (i)','Existing reference retained','The scan visibly prints 2.15 (i). English already uses 2.14 (i); the reference is protected and its printed form is recorded.')
ro('OM-SOL-0812',r'\bar j_!\bar j^*\bar F',r'Existing unbarred comparison in English retained','The comparison in parentheses repeats the barred expression in print. The earlier argument concerned the unbarred expression; record the printed repetition without changing this record-only place.')
ro('OM-SOL-0813','le membre de droite','Existing editorial treatment retained','Print says droite. The hypothesis on the barred proper morphism directly gives the left member of the displayed isomorphism; English already expresses that correction. This record-only report is retained in apparatus.')
