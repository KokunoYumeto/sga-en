from t3_provenance_tools import *
fix('OM-SOL-1246','The proper-support functor belongs to the composite fj, so the support mark must follow the closing parenthesis.',r'R^2(fj_!)',r'R^2(fj)_!')
for old in [r'R^{2}(fj_{!})\ZZ/n(1)$ dans',r'R^{2}(fj)_{!}\ZZ/n(1)$ dans']:
 patch('OM-SOL-1246','FR',490,old,r'\SGAReview{OM-SOL-1246}{R^{2}(fj_{!})\ZZ/n(1)}{R^{2}(fj)_{!}\ZZ/n(1)}$ dans',1)
fix('OM-SOL-1247','The Spec argument needs its own closing parenthesis before the second Hom argument G.',r'\Hom_S(\Spec(H^0(X,\Oo_X),G)',r'\Hom_S(\Spec(H^0(X,\Oo_X)),G)')
both('OM-SOL-1247','FR',493,r'\Hom_{S}(\Spec (H^0(X,\Oo_{X}),G)',r'\Hom_{S}(\Spec (H^0(X,\Oo_{X})),G)')
fix('OM-SOL-1280','The represented functor takes a test scheme S over k; section is the printed word error.','section S','schéma S / scheme S')
both('OM-SOL-1280','FR',544,'chaque section $S$','chaque schéma $S$')
old=r'\SGAvar{the presheaf which associates with every section $S$ over $k$ the set}{the presheaf which associates with every scheme $S$ over $k$ the set}{EN-V01268}'
new=r'the presheaf which associates with every \SGAReview{OM-SOL-1280}{section}{scheme} $S$ over $k$ the set'
patch('OM-SOL-1280','EN',544,old,new,1)
fix('OM-SOL-1285','The lifted section is defined over W(k), so its target is the lifted curve bar-X-1, rather than the special fiber.',r"s'_i\text{ section of }\bar X",r"s'_i\text{ section of }\bar X_1")
both('OM-SOL-1285','FR',546,r"section $s'_{i}$ de $\bar{X}$",r"section $s'_{i}$ de $\bar{X}_{1}$")
both('OM-SOL-1285','EN',546,r"section $s'_{i}$ of $\bar{X}$",r"section $s'_{i}$ of $\bar{X}_{1}$")
for id,pow in [('OM-SOL-1298',''),('OM-SOL-1299','^{i}')]:
 fix(id,'The preceding proper-support base-change diagram determines the two displayed direct images, whose support marks are omitted in print.',f'R{pow}f_W',f'R{pow}f_{{W!}}')
 for lang in ['FR','EN']:
  for form in ['W','W!']:
   old='R'+pow+'f_{'+form+r'}\ZZ/n(d)$'
   new=r'\SGAReview{'+id+'}{R'+pow+r'f_{W}\ZZ/n(d)}{R'+pow+r'f_{W!}\ZZ/n(d)}$'
   count=sum(TEXT[lang][a:b].count(old) for a,b in regions(lang,565))
   if count:patch(id,lang,565,old,new,count)
fix('OM-SOL-1312','The specialization is along the base-change map g in the cited formula, so its coefficient algebra is g-star A.',r'\mathcal B=f^*\mathcal A=M',r'\mathcal B=g^*\mathcal A=M')
for lang in ['FR','EN']:both('OM-SOL-1312',lang,575,r'\mathcal{B}=f^{\ast}\mathcal{A}=M',r'\mathcal{B}=g^{\ast}\mathcal{A}=M')
fix('OM-SOL-1317','The adjective agrees with plural objets.','objets ... relatif','objets ... relatifs')
for s in ['relatif','relatifs']:
 patch('OM-SOL-1317','FR',582,r'\hyperref[XVIII.par3.1.16.1]{3.1.16.1} '+s+' à \n',r'\hyperref[XVIII.par3.1.16.1]{3.1.16.1} \SGAReview{OM-SOL-1317}{relatif}{relatifs} à '+'\n',1)
