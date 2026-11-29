# SGA 4 completion: release build notes

Claude Opus 5.5 at effort high (subagent of main 329fb1e6, which runs Claude Opus 5.5 at effort max). Input, untouched:
`returns/SGA4_COMPLETION_final_20261129T1521Z_unzipped/SGA4_COMPLETION/` (the completion run by GPT-6.0 Astra (OpenAI),
ChatGPT Pro mode). Times from `date -u`.

## 15:42 UTC: start
- Build folder made: `orig/` (the two masters, byte copies; SHA-256 FR 51d07408..., EN 3253148b...; equal to their
  form-1 readers in the return), `tex/` (our masters and readers), `build/` (compiler work), `pdf/`, `scripts/`, `logs/`.

## 15:43-15:47 UTC: changes 1a and 1b (`scripts/apply_changes.py orig tex`, record `tex/CHANGES_1_APPLIED.json`)
- Found: \SGAOwnNote is the only AI-authored note macro (FR 87 uses, EN 45). \SGAPrintedNote/\SGAPrintedNoteText
  are the print's own notes (transcribed pages) and stay. One more AI note in the French only, not in a macro: the
  bracketed `\emph{[La note imprimée annonce un exercice ... (after a note by F. Orgogozo)]}` inside the print's
  footnote at IV 9.5.6 (once in the diplomatic branch, once in the corrected branch of the master); the English has no
  such inline note. The French master's exposés are in `\ifnum\SGAForm=0 <diplomatic> \else <corrected> \fi` branches;
  the English uses \SGAvar inline variants and \ifSGAdiplomatic.
