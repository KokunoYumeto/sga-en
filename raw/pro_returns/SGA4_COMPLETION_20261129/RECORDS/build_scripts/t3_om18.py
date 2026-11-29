import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
id='OM-SOL-0942';old=r"\Aa'(S^{-1})";new=r"\Aa'({S'}^{-1})"
decide(id,'confirmed print misprint',old,new,'The proof again prints S without a prime in the localization of Aa-prime. Its multiplicative system is the inverse image S-prime defined on the preceding page, so this occurrence follows the correction in (2.3.1).',True,'Same source-category localization correction in English.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,294,old,r'\SGAReview{'+id+'}{'+old+'}{'+new+'}',n,prefix=50)
ro('OM-SOL-0943','CD 1.2.1','Existing CD 1.2.1 / I 1.2.1 pair','The scan prints CD 1.2.1 without the chapter I. Preserve the exact supplied citation pair; the external reference has not been independently verified here.')
ro('OM-OPUS-0189','y ->[g] Z','y ->[g] z','The scan uses capital Z, whereas the base-category objects in this convention are x,y,z. Preserve the supplied capitalization pair exactly.')
ro('OM-SOL-0946','unlabelled arrow A -> B','arrow labelled f','The lower horizontal arrow of (2.4.1.2) is unlabelled on the scan. The paragraph says f and s are given, which identifies this arrow as f. Preserve the supplied whole-diagram pair.')
ro('OM-OPUS-0190',"B^1, v and s in S^1; A_1,F_*A_1,B_1", "B-prime, s in S^1 and u; A^1,F_*A^1,B^1",'The scan contains all the reported inconsistent labels before and within (2.4.1.4). The supplied protected pairs already distinguish the new auxiliary B-prime from the chosen replacement B^1, and superscript the chosen replacements. Retain those exact pairs.')
ro('OM-SOL-0947','s on the upper diagram left vertical','F_*(s)','The scan labels the arrow between F_*(A) and F_*(A-prime) by s. The surrounding text explicitly applies F_* to s. The existing whole-diagram pair already corrects the label and is retained.')
id='OM-SOL-0948'
decide(id,'confirmed print misprint','f with target A and source B','f with target B and source A','The scan reverses the source and target in the sentence introducing f. The arrow A -> B labelled f in (2.4.1.4), and the use of F_*A^1 over B, determine the intended orientation.',True,'Same target/source correction in English.',True)
patch(id,'FR',300,'de but\n$A$, de source $B$',r'\SGAReview{OM-SOL-0948}{de but $A$, de source $B$}{de but $B$, de source $A$}',2)
patch(id,'EN',300,'with target $A$, source $B$',r'with \SGAReview{OM-SOL-0948}{target $A$, source $B$}{target $B$, source $A$}',1)
ro('OM-SOL-0949','B^1','B-prime','The auxiliary object sought is printed B^1. The diagram names the new common source B-prime, distinct from the previously chosen B^1. The protected pair is retained.')
ro('OM-SOL-0950','v and s in S^1','s in S^1 and u','The scan calls the auxiliary arrow v, but (2.4.1.4) calls it u. Preserve the supplied exact wording pair, including its order.')
ro('OM-SOL-0951','A_1, F_*A_1, B_1','A^1, F_*A^1, B^1','These three labels are printed with subscripts in the diagram; the chosen replacements in the text use superscripts. The existing protected whole-diagram pair repairs the labels and is retained.')
ro('OM-SOL-0952','B ->[s_B] B_1','Mathematically required: B <-[s_B] B^1; protected diagram retained','The scan arrow s_B points from B to B_1. Earlier on this same page s_B was chosen with target B and source B^1, so it must point left. Both supplied protected diagram alternatives retain the rightward arrow; preserve them exactly and place this additional direction correction in the apparatus.')
