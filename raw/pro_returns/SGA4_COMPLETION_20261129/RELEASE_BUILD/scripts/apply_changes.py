r"""Build-level changes 1a and 1b to the two SGA 4 completion masters (29 Nov 2026; Claude Opus 5.5 at effort high).
1a: our own notes (\SGAOwnNote, and the one inline bracketed note of the French, wrapped in \SGAOwnInline) print
    nothing in the diplomatic form; the front-matter sentences about our notes are given a form-0 version.
1b: the French marker "(after a note by F. Orgogozo)" -> "(d'après une note de F. Orgogozo)" everywhere in the French
    master. Every replacement is exact and its number of occurrences is asserted.
usage: apply_changes.py ORIG_DIR OUT_DIR   (reads the two masters from ORIG_DIR, writes them to OUT_DIR)"""
import sys, json, hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ORIG, OUT = Path(sys.argv[1]), Path(sys.argv[2])

FR = [
 # 1a: the macro (one definition), and the new wrapper for the inline bracketed note
 (r"\long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}}",
  "% Our own notes (AI-authored) are not printed in the diplomatic form (release build, 29 Nov 2026).\n"
  r"\ifnum\SGAForm=0\relax" "\n"
  r"\long\def\SGAOwnNote#1#2{}" "\n"
  r"\long\def\SGAOwnInline#1{}" "\n"
  r"\else" "\n"
  r"\long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}}" "\n"
  r"\long\def\SGAOwnInline#1{#1}" "\n"
  r"\fi", 1),
 (r"exercice\emph{[La note imprimée annonce un exercice sans en donner le numéro; aucun renvoi déterminé ne peut être rétabli à partir de cette indication. (after a note by F. Orgogozo)]}.}",
  r"exercice\SGAOwnInline{\emph{[La note imprimée annonce un exercice sans en donner le numéro; aucun renvoi déterminé ne peut être rétabli à partir de cette indication. (after a note by F. Orgogozo)]}}.}", 2),
 # 1a: front matter
 (r"Ses notes éditoriales ne sont pas reproduites. Les notes marquées « (after a note by F. Orgogozo) » reformulent ses observations dans nos propres termes.\par\medskip",
  r"Ses notes éditoriales ne sont pas reproduites.\ifnum\SGAForm=0\relax\else{} Les notes marquées « (after a note by F. Orgogozo) » reformulent ses observations dans nos propres termes.\fi\par\medskip", 1),
 (r"Nos propres notes, y compris dans le texte de lecture, sont des notes de bas de page; celles qui reprennent une observation de cet éditeur portent la mention « (after a note by F. Orgogozo) ».",
  r"\ifnum\SGAForm=0\relax Nos propres notes ne figurent pas dans cette forme; elles sont données en notes de bas de page dans le texte corrigé avec apparat et dans le texte de lecture.\else Nos propres notes, y compris dans le texte de lecture, sont des notes de bas de page; celles qui reprennent une observation de cet éditeur portent la mention « (after a note by F. Orgogozo) ».\fi{}", 1),
 (r"reproduit la démonstration imprimée dans les trois formes; une note distincte précise la lacune.",
  r"reproduit la démonstration imprimée dans les trois formes\ifnum\SGAForm=0\relax\else; une note distincte précise la lacune\fi.", 1),
 # 1b: the marker in French, everywhere (87 notes + 2 inline + 2 front matter)
 ("(after a note by F. Orgogozo)", "(d'après une note de F. Orgogozo)", 91),
 # credits (coordinator, 29 Nov ~16:3x UTC): models and efforts as the records give them
 (r"\vfill GPT-6 Astra (OpenAI, ChatGPT Pro mode)\par 29 novembre 2026",
  r"\vfill GPT-6.0 Astra (OpenAI), mode Pro de ChatGPT\par Construction pour la publication : Claude Opus 5.5 (Anthropic), effort high\par 29 novembre 2026", 1),
 (r"Travail d'IA consigné : OpenAI Codex (GPT-5.6 Sol, traduction ; GPT-6 Astra, corrections et assemblage), Claude Opus 5.5 (Anthropic), GPT-6.1 Sol (OpenAI API). Le contrôle des scans du 11 novembre 2026 a été effectué par Claude Opus 5.5, effort high, et GPT-6.1 Sol, reasoning effort max. Le premier assemblage est dû à GPT-6 Astra, le 12 novembre 2026; la présente vérification est due à GPT-6 Astra (OpenAI, ChatGPT Pro mode), le 29 novembre 2026.",
  r"Travail d'IA consigné : la traduction anglaise, les retouches de la transcription et la première couche corrigée du français par OpenAI Codex, surtout GPT-5.6 Sol (effort de raisonnement max avec ultra activé) ; le contrôle des scans du 11 novembre 2026 par Claude Opus 5.5 (Anthropic, effort high) et GPT-6.1 Sol (API d'OpenAI, effort de raisonnement max) ; le report de ses corrections dans l'anglais, le 12 novembre 2026, par GPT-6.1 Sol (API d'OpenAI, effort de raisonnement high), revu par Claude Opus 5.5 (effort max) ; les premiers livres de lecture, le 12 novembre 2026, et la présente vérification, le 29 novembre 2026, par GPT-6.0 Astra (OpenAI), mode Pro de ChatGPT.", 1),
 (r"La présente construction est due à GPT-6 Astra (OpenAI, ChatGPT Pro mode), le 29 novembre 2026.",
  r"Ces livres ont été recompilés pour la publication par Claude Opus 5.5 (Anthropic, effort high), qui a ramené dans la page, par le seul balisage, les lignes et les formules qui dépassaient la marge et a retiré nos notes de la forme diplomatique ; contrôle par Claude Opus 5.5 (effort max), le 29 novembre 2026.", 1),
]
EN = [
 (r"\long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}}",
  "% Our own notes (AI-authored) are not printed in the diplomatic form (release build, 29 Nov 2026).\n"
  r"\ifSGAdiplomatic" "\n"
  r"\long\def\SGAOwnNote#1#2{}" "\n"
  r"\else" "\n"
  r"\long\def\SGAOwnNote#1#2{\footnote{\hypertarget{note.#1}{}#2}}" "\n"
  r"\fi", 1),
 (r"His editorial notes are not reproduced. Notes marked " '"' r"(after a note by F. Orgogozo)" '"' r" restate his observations in our own words.\par\medskip",
  r"His editorial notes are not reproduced.\ifSGAdiplomatic\else{} Notes marked ``(after a note by F. Orgogozo)'' restate his observations in our own words.\fi\par\medskip", 1),
 (r"Our own notes appear as footnotes, including in the reading text; those based on his observations end with ``(after a note by F. Orgogozo)''.",
  r"\ifSGAdiplomatic Our own notes are not printed in this form; they appear as footnotes in the corrected form with apparatus and in the reading text.\else Our own notes appear as footnotes, including in the reading text; those based on his observations end with ``(after a note by F. Orgogozo)''.\fi{}", 1),
 (r"V bis, p. 138 reproduces the printed argument in every form, with a separate note identifying the gap.",
  r"V bis, p. 138 reproduces the printed argument in every form\ifSGAdiplomatic\else, with a separate note identifying the gap\fi.", 1),
 # credits (coordinator, 29 Nov ~16:3x UTC): models and efforts as the records give them
 (r"Build by GPT-6 Astra (OpenAI, ChatGPT Pro mode)\par",
  r"Completion by GPT-6.0 Astra (OpenAI), ChatGPT Pro mode\par Release build by Claude Opus 5.5 (Anthropic) at effort high\par", 1),
 (r"Recorded AI work includes OpenAI Codex (GPT-5.6 Sol: translation; GPT-6 Astra: corrections and assembly), Claude Opus 5.5 (Anthropic), and GPT-6.1 Sol (OpenAI API). Claude Opus 5.5, effort high, and GPT-6.1 Sol, reasoning effort max, performed the scan check of 11 November 2026. GPT-6 Astra assembled the first readers on 12 November 2026; GPT-6 Astra (OpenAI, ChatGPT Pro mode) performed the present verification on 29 November 2026.",
  r"Recorded AI work: the English translation, the source-keeping edits and the first corrected layer of the French by OpenAI Codex, mostly GPT-5.6 Sol at reasoning effort max with ultra enabled; the scan check of 11 November 2026 by Claude Opus 5.5 (Anthropic) at effort high and GPT-6.1 Sol (OpenAI API) at reasoning effort max; the port of its corrections to the English, 12 November 2026, by GPT-6.1 Sol (OpenAI API) at reasoning effort high, reviewed by Claude Opus 5.5 at effort max; the first readers, 12 November 2026, and the present verification, 29 November 2026, by GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.", 1),
 (r"This build is credited to GPT-6 Astra (OpenAI, ChatGPT Pro mode), 29 November 2026.",
  r"These readers were rebuilt for release by Claude Opus 5.5 (Anthropic) at effort high, which brought the lines and formulas that ran into the margin back into the page, in the markup only, and left our notes out of the diplomatic form; checked by Claude Opus 5.5 at effort max, 29 November 2026.", 1),
]
log = {}
for name, edits in (('SGA4_FR_master_annote.tex', FR), ('SGA4_EN_annotated_master.tex', EN)):
    b = (ORIG / name).read_bytes()
    t = b.decode('utf-8')
    rec = []
    for old, new, n in edits:
        c = t.count(old)
        if c != n:
            raise SystemExit(f'{name}: expected {n} occurrences, found {c}: {old[:80]}')
        t = t.replace(old, new)
        rec.append({'old': old, 'new': new, 'count': n})
    nb = t.encode('utf-8')
    (OUT / name).write_bytes(nb)
    log[name] = {'sha256_in': hashlib.sha256(b).hexdigest(), 'sha256_out': hashlib.sha256(nb).hexdigest(), 'edits': rec}
    print(name, 'ok', len(rec), 'edits')
(OUT / 'CHANGES_1_APPLIED.json').write_bytes(json.dumps(log, ensure_ascii=False, indent=1).encode('utf-8'))
