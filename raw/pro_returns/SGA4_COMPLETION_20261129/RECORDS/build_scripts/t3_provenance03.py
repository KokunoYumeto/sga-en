from t3_provenance_tools import *
fix('DP0584','The previously viewed scan places i in the subscript of ell. Restore that nested index in the diplomatic French branch.',r'\mu_{\ell_i}',r'\mu_{\ell_i}',True)
patch('DP0584','FR',496,r'𝛍_{\ell i}',r'𝛍_{\ell_i}',1)
amend('DP0584',en_effect='English and corrected French already have the nested index.')
fix('OM-SOL-1248','The group introduced for the rigid analytic construction is U-m; the displayed Hom forgets its subscript.',r'\Hom(U,G)',r'\Hom(U_m,G)')
for l in ['FR','EN']:both('OM-SOL-1248',l,496,r'\Hom(U,G)',r'\Hom(U_m,G)')
for i in ['DP0585','DP0586']:fix(i,'The already verified glyph is capital Omega, with feet. The unpaired cap and Lambda transcriptions are restored to the author’s Omega notation.',r'L\Omega(G_s/k(s))',r'L\Omega(G_s/k(s))',True)
for l in ['FR','EN']:
 for b in [r'L\cap (G_{s}/k(s))',r'\mathrm{L}\Lambda(G_{s}/k(s))']:
  # The first and second occurrence have distinct dispute identifiers.
  for st,en in regions(l,498):
   poss=[];a=st
   while True:
    a=TEXT[l].find(b,a,en)
    if a<0:break
    poss.append(a);a+=len(b)
   for j,a in enumerate(poss):
    assert len(poss)==2,(l,b,len(poss))
    append('patches',dict(id=['DP0585','DP0586'][j],language=l,tome=3,page=498,start=a,end=a+len(b),old=b,new=r'L\Omega(G_{s}/k(s))'))
fix('DP0595','The already viewed scan has both s subscripts and a plus sign. Restore the two indices in the printed alternative; the tautological line-bundle relation is an isomorphism, so the corrected alternative replaces the stray plus by an isomorphism sign.',r'u_s^*\Oo(1)+\mathcal U_s^\vee',r'u_s^*\Oo(1)\simeq\mathcal U_s^\vee')
b=r'u_s^{\ast}\Oo(1)+\mathcal{U}_s^{\vee}';a=r'u_s^{\ast}\Oo(1)\simeq\mathcal{U}_s^{\vee}'
for old in [r'u^{\ast}\Oo(1)+\mathcal{U}^{\vee}',r'u^{\ast}\Oo(1)\simeq \mathcal{U}^{\vee}']:
 patch('DP0595','FR',504,old,r'\SGAReview{DP0595}{'+b+'}{'+a+'}',1)
patch('DP0595','EN',504,r'\SGAvar{u^{\ast}\Oo(1)+ \mathcal{U}^{\vee}}{u^{\ast}\Oo(1)\simeq \mathcal{U}^{\vee}}{EN-V01899}',r'\SGAReview{DP0595}{'+b+'}{'+a+'}',1)
fix('OM-SOL-1255','The French phrase facteur direct requires de before its ambient module. The scan omits that preposition.','facteur direct f_*L','facteur direct de f_*L')
both('OM-SOL-1255','FR',504,'facteur direct\n$f_{\\ast}\\Ll$','facteur direct\nde $f_{\\ast}\\Ll$')
amend('OM-SOL-1255',en_effect='The English direct summand of is already grammatical and unchanged.')
fix('OM-SOL-1257','Les and the following plural adjective refer to multiple diagrams, so the singular diagramme is a printed agreement error.','Les diagramme','Les diagrammes')
both('OM-SOL-1257','FR',511,'Les diagramme\n','Les diagrammes\n')
amend('OM-SOL-1257',en_effect='English already has the plural diagrams.')
fix('OM-SOL-1270','The k-i are quasi-isomorphisms of the complexes K-i; the ensuing expression applies ch to them. Their source and target must therefore be the complexes themselves.',r"k_i:\ch(K'_i)\to\ch(K_i)",r"k_i:K'_i\to K_i")
for l in ['FR','EN']:both('OM-SOL-1270',l,530,r"k_{i}:\ch(K'_{i})\rightarrow \ch(K_{i})",r"k_{i}:K'_{i}\rightarrow K_{i}")
fix('OM-SOL-1272','The opening parenthesis before ou sur has no closing partner. Close it after the citation without changing any citation markup.','Unclosed outer parenthesis','Closed outer parenthesis')
base=r'\cite[Corollaire~11.9]{SGA4-18:2})}'
for suf in ['',')']:
 patch('OM-SOL-1272','FR',537,base+suf+', et',base+r'\SGAReview{OM-SOL-1272}{}{)}, et',1)
amend('OM-SOL-1272',en_effect='The English parenthetical clause is already balanced; no English change is needed.')
