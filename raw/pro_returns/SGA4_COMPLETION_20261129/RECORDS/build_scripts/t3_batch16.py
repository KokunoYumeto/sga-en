from t3_scan_records import *
# Additional short summary, transcribed from the already viewed page 588.
fr=r'''\noindent\emph{Sommaire.}
\begin{enumerate}
\item Pureté pour l'anneau $k[[x_{1},\ldots,x_{n}]]$.
\item Le cas d'un anneau strictement local.
\item Pureté.
\item Acyclicité locale d'un morphisme régulier.
\item Théorème de finitude.
\item Dimension cohomologique des morphismes affines.
\item Morphismes affines -- fin de la démonstration.
\end{enumerate}

'''
en=r'''\noindent\emph{Contents.}
\begin{enumerate}
\item Purity for the ring $k[[x_{1},\ldots,x_{n}]]$.
\item The case of a strictly local ring.
\item Purity.
\item Local acyclicity of a regular morphism.
\item Finiteness theorem.
\item Cohomological dimension of affine morphisms.
\item Affine morphisms -- completion of the proof.
\end{enumerate}

'''
for l,n,old,frag in [('FR',2,r'Dans\SGApageno{3}{588}',fr),('EN',1,r'In\SGApage{3}{XIX}{588}',en)]:
 patch('DP0628',l,588,old,frag+old,n)
 (OUT/f'XIX_588_summary_{l}.tex').write_text(frag)
# Correct a trace transcription without altering its already correct editorial branch.
patch('DP0624','FR',582,r'\varphi ! \ZZ/n',r'\varphi_{!} \ZZ/n',1)
decide('DP0635','transcription-correction',r'\mu_n with oblique handwritten descender','𝛍_n','The scan shows the handwritten coefficient mu, not a slash followed by Latin u. The corrected French branch and English already recognize this; repair only the faulty trace transcription.',False,'English is already correct.')
patch('DP0635','FR',605,r'/u_{n}','𝛍_{n}',1)
for id,pr in [('OM-SOL-1327',"H^{p+q}(U',mu_n)"),('OM-SOL-1328',"H^q(U',mu_n)"),('OM-SOL-1329',"H^{N+1}(U',mu_n)")]:
 decide(id,'protected-existing-correction',pr,'Corresponding cohomology of the completed open U hat','The scan consistently uses U prime in these three displays. The corrected branch identifies it with the previously defined completed open; preserve that existing correction.',apparatus=True)
decide('DP0636','correct-print-misprint','ou','où','An enlarged crop confirms no accent above u. The relative clause defining the completed algebra requires où.',True,'English where already conveys the correct sense.')
patch('DP0636','FR',606,r', ou $\hat{B}=',r', \SGAReview{DP0636}{ou}{où} $\hat{B}=',2)
decide('DP0637','transcription-correction',r'(R^{2c}i\prime{}^!)',r'(R^{2c}i\prime{}^!)','The upper-right vertex visibly uses the immersion of the primed pair. The prime is missing from both masters.',False,'Restore the same prime.')
for l,n in [('FR',2),('EN',1)]:
 patch('DP0637',l,610,"& &\n(R^{2c}i^{!})","& &\n(R^{2c}i'{}^{!})",n)
decide('DP0638','transcription-correction-with-existing-variant',r'(R^{2b}v^!)(R^{2a}u^!)mu_n^{tensor c}, arrow xi','Restore xi and preserve the existing formula correction','The image confirms the two separately closed operator parentheses, tensor power and lower arrow label xi. The formula correction already exists as an editorial variant; supply the missing xi on all branches.',False,'Supply the missing lower-arrow label in both English diagram variants.',apparatus=True)
for l,n in [('FR',2),('EN',2)]:patch('DP0638',l,611,r'\ar[l]',r'\ar[l]^{\xi}',n)
decide('DP0639','restore-missing-footnote','Depends on resolution of singularities; see Introduction','Restore the repeated printed footnote text','The scan explicitly repeats the short footnote shared by 6.1 and 6.1 bis. The existing mark alone omits its text.',False,'Restore the translated original footnote.')
patch('DP0639','FR',618,r'\footnotemark. Soit $f:X\rightarrow Y$',r'\footnote{Dépend de la résolution des singularités (\cf Introduction).}. Soit $f:X\rightarrow Y$',2)
patch('DP0639','EN',618,r'\sgarepeatedfootnotemark{sga4.exp.XIX.note.resolution}. Let $f:X\rightarrow Y$',r'\sgarepeatedfootnotemark{sga4.exp.XIX.note.resolution}\footnotetext{Depends on the resolution of singularities (\cf Introduction).}. Let $f:X\rightarrow Y$',1)
decide('OM-OPUS-0254','correct-print-misprint','ou','où','The scan lacks the accent in the relative clause following (6.0). The masters already correct it; make the print reading explicit.',True,'English where already correct.')
patch('OM-OPUS-0254','FR',618,r"où $Y'=\Spec O_{Y,y}$",r"\SGAReview{OM-OPUS-0254}{ou}{où} $Y'=\Spec O_{Y,y}$",2)
decide('OM-SOL-1333','protected-existing-correction','p est égale','p est égal','The scan has feminine égale. The corrected French branch already restores masculine agreement; preserve it.',apparatus=True)
decide('DP0640','transcription-correction','delta(z)>d-q','delta(z)>d-q','The scan clearly has a strict inequality. The corrected branch and English already agree; repair the erroneous trace transcription without changing that correction.',False,'English already correct.')
patch('DP0640','FR',622,r'\delta(z)\geq d-q',r'\delta(z)>d-q',1)
decide('DP0641','transcription-correction','O_X, structure sheaf','O_X, structure sheaf','The printed glyph is the structure sheaf O. The zero in the trace transcription is repaired within the combined domain patch OM-SOL-1336; the existing corrected alphabet is retained.',False,'English alphabet already correct.')
decide('OM-SOL-1335','reject-report','H^{p+q}','H^{p+q}','The image visibly has H at the abutment, not P. Both masters also contain H. No correction is warranted.')
decide('OM-SOL-1336','correct-print-misprint','x in Gamma(X,O_X)','x in Gamma(X tilde,O_X tilde)','The localization under discussion is of the strict localization X tilde. A function defining the boundary there need not be global on the original proper support X; the section must be taken on X tilde.',True)
for l,old,new,n in [('FR',r'\Gamma(X,0_{X})',r'\Gamma(\widetilde X,O_{\widetilde X})',1),('FR',r'\Gamma(X,\Oo_{X})',r'\Gamma(\widetilde X,\Oo_{\widetilde X})',1),('EN',r'\Gamma(X,O_{X})',r'\Gamma(\widetilde X,O_{\widetilde X})',1)]:
 printed=old.replace('0_{X}','O_{X}')
 patch('OM-SOL-1336',l,623,old,r'\SGAReview{OM-SOL-1336}{'+printed+'}{'+new+'}',n)
