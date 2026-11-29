"""Authored transcription/translation of visually checked printed front pages."""
from pathlib import Path
import json, re
OUT=Path(__file__).resolve().parents[1]
DEST=OUT/'TRANSCRIBED_PAGES'
records=[]
def put(t,p,fr,en,folio=''):
    for lang,body in [('FR',fr),('EN',en)]:
        body=re.sub(r'^\s*\\clearpage\s*','',body)
        body=re.sub(r'\\clearpage\s*$','',body)
        body=re.sub(r'\\par(?=[A-ZÀ-Þ])',r'\\par ',body)
        text=f'% TP-t{t}-pdf{p:03}: visually checked AI transcription/translation.\n'
        text+=f'\\SGAOriginalPage{{{t}}}{{{folio or "front-"+str(p)}}}\n'+body+'\n'
        (DEST/f't{t}_pdf{p:03}_{lang}.tex').write_text(text)
    records.append(dict(id=f'TP-t{t}-pdf{p:03}',tome=t,pdf_page=p,folio=folio,image=f'pages/t{t}/t{t}_pdf{p:03}.png',method='Full-page visual transcription and sentence-by-sentence translation; printed folios retained.'))
def title(body):return '\\begin{center}\n'+body+'\n\\end{center}\n\\clearpage'
series=r'''{\Large Lecture Notes in Mathematics}\par\medskip
A collection of informal reports and seminars\par
Edited by A. Dold, Heidelberg and B. Eckmann, Zürich\par'''
nice=r'''\medskip Series: Université de Nice, Faculté des Sciences\par
Adviser: J. Dieudonné\par'''
bookfr='Théorie des Topos et Cohomologie Etale des Schémas'
booken='Theory of Topoi and Étale Cohomology of Schemes'
for t,num,year in [(1,269,1972),(2,270,1972),(3,305,1973)]:
    pub='Springer-Verlag\\par Berlin $\\cdot$ Heidelberg $\\cdot$ New York'
    s=series+(nice if t==2 else '')+f'\n\\bigskip {{\\LARGE {num}}}\\par\\bigskip\n'
    if t<3:
        fr=s+'Séminaire de Géométrie Algébrique du Bois Marie\\par 1963/64\\par SGA 4\\par\\medskip Dirigé par\\par M. Artin, A. Grothendieck, J. L. Verdier\\par\\bigskip '+bookfr+'\\par'
        en=s+'Bois Marie Algebraic Geometry Seminar\\par 1963/64\\par SGA 4\\par\\medskip Directed by\\par M. Artin, A. Grothendieck, J. L. Verdier\\par\\bigskip '+booken+'\\par'
        if t==2:fr+=' Tome 2\\par';en+=' Volume 2\\par'
        put(t,1,title(fr+'\\bigskip '+pub),title(en+'\\bigskip '+pub))
        fr=s+bookfr+'\\par';en=s+booken+'\\par'
        if t==2:fr+='Tome 2\\par';en+='Volume 2\\par'
        put(t,2,title(fr+'\\bigskip '+pub+f' {year}'),title(en+'\\bigskip '+pub+f' {year}'))
    else:
        put(t,1,title(s+bookfr+'\\par Tome 3\\par\\bigskip '+pub+' 1973'),title(s+booken+'\\par Volume 3\\par\\bigskip '+pub+' 1973'))
    isbn={1:('05896-6','14-02, 14A15, 14D15, 14E20, 14F20, 18-02, 55B30'),2:('06012-X','14-02, 14Dxx, 14F20, 14E20'),3:('06118-5','14-02, 14F20, 55-02, 55B99, 18-02, 18F10')}[t]
    copyright=r'''\clearpage
AMS Subject Classifications (1970): '''+isbn[1]+r'''\par\bigskip
ISBN 3-540-'''+isbn[0]+r''' Springer-Verlag Berlin $\cdot$ Heidelberg $\cdot$ New York\par
ISBN 0-387-'''+isbn[0]+r''' Springer-Verlag New York $\cdot$ Heidelberg $\cdot$ Berlin\par\bigskip
This work is subject to copyright. All rights are reserved, whether the whole or part of the material is concerned, specifically those of translation, reprinting, re-use of illustrations, broadcasting, reproduction by photocopying machine or similar means, and storage in data banks.

Under \S\,54 of the German Copyright Law where copies are made for other than private use, a fee is payable to the publisher, the amount of the fee to be determined by agreement with the publisher.

\copyright\ by Springer-Verlag Berlin $\cdot$ Heidelberg '''+str(year)+r'''. Library of Congress Catalog Card Number 72-84823. Printed in Germany.

Offsetdruck: Julius Beltz, Hemsbach/Bergstr.
\clearpage'''
    put(t,3 if t<3 else 2,copyright,copyright)
    names='N. BOURBAKI, P. DELIGNE, B. SAINT-DONAT' if t<3 else 'P. Deligne, B. Saint-Donat'
    exp={1:'I à IV',2:'V à VIII',3:'IX à XIX'}[t]
    fr='SÉMINAIRE DE GÉOMÉTRIE ALGÉBRIQUE DU BOIS-MARIE\\par\\bigskip 1963--1964\\par\\bigskip THÉORIE DES TOPOS ET COHOMOLOGIE ÉTALE DES SCHÉMAS\\par (SGA 4)\\par\\bigskip Un séminaire dirigé par\\par M. ARTIN, A. GROTHENDIECK, J. L. VERDIER\\par\\medskip Avec la collaboration de\\par '+names+f'\\par\\bigskip TOME {t}\\par '
    en='BOIS-MARIE ALGEBRAIC GEOMETRY SEMINAR\\par\\bigskip 1963--1964\\par\\bigskip THEORY OF TOPOI AND ÉTALE COHOMOLOGY OF SCHEMES\\par (SGA 4)\\par\\bigskip A seminar directed by\\par M. ARTIN, A. GROTHENDIECK, J. L. VERDIER\\par\\medskip With the collaboration of\\par '+names+f'\\par\\bigskip VOLUME {t}\\par '
    if t==1:fr+='THÉORIE DES TOPOS\\par';en+='THEORY OF TOPOI\\par'
    put(t,4 if t<3 else 3,title(fr+'(Exposés '+exp+')'),title(en+'(Exposés '+exp.replace(' à ',' to ')+')'))

