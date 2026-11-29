"""Full AI transcription and translation of the original V bis page 138."""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]
diagram=r'''\[
\xymatrix@R=6mm@C=9mm@M=1mm{
K'_\iota\ar[r]\ar[dd]_{\alpha_\iota}&
\displaystyle\prod_{r\in\operatorname{ob}(\Delta^+_{n+1[p]})}X'_2\ar[rr]\ar[dr]\ar[dd]&&X'_i\ar[dd]^{f_i}\\
&&X'_j\ar[ur]&\\
K_\iota\ar[r]&\displaystyle\prod_{\operatorname{ob}(\Delta^+_{n+1[p]})}X_2\ar[rr]\ar[dr]&&X_i\\
&&X_j\ar[ur]&
}
\]
'''
fr=r'''dont le carré de gauche est cartésien (ou bien $i=n+1=j$ et $\iota=\id$, ou bien $i<n+1$ et $f_i$ est un isomorphisme). Utilisant alors (\hyperref[Vbis.prop3.3.1]{3.3.1}) on voit que $\alpha_\iota$ est un morphisme de $G$-$1$-descente cohomologique universelle. On achève la démonstration en remarquant que $f_p$ s'identifie au morphisme canonique
$\displaystyle\bigcap_\iota K'_\iota\xrightarrow{X\alpha_\iota}\bigcap_\iota K_\iota$.
\SGAOwnNote{NOTE-VBIS-138}{Le diagramme imprime $X'_2$ et $X_2$ sous des produits indexés par $r$; les facteurs requis sont $X'_r$ et $X_r$. La dernière étape doit utiliser un même produit ambiant $P'=\prod_rX'_r\to P=\prod_rX_r$. Les carrés des égalisateurs étant cartésiens, leur intersection l'est aussi: $X'_p=P'\times_PX_p$. Ainsi $f_p$ est un changement de base du produit fini des $f_r$, auquel s'applique 3.3.1. La seule assertion de descente pour chaque $\alpha_\iota$ ne justifierait pas le passage aux intersections. (after a note by F. Orgogozo)}

Soit $[X'/X]^p$ le produit fibré itéré $(p+1)$-uple de $X'$ au-dessus de $X$. Grâce à (\hyperref[Vbis.lem3.3.3.3]{3.3.3.3}), il suffit de vérifier (\hyperref[Vbis.lem3.3.3.2]{3.3.3.2}) après un changement de base $[X'/X]^p\to X$. Après un tel changement de base, les hypothèses de (\hyperref[Vbis.lem3.3.3.2]{3.3.3.2}) sont encore vérifiées, et de plus $f_{n+1}$ admet une section. On peut alors appliquer (\hyperref[Vbis.lem3.0.2.4]{3.0.2.4}) pour achever la démonstration.

En ce qui concerne la descente effective, on a:

\begin{enonce*}{PROPOSITION 3.3.4}\etiquette[3.3.4]{Vbis.prop3.3.4}
Soit $X:\Delta^\circ\to B/S$ un foncteur. On suppose que $X_0\to S$ est un morphisme de $G^\circ$-$2$-descente universelle ainsi que les morphismes $X_{n+1}\to(\cosk_n(X))_{n+1}$ pour $n=0,1$. Alors le foncteur $X$ est $G^\circ$-$2$-fidèle et le reste après tout changement de base (autrement dit $X$ définit une augmentation de descente effective universelle au sens de (\hyperref[Vbis.def2.4.11]{2.4.11})).
\end{enonce*}

D'après \cite{SGA4-05bis:4} (7.12), il suffit de voir que $i_2^*(X)$ est $G^\circ$-$2$-fidèle et on utilise pour ce faire les lemmes suivants:
'''
en=r'''whose left-hand square is Cartesian (either $i=n+1=j$ and $\iota=\id$, or $i<n+1$ and $f_i$ is an isomorphism). Using (\hyperref[Vbis.prop3.3.1]{3.3.1}), we then see that $\alpha_\iota$ is a morphism of universal $G$-$1$-cohomological descent. The proof is completed by observing that $f_p$ is identified with the canonical morphism
$\displaystyle\bigcap_\iota K'_\iota\xrightarrow{X\alpha_\iota}\bigcap_\iota K_\iota$.
\SGAOwnNote{NOTE-VBIS-138}{The diagram prints $X'_2$ and $X_2$ in products indexed by $r$; the required factors are $X'_r$ and $X_r$. The last step needs a common ambient product $P'=\prod_rX'_r\to P=\prod_rX_r$. Since the equalizer squares are Cartesian, so is their intersection: $X'_p=P'\times_PX_p$. Thus $f_p$ is a base change of the finite product of the $f_r$, to which 3.3.1 applies. Descent for the individual $\alpha_\iota$ alone would not justify passage to the intersections. (after a note by F. Orgogozo)}

Let $[X'/X]^p$ be the iterated $(p+1)$-fold fiber product of $X'$ over $X$. By (\hyperref[Vbis.lem3.3.3.3]{3.3.3.3}), it suffices to verify (\hyperref[Vbis.lem3.3.3.2]{3.3.3.2}) after a base change $[X'/X]^p\to X$. After such a base change, the hypotheses of (\hyperref[Vbis.lem3.3.3.2]{3.3.3.2}) still hold, and moreover $f_{n+1}$ admits a section. We may then apply (\hyperref[Vbis.lem3.0.2.4]{3.0.2.4}) to complete the proof.

For effective descent, we have:

\begin{enonce*}{PROPOSITION 3.3.4}\etiquette[3.3.4]{Vbis.prop3.3.4}
Let $X:\Delta^\circ\to B/S$ be a functor. Suppose that $X_0\to S$ is a morphism of universal $G^\circ$-$2$-descent, as are the morphisms $X_{n+1}\to(\cosk_n(X))_{n+1}$ for $n=0,1$. Then the functor $X$ is $G^\circ$-$2$-faithful and remains so after every base change (in other words, $X$ defines an augmentation of universal effective descent in the sense of (\hyperref[Vbis.def2.4.11]{2.4.11})).
\end{enonce*}

By \cite{sga4.exp.Vbis.bib.4} (7.12), it suffices to see that $i_2^*(X)$ is $G^\circ$-$2$-faithful; for this we use the following lemmas:
'''
def write():
    for lang,body in [('FR',fr),('EN',en)]:
        text='% TP-t2-pdf143: printed proof retained in every form.\n\\SGATranscribedMarker{2}{Vbis}{138}\n'+diagram+body
        (OUT/'TRANSCRIBED_PAGES'/f't2_pdf143_{lang}.tex').write_text(text)
    (OUT/'records'/'VBIS_TRANSCRIPTION.json').write_text(json.dumps(dict(id='TP-t2-pdf143',tome=2,expose='Vbis',page='138',pdf_page=143,image='pages/t2/t2_pdf143.png',method='Full visual reading, enlarged product indices, and comparison with context page 137; original proof in all forms; own mathematical note.'),ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':write()
