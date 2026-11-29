from t3_scan_records import *
decide('OM-OPUS-0245','misprint','morphismes trace (2.8.1) et XVII 6.2. )','morphismes trace (cf. (2.8.1) et XVII 6.2)','The scan has a closing parenthesis after the two references with no matching outer opening parenthesis. Supply an opening parenthetical cf. and remove the stray full stop before its closing parenthesis. Both original cross-reference commands and targets remain unchanged.',True,'Make the corresponding parenthetical see insertion and punctuation repair in English, keeping both printed and corrected forms.')
for l,n,lead,cf in [('FR',2,'morphismes trace ',r'\cf '),('EN',1,'trace morphisms ','see ')]:
 patch('OM-OPUS-0245',l,558,lead+r'\eqhyperref[XVIII.eq2.8.1]{2.8.1}',lead+r'\SGAReview{OM-OPUS-0245}{}{('+cf+r'}\eqhyperref[XVIII.eq2.8.1]{2.8.1}',n)
 for ending in ['.)','']:
  old=r'\hyperrefext[XVII][XVII.subsec6.2]{6.2}'+ending+'\n'+r'\begin{equation*}'
  num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,558))
  if num:patch('OM-OPUS-0245',l,558,old,r'\hyperrefext[XVII][XVII.subsec6.2]{6.2}\SGAReview{OM-OPUS-0245}{.)}{)}'+'\n'+r'\begin{equation*}',num)
decide('OM-SOL-1290','record-only; explicit task restriction','(XVII 6.2.7.2)','(XVII 6.2.7.4)','The opening parenthetical reference visibly ends in 6.2.7.2. Preserve the supplied record-only corrected reference; its target is not newly inspected here.',False,'Retain the supplied English reference pair.',True)
for i,pre,post in [('OM-SOL-1291','2d}',r'\ZZ/n(d)='),('OM-SOL-1292','H^{2d}(',r'\ZZ/n(d))')]:
 decide(i,'misprint',pre+r"Rf'_V"+post,pre+r"Rf'_{V!}"+post,'The enlarged scan shows no support exclamation mark at this occurrence, whereas the source of t and the factorization diagram both have it. The truncation and its top cohomology must be formed from the same proper-support direct image.',True,'English silently supplies the support sign; retain the printed omission as the first alternative.')
 for l in ['FR','EN']:
  for base in [r"Rf'_{V}",r"Rf'_{V!}"]:
   old=pre+base+post;new=pre+r"\SGAReview{"+i+r"}{Rf'_{V}}{Rf'_{V!}}"+post
   num=sum(TEXT[l][s:e].count(old) for s,e in regions(l,562))
   if num:patch(i,l,562,old,new,num)
