# Pending corrections

What the next build of the English texts must carry. Nothing is built or released for these entries alone. For each:
what the print has (read on the scan), what our texts have, and what to carry where.

## SGA 1, XIII 2.11: a hypothesis our English adds without saying so

- **The print.** SGA 1, Exposé XIII (Mme M. Raynaud, after notes by A. Grothendieck), Lecture Notes in Mathematics 224
  (1971), Lemme 2.11, pp. 391–392, read on the scan. The 2003 re-edition (Documents Mathématiques 3, SMF;
  arXiv math/0206203v2, the French source of our English) has the same statement and no note there. The lemma asks only
  that the projection z₁ of y₁ be a generization of the projection z₂ of y₂, and concludes that the image of an inertia
  subgroup at y₁ under the specialization map is an inertia subgroup at y₂; the proof reduces this to the surjectivity
  of π′ and cites 5.6.
- **Our English.** Release v2026-11-30-sga1 (`01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex`) and its source
  `sources/native/SGA1/drafts/SGA1_XIII_2_3_English.texfrag` (unchanged since 24 Oct 2026) read: "... is a generization
  of the projection $z_2$ of~$y_2$, and choose a compatible specialization morphism $y_1\to y_2$. Suppose moreover that
  the sets of irreducible components of $D$ containing $z_1$ and $z_2$ coincide." Neither sentence is in the print or in
  the re-edition, and nothing in the text or in this repository's records says that they are ours.
- **Why a hypothesis is needed.** Without one the lemma fails. Over S = Spec C, with the identity specialization, take
  X = P¹ × P¹, D the four lines x = 0, x = ∞, y = 0, y = ∞, U = G_m², y₁ over the generic point of x = 0 and y₂ at the
  corner (0, 0). In the quotient of π₁(U) given by the Kummer cover (u, v) ↦ (u^ℓ, v^ℓ), the inertia at y₁ is μ_ℓ × 1
  and the inertia at y₂ is μ_ℓ × μ_ℓ, and the group is abelian. What the proof needs is that every branch of D at y₂
  (every irreducible component of D in the strict localization of X at y₂) passes through the point defined by y₁; the
  local tame groups then correspond factor by factor (5.6) and π′ is surjective. When the components of D are regular
  at z₂, this says that the same irreducible components of D contain z₁ and z₂, which is our sentence; but SGA 1
  defines normal crossings étale-locally (XIII 2.1), so a component of D may cross itself at z₂, and then our sentence
  is not enough. SGA 1 applies the lemma once, in the proof of 2.12, to curves, where one branch passes through each
  point; its results are unaffected.
- **To carry.** Mark the addition as ours, state it with branches, and add a note at the lemma. The text: "... and
  choose a compatible specialization morphism $y_1\to y_2$. Suppose moreover that every branch of $D$ at $y_2$ passes
  through the point defined by $y_1$." The note: "The specialization $y_1\to y_2$ and the hypothesis on the branches
  of $D$ are ours; they are not in the original (1971, pp. 391–392) or in the 2003 re-edition. A branch of $D$ at $y_2$
  is an irreducible component of $D$ in the strict localization of $X$ at $y_2$; when the components of $D$ are regular
  at $z_2$, the hypothesis says that the same irreducible components of $D$ contain $z_1$ and $z_2$. Without it the
  lemma fails when more branches pass through $y_2$ than through $y_1$: for $U=\mathbf{G}_m^2\subset
  \mathbf{P}^1\times\mathbf{P}^1$ over $\mathbf{C}$, the inertia at a point of the line $x=0$ maps onto
  $\mu_\ell\times1$ in the Kummer quotient of exponent $\ell$, and the inertia at the corner $(0,0)$ is
  $\mu_\ell\times\mu_\ell$. In the proof of 2.12, where the lemma is used, the hypothesis holds."
- **Checked.** Found by GPT-6 Astra (OpenAI), ChatGPT Pro mode, while writing Tome I.A of the Grothendieck series
  (December 2026). Checked on 16 December 2026 by Claude Opus 5.5 (Anthropic) at effort max: the print on the scan, the
  arXiv v2 source, the definition XIII 2.1, the counterexample by hand, and our English and Spanish texts. No human
  expert has checked it. The Spanish SGA 1 carries the same addition (sga-es, `PENDING_CORRECTIONS.md`).

## SGA 4: nothing pending here

The six misprints of XII 6.5 (tome 3, pp. 103–105) are corrected in the English reading books of 29 Nov 2026 (EN-V01357,
EN-V01196, EN-V01197, EN-V01358, EN-V01870, EN-V01871), and the hypothesis that XVI 2.2 omits (p. 214) is restored there
(OM-SOL-0863). The French reading books still lack the XII 6.5 corrections (sga-fr, `PENDING_CORRECTIONS.md`).