- 1a, French: `\ifnum\SGAForm=0\relax \long\def\SGAOwnNote#1#2{} \long\def\SGAOwnInline#1{} \else
  \long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}} \long\def\SGAOwnInline#1{#1} \fi`, and the two
  bracketed notes wrapped in \SGAOwnInline{...}. English: `\ifSGAdiplomatic \long\def\SGAOwnNote#1#2{} \else
  (definition unchanged) \fi`. Nothing links to the note.* anchors (no \hyperlink{note.), so dropping them in form 0
  breaks no link.
- 1a, front matter: in form 0 the sentence "Les notes marquées « … » reformulent …" / "Notes marked … restate …" is
  not printed; the preface sentence about our notes is replaced in form 0 by "Nos propres notes ne figurent pas dans
  cette forme; elles sont données en notes de bas de page dans le texte corrigé avec apparat et dans le texte de
  lecture." / "Our own notes are not printed in this form; they appear as footnotes in the corrected form with
  apparatus and in the reading text."; the clause "; une note distincte précise la lacune" / ", with a separate note
  identifying the gap" (V bis p. 138) is not printed in form 0. Decision: say where the notes are rather than say
  nothing, so the diplomatic reader is not silent about them.
- 1b: "(after a note by F. Orgogozo)" -> "(d'après une note de F. Orgogozo)" 91 times in the French master (87 notes,
  2 inline, 2 front-matter sentences). English unchanged. OUR_NOTES.tsv not touched.
- 15:47 UTC: baseline build b0 of the six readers (after 1a/1b, before any overflow fix) started: `scripts/build.py`
  (own driver; xelatex -no-pdf -interaction=nonstopmode -halt-on-error -disable-write18, 3 passes, xdvipdfmx; 2 jobs).

## 15:49-16:00 UTC: overflow, measured and fixed in the build
- Before (the run's own logs, `logs/overfull_before_return_logs.txt`, coordinator's overfull_count.py, threshold 2pt):
  FR diplomatique 89, corrigé 101, lecture 94; EN diplomatic 157, corrected 159, reading 160; largest 82.96pt.
- b0 = our build of the masters after 1a/1b, no overflow fix (MiKTeX 26.5 XeTeX; `logs/overfull_b0.txt`):
  FR 11 / 20 / 17; EN 133 / 139 / 140; largest 65.31pt. Our French counts are far lower than the run's for the same
  TeX: the run's TeX installation (rebuilt formats, its HOW_THE_RUN_WORKED) evidently broke French lines worse
  (likely missing French hyphenation); the English master never set \emergencystretch (the French has 2em).
- Causes found: (1) the English master has no \emergencystretch; (2) Orgogozo's macro `\def\resp{resp.\kern.3em}`
  (both masters) gives a space no line can break at, so every "resp. word" is one unbreakable block; (3) displays
  and diagrams wider than the line; (4) paragraphs with long inline formulas.
- Fixes, build markup only (`scripts/fixes_list.py`, `scripts/fix_overflow.py stage1 tex`, record
  `tex/OVERFLOW_FIXES_APPLIED.json`; stage1/ = masters after 1a/1b):
  * global preamble block in both masters, before the note macro: `\def\resp{resp.\hskip.3em\relax}` (the same .3em
    space as fixed glue, a legal break; his definition line stays in place, overridden after it);
    `\SGAparfix` (for one listed paragraph: \tolerance=9999, \emergencystretch=3em, restored by
    \AddToHookNext{para/after} when that paragraph ends; no \hfuzz); `\usepackage{adjustbox}`; English only
    `\emergencystretch=2em` (as the French).
  * per site (`scripts/make_site_fixes.py` -> `scripts/site_fixes_<lang>.json`, from the b2 logs): overwide displays
    (\[..\], $$..$$, align* -> aligned, eqnarray* -> rcl array in display style) set in
    `\adjustbox{max width=\displaywidth}{$\displaystyle ...$}` with labels kept outside; listed paragraphs get
    `\SGAparfix` at the start of one of their plain-text lines.
- b1 (EN \emergencystretch only): EN 21 / 25 / 24. b2 (+ \resp glue, both): FR 11 / 20 / 17, EN 17 / 21 / 20.
- b3 (+ 42 per-site fixes: FR 22, EN 20): EN 1 / 1 / 1 (6.78pt, one paragraph whose anchor the generator could not
  place: it resumes after a display), FR 0 / 0 / 0. That paragraph got a hand-placed \SGAparfix (fixes_list.py,
  MANUAL). b4: 0 boxes beyond 2pt in all six builds.
- `scripts/check_text_same.py tex/OVERFLOW_FIXES_APPLIED.json`: every site fix, with the allowed markup removed
  (\SGAparfix, the adjustbox wrapper, display delimiters, align*->aligned, eqnarray*->array preamble, labels moved out
  of the box), gives the same character string as before: 0 differences.
- Decision: \resp. Changing a macro of Orgogozo's edition is changing his markup, not removing an addition: his line
  `\def\resp{resp.\kern.3em}` stays where it is; our block redefines \resp after it with the same .3em as glue. The
  printed text is the same where no line breaks there.
- Decision: the run's French overflow (89-101 boxes) did not reproduce here; our counts are of our own build, and the
  PDFs to publish are ours.

## 16:07-16:18 UTC: visual check (b4/b5), two front-matter bugs found and fixed
- Looked at (75 dpi renders in `visual/`, `visual/final/`): FR and EN credits pages (p. 2), the preface (p. 4) in
  the diplomatic forms, Exposé I p. 1 in the reading and diplomatic forms (p. 30: our note on "univers" present in the
  reading text, absent in the diplomatic, the print's footnote i in both), fitted displays FR p. 331 (V 4.10, the
  Čech groups), FR p. 745 (XVII prism diagram), FR p. 846 (XVIII 1.3.18: eqnarray as array), EN p. 328 (same V
  display), fixed paragraphs FR p. 295 (IV 13.4, loose first line, nothing in the margin) and EN p. 286 (IV 12.7),
  V p. 1 summary page (FR p. 312, EN p. 308), V bis p. 138 (FR p. 399, EN p. 397, our note on the gap in the reading
  text), the terminological index of tome 3 (FR p. 922, EN p. 914), FR p. 311 (sommaire du fascicule 2).
- Bug 1 (mine): the preface sentence I made conditional ended in `\fi` at a line end, which swallowed the space
  before the next sentence ("lecture.Les pages", "reading text.The"): fixed with `\fi{}` in both masters (b5).
- Bug 2 (the run's, in the sentence I changed): the English credits sentence used straight double quotes, printed as
  two closing quotes; set as ``...'' (b6, English only).
- Final: FR from b5, EN from b6, copied to `final/` (tex, pdf, logs; masters = form-1 readers byte for byte; master
  PDFs = copies of the form-1 PDFs, as the run did).

## 16:18-16:21 UTC: final checks (`final/`, `logs/CHECKS_final.json`, `logs/overfull_final.txt`)
- Pages: FR 1044 / 1622 / 923, EN 1112 / 1648 / 915 (diplomatic / corrected / reading); masters 1622 and 1648.
- TeX errors 0, undefined references and citations 0, rerun requests none, missing characters 0 in all eight.
- Overfull boxes beyond 2pt: 0 in all eight. All boxes: FR 2 / 2 / 5 (largest 1.67pt, 1.99pt, 1.99pt), EN 0 / 0 / 0.
- Marker in PDF text: diplomatic forms 0 (both markers); FR corrected and reading 48 "(d'après une note de F.
  Orgogozo)" and 0 English markers; EN corrected and reading 46 "(after a note by F. Orgogozo)".
- Privacy (patterns of scan_private.py, kept in a local unpublished file): 0 hits in the eight TeX, the PDF text,
  metadata and raw bytes, the whole return folder and the build files to publish (the one hit is the generic
  fallback regex in checks.py itself).
- His note wording (`nde_wording_check.py 8`): French finals: two passages, 13 and 10 words, both misprint-apparatus
  records quoting the print (FRV-18-0022 "du fibré trivial obtenu en tensorisant ..." and the XVIII 1.5.10.4 record),
  as in the coordinator's run. English finals: one 8-word run, "that S is local with closed point s" (stock phrase).
  Base for the English: the 271 sga-en SGA 4 .texfrag sources of the 12 Nov working tree (read from disk, no git),
  concatenated with every \nde/\ndetext/\acorriger removed (`scripts/strip_nde.py`); without that removal the
  sources hold the translated notes and the check is empty. Records (337 text files of the return): French: the same
  two misprint records and one formula; English: the same stock phrase.
- xdvipdfmx: duplicate-destination warnings (@Hfootnote.9, @table.6.1, @Hfootnote.2581/3518) as in the run's own
  conversion logs; not introduced here.
- Models, from records: the English SGA 4 translation threads in Codex's state_5.sqlite (read-only): GPT-5.6 Sol at
  reasoning effort ultra in 830 of the 849 threads with English/translation in the title (others: GPT-5.6 Sol high 3,
  medium 1, unset 6; GPT-5.6 Terra high 7; GPT-6 Sol ultra 1; GPT-6.1 Sol ultra 1); no GPT-6 Astra thread names
  SGA 4. The 12 Nov English port: GPT-6.1 Sol at reasoning effort high (sga4_port_20261112/METHODOLOGY.md), hand
  check by Claude Opus 5.5 at effort max (agent a185869595eea33fb, effort in its transcript).

## 16:21-16:23 UTC: release plan
- `RELEASE_PLAN.md` written: raw folders `raw/pro_returns/SGA4_COMPLETION_20261129/` in sga-fr (FR readers + master)
  and sga-en (EN readers + master, RECORDS = the return minus readers/masters, RELEASE_BUILD = this folder's notes,
  fix records, check outputs and scripts), releases `v2026-11-29-sga4` in both, README texts in both languages.
- Decision: hold NOTE_FOR_THE_EDITOR.md and its three companion records and script until the letter to Orgogozo goes.
- Decision: our scripts codex_threads*.py and private_patterns.txt are not published (local paths, personal patterns).
- Repositories read through the GitHub API only (contents, releases); no git operation on sga-fr or sga-en.

## 16:27-16:33 UTC: credit lines corrected (coordinator, 29 Nov ~16:3x UTC), rebuild b7
- Three more edits per master in `scripts/apply_changes.py` (title page, the "Travail d'IA consigné" / "Recorded AI
  work" sentence, the "La présente construction" / "This build is credited" sentence), text as the coordinator gave
  it (French written in proper UTF-8; the brief's text arrived with mangled accents). Each line matched the quoted
  form exactly; the TeX comments naming GPT-6 Astra on the transcribed pages are untouched.
- b7: all six rebuilt; `final_b5b6/` keeps the previous final set; `final/` is now b7.
- Checks on b7 (`logs/CHECKS_final.json`, `logs/overfull_final.txt`): pages unchanged (FR 1044/1622/923, EN
  1112/1648/915); errors, undefined, missing characters 0; boxes beyond 2pt 0 (largest 1.99pt); markers diplomatic 0,
  FR 48 French / 0 English, EN 46; privacy 0; nde wording check as before (FR the two misprint records, EN one 8-word
  stock phrase); every reader = master with only the switch line.
- Looked at: title page and credits pages (pp. 1-3) of the FR reading and diplomatic, EN reading and diplomatic. The
  new lines print as given; the rights statement now runs onto p. ii in all four (the credits grew).
- RELEASE_PLAN.md: section 5 model names and efforts updated, section 6 first point updated, file table re-hashed.
