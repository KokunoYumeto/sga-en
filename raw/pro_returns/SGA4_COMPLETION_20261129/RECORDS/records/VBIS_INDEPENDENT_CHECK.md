# Independent local check of the restored V bis argument

GPT-6 Astra (OpenAI, ChatGPT Pro mode), separate Tome 2 review, 29 November 2026.

## Evidence and scope

The reviewer visually examined `pages/t2/t2_pdf142.png` and `pages/t2/t2_pdf143.png` (printed pp. 137–138) and read the supplied text of the finite-limit assumptions in §3.0, the coskeleton formula (3.0.1.2), Proposition 3.3.1, and Lemmas 3.3.3.2–3.3.3.3. This is a targeted local argument check, not an independent re-proof of the exposé’s general descent theorems.

The check found no omission from the printed page-138 passage and no gap in the new note’s common-ambient-product justification.

## Common ambient product

Fix $p>n+1$, and let $C=\Delta^+_{n+1[p]}$. Products are taken in $B/S$:

\[
P=\prod_{r\in\operatorname{Ob}C}X_r,
\qquad
P'=\prod_{r\in\operatorname{Ob}C}X'_r.
\]

An object of the indexing category includes its map to \([p]\); repeated component degrees therefore give separate product factors. The category is finite.

For an arrow \(\iota:i\to j\), the compatibility maps \(P\rightrightarrows X_i\) define \(K_\iota\), with the analogous construction upstairs. If \(i<n+1\), Lemma 3.3.3.2(iii) makes \(f_i\) an isomorphism, so the upstairs equality is equivalent to its downstairs image. If \(i=n+1\), injectivity in the indexing category forces \(j=n+1\) and \(\iota=\mathrm{id}\), and the compatibility condition is vacuous. In both cases,

\[
K'_\iota=P'\times_P K_\iota.
\]

All these squares use the same map \(P'\to P\). Their finite intersection consequently yields

\[
X'_p=\bigcap_\iota K'_\iota
=P'\times_P\bigcap_\iota K_\iota
=P'\times_P X_p.
\]

Proposition 3.3.1(e), iterated finitely, gives universal \(G\)-\(1\)-cohomological descent for \(P'\to P\): its factors are isomorphisms or copies of \(f_{n+1}\). Base change gives the required property for \(f_p\). Descent for the individual \(\alpha_\iota\), without the common Cartesian square, would not alone establish this intersection step.

## Transcription check

Both language fragments retain the complete diagram, including the printed \(X'_2\), \(X_2\), and \(\alpha_\iota\); the Cartesian-square explanation; the final intersection sentence; the iterated-fiber-product reduction finishing Lemma 3.3.3.2; Proposition 3.3.4; and its complete introductory proof sentence. The English conveys the same content.

The exact French page block occurs in both French branches, and the exact English block occurs once in the English master. Each is followed by Lemma 3.3.4.1. The printed proof remains the common text of all forms; the mathematical explanation is a separate note.

## Source

Saint-Donat, B. (1972). Techniques de descente cohomologique (Exposé V bis). In M. Artin, A. Grothendieck, & J.-L. Verdier (Eds.), *Théorie des topos et cohomologie étale des schémas, Tome 2* (Lecture Notes in Mathematics, Vol. 270, pp. 83–162). Springer-Verlag. The present check uses the supplied scans of pp. 137–138 and the supplied text of the cited preceding statements.