def contents(rows,lang,heading):
    body='\\clearpage\\section*{'+heading+'}\n\\begin{SGAContents}\n'
    for label,fr,en,p in rows:body+='\\SGACT{'+label+'}{'+(fr if lang=='FR' else en)+'}{'+str(p)+'}\n'
    return body+'\\end{SGAContents}\n'
rows2=[
('V','Cohomologie dans les topos, par J.-L. Verdier','Cohomology in topoi, by J.-L. Verdier',1),
('V bis','Techniques de descente cohomologique, par B. Saint-Donat','Cohomological descent techniques, by B. Saint-Donat',83),
('VI','Conditions de finitude. Topos et Sites fibrés. Applications aux questions de passage à la limite, par A. Grothendieck et J.-L. Verdier','Finiteness conditions. Fibered topoi and sites. Applications to questions of passage to the limit, by A. Grothendieck and J.-L. Verdier',163),
('VII',"Site et Topos étales d'un schéma, par A. Grothendieck",'The étale site and topos of a scheme, by A. Grothendieck',341),
('VIII','Foncteurs fibres, supports, étude cohomologique des morphismes finis, par A. Grothendieck','Fiber functors, supports, cohomological study of finite morphisms, by A. Grothendieck',366),
('','Index terminologique','Terminological index',413),('','Index des notations','Index of notation',417)]
put(2,5,contents(rows2,'FR','Sommaire du fascicule 2'),contents(rows2,'EN','Contents of fascicle 2'))
rows3=[
('IX',r"Faisceaux constructibles. Cohomologie \SGAReview{N-3-V-1}{d'un}{d'une} courbe algébrique",'Constructible sheaves. Cohomology of an algebraic curve',1),
('X','Dimension cohomologique: premiers résultats','Cohomological dimension: first results',43),
('XI',"Comparaison avec la cohomologie classique: cas d'un préschéma lisse",'Comparison with classical cohomology: the case of a smooth prescheme',64),
('XII','Théorème de changement de base pour un morphisme propre','Base change theorem for a proper morphism',79),
('XIII','Théorème de changement de base pour un morphisme propre: fin de la démonstration','Base change theorem for a proper morphism: conclusion of the proof',132),
('XIV','Théorème de finitude pour un morphisme propre; dimension cohomologique des schémas algébriques affines','Finiteness theorem for a proper morphism; cohomological dimension of affine algebraic schemes',145),
('XV','Morphismes acycliques','Acyclic morphisms',168),
('XVI','Théorème de changement de base par un morphisme lisse, et applications','Smooth base change theorem and applications',206),
('XVII','Cohomologie à supports propres','Cohomology with proper supports',250),
('','Appendice par B. Saint-Donat','Appendix by B. Saint-Donat',462)]
rows3=[(n,fr+(', par P. Deligne' if n=='XVII' else ', par M. Artin') if n else fr,en+(', by P. Deligne' if n=='XVII' else ', by M. Artin') if n else en,p) for n,fr,en,p in rows3]
put(3,4,contents(rows3,'FR','Table des Matières'),contents(rows3,'EN','Table of Contents'),'V')
rows3b=[('XVIII','La formule de dualité globale, par P. Deligne','The global duality formula, by P. Deligne',481),('XIX',"Cohomologie des préschémas excellents d'égales caractéristiques, par M. Artin",'Cohomology of excellent preschemes of equal characteristics, by M. Artin',588),('','Index des notations','Index of notation',639),('','Index terminologique','Terminological index',640)]
put(3,5,contents(rows3b,'FR','Table des Matières (suite)'),contents(rows3b,'EN','Table of Contents (continued)'),'VI')
(OUT/'records'/'FRONT_BASIC_TRANSCRIPTIONS.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