decide('DP0642','transcription-correction','Comma after the Leray spectral sequence','Comma','The scan has a comma, continuing the sentence with on se ramène. The masters inserted a period.',False,'Restore the sentence continuation.')
for l,n in [('FR',2),('EN',1)]:patch('DP0642',l,633,r'H^{p+q}(U,\ZZ / \ell){\quoi}.',r'H^{p+q}(U,\ZZ / \ell){\quoi},',n)
decide('OM-SOL-1341','correct-print-misprint','and identifies ... with the open C=V(x/y)','which identifies ... with the closed C=V(x/y)','The scan calls the zero locus open and attaches the clause to the open immersion. V(x/y) is the complementary closed boundary C in the other blow-up chart.',True)
old="et\ns'identifie dans l'autre ouvert $\\Spec B[x/y]$ de $Z$ à l'ouvert"
new="\\SGAReview{OM-SOL-1341}{et}{qui}\ns'identifie dans l'autre ouvert $\\Spec B[x/y]$ de $Z$ \\SGAReview{OM-SOL-1341}{à l'ouvert}{au fermé}"
patch('OM-SOL-1341','FR',633,old,new,2)
old='and in the\nother open subset $\\Spec B[x/y]$ of $Z$ it is identified with the open\nsubset'
new='\\SGAReview{OM-SOL-1341}{and in the\nother open subset $\\Spec B[x/y]$ of $Z$ it is identified with the open\nsubset}{which in the other open subset $\\Spec B[x/y]$ of $Z$ is identified with the closed subset}'
patch('OM-SOL-1341','EN',633,old,new,1)
decide('DP0643','transcription-correction','Amer. ... vol 88,','Amer. ... vol 88,','The scan has a period after Amer and a comma after volume 88. Restore both punctuation marks.',False,'Same bibliographic punctuation.')
for l,n in [('FR',2),('EN',1)]:patch('DP0643',l,638,'Amer, Journal Math. vol 88 ${\\rm','Amer. Journal Math. vol 88, ${\\rm',n)
decide('OM-OPUS-0258','correct-print-misprint','vol. 63 (1963)','vol. 63 (1956)','The XIX scan prints 1963. The independent bibliography in XVI, p.249 (image 254), explicitly gives the identical title, journal and volume with year 1956; this cross-check supports the correction.',True)
for l,n in [('FR',2),('EN',1)]:patch('OM-OPUS-0258',l,638,'vol. 63 (1963)',r'vol. 63 (\SGAReview{OM-OPUS-0258}{1963}{1956})',n)
append('check_events',dict(statement_id='OM-OPUS-0258',date=datetime.datetime.now(datetime.timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI, ChatGPT Pro mode), completion run, Tome 3 workstream',type='used and rechecked in this run',outcome='Independent printed bibliography gives the same title and volume with year 1956.',image='pages/t3/t3_pdf254.png'))
decide('OM-SOL-1343','protected-existing-correction','Abyankhar','Abhyankar','The misspelling is confirmed in bibliography [2]. The corrected French branch already supplies Abhyankar; preserve that correction. The independent XVI bibliography p.249 also spells the name Abhyankar.',apparatus=True)
# Update summary decisions and the subscript transcription decision without duplicating IDs.
p=OUT/'decisions.jsonl';rows=[json.loads(x) for x in p.read_text().splitlines()]
for r in rows:
 if r['id'] in ['DP0628','DP0630']:
  r.update(adopted='Seven-item Sommaire restored in French and English',reason='All seven entries are visible on the image; bilingual source fragments and original-offset patches restore the complete summary.',en_effect='Seven translated contents entries restored.')
 if r['id']=='DP0624':r.update(verdict='transcription-correction',reason='The print places the support mark in the subscript. Repair the erroneous trace transcription; the existing corrected branch and English already agree.',en_effect='English already correct.')
p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