amend('OM-SOL-1317',en_effect='English relative has no number inflection and is unchanged.')
fix('OM-SOL-1318','The terminal K-double-prime expression has one unmatched closing parenthesis; remove that extra parenthesis.',r"K''(U,V,\varphi))",r"K''(U,V,\varphi)")
review=r"\SGAReview{OM-SOL-1318}{K''(U,V,\varphi))}{K''(U,V,\varphi)}"
for old in [r"K''(U,V,\varphi)){\quoi}",r"K''(U,V,\varphi){\quoi}"]:
 patch('OM-SOL-1318','FR',582,old,review+r'{\quoi}',1)
patch('OM-SOL-1318','EN',582,r"\SGAvar{\ZZ/N(-d)=K''(U,V,\varphi))}{\ZZ/n(-d)=K''(U,V,\varphi)}{EN-V01920}",r'\SGAvar{\ZZ/N(-d)}{\ZZ/n(-d)}{EN-V01920}='+review,1)
fix('DP0626','The already viewed second occurrence uses t with no subscript. Restore that author notation while leaving the adjacent original reference markup unchanged.','t','t',True)
patch('DP0626','FR',583,'définition de $t_f$','définition de $t$',1)
patch('DP0626','EN',583,'definition of $t_f$','definition of $t$',1)
fix('OM-SOL-1321','The boundary divisor is taken in the resolved scheme X-prime, which contains the stated open immersion of U.',r'Y=X-U',r"Y=X'-U")
for lang in ['FR','EN']:both('OM-SOL-1321',lang,589,r'Y=X-U',r"Y=X'-U")
for id,exp in [('OM-SOL-1327','p+q'),('OM-SOL-1328','q'),('OM-SOL-1329','N+1')]:
 old='H^{'+exp+"}(U',𝛍_{n})";new='H^{'+exp+r'}(\hat{U},𝛍_{n})'
 fix(id,'The Leray sequence is for the completion map g from U-hat to U; its abutment and following terms therefore have domain U-hat.',old,new)
 for lang in ['FR','EN']:both(id,lang,605,old,new)
fix('OM-SOL-1333','The predicate adjective agrees with the masculine mathematical symbol p.','p est égale','p est égal')
both('OM-SOL-1333','FR',618,'$p$ est égale à la','$p$ est égal à la')
amend('OM-SOL-1333',en_effect='English is equal has no gender inflection and is unchanged.')
fix('OM-SOL-1343','The author’s surname is Abhyankar, as independently spelled in the already reviewed Tome 3 bibliography at p.249. Correct the name while retaining the bibliography identifier.','Abyankhar','Abhyankar')
for name in ['Abyankhar','Abhyankar']:
 old=r'\bibitem{SGA4-19:2} \textsc{'+name+'}'
 patch('OM-SOL-1343','FR',638,old,r'\bibitem{SGA4-19:2} \textsc{\SGAReview{OM-SOL-1343}{Abyankhar}{Abhyankar}}',1)
patch('OM-SOL-1343','EN',638,r'\SGAvar{\bibitem{sga4.exp.XIX.bib.2}\textsc{Abyankhar}, S.}{\bibitem{sga4.exp.XIX.bib.2} \textsc{Abhyankar}, S.}{EN-V01385}',r'\bibitem{sga4.exp.XIX.bib.2} \textsc{\SGAReview{OM-SOL-1343}{Abyankhar}{Abhyankar}}, S.',1)
# This English clause is an original human editorial addition, not a translation insertion.
p=OUT/'patches.jsonl';rows=[json.loads(s) for s in p.read_text().splitlines()];rows=[r for r in rows if r['id']!='C756'];p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
p=OUT/'english_fixes.jsonl';rows=[json.loads(s) for s in p.read_text().splitlines()]
for r in rows:
 if r['id']=='C756':
  r.update(verdict='apparatus only; original editorial addition retained',reason='The original 71766d9 source explicitly adds the rigidification hypothesis at this locus. Preserve its existing English translation; the printed absence is recorded in the apparatus.',apparatus=True,patch_ids=[],protection_provenance={'source':'Orgogozo71766d9:18/18.tex','sha256':hashlib.sha256((SRC/'orgogozo_71766d9/18/18.tex').read_bytes()).hexdigest(),'basis':'original editorial addition','finding':'The rigidification clause is explicitly present in the original source.'})
p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
