from t3_scan_records import *
def d(i,v,p,a,r,c=False,e='',ap=None):decide(i,v,p,a,r,c,e,ap)
def review(i,l,p,old,printed,new,n=2):patch(i,l,p,old,r'\SGAReview{'+i+'}{'+printed+'}{'+new+'}',n)
def om(i,p,r):d(i,'record-only: protected editorial material',p,'Existing editorial variant retained',r,False,'Existing English variant retained',True)
for i in ['DP0550','DP0551']:d(i,'scan agrees with proposed reading; protected variant retained',r'\otimes',r'\otimes','The lower-left corner has a circled tensor sign; the boxed tensor is in the upper-right corner. Existing variant structure is protected.',False,'Existing bilingual variant retained',True)
d('OM-OPUS-0195','accepted print misprint','lesquel','lequel','The scan reads lesquel; the singular antecedent diagramme requires lequel.',True,'English in which already has the correct relation')
review('OM-OPUS-0195','FR',370,'lequel','lesquel','lequel')
om('OM-SOL-1066',r'p^*K\otimes q^*L','The lower-right tensor has neither a derived superscript nor a coefficient subscript in print; both are supplied in the protected variant.')
om('OM-SOL-1067','les flèches de Künneth','The printed explanation uses the plural; existing singular correction remains protected.')
d('DP0552','scan confirms absent reference; protected reference retained','No 4.1.9 reference','Existing 4.1.9 hyperlink retained','The inequality is followed directly by est équivalente in print. The hyperlink is protected.',False,'Existing reference retained',True)
d('DP0553','scan confirms fuller printed citation; protected citation retained','DOLD PUPPE [1.2.9 pg.213]','Existing citation markup retained','The image has 1.2.9; the citation and its variant markup are protected.',False,'Existing citation retained',True)
d('DP0554','transcription repair','Condition','Condition','Capital C is clear at the beginning of item (i).',True,'Capitalize the corresponding English item')
patch('DP0554','FR',391,r'\item condition\SGApageno',r'\item Condition\SGApageno',2)
patch('DP0554','EN',391,r'\item condition\SGApage',r'\item Condition\SGApage',1)
d('OM-SOL-1091','accepted print misprint','isomorphisme de topos','morphisme de topos','Condition (ii) is used below for the general morphism u; for an isomorphism the bounded direct-image condition would impose no needed acyclicity. The canonical-resolution argument concerns morphisms.',True,'Use morphism, with printed isomorphism preserved in original form')
review('OM-SOL-1091','FR',391,'isomorphisme de topos','isomorphisme de topos','morphisme de topos')
review('OM-SOL-1091','EN',391,'an isomorphism of topoi','an isomorphism of topoi','a morphism of topoi',1)
d('DP0555','transcription repair',r'R\Sym^n_S(\bar u)_*',r'R\Sym^n_S(\bar u)_*','The subscript in the composite is the capital base-scheme S.',True,'English already uses capital S')
patch('DP0555','FR',394,r'R\Sym^n_s(\bar{u})_*',r'R\Sym^n_S(\bar{u})_*',2)
d('DP0556','scan agrees with composed functor; protected variant retained',r'L\Gamma^n_{ext}j_!',r'L\Gamma^n_{ext}j_!','The j with lower exclamation mark is a following functor. The original and corrected master branches already encode an editorial change here.',False,'English already has the following j_! factor',True)
d('DP0557','scan confirms two primes; protected reference retained',"5.5.13.5 (vii'')",'Existing reference variants retained','The displayed final-arrow label has two primes in the image; the existing reference replacement stays protected.',False,'Existing reference variants retained',True)
d('OM-SOL-1094','accepted print misprint',r'R\Sym_S(u)_!',r'R\Sym^n_S(u)_!','The degree n is missing in (5.5.19.2), although its codomain and both neighboring occurrences specify the nth symmetric power.',True,'Encode the missing degree in the English original form')
review('OM-SOL-1094','FR',394,r'R\Sym_{S}(u)_{!}L\Gamma^{n}_{\ext}',r'R\Sym_{S}(u)_{!}L\Gamma^{n}_{\ext}',r'R\Sym^{n}_{S}(u)_{!}L\Gamma^{n}_{\ext}')
review('OM-SOL-1094','EN',394,r'R\Sym^n_S(u)_{!}L\Gamma^n_{\ext}\leqno',r'R\Sym_S(u)_{!}L\Gamma^n_{\ext}',r'R\Sym^n_S(u)_{!}L\Gamma^n_{\ext}',1)
# Keep the display-number command outside the review macro.
p=OUT/'patches.jsonl';rows=[json.loads(x) for x in p.read_text().splitlines()]
for r in rows:
 if r['id']=='OM-SOL-1094' and r['language']=='EN':r['new']+=r'\leqno'
