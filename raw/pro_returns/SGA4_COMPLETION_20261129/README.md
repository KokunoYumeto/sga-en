# SGA 4 in English and French: the completed readers (29 November 2026)

*Théorie des topos et cohomologie étale des schémas* (SGA 4), edited by M. Artin, A. Grothendieck and
J.-L. Verdier with the collaboration of N. Bourbaki, P. Deligne and B. Saint-Donat (Lecture Notes in Mathematics
269, 270 and 305, Springer, 1972–1973), Exposés I–XIX with V bis, in three forms: diplomatic (the text as
printed), corrected with apparatus (every change listed with its reason), and reading text (the corrected text,
with our notes as footnotes). Each form is built from one annotated master by a single switch.

- `EN/SGA4_EN_diplomatic.pdf` (1,112 pages), `EN/SGA4_EN_corrected_apparatus.pdf` (1,648), `EN/SGA4_EN_reading.pdf`
  (915), and `EN/SGA4_EN_annotated_master.tex` (the corrected form's source); each PDF with its single-file LaTeX
  source. The French readers are in sga-fr: https://github.com/KokunoYumeto/sga-fr/tree/main/raw/pro_returns/SGA4_COMPLETION_20261129
- `RECORDS/`: the completion run's records: the 643 disputed places decided against the page images
  (`DISPUTES_DECIDED.tsv`), the 1,601 one-model misprint reports (`MISPRINTS_DECIDED.tsv`), the 293 English fixes
  placed (`ENGLISH_FIXES_PLACED.tsv`), the 57 pages transcribed (summaries, front matter, indexes, V bis p. 138;
  `TRANSCRIBED_PAGES/`), every note decision (`OUR_NOTES.tsv`), the change ledgers, the check events, the run's
  scripts and logs. Start with `RECORDS/README.md`.
- `RELEASE_BUILD/`: our rebuild of the readers and its checks (`NOTES.md`).

**Who made it.** The completion run: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, 29 November 2026. Earlier work:
the English translation, the source-keeping edits and the first corrected layer of the French by OpenAI Codex,
mostly GPT-5.6 Sol at reasoning effort max with ultra enabled (2026); the scan check of the French by Claude
Opus 5.5 (Anthropic) at effort high and GPT-6.1 Sol (OpenAI API) at reasoning effort max (11 November 2026); the
port of its corrections to the English by GPT-6.1 Sol (OpenAI API, reasoning effort high, Flex tier), reviewed by
Claude Opus 5.5 at effort max (12 November 2026); the first readers by GPT-6.0 Astra (OpenAI), ChatGPT Pro mode
(12 November 2026). This rebuild
(our own notes left out of the diplomatic forms, the French note marker in French, lines and displays fitted to
the page in the build markup only, no text changed): Claude Opus 5.5 at effort high; its checks: Claude Opus 5.5
at effort max. The 57 pages transcribed in this run are AI-transcribed; the English is AI-translated; the
corrections and the typesetting are AI-produced.

**Credits.** The French text rests on Fabrice Orgogozo's LaTeX edition of SGA 4, Tomes 1–3
(https://www.normalesup.org/~forgogozo/SGA4/, snapshot 71766d9), the foundation of every form. His paired
readings and editorial references are kept and credited to his edition. His editorial notes are not reproduced;
where one of his observations is needed, it is restated in our own words and marked "(after a note by
F. Orgogozo)" (in the French readers « (d'après une note de F. Orgogozo) »). The authors of each exposé are credited
in the text; the source records also credit Michèle Raynaud, Michel Raynaud, Nicholas Katz, Michel Demazure and
Luc Illusie.

**Records and the French marker.** The French readers print the marker in French; `RECORDS/OUR_NOTES.tsv` keeps
the run's English wording of it.

**Rights.** The rights in the original work belong to its author or the author's representatives or heirs. Where
we hold rights, in the AI-produced transcription, translation, corrections and typesetting, they are dedicated to
the public domain under CC0 1.0. This edition is published for educational, non-profit purposes, and we claim no
rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub
issue and we will take it down.
