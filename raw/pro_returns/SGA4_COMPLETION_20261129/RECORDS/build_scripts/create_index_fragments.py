"""Visually checked original index entries, with English translations.
The printed order and printed locators are retained in both languages.
"""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]
P=[]
def add(t,p,page,rows,heading=''):
    data=[x.split('|') for x in rows.strip().splitlines() if x.strip()]
    assert all(len(x)==3 for x in data),(t,p)
    P.append(dict(tome=t,pdf=p,page=page,rows=data,heading=heading))
add(1,536,520,r'''
Accessible (foncteur)|Accessible (functor)|I 9.2
Accessible (objet)|Accessible (object)|I 9.3
Adhérence d'un sous-topos|Closure of a subtopos|IV 9.4.8
Artinien (ensemble)|Artinian (set)|I 0, I 11.6
Artinien (objet)|Artinian (object)|I 8.12.6
Bicouvrant (morphisme famille)|Bicovering (morphism, family)|II 5.2
Cartésien, cocartésien|Cartesian, cocartesian|I 10.1
$\mathcal U$-catégorie|$\mathcal U$-category|I 1.1
Catégorie filtrante|Filtered category|I 2.7
Catégorie des points (d'un topos)|Category of points (of a topos)|IV 4.6.3
Catégorie pseudo-filtrante|Pseudofiltered category|I 2.7
Cofinal (foncteur sous-catégorie)|Cofinal (functor, subcategory)|I 8.1.1
Cogénératrice (sous-catégorie)|Cogenerating (subcategory)|I 7.1
Comparaison (lemme de)|Comparison (lemma)|III 4.1
Constant, essentiellement constant (Ind-objet)|Constant, essentially constant (ind-object)|I 8.4
Couvrant (crible)|Covering (sieve)|II 1.1.1
Couvrant (morphisme famille)|Covering (morphism, family)|II 5.2
Couvrante (famille)|Covering (family)|II 1.2
Crible|Sieve|I 4.1
Dominant (morphisme de topos)|Dominant (morphism of topoi)|IV 8.8
Epimorphique effective universelle (famille)|Universally effective epimorphic (family)|II 2.5
Epimorphique (famille)|Epimorphic (family)|I 10.3
Epimorphique strict universel (crible, famille)|Universally strict epimorphic (sieve, family)|II 2.5
Epimorphique universelle (famille)|Universally epimorphic (family)|I 10.3
Epimorphisme, épimorphisme strict|Epimorphism, strict epimorphism|I 10.3
Epimorphisme effectif|Effective epimorphism|I 10.3
Essentiel (morphisme, point)|Essential (morphism, point)|IV 7.6
Etendue|Étendue|IV 9.8.2
Extérieur d'un sous-topos|Exterior of a subtopos|IV 9.4.8
Faisceau (à valeur dans une catégorie $D$)|Sheaf (with values in a category $D$)|II 6.1
Faisceau (d'ensemble)|Sheaf (of sets)|II 2.1
Faisceau (des morphismes)|Sheaf (of morphisms)|IV 10.2
Faisceau (de recollement)|Sheaf (of gluing)|IV 9.6
Filtration cardinale|Cardinal filtration|I 9.12
Foncteur cocontinu|Cocontinuous functor|III 2.1
''','terminological')
add(1,537,521,r'''
Foncteur conservatif|Conservative functor|I 6.1
Foncteur continu|Continuous functor|III 1.1
Foncteur de recollement|Gluing functor|IV 9.3.5
Foncteur exact à gauche (à droite, exact)|Left exact (right exact, exact) functor|I 2.4
Foncteur fibre|Fiber functor|IV 4.6.3
Foncteur fidèle|Faithful functor|I 6.1
Foncteur prolongement par zéro|Extension-by-zero functor|IV 11.3.1
Foncteur restriction des scalaires|Restriction-of-scalars functor|IV 11.1.4
Foncteur section|Section functor|IV 4.3.6
Foncteurs fibre|Fiber functors|IV 6.0
Frontière d'un sous-topos|Boundary of a subtopos|IV 9.4.8
Génératrice, cogénératrice (famille)|Generating, cogenerating (family)|I 7.1
Génératrice, cogénératrice (sous-catégorie)|Generating, cogenerating (subcategory)|I 7.1, I 7.9
Génératrice (famille \ldots\ d'un site)|Generating (family \ldots\ of a site)|II 3.0.1
Génératrice (famille topologiquement \ldots\ d'un site)|Generating (topologically \ldots\ family of a site)|II 3.0.1
Générisation (d'un point)|Generalization (of a point)|IV 4.2.2
Gros topos (d'un espace topologique)|Big topos (of a topological space)|IV 4.10, IV 2.5
Image directe de modules|Direct image of modules|IV 13.2.1
Image d'un morphisme de topos|Image of a morphism of topoi|IV 9.1.7
Image inverse (d'un sous-topos)|Inverse image (of a subtopos)|IV 9.1.6
Image inverse (de topos induit)|Inverse image (of an induced topos)|IV 5.10
Image réciproque de modules|Inverse image of modules|IV 13.2.2
Inaccessible (cardinaux)|Inaccessible (cardinals)|I 0
Inaccessible (cardinaux)|Inaccessible (cardinals)|I 11.5
Inclusion (morphisme d')|Inclusion (morphism)|IV 5.2
Ind-adjoint|Ind-adjoint|I 8.11.1
Ind-objets|Ind-objects|I 8
Ind-objet strict|Strict ind-object|I 8.12.1
Ind-représentable (foncteur)|Ind-representable (functor)|I 8.2
Induit (topos)|Induced (topos)|IV 5.2
Intérieur d'un sous-topos|Interior of a subtopos|IV 9.4.8
Limite inductive|Inductive limit|I 2.3.1
Limite inductive universelle|Universal inductive limit|I 2.5
Limite projective|Projective limit|I 2.1
$\mathcal U$-limite projective|$\mathcal U$-projective limit|I 2.2.1
Limite projective et inductive finie|Finite projective and inductive limit|I 2.3.1
Locale (relation de nature)|Local (relation of a certain nature)|IV 8.2
Localisation (foncteur de)|Localization (functor)|IV 5.4
Localisation (morphisme de)|Localization (morphism)|IV 5.2
''')
add(1,538,522,r'''
Monomorphique, monomorphisme|Monomorphic, monomorphism|I 10.4
Morphisme de topos|Morphism of topoi|IV 3.1
Morphisme (de sites)|Morphism (of sites)|IV 4.9
Morphismes de topos annelés|Morphisms of ringed topoi|IV 13.1
Morphismes de topos localement annelés|Morphisms of locally ringed topoi|IV 13.9
Objet initial|Initial object|II 4.5
Ouvert (d'un topos)|Open (of a topos)|IV 8.2
Petit (ensemble, groupe, anneau, catégorie\ldots)|Small (set, group, ring, category\ldots)|I 1.0
$\mathcal U$-petit (ensemble)|$\mathcal U$-small (set)|I 1.0
Plongement|Embedding|IV 9.1.1
Plongement fermé|Closed embedding|IV 9.3.5
Plongement ouvert|Open embedding|IV 9.2.1
Point géométrique|Geometric point|IV 13.9
Points (d'un topos)|Points (of a topos)|IV 6.0
Préfaisceau représenté|Represented presheaf|I 1.3.3
Préfaisceau représentable|Representable presheaf|I 1.4.1
Préfaisceaux (d'ensembles)|Presheaves (of sets)|I 1.2
Prétopologie|Pretopology|II 1.3
Pro-adjoint|Pro-adjoint|I 8.11.5
Pro-objets|Pro-objects|I 8, I 8.10
Pro-représentable (foncteur)|Pro-representable (functor)|I 8.12
Pro-représentables (foncteurs)|Pro-representable (functors)|I 8.10.10
Projecteur|Projector|I 10.6
Prolongement par le vide|Extension by the empty set|III 5.3
Quarrable (flèche, morphisme)|Pullbackable (arrow, morphism)|I 10.7
Quotient, quotient strict effectif, universel|Quotient, strict effective quotient, universal|I 10.8
Raffinement|Refinement|II 1.1
Relation d'équivalence|Equivalence relation|I 10.9
Relation d'équivalence locale|Local equivalence relation|IV 9.8.3
Relation d'équivalence effective, effective universelle|Effective, universally effective equivalence relation|I 10.10
Restriction (de Weil)|Restriction (of Weil)|IV 5.2
Restriction (d'un faisceau)|Restriction (of a sheaf)|IV 5.4, III 5.3
Séparé (préfaisceau)|Separated (presheaf)|II 2.1
Site|Site|II 1.1.5
$\mathcal U$-site|$\mathcal U$-site|II 3.0.2
Site localement annelé|Locally ringed site|IV 13.9
Sobre (espace topologique)|Sober (topological space)|IV 4.2.1
Somme disjointe|Disjoint sum|II 4.5
''')
add(1,539,523,r'''
Sous-objet, sous-objet strict|Subobject, strict subobject|I 10.11
Sous-topos|Subtopos|IV 9.1.1
Sous-topos complémentaires|Complementary subtopoi|IV 9.1.13
Sous-topos complémenté|Complemented subtopos|IV 9.1.13
Sous-topos fermé|Closed subtopos|IV 9.3.5
Sous-topos localement fermé|Locally closed subtopos|IV 9.4.9
Sous-topos ouvert|Open subtopos|IV 9.2.3
Spécialisation (d'un point)|Specialization (of a point)|IV 4.2.2
Stable par descente|Stable under descent|IV 8.2
Strictement ind-représentable|Strictly ind-representable|I 8.12.1
Support (d'un groupe, d'une section d'un groupe)|Support (of a group, of a section of a group)|IV 9.3.5
$r$-structure|$r$-structure|IV 9.8.3
Support, cosupport|Support, cosupport|IV 8.5
Topologie|Topology|II 1.1
$\mathcal U$-topologie|$\mathcal U$-topology|II 3.0.2
Topologie canonique|Canonical topology|II 2.5
Topologie discrète|Discrete topology|II 1.1.4
Topologie grossière et chaotique|Coarse and chaotic topology|II 1.1.4
Topologie induite|Induced topology|III 3.1
Topos|Topos|IV 1.1
$\mathcal U$-topos|$\mathcal U$-topos|IV 1.1
Topos annelé|Ringed topos|IV 11.1.1
Topos classifiant|Classifying topos|IV 2.3, 2.4, 2.5
Topos équivalents|Equivalent topoi|IV 3.4
Topos fini|Finite topos|IV 9.1.12
Topos initial, final|Initial, final topos|IV 2.2
Topos rigide|Rigid topos|IV 9.8.2 b)
Univers|Universe|I 0
Univers|Universe|I 11.1
Univers (axiome des)|Universes (axiom of)|I 11.4
Voisinage|Neighborhood|IV 6.8
''')
add(1,540,524,r'''
$\mathbf a:\widehat C\longrightarrow\widetilde C$|$\mathbf a:\widehat C\longrightarrow\widetilde C$|II 3.4
$\mathbf aF$|$\mathbf aF$|II 3.5
$(B,A,f)$ ($f:A\longrightarrow B$ un foncteur)|$(B,A,f)$ ($f:A\longrightarrow B$ a functor)|IV 9.5.1
$B_G$|$B_G$|IV 2.3, 4.5
$\widetilde C$|$\widetilde C$|II 2.1, 6.3.3
$C,C',D,\ldots$ catégories|$C,C',D,\ldots$ categories|
$\widehat C,\widehat C_{\mathcal U}$|$\widehat C,\widehat C_{\mathcal U}$|I 1.2; II 6.3.3; IV 2.6, 4.6
$\widetilde C_A,\widetilde C_{\mathrm{ab}}$|$\widetilde C_A,\widetilde C_{\mathrm{ab}}$|II 6.3.3
$C/F$|$C/F$|I 3.4.0
$\operatorname{Cov}(X)$|$\operatorname{Cov}(X)$|II 1.3
$\widetilde C_{\mathcal U}$|$\widetilde C_{\mathcal U}$|II 3.6
${}_AE,E_A,E_{\mathrm{ab}}$ ($E$ topos)|${}_AE,E_A,E_{\mathrm{ab}}$ ($E$ a topos)|IV 11.1.2
$E_{/X}$|$E_{/X}$|IV 5.1
$\mathbf{Fib}(E)$|$\mathbf{Fib}(E)$|IV 6.2
$\operatorname{Filt}(E)$|$\operatorname{Filt}(E)$|I 9.12
$\Gamma(E,X),\Gamma(X)$|$\Gamma(E,X),\Gamma(X)$|IV 4.3.6
$\operatorname{Hom}_A(M,N),\operatorname{Hom}(M,N)$|$\operatorname{Hom}_A(M,N),\operatorname{Hom}(M,N)$|IV 12.1
$\operatorname{Hom}_E(X,Y),\operatorname{Hom}(X,Y)$|$\operatorname{Hom}_E(X,Y),\operatorname{Hom}(X,Y)$|IV 10.2
$\mathbf{Homtopan}(E,E'),\mathbf{Homtoplocan}(E,E')$|$\mathbf{Homtopan}(E,E'),\mathbf{Homtoplocan}(E,E')$|IV 13.9 c)
$\mathbf{Homtop}(E,E')$|$\mathbf{Homtop}(E,E')$|IV 3.2, 3.3
$h(X),h_{\mathcal U}(X)$|$h(X),h_{\mathcal U}(X)$|I 1.3
$i:\widetilde C\hookrightarrow\widehat C$|$i:\widetilde C\hookrightarrow\widehat C$|
$\operatorname{Ind}(C),\operatorname{Ind}_{\mathcal U}(C),\operatorname{Ind}_{\mathcal V}(C,\mathcal U)$|$\operatorname{Ind}(C),\operatorname{Ind}_{\mathcal U}(C),\operatorname{Ind}_{\mathcal V}(C,\mathcal U)$|I 8.2.4.4
$\xrightarrow{\sim}$ isomorphisme|$\xrightarrow{\sim}$ isomorphism|
$j_{X!}^{\mathrm{ab}},j_{X!}^{\mathrm{ens}}$|$j_{X!}^{\mathrm{ab}},j_{X!}^{\mathrm{ens}}$|IV 11.3.2
$J(X)$|$J(X)$|II 1.1
$j_X:E/X\longrightarrow E$|$j_X:E/X\longrightarrow E$|IV 5.2
$j_{X!},j_X^*,j_{X*}$|$j_{X!},j_X^*,j_{X*}$|III 11.2.2; IV 5.2.2, 11.2.2, 11.3.1
''','notation')
add(1,541,525,r'''
(Karfiness)|(Karfiness)|IV 9.1.12
$L$ (foncteur)|$L$ (functor)|II 3.1
Lib (Women's Liberation) cf. aussi|Lib (Women's Liberation) see also|I 5.8.2, II 6.5
$\displaystyle\lim_I$|$\displaystyle\lim_I$|I 2.1
$\displaystyle\lim_I$ (limite inductive)|$\displaystyle\lim_I$ (inductive limit)|
$\operatorname{loc}(f)$|$\operatorname{loc}(f)$|IV 5.5.2
$\operatorname{loc}(R),\operatorname{glob}(r)$|$\operatorname{loc}(R),\operatorname{glob}(r)$|IV 9.8.3 b)
$M\otimes_A N$|$M\otimes_A N$|IV 12.7
$\hookrightarrow$ monomorphisme ou foncteur|$\hookrightarrow$ monomorphism or functor|
$\mathbf{Morsite}(C',C)$|$\mathbf{Morsite}(C',C)$|IV 4.9.3
$\operatorname{Ouv}(X)$|$\operatorname{Ouv}(X)$|IV 2.1
$\varnothing_{\mathrm{top}}$|$\varnothing_{\mathrm{top}}$|IV 4.4
$\Phi_V,\Psi_V,\Xi_V,\Lambda$|$\Phi_V,\Psi_V,\Xi_V,\Lambda$|IV 10.5
$\mathbf{Points}(E)$|$\mathbf{Points}(E)$|IV 4.6.3, 6.1
$\mathbf{Pt}(E)$|$\mathbf{Pt}(E)$|IV 6.1
$\mathbf{Ptgeom}(E)$|$\mathbf{Ptgeom}(E)$|IV 13.9 f)
$\operatorname{Pro}(C),\operatorname{Pro}_{\mathcal U}(C),\operatorname{Pro}_{\mathcal V}(C,\mathcal U)$|$\operatorname{Pro}(C),\operatorname{Pro}_{\mathcal U}(C),\operatorname{Pro}_{\mathcal V}(C,\mathcal U)$|I 9.10.2
$\operatorname{Quot}(U),Q_X$|$\operatorname{Quot}(U),Q_X$|IV 9.8.3 a)
$\operatorname{Res}(h)$|$\operatorname{Res}(h)$|IV 11.1.4
(Topfin)|(Topfin)|IV 9.1.12
$\operatorname{Top}(X/r)$|$\operatorname{Top}(X/r)$|IV 9.8.3 h)
$\operatorname{Top}(f)$|$\operatorname{Top}(f)$|IV 4.9.1, 4.1.1
$\operatorname{Top}(X)$|$\operatorname{Top}(X)$|IV 4.1, 2.1, 4.2
$\operatorname{TOP}(f)$|$\operatorname{TOP}(f)$|IV 4.1.3
$\operatorname{TOP}(X)$|$\operatorname{TOP}(X)$|IV 2.5, 4.1
$u^*$|$u^*$|I 5.0
$\SGAReview{N-1-525-1}{u^*,u^*,u_!}{u^*,u_*,u_!}$|$\SGAReview{N-1-525-1}{u^*,u^*,u_!}{u^*,u_*,u_!}$|I 5.1, 5.9; IV 3
$u^{-1},u^*,u_*$|$u^{-1},u^*,u_*$|IV 13.2.3
$u_s,u^*$|$u_s,u^*$|III 1.1.1
$\mathcal U$-Ens|$\mathcal U$-Ens|I 0
$\mathcal U,\mathcal V$ univers|$\mathcal U,\mathcal V$ universes|I 0, 11
$(\mathcal V,\mathcal U\text{-Top})$|$(\mathcal V,\mathcal U\text{-Top})$|IV 3.3
$\mathbf{Vois}(p)$|$\mathbf{Vois}(p)$|IV 6.8
$X_{\complement U}$|$X_{\complement U}$|IV 9.3.2
$(X'/U)$|$(X'/U)$|IV 5.2
''')
add(2,418,413,r'''
Algébrique (topos, objet)|Algebraic (topos, object)|VI 2.3
Augmentation de descente effective|Augmentation of effective descent|V bis 2.2.2
Biscindage|Bisplitting|VI 7.1.4
Cartésien (morphisme)|Cartesian (morphism)|VI 6.1
Cartésiens (foncteurs)|Cartesian (functors)|VI 6.1.4
Catégorie localement filtrante|Locally filtered category|V 8.1.0
Centre (d'un topos local)|Center (of a local topos)|VI 8.4.6
Cohérent (morphisme)|Coherent (morphism)|VI 1.7, 1.21
Cohérent (morphisme de topos)|Coherent (morphism of topoi)|VI 3.1, 8.3.14
Cohérent (topos)|Coherent (topos)|VI 3.3, 8.3.13, 2.3, 5.2
Cohérent (topos localement --)|Coherent (locally -- topos)|VI 2.3
Cohomologie à support dans $Z$ (groupe de, faisceau de)|Cohomology with support in $Z$ (group, sheaf)|V 6.3
Cohomologie de Čech (groupe)|Čech cohomology (group)|V 2.4.3
Cohomologie de Čech (préfaisceau)|Čech cohomology (presheaf)|V 2.4.5
Complexe de Čech|Čech complex|V 2.4.3
Constructible|Constructible|VI 1.9.3, 1.21
Descente cohomologique effective|Effective cohomological descent|V bis 2.2.6
Descente cohomologique relative|Relative cohomological descent|V bis 2.4
$G$-1-descente cohomologique|$G$-1-cohomological descent|V bis 3.1.2
Faisceaux acycliques|Acyclic sheaves|
Faisceaux $C$-acycliques|$C$-acyclic sheaves|V 4.1
Faisceaux Ext à supports dans $Z$|Ext sheaves with supports in $Z$|V 6.8.2
Faisceaux flasques|Flabby sheaves|V 4.1
''','terminological')
add(2,419,414,r'''
Famille de supports|Family of supports|V 6.12
Famille de supports de caractère local|Family of supports of local character|V 6.12.2
Fibrée (catégorie)|Fibered (category)|VI 6.1
Fibre (catégorie)|Fiber (category)|VI 6.1.1
Foncteur cofinal (entre catégories localement filtrantes)|Cofinal functor (between locally filtered categories)|V 8.1.4
Foncteur fibre|Fiber functor|VIII 3.3
Groupe Ext à support dans $Z$|Ext group with support in $Z$|V 6.8.5
Homologie|Homology|V 7.2.0
Homotopie|Homotopy|V 7.3.1
Hyper-recouvrement|Hypercovering|V 7.3.1
Limite inductive (d'une catégorie fibrée)|Inductive limit (of a fibered category)|VI 6.3
Limite inductive locale|Local inductive limit|V 8.2.1
Limite projective (d'une catégorie fibrée)|Projective limit (of a fibered category)|VI 6.10
Limite projective de topos fibrés|Projective limit of fibered topoi|VI 8.1.1
Localisé strict|Strict localization|VIII 4.3
Morphisme de $\mathcal U$-\SGAReview{N-2-414-1}{site}{sites} fibrés|Morphism of fibered $\mathcal U$-sites|VI 7.2.2
Morphismes cartésiens de $\mathcal U$-sites fibrés|Cartesian morphisms of fibered $\mathcal U$-sites|VI 7.2.2
Morphisme spécial (de préfaisceaux simpliciaux)|Special morphism (of simplicial presheaves)|V 7.3.3
Noethérien|Noetherian|VI 2.11
Objet semi-simplicial tronqué|Truncated semi-simplicial object|V 7.1.0
Parfait (topos)|Perfect (topos)|VI 1.27
Plats (Modules)|Flat (modules)|V 1.1
Plat (Morphisme de topos)|Flat (morphism of topoi)|V 1.8
Point géométrique|Geometric point|VIII 3.1
Prénoethérien|Prenoetherian|VI 1.30
Quasi-compact (objet)|Quasi-compact (object)|VI 1.1, 1.21
Quasi-compact (morphisme)|Quasi-compact (morphism)|VI 1.7, 1.21
Quasi-compact (morphisme de topos)|Quasi-compact (morphism of topoi)|VI 3.1
''')
add(2,420,415,r'''
Quasi-séparé (morphisme)|Quasi-separated (morphism)|VI 1.7, 1.21
Quasi-séparé (morphisme de topos)|Quasi-separated (morphism of topoi)|VI 3.1
Quasi-séparé (topos)|Quasi-separated (topos)|VI 2.3
Résolution Standard|Standard resolution|V 2.3.6
Sections cartésiennes|Cartesian sections|VI 6.10
Semi-représentable|Semi-representable|V 7.3
$\mathcal U$-site fibré|Fibered $\mathcal U$-site|VI 7.2.1
Site total|Total site|VI 7.4.1
Squelette, Cosquelette|Skeleton, coskeleton|V 7.1.1
Strictement local (anneau, schéma)|Strictly local (ring, scheme)|VIII 4.2
Suite spectrale de Cartan--Leray (relative à un morphisme de topos)|Cartan--Leray spectral sequence (relative to a morphism of topoi)|V 5.3
Suite spectrale de Cartan--Leray (relative à un recouvrement)|Cartan--Leray spectral sequence (relative to a covering)|V 3.2
Suite spectrale de descente|Descent spectral sequence|VIII 8.1
Topologie de Zariski|Zariski topology|VII 4.2
Topologie étale|Étale topology|VII 1.2
Topologie fidèlement plate quasi-compacte|Faithfully flat quasi-compact topology|VII 4.2
Topologie totale (d'un $\mathcal U$-site fibré)|Total topology (of a fibered $\mathcal U$-site)|VI 7.4.1
$D$-topos|$D$-topos|V bis 1.2.1
$D$-topos annelé|Ringed $D$-topos|V bis 1.3.1
Topos classifiant|Classifying topos|VIII 2.1
Topos étale|Étale topos|VIII 1.2
Topos fibré|Fibered topos|VI 7.1
Topos fibré annelé|Ringed fibered topos|VI 8.6.1
Topos fibré annelé plat|Flat ringed fibered topos|VI 8.6.4
$\mathcal U$-topos fibré associé|Associated fibered $\mathcal U$-topos|VI 7.2.6
Topos fini, profini|Finite, profinite topos|VI 2.9.4
Topos local|Local topos|VI 8.4.6
Topos localisé|Localized topos|VI 8.4.2
''')
add(2,421,416,r'''
Topos simplicial|Simplicial topos|V bis 1.2.1
Topos total|Total topos|VI 7.4.3.3
''')
add(2,422,417,r'''
$A^{\mathrm{hs}}$|$A^{\mathrm{hs}}$|VIII 4.4
$A_\bullet(\mathcal U)$|$A_\bullet(\mathcal U)$|V 1.10.3
$C^{\sim/I}$|$C^{\sim/I}$|VI 7.2.6.6
$C^\bullet(\mathcal U,M)$|$C^\bullet(\mathcal U,M)$|V 2.3.3.1
$E_{\mathrm{coh}},E_{\mathrm{PF}}$|$E_{\mathrm{coh}},E_{\mathrm{PF}}$|VI 1.2.4, 8.3.13
$E_{\mathrm{cons}}$|$E_{\mathrm{cons}}$|VI 2.9.3
$\operatorname{Et}_{/X}$|$\operatorname{Et}_{/X}$|VII 1.3
$\operatorname{Ext}^q_A(E,M,N)$|$\operatorname{Ext}^q_A(E,M,N)$|V 2.1.1
$\operatorname{Ext}^q_{A,Z}(X;M,N)$|$\operatorname{Ext}^q_{A,Z}(X;M,N)$|V 6.8.5
$\operatorname{Ext}^q_{A,\Phi}(X;\cdot,\cdot)$|$\operatorname{Ext}^q_{A,\Phi}(X;\cdot,\cdot)$|V 6.13.8
$\mathbf{Ext}^q_A(M,N)$|$\mathbf{Ext}^q_A(M,N)$|V 6.0.1
$\mathbf{Ext}^q_{A,Z}(M,N)$|$\mathbf{Ext}^q_{A,Z}(M,N)$|V 6.8.2
$\mathbf{Ext}^q_{A,\Phi}(\cdot,\cdot)$|$\mathbf{Ext}^q_{A,\Phi}(\cdot,\cdot)$|V 6.13.8
$F\mapsto F_\xi$|$F\mapsto F_\xi$|VIII 3.3
$\underset{\rightarrow}{F},(\underset{\rightarrow}{F})^N$|$\underset{\rightarrow}{F},(\underset{\rightarrow}{F})^N$|VI 8.2.3
$\SGAReview{N-2-417-1}{}{\mu_i}:F\to F_i,\quad\SGAReview{N-2-417-1}{}{\mu}:F\times I\to F$|$\SGAReview{N-2-417-1}{}{\mu_i}:F\to F_i,\quad\SGAReview{N-2-417-1}{}{\mu}:F\times I\to F$|VI 8.1.3
$f^*,f_*$|$f^*,f_*$|VII 1.4
(fpqc)|(fpqc)|VII 4.2
$\mathcal F(S^{-1})$|$\mathcal F(S^{-1})$|VI 6.2, 6.5
$H^*(\pi,M)$|$H^*(\pi,M)$|VIII 2.3
$H^i(X,F)$|$H^i(X,F)$|VII 1.3
$HR_p$|$HR_p$|V 7.3
$\mathbf{HR}_p$|$\mathbf{HR}_p$|V 7.3.1.6
$\overset{r}{\check H}^q,\check{\check H}^q$|$\overset{r}{\check H}^q,\check{\check H}^q$|V 7.4.0
$H^q(E,N)$|$H^q(E,N)$|V 2.1.1
$H^q(\mathcal U,M)$|$H^q(\mathcal U,M)$|V 2.3.3
$H^q(X,M)$|$H^q(X,M)$|V 2.4.1
$H^q(X,N)$|$H^q(X,N)$|V 2.1.1
$H^q_\Phi$|$H^q_\Phi$|V 6.13.8
$\mathbf H^q_\Phi$|$\mathbf H^q_\Phi$|V 6.13.8
$H^q_Z(E,\cdot)$|$H^q_Z(E,\cdot)$|V 6.3
$\mathbf H^q_Z(\cdot)$|$\mathbf H^q_Z(\cdot)$|V 6.3
$\mathcal H^q(M)$|$\mathcal H^q(M)$|V 2.4.2.2
$\check{\mathcal H}^q(G)$|$\check{\mathcal H}^q(G)$|V 2.4.5.2
$\mathbf{Hom}_{\mathrm{Cart}/I}(F,G)$|$\mathbf{Hom}_{\mathrm{Cart}/I}(F,G)$|VI 6.1.4, 6.9
$\operatorname{Hom}_f(X,Y)$|$\operatorname{Hom}_f(X,Y)$|VI 6.0
$\mathbf{Hom}_I(F,G)$|$\mathbf{Hom}_I(F,G)$|VI 6.0
$\operatorname{Hom}_\xi(X,Y)$|$\operatorname{Hom}_\xi(X,Y)$|VI 6.1.1
$\mathbf{Homtop}_{\mathrm{Cart}/I}(F,G)$|$\mathbf{Homtop}_{\mathrm{Cart}/I}(F,G)$|VI 7.1.7
$\mathbf{Homtop}_I(F,G)$|$\mathbf{Homtop}_I(F,G)$|VI 7.1.7
$\varprojlim{}^q$|$\varprojlim{}^q$|V 2.3.1
$\underset{\mathcal E^\circ}{\underrightarrow{\operatorname{Lim}}}$|$\underset{\mathcal E^\circ}{\underrightarrow{\operatorname{Lim}}}$|VI 6.3
$\underset{\mathcal E^\circ}{\underleftarrow{\operatorname{Lim}}}\,\mathcal F$|$\underset{\mathcal E^\circ}{\underleftarrow{\operatorname{Lim}}}\,\mathcal F$|VI 6.9
$\underset{I}{\underleftarrow{\operatorname{Limtop}}}\,F,\underset{I}{\underleftarrow{\operatorname{Limtop}}}\,F_i,\underset{\leftarrow}{F}$|$\underset{I}{\underleftarrow{\operatorname{Limtop}}}\,F,\underset{I}{\underleftarrow{\operatorname{Limtop}}}\,F_i,\underset{\leftarrow}{F}$|VI 8.1.3
$\operatorname{Loc}_p(E)$|$\operatorname{Loc}_p(E)$|VI 8.4.2.1
$\mathbf{Morsite}_{\mathrm{Cart}/I}(C,D)$|$\mathbf{Morsite}_{\mathrm{Cart}/I}(C,D)$|VI 7.2.2.2
$\mathbf{Morsite}_I(C,D)$|$\mathbf{Morsite}_I(C,D)$|VI 7.2.2
$Q:F\mapsto\operatorname{Top}(F)$|$Q:F\mapsto\operatorname{Top}(F)$|VI 8.5.1.2
$R^qu_*$|$R^qu_*$|V 5.0
$[R\mid_f S],[R\mid S]$|$[R\mid_f S],[R\mid S]$|V bis 1.2.7
(Sch)|(Sch)|VII 1.1
$\operatorname{sk}_n,\operatorname{cosk}_n$|$\operatorname{sk}_n,\operatorname{cosk}_n$|V 7.1.1
$S_\bullet(\mathcal U)$|$S_\bullet(\mathcal U)$|V 1.10
$\operatorname{Top}(C)$|$\operatorname{Top}(C)$|VI 7.4.3.3
''','notation')
add(2,423,418,r'''
$X_{\mathrm{ét}}$|$X_{\mathrm{ét}}$|VII 1.2
$\widetilde X_{\mathrm{ét}}$|$\widetilde X_{\mathrm{ét}}$|VII 1.2
$[[X\mid_u X']]$|$[[X\mid_u X']]$|V bis 1.2.7
$X_{\mathrm{Zar}}$|$X_{\mathrm{Zar}}$|VII 4.2.2
$\alpha_i:F_i\to F$|$\alpha_i:F_i\to F$|VI 7.4.3.4, 7.4.12
$\Delta,\Delta(E),\Delta[n],\Delta E[n],\Delta_n$|$\Delta,\Delta(E),\Delta[n],\Delta E[n],\Delta_n$|V 7.1.0
$\varepsilon_{C/I}:C\to C^{\sim/I}$|$\varepsilon_{C/I}:C\to C^{\sim/I}$|VI 7.2.6.7, 7.4.11
''')
add(3,644,639,r'''
$\operatorname{cd}_\ell X$|$\operatorname{cd}_\ell X$|
$d(F)$|$d(F)$|XIV 2.1.2
$(G_m)_X$|$(G_m)_X$|IX 3.0
$\mathbf{Isom}_F(P,P')$|$\mathbf{Isom}_F(P,P')$|XII 6.6
$K\boxtimes_{\mathcal A}L$|$K\boxtimes_{\mathcal A}L$|XVII 5.4
$\operatorname{Pic}X$|$\operatorname{Pic}X$|IX 3.3
$Rf_!$|$Rf_!$|XVII 7.3
$R^+f_!$|$R^+f_!$|XVII 7.1
$\operatorname{Tr}_f$|$\operatorname{Tr}_f$|XVII 6.2.3
$X_{\mathrm{cl}}$|$X_{\mathrm{cl}}$|XI 4.0; XVI 4.1
$\Gamma^k(M)$|$\Gamma^k(M)$|XVII 5.5.2.3
$\delta(F)$|$\delta(F)$|XIV 2.2
$(\mu_n)_X$|$(\mu_n)_X$|IX 3.0
''','notation')
add(3,645,640,r'''
Acyclicité locale|Local acyclicity|XIX 4.1
Acyclique (morphisme, schéma)|Acyclic (morphism, scheme)|XV 1.3, 1.7
Asphérique (morphisme, schéma)|Aspherical (morphism, scheme)|XV 1.7
\SGAReview{N-3-640-1}{Bon}{Bons} voisinages|Good neighborhoods|XI 3.2
Champ de Picard|Picard stack|XVIII 1.4.10
Changement de base (morphisme de)|Base change (morphism)|XII 4.1
Complexe $I$-uple (naïf ou non)|$I$-fold complex (naive or otherwise)|XVII 0.4
Connexe par arcs|Path connected|IX 2.12
Constant (faisceau localement)|Constant (locally, sheaf)|IX 2.0
Constructible (faisceau)|Constructible (sheaf)|IX 2.3
Foncteur gradué|Graded functor|XVII 0.3
Foncteur gradué exact|Exact graded functor|XVII 1.1.3
Ind-$p$-groupe|Ind-$p$-group|IX 1.3
$\ell$-dimension cohomologique|$\ell$-cohomological dimension|X 1
Morphisme compactifiable|Compactifiable morphism|XVII 3.2
Morphisme de Künneth symétrique|Symmetric Künneth morphism|XVII 5.5.17.2
Morphisme trace|Trace morphism|XVII 6.2; XVIII 1.1.6
Pureté|Purity|XVI 3.3, 3.6, 3.7; XIX 1, 3.2
Résolution de Godement|Godement resolution|XII 3.4; XVII 4.2
Torsion (faisceau de)|Torsion (sheaf)|IX 1.1
Trace d'un torseur|Trace of a torsor|XVII 6.3
''','terminological')
def write():
    for p in P:
        for lang,col in [('FR',0),('EN',1)]:
            s=f'% TP-t{p["tome"]}-pdf{p["pdf"]:03}: visually checked AI transcription/translation.\n'
            s+=f'\\SGAOriginalPage{{{p["tome"]}}}{{{p["page"]}}}\n'
            if p['heading']:
                name={'terminological':('Index terminologique','Terminological index'),'notation':('Index des notations','Index of notation')}[p['heading']][col]
                s+='\\section*{'+name+'}\n'
            s+='\\begin{SGAIndex}\n'+''.join('\\SGAIndexEntry{'+r[col]+'}{'+r[2]+'}\n' for r in p['rows'])+'\\end{SGAIndex}\n'
            (OUT/'TRANSCRIBED_PAGES'/f't{p["tome"]}_pdf{p["pdf"]:03}_{lang}.tex').write_text(s)
    rec=[dict(id=f'TP-t{p["tome"]}-pdf{p["pdf"]:03}',tome=p['tome'],pdf_page=p['pdf'],page=p['page'],entries=len(p['rows']),image=f'pages/t{p["tome"]}/t{p["tome"]}_pdf{p["pdf"]:03}.png',method='Each entry and locator visually transcribed; translation preserves original entry order.') for p in P]
    (OUT/'records'/'INDEX_TRANSCRIPTIONS.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':write()
