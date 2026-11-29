from t3_scan_records import *
decide('OM-OPUS-0250','misprint',r'A[1/x_r]',r'A_\alpha[1/x_r]','The first line omits alpha. The argument concerns a section of the smooth algebra A-alpha[1/x-r], which is explicitly named again on the following line.',True,'Restore the omission as the first alternative to the corrected English expression.')
for l,lead in [('FR','fermée de $'),('EN','closed fiber\nof $')]:
 for b in [r'A[1/x_{r}]',r'A_{\alpha}[1/x_{r}]']:
  old=lead+b
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,602))
  if num:patch('OM-OPUS-0250',l,602,old,lead+r'\SGAReview{OM-OPUS-0250}{A[1/x_{r}]}{A_{\alpha}[1/x_{r}]}',num)
decide('OM-OPUS-0251','misprint',r'(R^*i^!)\mu_n',r'(R^2i^!)\mu_n','The scan shows a star in the exponent of R in 3.3.2. The regular immersion has codimension one, and the next term is the first higher direct image on its complement; the required support degree is two.',True,'Restore the printed star as the first alternative to the corrected English degree.')
for l in ['FR','EN']:
 for b in [r'R^{\ast}i^{!}',r'R^{2}i^{!}']:
  old='('+b+r')𝛍_{n}\simeq i^{\ast}'
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,609))
  if num:patch('OM-OPUS-0251',l,609,old,r'(\SGAReview{OM-OPUS-0251}{R^{\ast}i^{!}}{R^{2}i^{!}})𝛍_{n}\simeq i^{\ast}',num)
decide('OM-SOL-1331','misprint',"groupes cycliques d'ordres n","groupes cycliques d'ordre n",'The scan has the plural ordres. The one fixed integer n is the common order of every cyclic group, so the singular is appropriate.',True,'The existing English groups of order n already expresses both French readings naturally; no English text change is needed.')
for old in ["cycliques d'ordres $n$","cycliques d'ordre $n$"]:
 patch('OM-SOL-1331','FR',609,old,r"cycliques \SGAReview{OM-SOL-1331}{d'ordres}{d'ordre} $n$",1)
decide('OM-SOL-1334','misprint','le corps des fonctions rationnelles',"l'anneau des fonctions rationnelles",'The scan calls R(A) a field in Corollary 6.3, although A is not assumed integral. The preceding paragraph on the same page defines R(A) as its ring of rational functions. Use that ring formulation consistently.',True,'Change field to ring in the corrected English form and retain field in the printed form.')
patch('OM-SOL-1334','FR',619,'Soit $R(A)$ le corps des fonctions rationnelles',r"Soit $R(A)$ \SGAReview{OM-SOL-1334}{le corps}{l'anneau} des fonctions rationnelles",2)
patch('OM-SOL-1334','EN',619,'Let $R(A)$ be the field of rational functions',r'Let $R(A)$ be the \SGAReview{OM-SOL-1334}{field}{ring} of rational functions',1)
