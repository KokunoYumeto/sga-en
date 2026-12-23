# SGA in English: Grothendieck's *Séminaire de géométrie algébrique du Bois Marie* (SGA 1–7)

**Read online:** SGA 1 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga1/)); SGA 2 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga2/)); SGA 3 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga3/)); SGA 4 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga4/)); SGA 4½ ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga4-half/)); SGA 5 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga5/)); SGA 6 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga6/)); SGA 7 ([English](https://kokunoyumeto.github.io/ega-fga-sga/en/sga7/)). On the website each statement and numbered paragraph has its own address, the references are links and the text can be searched; the site is built from this repository. It was last built on 2 December 2026, so its SGA 1, SGA 4 and SGA 4½ are older than the books below.

An English translation of the *Séminaire de géométrie algébrique du Bois Marie* (SGA), the seminars on algebraic
geometry directed by Alexander Grothendieck and his collaborators at the IHÉS from 1960 to 1969: SGA 1, SGA 2, SGA 3,
SGA 4, SGA 5, SGA 6 and SGA 7, together with Pierre Deligne's SGA 4½ (1977). It covers étale coverings and the
fundamental group, local cohomology, group schemes, topos theory and étale cohomology, ℓ-adic cohomology,
intersection theory and Riemann–Roch, and monodromy.

## How it was made

The English text is AI-translated from French texts of the seminars, volume by volume:

- SGA 1 from the French TeX of the retypesetting by Bas Edixhoven's volunteer project
  ([arXiv math/0206203v2](https://arxiv.org/abs/math/0206203v2)), brought back to the text of 1971 by comparison with the
  images of the print (December 2026);
- SGA 2 from the French TeX of the re-edition edited by Yves Laszlo (Documents Mathématiques 4, Société mathématique
  de France, 2005; [arXiv math/0511279v1](https://arxiv.org/abs/math/0511279v1)), whose numbering and labels it
  follows, with the page numbers of the 1968 edition in the margin;
- SGA 3 following the original printing of 1970 (Lecture Notes in Mathematics 151–153) alone, checked against it in
  every exposé (27–29 November 2026); nothing added by the re-edition of Philippe Gille and Patrick Polo is kept;
- SGA 4 from the French LaTeX edition of SGA 4 distributed by Fabrice Orgogozo
  ([normalesup.org/~forgogozo/SGA4](https://www.normalesup.org/~forgogozo/SGA4/));
- SGA 4½ from Daniel Miller's LaTeX typesetting;
- SGA 7 I from a recomposed PDF of the published volume.

Jacob C. Reinhold's English translation was used for comparison and drafting in SGA 2 and SGA 3. Recorded AI work
includes OpenAI Codex (GPT-5.6 Sol: translation; GPT-6 Astra: corrections and assembly, September–October 2026; both at reasoning effort ultra) and Claude Opus 5.5 (Anthropic, at effort max: the SGA 2 and SGA 3 sources of 26 October
2026, and the translation of SGA 3 revised against the 1970 printing in November 2026). Claude Opus 5.6 (Anthropic, at effort max)
revised SGA 1, SGA 4 and SGA 4½ in December 2026, SGA 1 with a second reading at effort xhigh. GPT-6.1 Sol (OpenAI API,
effort high, Flex tier) proposed the edits that carry the corrections of the
scan check of the French text into SGA 4 (November 2026); each edit was checked by hand. The release
notes record the correction rounds: spectrum notation in SGA 1 (25 September 2026), mathematical and reference
corrections in SGA 1 and SGA 7 II (3 October 2026), references in SGA 3 (24 October 2026), the scan-check corrections in SGA 4 (12 November 2026). The readers of
14 November 2026 (SGA 4½, 5, 6 and 7) were built by GPT-6 Astra (OpenAI, ChatGPT Pro mode) from the scan-checked French
text; their release notes name the models of each step with their effort settings.

## Status

The translation is complete, as the table below shows. Errors may remain. The readers of SGA 4 (reading text),
SGA 4½, SGA 5, SGA 6 and SGA 7 of 14 November 2026 are built from the French text checked page by page against the
printed volumes; SGA 6 is now compared in full with the French text. SGA 3 follows the original printing of 1970.
The cumulative reader of 1 December 2026 holds all volumes in one PDF; SGA 1, SGA 4 and SGA 4½ have newer books of December 2026.

## Other editions of SGA

- Spanish: [sga-es](https://github.com/KokunoYumeto/sga-es): complete, SGA 1–7 and SGA 4½ (13 books).
- Brazilian Portuguese: [ega-fga-sga-pt-br](https://github.com/KokunoYumeto/ega-fga-sga-pt-br): SGA 4½ complete;
  SGA 5 complete; SGA 3, Exposés VIII and IX.
- Vietnamese: [ega-fga-sga-vi](https://github.com/KokunoYumeto/ega-fga-sga-vi): no SGA volume yet.

All editions of EGA, FGA and SGA made in this project are listed in
[ega-fga-sga](https://github.com/KokunoYumeto/ega-fga-sga).

## Which book to read

Each volume comes in three forms, all made from one text checked page by page against the printed volume. **Start with the reading text.**

- **Reading text** (`*_reading.pdf`): the corrected English text, for reading the mathematics.
- **Diplomatic** (`*_diplomatic.pdf`): the text as printed in the original volume, misprints included where they change the English, for checking against the printed page.
- **Corrected, with apparatus** (`*_corrected_apparatus.pdf`): the corrected text with every change listed, for anyone who wants to see what was changed and why. An apparatus entry records one change: the printed reading, the corrected reading, the page and the source of the correction; readings that could not be decided are listed apart.
- **Cumulative linked reader** (`00_SGA_EN_CUMULATIVE_LINKED_READER.pdf`): all volumes in one linked PDF (the reading text where a volume has the three forms), for searching and moving across SGA; state of 1 December 2026.
- **Complete readers** of SGA 2 and SGA 3 (`*_COMPLETE_READER.pdf`): one book per volume, with the full text.

## Readers of 14 November 2026

New readers of SGA 4 (reading text), SGA 4½, SGA 5, SGA 6 and SGA 7, built from the French text checked page by page against the printed volumes, in three forms: diplomatic (the text as printed, misprints included), corrected with an apparatus of every change, and a reading text. Built by GPT-6 Astra (OpenAI, ChatGPT Pro mode); PDF check and build fixes by Claude Opus 5.5 at effort high (SGA 6: at effort max). Release: [v2026-11-14-english-edition](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-11-14-english-edition); its notes give the state of each volume and the checks.

| Volume | Subject | Diplomatic | Corrected, with apparatus | Reading text |
|---|---|---|---|---|
| SGA 1 | Étale coverings and the fundamental group | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_reading.tex) |
| SGA 4 | Topos theory and étale cohomology | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_reading.tex) |
| SGA 4½ | Étale cohomology | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_reading.tex) |
| SGA 5 | ℓ-adic cohomology and L-functions | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_reading.tex) |
| SGA 6 | Intersection theory and Riemann–Roch | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_reading.tex) |
| SGA 7 I and II | Monodromy groups | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_diplomatic.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_diplomatic.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_corrected_apparatus.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_corrected_apparatus.tex) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.tex) |

The complete readers of SGA 1, SGA 2, SGA 3 and SGA 4 and the cumulative reader of all volumes are attached to the same release, rebuilt on 15 November 2026 for the PDF check; the release of 12 November 2026 below stays as it was. On 30 November 2026 the cumulative reader was rebuilt from the newest reader of every volume (SGA 1 and SGA 2 of 30 November, SGA 3 and SGA 4 of 29 November, SGA 4½ to SGA 7 of 14 November): release [v2026-11-30-cumulative](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-11-30-cumulative), 3,849 pages; the reader of 14–15 November stays on its release. On 28 November 2026 the SGA 4 complete reader was rebuilt without the editorial notes ("N.D.E.") of Fabrice Orgogozo's LaTeX edition, which it had carried in translation; its PDF and LaTeX on that release were replaced by the new files of the same names (856 pages). The build records of every reader are in [`raw/pro_returns/`](raw/pro_returns/), the PDF check in [`raw/pdf_check_20261114/`](raw/pdf_check_20261114/).

On 1 December 2026 the numbers of SGA 4½ were corrected in all three forms: the readers of 14 November had set Arcata's numbering in every exposé, so that the statements of the six exposés from the *Report* to the *Finiteness theorems* had lost their section number ("Theorem (1)" for 1.1). They are numbered as in the print in release [v2026-12-01-sga4half](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-01-sga4half); the text is unchanged. The [revision of 22 December 2026](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-22-sga4half) no longer reproduces the typesetter's note, gives the references between the chapters of *Arcata* their chapter number again, corrects sixteen more misprints of the original ([list with the reasons](https://github.com/KokunoYumeto/sga-fr/blob/main/records/sga4_5/CORRECTIONS_SGA4HALF_20261222.tsv)), and has a glossary; its files were replaced on 23 December 2026, with the citations in the form of the print again and four entries of the apparatus withdrawn because the print has the right reading there ([list](https://github.com/KokunoYumeto/sga-fr/blob/main/records/sga4_5/ENTREES_RETIREES_SGA4HALF_20261223.tsv)). The cumulative reader was rebuilt with the text of 1 December ([v2026-12-01-cumulative](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-01-cumulative)).

**SGA 1, new version of 23 December 2026.** The first English version was accurate, but often stiff, and in the first six exposés it did not always sound like the people who are speaking. About a third of the running text now has new wording, so that the voices of Alexander Grothendieck and Michèle Raynaud come through; here are [passages of both versions beside the original](sources/native/SGA1/PASSAGES_FIRST_AND_PRESENT_VERSION.md). The text is that of 1971: it was compared, word by word and formula by formula, with the images of the print, the remarks added in 2003 are out, and Grothendieck's Introduction and Foreword, which the first version lacked, are in. The book has the text as printed (260 pages), the corrected text with a list of 460 corrections and their reasons (306) and a reading text (260); it has the two indexes of the print, a glossary and a note of ours on Lemma XIII 2.11, which needs one more condition. The list is also [a table](https://github.com/KokunoYumeto/sga-fr/tree/main/records/sga1/corrections_20261223), with the French readings. The books and their LaTeX are in release [v2026-12-23-sga1](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-23-sga1), the source in [`sources/native/SGA1/`](sources/native/SGA1/README.md). Claude Opus 5.6 at effort max, with a second reading of the whole translation beside the French by Claude Opus 5.6 at effort xhigh.

On 30 November 2026 the numbers of the English SGA 2 were corrected: Proposition XI 3.7.1 had been counted as 3.8, so 3.8 to 3.18 had printed one higher (Samuel's conjecture, XI 3.14, as 3.15), and XIV 1.8.1, 1.8.2, 1.8.2.1 and 4.2.0 had no or a wrong number; its reader (176 pages) and its LaTeX are in release [v2026-11-30-sga2](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-11-30-sga2). It is in the cumulative reader.

On 29 November 2026 the English SGA 3 was completed against the 1970 printing: every exposé read against the scans, the notation and terminology indexes of 1970 restored, and nothing of the re-edition kept. Its reader (1,061 pages), LaTeX and check records are in release [v2026-11-29-sga3-1970](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-11-29-sga3-1970). The scan of LNM 153 used lacks printed page 255, so XXII 6.1.7 and the start of 6.1.8 keep the earlier English; one letter at the clipped edge of p. 268 is unread. It is the SGA 3 of the cumulative reader of 30 November 2026.

On 29 November 2026 the English SGA 4 was completed: the 643 places where the two scan checks disagreed decided against the page images, the one-model misprint reports decided, the summaries, front matter and indexes transcribed (57 pages), in three forms built from one annotated master. On 22 and 23 December 2026 it was revised together with the French. Every formula, reference and correction was compared with the French, and every difference between the printed and the corrected text with the page of the print: where the print is right the corrected text follows it, and 48 misprints and 71 wrong references of the original are recorded for the first time. In some 160 places an aside, quotation marks or an exclamation mark that the translation had lost are back. One list of corrections with whole formulas ([as a table](https://github.com/KokunoYumeto/sga-fr/tree/main/records/sga4/corrections_20261223)) replaces the apparatus, each French term has one English word, and a glossary is added. It has a reading text (899 pages), the text as printed (895) and the corrected text with the list of corrections (1,092). Neither the editorial notes ("N.D.E.") of Fabrice Orgogozo's LaTeX edition nor the passages it added to the text are reproduced; where one of its observations is needed it is restated in our own words and marked "(after a note by F. Orgogozo)". The books and their LaTeX are in release [v2026-12-22-sga4](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-22-sga4), the source in [`sources/native/SGA4/`](sources/native/SGA4/README.md), the records of the completion in [raw/pro_returns/SGA4_COMPLETION_20261129](raw/pro_returns/SGA4_COMPLETION_20261129/README.md); the French books are in [sga-fr](https://github.com/KokunoYumeto/sga-fr/releases/tag/v2026-12-22-sga4), the Spanish ones in [sga-es](https://github.com/KokunoYumeto/sga-es/releases/tag/v2026-12-22-r31).

## Contents

The cumulative reader holds all volumes, with links between them; for SGA 1, SGA 4 and SGA 4½ the books in the table are newer:
[PDF, 3,850 pages](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-01-cumulative/00_SGA_EN_CUMULATIVE_LINKED_READER.pdf) (release of
[1 December 2026](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-12-01-cumulative)). The single
volumes are below; the cumulative LaTeX and the editable-source ZIP of the edition of 12 November 2026 are in
[its release](https://github.com/KokunoYumeto/sga-en/releases/tag/v2026-11-12-english-edition).

| Volume | Subject | What it contains | Reader |
|---|---|---|---|
| SGA 1 | Étale coverings and the fundamental group | Complete as published; Exposé VII was never written; new version, compared with the print of 1971 (23 December 2026), in three forms | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-23-sga1/01_SGA1_EN_reading.tex) |
| SGA 2 | Local cohomology and Lefschetz theorems | Complete; numbered as in the French text since 30 November 2026 | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-30-sga2/02_SGA2_EN_COMPLETE_READER.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-30-sga2/02_SGA2_EN_COMPLETE_READER.tex) |
| SGA 3 | Group schemes | Complete; follows the original printing of 1970 alone, checked against it in every exposé (29 November 2026) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-29-sga3-1970/03_SGA3_EN_COMPLETE_READER.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-29-sga3-1970/03_SGA3_EN_COMPLETE_READER_LATEX.zip) |
| SGA 4 | Topos theory and étale cohomology | Complete; completed against the printed volumes (29 November 2026) and revised (23 December 2026), in three forms | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4/04_SGA4_EN_reading.tex) |
| SGA 4½ | Étale cohomology | Complete | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-12-22-sga4half/05_SGA4HALF_EN_reading.tex) |
| SGA 5 | ℓ-adic cohomology and L-functions | Complete as published: all ten published exposés | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/06_SGA5_EN_reading.tex) |
| SGA 6 | Intersection theory and Riemann–Roch | Complete; compared in full with the French text | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/07_SGA6_EN_reading.tex) |
| SGA 7 I | Monodromy groups, I | Complete as published: Exposés I, II and VI–IX (Exposés III–V were never written separately) | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.tex) |
| SGA 7 II | Monodromy groups, II | Complete: Exposés X–XXII | [PDF](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.pdf) · [LaTeX](https://github.com/KokunoYumeto/sga-en/releases/download/v2026-11-14-english-edition/08_SGA7_EN_reading.tex) |

Notes headed "Translator's note" belong to this translation. In SGA 2, notes headed "Editor's note" are by Yves
Laszlo, the editor of the re-edition. In SGA 3, the English follows the 1970 printing alone: the notes and
Additions that gave what the re-edition by Philippe Gille and Patrick Polo adds were removed (26–29 November 2026). In SGA 4, the editorial
notes ("N.D.E.") of the French LaTeX edition distributed by Fabrice Orgogozo are not reproduced (removed on 28 November 2026), nor are the passages it added to the text (22 December 2026).

The reading texts of SGA 4½, SGA 5, SGA 6 and SGA 7 (14 November 2026), the newest text of these volumes, are in LaTeX in
[`sources/reading/`](sources/reading/README.md).

The LaTeX sources in this repository are in `sources/native/`, one folder per volume, each with a README that names
its main file: [SGA 1](sources/native/SGA1/README.md) · [SGA 2](sources/native/SGA2/README.md) ·
[SGA 3](sources/native/SGA3/README.md) · [SGA 4](sources/native/SGA4/README.md) ·
[SGA 4½](sources/native/SGA4HALF/README.md) · [SGA 5](sources/native/SGA5/README.md) ·
[SGA 6](sources/native/SGA6/README.md) · [SGA 7 I](sources/native/SGA7I/README.md) ·
[SGA 7 II](sources/native/SGA7II/README.md). [COMPONENT_COVERAGE.tsv](COMPONENT_COVERAGE.tsv) lists the coverage of
each volume; [SOURCE_AUTHORITY.md](SOURCE_AUTHORITY.md) explains the numbering of SGA 7 I.

## Sources and credits

- The original volumes keep their authors, seminar contributors and editors, named in each text. The collection
  includes work of Alexander Grothendieck, Michèle Raynaud, Michel Raynaud, Pierre Deligne, Nicholas Katz, Michel
  Demazure, Michael Artin, Jean-Louis Verdier, Luc Illusie and their collaborators.
- SGA 1: the French retypesetting by the volunteers of a project directed by Bas Edixhoven, completed by the Société
  mathématique de France ([arXiv math/0206203v2](https://arxiv.org/abs/math/0206203v2)). The remarks that Michel Raynaud
  added to it in 2003 are not reproduced since 23 December 2026.
- SGA 2: *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*, re-edition
  edited by Yves Laszlo, Documents Mathématiques 4, Société mathématique de France, 2005
  ([arXiv math/0511279v1](https://arxiv.org/abs/math/0511279v1)). Most of its French typesetting was done by
  volunteers of Bas Edixhoven's project (L. Bayle, N. Borne, O. Brinon, J. Buresi, M. Chardin, F. Ducrot,
  P. Graftiaux, F. Han, P. Karwasz, L. Koelblen, D. Madore, S. Morel, D. Naie, B. Osserman, J. Riou and V. Sécherre);
  C. Sabbah adapted it to the SMF format.
- SGA 2 and SGA 3: Jacob C. Reinhold's
  [English translation](https://github.com/jcreinhold/sga/tree/e7a259f3f8608ad3edf9bf6eead3fd504dd2d23e) (snapshot
  `e7a259f3f8608ad3edf9bf6eead3fd504dd2d23e`), used for comparison and drafting. English wording taken from it
  remains attributed to him, and his CC BY 4.0 notice applies to his contribution.
- SGA 3: the original printing, Lecture Notes in Mathematics 151–153 (Springer, 1970), which the English follows;
  the re-edition by Philippe Gille and Patrick Polo (Documents Mathématiques 7 and 8, Société mathématique de
  France, 2011; the 2009 drafts of Volume II), from which the English was first translated before it was brought to
  the 1970 text. To read SGA 3 in French, use their edition:
  the re-edition, the drafts of Tome II and, for Tomes I and III, their transcription of the 1970 text are free on
  Patrick Polo's page, [webusers.imj-prg.fr/~patrick.polo/SGA3](https://webusers.imj-prg.fr/~patrick.polo/SGA3/).
- SGA 4: the French LaTeX edition of SGA 4, Tomes 1–3, distributed by Fabrice Orgogozo
  ([normalesup.org/~forgogozo/SGA4](https://www.normalesup.org/~forgogozo/SGA4/); source snapshot at git commit
  `71766d9`), from which the English was translated. Neither its editorial notes ("N.D.E.") nor the passages it added
  to the text are reproduced.
- SGA 4½: Daniel Miller's LaTeX typesetting of the French text; the typesetter's note is not reproduced (published at
  `github.com/dkmiller/sga4.5`, which is no longer online; the French text is in
  [sga-fr](https://github.com/KokunoYumeto/sga-fr/tree/main/volumes/sga4_5), and a copy survives at [NomiL/sga4.5](https://github.com/NomiL/sga4.5)).
- SGA 7 I: the published volume, [Springer LNM 288](https://doi.org/10.1007/BFb0068688), and the recomposed
  [SGA 7 I PDF](https://geotoppos.org/divers/SGA7I.pdf).

## Rights

The rights in the original works belong to their authors or the authors' representatives or heirs. Our transcriptions, translations, corrections and typesetting were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). All of this work reproduces or translates the original works, so nothing here licenses or authorizes any reproduction, translation or other use of them. These editions are published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in any of these works and object to its publication here, please [open a GitHub issue](https://github.com/KokunoYumeto/sga-en/issues) and we will take it down.
