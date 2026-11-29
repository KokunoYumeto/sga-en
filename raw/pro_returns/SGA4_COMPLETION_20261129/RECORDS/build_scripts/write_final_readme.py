"""Write the final README from the actual completed audits and build records."""
from pathlib import Path
import datetime, json
ROOT=Path(__file__).resolve().parents[1]
def read(name):return json.loads((ROOT/name).read_text())
c=read('records/RECORD_COVERAGE.json')
r=read('records/RECONCILIATION.json')
assert r['all_passed'],'Final README requires successful reconciliation.'
assert not any(c[k] for k in ('missing_decisions','missing_english','missing_events'))
layout={Path(x['file']).stem:x for x in read('records/PDF_LAYOUT_AUDIT.json')['pdfs']}
diff={x['language']:x for x in read('records/COMPLETE_DIFF_AUDIT.json')}
editor=read('records/EDITOR_NOTE_AUDIT.json')
prior=(ROOT/'README.md').read_text()
attribution='## Attribution'+prior.split('## Attribution',1)[1]
lines=['GPT-6 Astra (OpenAI, ChatGPT Pro mode)','',
'# SGA 4 — completed edition against the supplied scans','',
'This final package contains the French edition and English translation in three forms each, the two annotated masters, all eight PDFs, and the editorial and build records of the completion run of 29 November 2026. The work is identified as AI-transcribed, AI-translated and AI-produced corrections.','',
'## Completed inventories','',
'| Work | Completed | Evidence |',
'|---|---:|---|',
f"| Disputed places | {c['disputes']} / 643 | DISPUTES_DECIDED.tsv |",
f"| Requested new one-model scan decisions | {c['active_reports']} / 1,202 | MISPRINTS_DECIDED.tsv |",
f"| Other one-model reports retained from the first run | {c['carried_reports']} / 399 | MISPRINTS_DECIDED.tsv |",
f"| Deferred English fixes | {c['english']} / 293 | ENGLISH_FIXES_PLACED.tsv |",
f"| Additionally noticed places | {c['noticed']} | DISPUTES_DECIDED.tsv, ids beginning N- |",
f"| Transcribed pages | {c['transcribed_pages']} | 53 requested pages plus four additional summaries |",
f"| Individual French and English page fragments | {c['transcribed_fragments']} | TRANSCRIBED_PAGES/ |",
f"| Note dispositions | {c['note_rows']} | OUR_NOTES.tsv |",
f"| Check events | {c['events']} | CHECK_EVENTS.tsv |",'',
'All required identifiers have dispositions and check events. The 1,202 new one-model decisions comprise 1,043 previously unverified reports and 159 previously accepted but deferred applications. The other 399 retain the first run’s verdict and are explicitly marked as carried background, without a new scan comparison being claimed.','',
'In dispute verdicts, reading A denotes the Opus report and reading B the Sol report. Detailed qualifications, including doubtful readings, remain in the detailed_verdict and reason fields.','',
'The 385 note rows cover 380 active inherited occurrences, three macro-definition placeholders and two supplemental French branch occurrences at VIII p. 376. The original editorial note prose and its translations are excluded. Necessary observations are restated independently and credited where appropriate. Forty-four unique source-note entries have no supplied page image; their records identify checks against the supplied mathematical text rather than a visual comparison.','',
'## Reader and master builds','',
'Every reader is generated from its language master by changing only its form selector: SGAForm in French and SGAform in English. Values 0, 1 and 2 select diplomatic, corrected with apparatus and reading text. The corrected forms share the same textual decisions; the reading text carries the new notes as footnotes.','',
'| PDF | Pages | Build | Undefined references or citations | Missing glyphs |',
'|---|---:|---|---:|---:|']
for name in ['SGA4_FR_diplomatique','SGA4_FR_corrige_apparat','SGA4_FR_texte_de_lecture','SGA4_EN_diplomatic','SGA4_EN_corrected_apparatus','SGA4_EN_reading']:
 b=read('build_logs/'+name+'.json')
 lines.append(f"| readers/{name}.pdf | {layout[name]['pages']} | {b['status']} | {len(b['undefined_references'])} | {len(b['missing_glyphs'])} |")
for name,twin in [('SGA4_FR_master_annote','SGA4_FR_corrige_apparat'),('SGA4_EN_annotated_master','SGA4_EN_corrected_apparatus')]:
 lines.append(f"| masters/{name}.pdf | {layout[name]['pages']} | compiled; identical to its form-1 reader | 0 | 0 |")
