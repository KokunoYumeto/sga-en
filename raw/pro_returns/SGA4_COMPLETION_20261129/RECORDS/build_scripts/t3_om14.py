import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def ro(id,printed,adopted,reason):decide(id,'record-only; protected editorial material retained',printed,adopted,reason,False,'Exact supplied English pair retained.',True)
ro('OM-SOL-0888','i <_2 i','j <_2 i','The second condition below the summation sign is visibly i <_2 i. The sign counts inversions between the two orders, requiring j <_2 i. The supplied protected readings are retained.')
id='OM-SOL-0890'
decide(id,'confirmed print misprint',r'-d_j[1_i]^{\sheafk+1_i}',r'-d_j^{\sheafk+1_i}','The scan repeats [1_i] on the differential on the right. The shifted differential is the negative of the original differential at the shifted degree; repeating the shift would change its source degree. Remove only the second [1_i] in corrected forms.',True,'Same print/corrected formula pair in English.',True)
for l,n in [('FR',2),('EN',1)]:
 old=r'-d_j[1_i]^{\sheafk +1_i}'
 patch(id,l,261,old,r'\SGAReview{'+id+'}{'+old+r'}{-d_j^{\sheafk +1_i}}',n)
ro('OM-SOL-0891',r'\sigma^{\underline{k}}',r'\sigma^k','The exponent over sigma is underlined on the scan. This paragraph concerns singly graded complexes, hence an integer k. The supplied protected pair is retained.')
ro('OM-SOL-0892','f* from F(K) to F(L)','f* from F(K) to F(M)','The printed destination is F(L). The connecting degree-one map of the displayed dual short exact sequence runs from F(K) to F(M). The supplied protected readings are retained.')
id='OM-SOL-0893'
decide(id,'confirmed print misprint','(k,L,M,u,v,f)','(K,L,M,u,v,f)','The tuple on the scan starts with a lower-case k. The complex in the preceding exact sequence is K; both masters have silently normalized this letter. Expose the printed/corrected distinction.',True,'Same lower-case/upper-case pair in English.',True)
for l,n in [('FR',2),('EN',1)]:patch(id,l,263,'$(K,L,M,u,v,f)$',r'$\SGAReview{'+id+r'}{(k,L,M,u,v,f)}{(K,L,M,u,v,f)}$',n)
