# Decisions made during this run

GPT-6 Astra (OpenAI, ChatGPT Pro mode).

This register records implementation interpretations, not unverified readings.

## RUN-001: extraction recovery

The workspace filesystem was full. The incomplete extraction was moved to an available filesystem and only missing or truncated members were extracted. This preserves the instruction to unpack once while recovering from the environmental failure.

## RUN-002 — editorial protection and provenance

The protected 88 APPARATUS items keep the editor's references and reading pairs. A prior-run FRV/EN-V identifier alone does not identify an Orgogozo intervention: the stored source provenance distinguishes his ORG pairs from later AI or frozen-state variants. Scan errors in the latter can be repaired without retargeting the editor's original reference. A correction proposed in a record-only report is recorded in the apparatus without changing the human material.

## RUN-003 — composite page references

A few dispute descriptions mention several printed pages although their assigned image covers only one of them. The decision records name each image actually examined and distinguish a correction at that image from propagation of an identical term or notation into an adjacent source context. No absent page is claimed as visually inspected. The available context images are used where supplied.

## RUN-004 — notes, pairs, and removed wording

The restriction on reproducing editorial notes applies to their French and English text in the body, apparatus, change ledgers and scripts. Source notes are identified by hashes, never by quotations. Paired readings remain attributed records after embedded note arguments are removed. A variant entirely within an excluded note disappears as note material. The explicit instruction for V bis p. 138 governs both the body and any inherited apparatus that would otherwise reproduce the substituted proof.

## RUN-005 — evidence for new notes

The new notes state only a necessary mathematical point or a limitation established by the supplied text. They do not adopt later theorems merely cited in an inherited note. A source page not supplied as an image is not declared visually checked; its note is checked against the supplied mathematical source and the precise check method is recorded. Targeted verification is not described as a re-proof of SGA 4.

## RUN-006 — transcribed page conventions

All textual content and printed locators of the requested pages are preserved. Publisher logos are not newly drawn. English index entries retain the French order so that the original structure and every locator can be compared. Printed folios in contents and indexes continue to refer to the original volumes, not to the pagination of the newly typeset PDF. The missing summaries found on IX, X, XI and XIX pages are restored by the same method.

## RUN-007 — checkpoint status

The intermediate archive is a complete snapshot of authored deliverables and documentation so far. Progress inventories in an intermediate archive are work records, not undecided items in a final edition. The final reconciliation must account for every required id before publication status is asserted.

## RUN-008 — complete difference certificate

The logical editorial ledger is supplemented by an exhaustive source-to-final difference ledger. Every hunk has original and final character offsets, a source identifier and both hashes. A hunk intersecting a removed note, the old documentary apparatus, the excluded substitute proof or private source metadata has a hash-only before-field. Applying all after-fields to the supplied original master reconstructs the final master exactly. Runtime font fallbacks, removal of obsolete definitions, and form-selector support are included in this audit; they do not authorize changes of mathematical notation.

## RUN-009 — blank references at VIII p. 376

The two reference slots are blank in the printed proof. The inherited paired additions are retained exactly and remain credited to the Orgogozo edition. A short original note identifies the blanks without guessing a theorem number. The protected editorial indications are not treated as uncompleted work of this run.

## RUN-010 — expandable variant selection in diagrams

The form switch selects the definition of the new variant macro once in the preamble. Individual occurrences then expand directly to their selected reading, including inside diagram alignments. This avoids inserting conditional-control tokens into mathematical layout while keeping the six readers generated solely by the documented language-specific switch.

## RUN-011 — observed PDF overflow

The English VI 1.28 formula is set as a display with both readings unchanged. Six inherited apparatus links following the wide XVII p. 278 diagram are placed below it; all six targets and the diagram remain unchanged. The long English VI running head is abbreviated while its full title remains in the chapter heading and contents. These repairs address clipping observed in the compiled PDF and introduce no mathematical change.

The spacing between credit paragraphs is reduced locally so that the full credits, rights statement and links remain together instead of leaving a URL alone on the next page. The inherited current-build date is updated to 29 November 2026; the separate first-run and translation-release dates remain 12 November 2026.

## RUN-012 — literal newline encoding

The French compilation exposed an intended line break encoded as an undefined TeX control sequence in the two OM-SOL-1317 patch replacements. Both replacements and their generator now contain an actual newline. The printed and corrected words, source offsets, references and English patches are unchanged. The final French builds are rerun from the repaired source.
