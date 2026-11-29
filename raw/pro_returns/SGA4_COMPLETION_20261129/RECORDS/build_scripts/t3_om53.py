from t3_scan_records import *
decide('OM-OPUS-0240','misprint',r'f_*\GG_m(\mathfrak m)\text{ in both occurrences}',r'\bar f_*\GG_m(\mathfrak m)\text{ in both occurrences}','Both the paragraph and its quoted restatement print unbarred f. The modulus sheaf is on the completed curve, whose structure map is bar f. The two masters silently supply both bars; pair both occurrences.',True,'Use both paired bars in English.')
for l,n in [('FR',4),('EN',2)]:patch('OM-OPUS-0240',l,540,r'\bar{f}_{\ast}\GG_{m}(\mathfrak{m})',r'\SGAReview{OM-OPUS-0240}{f_{\ast}}{\bar{f}_{\ast}}\GG_{m}(\mathfrak{m})',n)
decide('OM-SOL-1283','misprint',r'\sheafPic_{\mathfrak m,X/k}',r'\sheafPic_{\mathfrak m,\bar X/k}','The first group in the paragraph has no bar on X, whereas the identity-component subgroup immediately following it and all subsequent Ext terms have bar X. The modulus is defined on that complete curve. Supply the missing bar.',True,'Correct the same missing bar in English while retaining the print alternative.')
for l,n in [('FR',2),('EN',1)]:patch('OM-SOL-1283',l,545,r'\sheafPic_{\mathfrak{m},X/k}',r'\SGAReview{OM-SOL-1283}{\sheafPic_{\mathfrak{m},X/k}}{\sheafPic_{\mathfrak{m},\bar{X}/k}}',n)
decide('OM-SOL-1289','misprint',r'\underline w_0,\ldots,w_n',r'\underline w_0,\ldots,\underline w_n','The last entry in the first enumeration has no underline, although every later w_n and the initial w_0 denotes an underlined tuple of parameters. Restore that tuple notation in the corrected form.',True,'English silently has the underline; preserve both readings.')
a=r'\underline{w}_{0},\ldots,w_{n}';b=r'\underline{w}_{0},\ldots,\underline{w}_{n}';new=r'\underline{w}_{0},\ldots,\SGAReview{OM-SOL-1289}{w_{n}}{\underline{w}_{n}}'
for l in ['FR','EN']:
 for old in [a,b]:
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,551))
  if num:patch('OM-SOL-1289',l,551,old,new,num)
