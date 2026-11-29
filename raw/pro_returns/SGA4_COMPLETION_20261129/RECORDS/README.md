GPT-6 Astra (OpenAI, ChatGPT Pro mode)

# SGA 4 — completed edition against the supplied scans

This final package contains the French edition and English translation in three forms each, the two annotated masters, all eight PDFs, and the editorial and build records of the completion run of 29 November 2026. The work is identified as AI-transcribed, AI-translated and AI-produced corrections.

## Completed inventories

| Work | Completed | Evidence |
|---|---:|---|
| Disputed places | 643 / 643 | DISPUTES_DECIDED.tsv |
| Requested new one-model scan decisions | 1202 / 1,202 | MISPRINTS_DECIDED.tsv |
| Other one-model reports retained from the first run | 399 / 399 | MISPRINTS_DECIDED.tsv |
| Deferred English fixes | 293 / 293 | ENGLISH_FIXES_PLACED.tsv |
| Additionally noticed places | 70 | DISPUTES_DECIDED.tsv, ids beginning N- |
| Transcribed pages | 57 | 53 requested pages plus four additional summaries |
| Individual French and English page fragments | 114 | TRANSCRIBED_PAGES/ |
| Note dispositions | 385 | OUR_NOTES.tsv |
| Check events | 3051 | CHECK_EVENTS.tsv |

All required identifiers have dispositions and check events. The 1,202 new one-model decisions comprise 1,043 previously unverified reports and 159 previously accepted but deferred applications. The other 399 retain the first run’s verdict and are explicitly marked as carried background, without a new scan comparison being claimed.

In dispute verdicts, reading A denotes the Opus report and reading B the Sol report. Detailed qualifications, including doubtful readings, remain in the detailed_verdict and reason fields.

The 385 note rows cover 380 active inherited occurrences, three macro-definition placeholders and two supplemental French branch occurrences at VIII p. 376. The original editorial note prose and its translations are excluded. Necessary observations are restated independently and credited where appropriate. Forty-four unique source-note entries have no supplied page image; their records identify checks against the supplied mathematical text rather than a visual comparison.

## Reader and master builds

Every reader is generated from its language master by changing only its form selector: SGAForm in French and SGAform in English. Values 0, 1 and 2 select diplomatic, corrected with apparatus and reading text. The corrected forms share the same textual decisions; the reading text carries the new notes as footnotes.

| PDF | Pages | Build | Undefined references or citations | Missing glyphs |
|---|---:|---|---:|---:|
| readers/SGA4_FR_diplomatique.pdf | 1046 | compiled | 0 | 0 |
| readers/SGA4_FR_corrige_apparat.pdf | 1622 | compiled | 0 | 0 |
| readers/SGA4_FR_texte_de_lecture.pdf | 925 | compiled | 0 | 0 |
| readers/SGA4_EN_diplomatic.pdf | 1112 | compiled | 0 | 0 |
| readers/SGA4_EN_corrected_apparatus.pdf | 1646 | compiled | 0 | 0 |
| readers/SGA4_EN_reading.pdf | 911 | compiled | 0 | 0 |
| masters/SGA4_FR_master_annote.pdf | 1622 | compiled; identical to its form-1 reader | 0 | 0 |
| masters/SGA4_EN_annotated_master.pdf | 1646 | compiled; identical to its form-1 reader | 0 | 0 |

The master sources are byte-identical to their form-1 reader sources, and the corresponding master PDFs are identical copies of those successful builds. Each build record stores source and PDF hashes. Compilation uses three XeLaTeX passes followed by PDF conversion. Nonfatal overfull-box diagnostics are retained in the logs; the final geometric inspection finds no text outside the physical page bounds. Selected title, credit, summary, index, proof, formula, diagram and apparatus pages were also inspected visually.

## Editorial preservation and verification

The 88 disputes designated APPARATUS are decided in the apparatus. Original paired readings, editorial references and citations remain attributed to Orgogozo’s edition. The literal sisi inventories remain 14 in French and 11 in English, with their definitions and balanced arguments checked against the input masters. The preservation audit distinguishes 1,261 original-source pairs, 41 materially different transmitted pairs and 1,171 English human-pair records. Identical transmitted records retain alias anchors. Embedded restricted note wording and the explicitly excluded substitute proof are removed under the task’s instructions.

The printed proof on V bis p. 138 is present in every form. A separate original note identifies the product-index error and the common ambient product needed to justify the intersection step. VBIS_138.md records the textual and mathematical decisions.

The complete difference certificates reconstruct both final masters exactly from the supplied originals: 2,521 French difference hunks and 1,743 English difference hunks. The ledgers also retain logical editorial operations, distinguished by record_kind. Restricted before-text is represented by a SHA-256 identifier. All 114 delivered fragments are present in their language masters.

The final reconciliation passes all 72 checks. records/RECONCILIATION.json contains their results; records/NOTE_PROSE_AUDIT.json distinguishes shared wording from the printed work from excluded editorial prose. The privacy audit covers authored text, scripts and logs, with a separate PDF-metadata check.

