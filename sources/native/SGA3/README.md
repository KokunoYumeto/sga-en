# SGA 3 — English editable sources

This English edition follows the 1970 printing of *Schémas en groupes*, Lecture Notes in Mathematics 151–153, alone. It was first translated in 2026 from the French re-edition edited by Philippe Gille and Patrick Polo (SMF, 2011; 2009 drafts for Volume II), then brought to the 1970 text in October–November 2026. The script pass of 26 November began the removal of everything derived from that re-edition; the collation runs of 27 and 28 November completed the removal and restoration against the supplied 1970 scans. Later notes, Additions, corrections and editorial structures are excluded. Printed 1970 misprints are retained without later annotations.

Translation: OpenAI Codex (GPT-5.6 Sol, reasoning effort ultra) and Claude Opus 5.5 (effort max). Script pass of 26 November 2026: Claude Opus 5.5 (effort high). Collation runs of 27 and 28 November 2026: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The collation records are textual evidence, not independent certification of mathematical proofs.

## Build

The main document is [SGA3_English_Full_Volume_Native_Cumulative.tex](SGA3_English_current_buildable_source_20260823/source/SGA3_English_Full_Volume_Native_Cumulative.tex). From its containing directory, run `pdflatex -interaction=nonstopmode -halt-on-error SGA3_English_Full_Volume_Native_Cumulative.tex` repeatedly until the auxiliary files settle. A portable driver is provided as `scripts/build_reader.py` at the root of the delivered audit package. It preserves the existing pdfLaTeX build and reports convergence.

The reader includes Exposés I–XXVI, the original editorial notice and Introduction, the three indexes of notation and the terminological index. The original index order and references are retained. The table of contents and hyperlinks provide navigation in this English pagination.

[Sources and attribution](SOURCES.md) · [Rights](RIGHTS_NOTICE.md). The audit package documents the absent LNM 153 page 255 and a clipped symbol on page 268; neither is claimed as a successfully read scan passage.
