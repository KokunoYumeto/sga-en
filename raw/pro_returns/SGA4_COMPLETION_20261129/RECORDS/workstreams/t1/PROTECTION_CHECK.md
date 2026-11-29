# Final read-only protection check

Checked at 2026-11-29 10:13:28 UTC against the final frozen Tome 3 patch register. Masters and workstream patch registers were not changed. The separately authorized editor-note refresh is described below. This is a source/provenance check, not a new scan-reading judgment.

## Result

No unapproved change to protected human markup was found in the requested protected-ID subset. Four IDs account for 14 patches (7 French, 7 English). Three patches change punctuation beside an unchanged reference; eleven restore original human readings altered during later processing.

| ID | Page | French patches | English patches | Finding |
|---|---:|---:|---:|---|
| DP0127 | 427 | 2 | 1 | Both French edits insert a dot after the existing hyperref command. The English edit restores surrounding parentheses and the same adjoining dot. The complete command, target, and display argument are byte-for-byte unchanged. |
| OM-SOL-0290 | 476 | 4 | 4 | Four French corrected-branch arguments are restored to e_mathcalU, matching the original corrected arms. Four English review wrappers restore mathcalU/e_mathcalU. Original source calls were independently located; no reference or citation command changes. |
| OM-SOL-0296 | 484 | 1 | 1 | French corrected text is restored to T/P. English receives the original T_/p versus T/P pair. Both readings match the original human record; no reference or citation command changes. |
| OM-SOL-0299 | 486 | 0 | 1 | The English passage restores the original globally/locally, R/r, and absent/R choices. It removes the later mathematical sharpening from running text; that qualification remains in apparatus. No reference or citation command changes. |

The original records used to confirm the restorations are `records_12nov/HUMAN_ORIGINAL_SOURCE_RECORDS.json` entries A-ORG-04-0072–0075, A-ORG-04-0082, and A-ORG-04-0083–0085. Their calls were independently found in the original snapshot source; their corrected arguments were not inferred from the later masters.

## Snapshot and coverage

The selection covered all 88 DP APPARATUS IDs, all 353 explicitly record-only OM IDs, and the further 53 OM IDs whose first-run disposition keeps editorial material. No selected patch came from the root, Tome 2, or Tome 3 workstream. The full snapshot contains 3,802 patches: 2,572 French and 1,230 English.

| Patch register | Patch records | SHA-256 |
|---|---:|---|
| `workstreams/root/patches.jsonl` | 2 | `c2cbf21fecb323aab08d01354fc3c44818f908f6c0238ca91da4414e5c373502` |
| `workstreams/t1/patches.jsonl` | 1132 | `9062b7facc65b2d546d479134428bc88844e052a72525d3dbb391c277dbb947d` |
| `workstreams/t2/patches.jsonl` | 1434 | `c19934c5f2960dd0e864b95caa8121db0b9c6ea53a93f951ca819bf5e93fee73` |
| `workstreams/t3/patches.jsonl` | 1234 | `4c2d92f9874f97f6119b022f56429da0f9930a27c9225d5d3d9e425fac65be07` |

The four register hashes remained unchanged during the final inspection. The Tome 3 hash matches its announced freeze. A supplemental check across all patch intervals, including newly inserted commands, found zero removals, retargetings, or display-argument changes to existing reference/citation/label commands outside original note macros. Existing literal `sisi` calls outside those notes also had zero changes. This does not substitute for the separate original-provenance audit of every historical AI variant wrapper.

## Concrete reference addition

One new command is added by `workstreams/t3/patches.jsonl` record 1230, **OM-SOL-0699**, tome 3 p.15: `\hyperref[VI.def6.3]{VI 6.3}`. It fills an originally blank reference only in the corrected arm of `SGAReview`; the diplomatic arm preserves the blank. The other French and English patches for this report leave their existing reference commands unchanged. The report is neither a DP APPARATUS item nor an explicitly record-only OM item. This is a new editorial reference completion, not a change to protected original markup.

## Selected patch locations

Character offsets refer to the supplied first-run master. Exact old/new snippets and patch payload hashes are in `workstreams/t1/PROTECTION_CHECK.json`.

| ID | Language | Patch register line | Character start | Character end |
|---|---|---:|---:|---:|
| DP0127 | FR | 499 | 1375486 | 1375523 |
| DP0127 | FR | 500 | 1844475 | 1844512 |
| DP0127 | EN | 501 | 912731 | 912789 |
| OM-SOL-0290 | FR | 1120 | 1965641 | 1965651 |
| OM-SOL-0290 | FR | 1121 | 1965667 | 1965677 |
| OM-SOL-0290 | FR | 1122 | 1965691 | 1965701 |
| OM-SOL-0290 | FR | 1123 | 1965721 | 1965731 |
| OM-SOL-0290 | EN | 1124 | 1033646 | 1033656 |
| OM-SOL-0290 | EN | 1125 | 1033672 | 1033682 |
| OM-SOL-0290 | EN | 1126 | 1033696 | 1033706 |
| OM-SOL-0290 | EN | 1127 | 1033725 | 1033735 |
| OM-SOL-0296 | FR | 1128 | 1984751 | 1984771 |
| OM-SOL-0296 | EN | 1129 | 1053142 | 1053162 |
| OM-SOL-0299 | EN | 1130 | 1058185 | 1058309 |

## Authorized editor-note refresh

The final builder run yields 1,260 rows, adding the verified original-source differences DP0626 and DP0638 to the earlier frozen 1,258-row list. All 898 earlier AF identifiers remain covered. N-3-542-1 is explicitly excluded: it restores an original human rigidification addition lost in the later French master and is not attributed as an error in the original transcription. The exclusion is implemented in the builder and stated in the note and audit.

## Implementation-only hash refresh

The subsequent OM-SOL-1317 repair changes only the terminal literal TeX backslash-n into an actual newline in French patch records 1205 and 1206. Reversing precisely these two string changes reconstructs the preceding whole-register SHA-256 exactly. This independently verifies that all other patches, all English bytes, the readings and the reference commands are unchanged. The source-reference audit was rerun with the same findings. The editor-note candidate set is unaffected, so its content was not regenerated.