A settled disposition may retain a doubtful reading when the supplied image and context cannot establish an emendation; its reason and uncertainty are stated. Such a disposition is a final editorial decision, not an unprocessed queue item. The run verifies the listed places and the specifically recorded local arguments. It does not claim an independent re-proof of every theorem in SGA 4.

## File guide

| File or directory | Contents |
|---|---|
| masters/ | Two annotated TeX masters and their PDFs |
| readers/ | Six complete single-switch TeX readers and their PDFs |
| TRANSCRIBED_PAGES/ | One French and one English TeX fragment for each transcribed page |
| DISPUTES_DECIDED.tsv | All original disputes and newly noticed places, with readings, reasons and image evidence |
| MISPRINTS_DECIDED.tsv | All 1,601 one-model reports, distinguishing new checks from carried verdicts |
| OUR_NOTES.tsv | Every inherited-note disposition, identified without reproducing restricted prose |
| ENGLISH_FIXES_PLACED.tsv | The 293 deferred English dispositions |
| CHANGES_FR.tsv; CHANGES_EN.tsv | Logical operations and exhaustive source-to-final difference records |
| CHECK_EVENTS.tsv | Check type, reviewer, date, outcome and evidence for every decided or transcribed place |
| VBIS_138.md | Restoration of the printed proof and explanation of its gap |
| OPEN_DECISIONS.md | Closed implementation choices and their reasons |
| APPARATUS_COUNTS.md | Reconciled inventories and preservation counts |
| NOTE_FOR_THE_EDITOR.md | Unsent factual list of 1,260 source-checked transcription discrepancies, with its detailed TSV and audit in records/ |
| workstreams/ | Source-offset patches, volume review records, English decisions and check events |
| records/ | Source integrity, provenance, note, page, difference, PDF and reconciliation audits; HOW_THE_RUN_WORKED.md |
| build_scripts/; scripts/ | Assembly, validation, compilation, editor-note and packaging programs |
| build_logs/ | Sanitized compiler outputs and exact build metadata |

The supplied scans and unchanged input files are not duplicated. Their paths in the records are relative to the supplied input ZIP. No earlier checkpoint ZIP is included. records/SNAPSHOT_CONTENTS.json gives byte sizes and SHA-256 values for every other member; it is included but is not self-hashed.

## Rebuilding and validating

Run from this package’s root. INPUT denotes the unpacked supplied source package; BUILD is a separate directory for transient compiler products. Python 3, Git, PyMuPDF, XeLaTeX, xdvipdfmx and the TeX packages named in the master preambles are required. The masters provide font fallbacks. A prepared TeX installation may be selected with build.py’s optional --format and --font-map arguments.

```sh
python build_scripts/finalize_records.py --source INPUT --require-complete
python build_scripts/assemble.py --source INPUT
python build_scripts/complete_diff.py --source INPUT
python build_scripts/build.py --work BUILD --passes 3 --jobs 2
python build_scripts/audit_note_prose.py --source INPUT
python build_scripts/inspect_pdfs.py
python build_scripts/reconcile.py --source INPUT
```

The supplied page fragments and review records are the authored inputs to this reproduction. Their construction scripts remain included. Visual review remains the evidence for scan readings; a successful rebuild does not substitute for that evidence.

## Attribution

Artin, M., Grothendieck, A., & Verdier, J.-L. (Eds.). (1972–1973). *Théorie des topos et cohomologie étale des schémas* (SGA 4; Lecture Notes in Mathematics 269, 270, 305). Springer-Verlag. With the collaboration of N. Bourbaki, P. Deligne and B. Saint-Donat. The individual exposés retain their author credits.

Fabrice Orgogozo's LaTeX edition, snapshot 71766d9, is the foundation of every form. His paired readings and protected editorial references remain credited to his edition. His editorial notes are not reproduced; a necessary observation is stated in new words and credited by the ending “(after a note by F. Orgogozo)”.

The source records also credit Michèle Raynaud, Michel Raynaud, Nicholas Katz, Michel Demazure and Luc Illusie. Credits for other volumes of the collection retain their original scope: Bas Edixhoven; Yves Laszlo; L. Bayle; N. Borne; O. Brinon; J. Buresi; M. Chardin; F. Ducrot; P. Graftiaux; F. Han; P. Karwasz; L. Koelblen; D. Madore; S. Morel; D. Naie; B. Osserman; J. Riou; V. Sécherre; C. Sabbah; Jacob C. Reinhold; Philippe Gille; Patrick Polo; Daniel Miller; Société mathématique de France.

Prior AI work: OpenAI Codex/GPT-5.6 Sol (English translation); Claude Opus 5.5, effort high, and GPT-6.1 Sol, reasoning effort max (the scan check of 11 November 2026); GPT-6 Astra (the first assembly on 12 November 2026). This completion run is credited to GPT-6 Astra (OpenAI, ChatGPT Pro mode). The English descends from sga-en, snapshot 4a4cbac, and the readers of 12 November 2026.

## Rights

The rights in the original work belong to its author or the author's representatives or heirs. Where we hold rights, in the AI-produced transcription, translation, corrections and typesetting, they are dedicated to the public domain under CC0 1.0. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.