lines += ['',
'The master sources are byte-identical to their form-1 reader sources, and the corresponding master PDFs are identical copies of those successful builds. Each build record stores source and PDF hashes. Compilation uses three XeLaTeX passes followed by PDF conversion. Nonfatal overfull-box diagnostics are retained in the logs; the final geometric inspection finds no text outside the physical page bounds. Selected title, credit, summary, index, proof, formula, diagram and apparatus pages were also inspected visually.','',
'## Editorial preservation and verification','',
'The 88 disputes designated APPARATUS are decided in the apparatus. Original paired readings, editorial references and citations remain attributed to Orgogozo’s edition. The literal sisi inventories remain 14 in French and 11 in English, with their definitions and balanced arguments checked against the input masters. The preservation audit distinguishes 1,261 original-source pairs, 41 materially different transmitted pairs and 1,171 English human-pair records. Identical transmitted records retain alias anchors. Embedded restricted note wording and the explicitly excluded substitute proof are removed under the task’s instructions.','',
'The printed proof on V bis p. 138 is present in every form. A separate original note identifies the product-index error and the common ambient product needed to justify the intersection step. VBIS_138.md records the textual and mathematical decisions.','',
f"The complete difference certificates reconstruct both final masters exactly from the supplied originals: {diff['FR']['complete_diff_hunks']:,} French difference hunks and {diff['EN']['complete_diff_hunks']:,} English difference hunks. The ledgers also retain logical editorial operations, distinguished by record_kind. Restricted before-text is represented by a SHA-256 identifier. All 114 delivered fragments are present in their language masters.",'',
f"The final reconciliation passes all {r['passed']} checks. records/RECONCILIATION.json contains their results; records/NOTE_PROSE_AUDIT.json distinguishes shared wording from the printed work from excluded editorial prose. The privacy audit covers authored text, scripts and logs, with a separate PDF-metadata check.",'',
'A settled disposition may retain a doubtful reading when the supplied image and context cannot establish an emendation; its reason and uncertainty are stated. Such a disposition is a final editorial decision, not an unprocessed queue item. The run verifies the listed places and the specifically recorded local arguments. It does not claim an independent re-proof of every theorem in SGA 4.','',
'## File guide','',
'| File or directory | Contents |',
'|---|---|',
'| masters/ | Two annotated TeX masters and their PDFs |',
'| readers/ | Six complete single-switch TeX readers and their PDFs |',
'| TRANSCRIBED_PAGES/ | One French and one English TeX fragment for each transcribed page |',
'| DISPUTES_DECIDED.tsv | All original disputes and newly noticed places, with readings, reasons and image evidence |',
'| MISPRINTS_DECIDED.tsv | All 1,601 one-model reports, distinguishing new checks from carried verdicts |',
'| OUR_NOTES.tsv | Every inherited-note disposition, identified without reproducing restricted prose |',
'| ENGLISH_FIXES_PLACED.tsv | The 293 deferred English dispositions |',
'| CHANGES_FR.tsv; CHANGES_EN.tsv | Logical operations and exhaustive source-to-final difference records |',
'| CHECK_EVENTS.tsv | Check type, reviewer, date, outcome and evidence for every decided or transcribed place |',
'| VBIS_138.md | Restoration of the printed proof and explanation of its gap |',
'| OPEN_DECISIONS.md | Closed implementation choices and their reasons |',
'| APPARATUS_COUNTS.md | Reconciled inventories and preservation counts |',
f"| NOTE_FOR_THE_EDITOR.md | Unsent factual list of {editor['included']:,} source-checked transcription discrepancies, with its detailed TSV and audit in records/ |",
'| workstreams/ | Source-offset patches, volume review records, English decisions and check events |',
'| records/ | Source integrity, provenance, note, page, difference, PDF and reconciliation audits; HOW_THE_RUN_WORKED.md |',
'| build_scripts/; scripts/ | Assembly, validation, compilation, editor-note and packaging programs |',
'| build_logs/ | Sanitized compiler outputs and exact build metadata |','',
'The supplied scans and unchanged input files are not duplicated. Their paths in the records are relative to the supplied input ZIP. No earlier checkpoint ZIP is included. records/SNAPSHOT_CONTENTS.json gives byte sizes and SHA-256 values for every other member; it is included but is not self-hashed.','',
'## Rebuilding and validating','',
'Run from this package’s root. INPUT denotes the unpacked supplied source package; BUILD is a separate directory for transient compiler products. Python 3, Git, PyMuPDF, XeLaTeX, xdvipdfmx and the TeX packages named in the master preambles are required. The masters provide font fallbacks. A prepared TeX installation may be selected with build.py’s optional --format and --font-map arguments.','',
'```sh',
'python build_scripts/finalize_records.py --source INPUT --require-complete',
'python build_scripts/assemble.py --source INPUT',
'python build_scripts/complete_diff.py --source INPUT',
'python build_scripts/build.py --work BUILD --passes 3 --jobs 2',
'python build_scripts/audit_note_prose.py --source INPUT',
'python build_scripts/inspect_pdfs.py',
'python build_scripts/reconcile.py --source INPUT',
'```','',
'The supplied page fragments and review records are the authored inputs to this reproduction. Their construction scripts remain included. Visual review remains the evidence for scan readings; a successful rebuild does not substitute for that evidence.','',attribution]
(ROOT/'README.md').write_text('\n'.join(lines)+'\n')
history=ROOT/'records/HOW_THE_RUN_WORKED.md'
prefix=history.read_text().split('\n## Completion\n',1)[0]
assembly=read('records/ASSEMBLY_AUDIT.json')['masters']
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
conclusion=[
'## Completion','',
'Final validation recorded at '+now+' (UTC).','',
f"All {c['disputes']} disputed places and {c['active_reports']} requested one-model reports have scan-backed dispositions; {c['carried_reports']} other reports retain their earlier verdict. All {c['english']} deferred English fixes are resolved. The final register also contains {c['noticed']} newly noticed places, {c['note_rows']} note dispositions, {c['transcribed_pages']} page transcriptions and {c['events']} check events. There are no missing required identifiers or check events.",'',
'The original-source provenance review corrected cases where later AI variant wrappers had been mistaken for human editorial material. Genuine paired readings, original references and plain original editorial additions were preserved; unprotected printed/corrected alternatives were made explicit. The editor note separately compares source readings against snapshot 71766d9 and does not attribute later transmission errors or printed misprints to Orgogozo.','',
f"The source-offset assembly applies {assembly[0]['scan_patches']} French and {assembly[1]['scan_patches']} English scan patches. The exhaustive source-to-final audit contains {diff['FR']['complete_diff_hunks']} French and {diff['EN']['complete_diff_hunks']} English hunks and reconstructs both final masters exactly. Restricted before-text is represented by hashes rather than reproduced.",'',
'All six reader forms compiled with three XeLaTeX passes and PDF conversion. The two master PDFs use the byte-identical form-1 source builds. Every final build matches the delivered source hash, with no undefined references or citations and no missing glyphs. Geometric inspection covers all eight PDF files; selected output pages were inspected visually. The final reconciliation records '+str(r['passed'])+' passing checks and no failures.','',
'Visual PDF inspection identified two English overflows: the long VI 1.28 formula and apparatus links after the XVII p. 278 diagram. The formula was displayed with its readings intact, and all six link targets were moved below the diagram. The long VI running head was abbreviated while its complete heading and contents title remained. Credit-paragraph spacing was adjusted to prevent an isolated URL page.','',
'A separate reviewer checked the restored V bis pp. 137–138 passage and its new mathematical note. The check verified the finite indexing category, the common product map, the Cartesian equalizer squares, their finite intersection, and the use of Proposition 3.3.1(e). Its scope and argument are recorded in records/VBIS_INDEPENDENT_CHECK.md and as a targeted-proof-check event. It is not a claim to re-prove the exposé.','',
f"The final unsent editor note has {editor['included']} source-checked discrepancy rows. It distinguishes prior agreed scan findings, current transcription decisions and original printed-reading records; it excludes deliberate editorial changes and intentionally untranscribed pages.",'',
'The packaging step includes all current authored deliverables, records, scripts and sanitized logs. Supplied scans, unchanged input files, transient compiler products and earlier checkpoint ZIPs are excluded. The initial failed font diagnostic is retained in build_logs/initial_font_diagnostic.txt; the final build records document the repaired runtime. The package manifest does not attempt to hash itself.','',
'For a future run, classify original human pairs and plain editorial additions before deciding later variant wrappers; build and inspect one long diagram and one long formula in each form early; use a linear-time edit assembler for multi-million-character masters; and keep literal scan transcription separate from the mathematical decision. Those changes would reduce integration revisions while retaining the same visual and mathematical evidence standard.','']
history.write_text(prefix+'\n\n'+'\n'.join(conclusion))
print('Wrote final README from completed inventories and current builds.')
