import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-0916',r'D^+(\Bb)',r'D^+(\Aa)','The scan prints Bb for the restricted source category, while the functor is defined on D(Aa). The exact supplied pair already distinguishes the correct source category; retain it.')
ro('OM-SOL-0921',r'H^j(\tau_{\ge i}(L))=0',r'H^j(\tau_{\ge i}(M))=0','The scan has L inside this truncation. The paragraph has just introduced the acyclic cone M and derives the vanishing of F(M), so the existing M correction is coherent. Retain the supplied pair.')
id='OM-SOL-0925'
decide(id,'confirmed print misprint',r'\epsilon',r'\Ee','The initial category symbol of Proposition 2.1.3 is a small epsilon on the scan, while the fibers and preceding definition use Ee. Normalize only this isolated name in corrected forms.',True,'Same symbol pair in English.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,284,r'$\epsilon$',r'$\SGAReview{OM-SOL-0925}{\epsilon}{\Ee}$',n)
id='OM-SOL-0926'
decide(id,'confirmed print omission','unlabelled bottom arrow x-prime -> x','bottom arrow labelled g','The bottom horizontal arrow in (2.1.3.1) has no printed label. The following formula uses g* and the proof states fg-prime=gf-prime; these identify its intended label g.',True,'Same omitted/restored arrow label in English.',True)
old="\\xymatrix{\ny'  \\ar[r]^{g'} \\ar[d]_{f'}& y\\ar[d]^{f}         \\\\\nx'          \\ar[r]    & x.\n}"
new=old.replace("x'          \\ar[r]    & x.","x'          \\ar[r]_{g}    & x.")
for l,n in [('FR',2),('EN',1)]:patch(id,l,284,old,r'\SGAReview{'+id+'}{'+old+'}{'+new+'}',n)
for id,old,new,reason in [
 ('OM-SOL-0927',r"g'_{\ast}f'_{\ast}{g'}^{\ast}F",r"g_{\ast}f'_{\ast}{g'}^{\ast}F",'The scan has g-prime as the outer direct image. The inner f-prime direct image lies over x-prime, whose map to x is g, so the extra prime is ill-typed.'),
 ('OM-SOL-0928',r"${f'}^{\ast}f'_{\ast}F$",r"$f^{\ast}f_{\ast}F$",'The scan has primes on both f symbols in the second additional inverse image. F lies over y, so the required adjunction object is f*f_*F over y; f-prime has the wrong source.')]:
 decide(id,'confirmed print misprint',old,new,reason,True,'Same print/corrected formula pair in English.',True)
 for l,n in [('FR',2),('EN',1)]:patch(id,l,285,old,r'\SGAReview{'+id+'}{'+old+'}{'+new+'}',n)
ro('OM-SOL-0929','First Hom_y(F,F) chain asserted bijective','Omit the first chain; retain the valid Hom_x-prime adjunction chain','The scan asserts both chains are bijections. Pullback need not induce a bijection on endomorphisms of F, whereas the second chain follows from the strict direct and inverse image properties. The supplied protected deletion already implements this repair and is retained.')
ro('OM-SOL-0930','(2.1.2.2)','(2.1.3.2)','The second diagram reference in the proof prints 2.1.2.2; the base-change diagram on the preceding page is 2.1.3.2. Retain the supplied exact reference pair.')
ro('OM-SOL-0931','bijections; first equality in the final Hom chain','maps; first arrow in the final Hom chain','The scan says bijections and prints an equality first. The natural operation sends the identity of F to the base-change morphism but need not be bijective on all endomorphisms. The supplied protected wording and arrow pairs already make this distinction.')
ro('OM-SOL-0932',r'u_3=g^{1*}(u_2)',r"u_3=g'^*(u_2)",'The final paragraph prints a raised 1 after g. The diagram and stated pullback composition require g-prime; retain the exact existing pair.')
