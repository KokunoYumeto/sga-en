# How this run worked

GPT-6 Astra (OpenAI, ChatGPT Pro mode).

## Start

Run start: 2026-11-29T08:04:00.940752+00:00 (UTC). README_ZIP.md and MANIFEST.tsv were read first. Extraction encountered a full workspace filesystem; the partial extraction was moved to an available temporary filesystem and completed without re-extracting completed files. The sources are kept separate from deliverables. No unchanged input file or scan will be returned.

## Verification standard

Every scan decision requires actual visual examination; OCR may locate a passage but does not establish a reading. Unexamined items will not be counted as verified. Compilation and reconciliation are checked separately from textual accuracy.

## First assembly and checkpoint preparation

The reviewers divided the scan comparisons by tome while the coordinating run transcribed the 53 missing pages, read the inherited notes, wrote short replacement notes, and assembled both masters. Exact source-offset patches are checked for overlap and source equality. The front matter, summaries and indexes are inserted at their original locations. The apparatus is reconstructed from the source-labelled readings, with note-only material removed. The first compilation attempt exposed missing TeX format caches in the execution environment; runtime repair is underway. Current progress: {'DP': 588, 'OM': 409, 'N-': 12}. This describes the actual work, not a claim of completion.

Checkpoint 01 was saved at the first 45-minute boundary. It contains 186 authored/documentary files (13,914,375 ZIP bytes). The archive contains no scans or unchanged source files. Its complete entry inventory is in `records/SNAPSHOT_CONTENTS.json`.

## Second checkpoint preparation

All 643 disputed entries and all 293 deferred English fixes have been reviewed. The remaining one-model reports are being completed in page order. The requested 53 transcriptions are joined by four summaries found on IX, X, XI and XIX pages. Each is a separate French and English fragment integrated in its exposé.

The note review read the inherited notes privately and made 135 source-note dispositions. All available image locations associated with those notes were inspected; 44 unique source-note entries have no supplied image. Those cases are explicitly recorded as checks against the supplied mathematical text, not scan comparisons. Original note wording is excluded from all deliverables, including the change ledgers. The source before-fields use hashes wherever restricted material would otherwise be reproduced.

The exact-difference audit reconstructs each assembled master from the supplied original and the recorded replacements, then compares the full-file SHA-256. A separate preservation audit checks all 1,261 original paired records, the 41 different transmitted records and the 1,171 English paired records. Reviewers also distinguish those human pairs from later AI variants; a variant identifier alone is not evidence of human provenance.

The TeX runtime needed a private format, font discovery and a complete font map. Successful preliminary English builds have no missing glyphs. A citation key introduced in the restored English proof was corrected to the existing bibliography key. The new variant macro now selects its definition once in the preamble, which resolves conditional expansion inside diagrams. Final builds, reference checks, page inspection and reconciliation continue after this checkpoint.

For a future run, record the provenance class of every inherited variant before scan review and validate diagram-safe expansion on the first integrated examples. These two steps would reduce repeated integration work without changing the visual-check standard.

Checkpoint 02 was packaged at 09:34:12 UTC and saved durably. It contains 302 current deliverable/documentary files, 47,979,938 ZIP bytes; SHA-256 13e01710f6be67275d1b5fe644ea5a3148dd1edd4cb036abb60ae2f4d50986aa. It contains no earlier ZIP. Work continues from the recorded unfinished counts.


## Completion

Final validation recorded at 2026-11-29T10:19:41.004177+00:00 (UTC).

All 643 disputed places and 1202 requested one-model reports have scan-backed dispositions; 399 other reports retain their earlier verdict. All 293 deferred English fixes are resolved. The final register also contains 70 newly noticed places, 385 note dispositions, 57 page transcriptions and 3051 check events. There are no missing required identifiers or check events.

The original-source provenance review corrected cases where later AI variant wrappers had been mistaken for human editorial material. Genuine paired readings, original references and plain original editorial additions were preserved; unprotected printed/corrected alternatives were made explicit. The editor note separately compares source readings against snapshot 71766d9 and does not attribute later transmission errors or printed misprints to Orgogozo.

The source-offset assembly applies 2572 French and 1230 English scan patches. The exhaustive source-to-final audit contains 2521 French and 1743 English hunks and reconstructs both final masters exactly. Restricted before-text is represented by hashes rather than reproduced.

All six reader forms compiled with three XeLaTeX passes and PDF conversion. The two master PDFs use the byte-identical form-1 source builds. Every final build matches the delivered source hash, with no undefined references or citations and no missing glyphs. Geometric inspection covers all eight PDF files; selected output pages were inspected visually. The final reconciliation records 72 passing checks and no failures.

Visual PDF inspection identified two English overflows: the long VI 1.28 formula and apparatus links after the XVII p. 278 diagram. The formula was displayed with its readings intact, and all six link targets were moved below the diagram. The long VI running head was abbreviated while its complete heading and contents title remained. Credit-paragraph spacing was adjusted to prevent an isolated URL page.

A separate reviewer checked the restored V bis pp. 137–138 passage and its new mathematical note. The check verified the finite indexing category, the common product map, the Cartesian equalizer squares, their finite intersection, and the use of Proposition 3.3.1(e). Its scope and argument are recorded in records/VBIS_INDEPENDENT_CHECK.md and as a targeted-proof-check event. It is not a claim to re-prove the exposé.

The final unsent editor note has 1260 source-checked discrepancy rows. It distinguishes prior agreed scan findings, current transcription decisions and original printed-reading records; it excludes deliberate editorial changes and intentionally untranscribed pages.

The packaging step includes all current authored deliverables, records, scripts and sanitized logs. Supplied scans, unchanged input files, transient compiler products and earlier checkpoint ZIPs are excluded. The initial failed font diagnostic is retained in build_logs/initial_font_diagnostic.txt; the final build records document the repaired runtime. The package manifest does not attempt to hash itself.

For a future run, classify original human pairs and plain editorial additions before deciding later variant wrappers; build and inspect one long diagram and one long formula in each form early; use a linear-time edit assembler for multi-million-character masters; and keep literal scan transcription separate from the mathematical decision. Those changes would reduce integration revisions while retaining the same visual and mathematical evidence standard.


## Third checkpoint and final packaging

The third 45-minute checkpoint boundary fell at 10:19:12 UTC. Packaging followed completion of the final audits and began at 10:20:33 UTC; durable saving was confirmed at 10:21:49 UTC. SGA4_COMPLETION_checkpoint_03.zip contains 353 authored/documentary files, 60,933,875 bytes, SHA-256 d91e8cac817a610edda90bf585c427388a7cd54c10e2bb635f658c1e6c8f217c. Its manifest, CRCs, all reader/master files, absence of unchanged inputs, and 72 passing reconciliation checks were verified before saving. The final archive preserves this complete validated work and adds this closing checkpoint record; no previous ZIP is nested.