p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
om('OM-SOL-1095',"5.5.13.5 (vii'')",'The print places this reference over the final arrow; the protected corrected composition and reference are retained.')
for i in ['DP0558','DP0559']:d(i,'page boundary verified; no missing content','Page 396 ends with the announcement; page 397 opens with the diagram','Complete continuous master retained','Both consecutive scans were viewed. The diagram is present in both language masters; the dispute concerns the earlier page cut.',False,'No change required')
d('OM-SOL-1097','accepted print misprint',r'\Sym^n_S(u\prime)_!',r'\Sym^n_{S\prime}(u\prime)_!','Both lower-right direct images in (v double-prime) have base S in print; u-prime is a morphism over S-prime in the base-change diagram, requiring S-prime.',True,'Correct both corresponding lower-row terms')
for l,o,n,count in [
 ('FR',r"\Sym^{n}_S(u')_{!} ",r"\Sym^{n}_{S'}(u')_{!} ",2),
 ('FR',r"\Sym^{n}_{S}(u')_{!}L\Gamma^{n}_{\ext}g'^{\ast}.",r"\Sym^{n}_{S'}(u')_{!}L\Gamma^{n}_{\ext}g'^{\ast}.",2),
 ('EN',r"\Sym^n_S(u')_{!}\Sym^n_g",r"\Sym^n_{S'}(u')_{!}\Sym^n_g",1),
 ('EN',r"\Sym^n_S(u')_{!}L\Gamma^n_{\ext}g'^{\ast}.",r"\Sym^n_{S'}(u')_{!}L\Gamma^n_{\ext}g'^{\ast}.",1)]:review('OM-SOL-1097',l,396,o,o,n,count)
d('DP0560','transcription repair','One terminal comma','One terminal comma','The final diagram has one comma, whereas the TeX cell contains two.',True,'Remove the extra English comma too')
for l,n in [('FR',2),('EN',1)]:patch('DP0560',l,405,r'\Spec(k), \ar[l],',r'\Spec(k), \ar[l]',n)
om('OM-OPUS-0208',r'(\mathbb Z/\ell)_X','The printed summand still has subscript X; the surrounding sentence identifies the component X-prime. Existing editorial correction remains protected.')
d('DP0561','doubtful glyph; retained','A phi-shaped typewritten glyph in all three occurrences',r'\Phi','The glyph has a small oval and long stem, but the typewritten capital/lowercase distinction is not secure enough to change the named functor. Retain Phi consistently, with the ambiguity recorded.',False,'Retain the existing Phi notation')
om('OM-SOL-1124',r'\Phi','The final printed occurrence lacks the X subscript; the existing subscript insertion remains protected.')
d('DP0562','scan confirms absent word; protected variant retained','un morphisme quasi-fini plat','Existing separated-word variant retained','No séparé appears in the printed first sentence of 6.3.16.',False,'Existing English variant retained',True)
om('OM-SOL-1162',r'\Tr_g(u)_n; \Tr_f\Tr_g(u); \Tr_{fg}(u)','These three labels are visible on the diagram. Existing trace-label corrections remain protected.')
om('OM-SOL-1163',"S'",'The first sentence prints S-prime; the existing S-double-prime variant remains protected.')
d('OM-SOL-1164','accepted print misprint',"en terme d'anneaux","en termes d'anneaux",'The printed singular is a grammatical error in the expression en termes de.',True,'English already uses plural terms')
review('OM-SOL-1164','FR',446,"en terme d'anneaux","en terme d'anneaux","en termes d'anneaux")
om('OM-SOL-1165',r'f_!T','The definition prints T as the object after the direct-image functor; its protected correction to the sheaf is retained.')
om('OM-SOL-1166','(IV 14. blank)','The printed cross-reference is visibly incomplete. Existing replacement reference remains protected.')
