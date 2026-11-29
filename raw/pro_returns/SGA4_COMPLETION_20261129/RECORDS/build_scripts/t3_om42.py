from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; explicit task restriction',p,a,r,False,'Supplied English editorial material retained under the record-only instruction.',True)
for i,p,a,r in [
('OM-SOL-1178','x(Z)','x(z)','The first image of the point z is printed x(Z), with uppercase Z; the next proof uses x(z).'),
('OM-SOL-1179','y(Z)','y(z)','The second image of the point z is printed y(Z), with uppercase Z; the final completion argument uses y(z).'),
('OM-SOL-1180','x(Z)','x(z)','The conclusion prints x(Z) for the point where the symmetric-power map is etale. The quantified point is z.'),
('OM-SOL-1181',"S' to S", "T' to T",'The base-change sentence prints S-prime to S, but the scheme under discussion is the symmetric power over T.'),
('OM-SOL-1182','de présentation finie sur S','de présentation finie sur T','The finite-presentation assertion prints S, whereas the relative symmetric power and the assumed finite presentation are over T.'),
('OM-SOL-1183','plat sur S','plat sur T','The same sentence prints S in its flatness assertion; the ensuing fiberwise argument is over T.'),
('OM-SOL-1184',"S spectre d'un corps", "T spectre d'un corps",'The field reduction prints S although it is the base T whose fiber is being considered.'),
('OM-SOL-1185','completion at Z','completion at z','The first completion has uppercase Z in the scan. The algebra in the next line is localized at the point x(z); the supplied capitalization correction is retained.'),
('OM-SOL-1186','6.3.2.3','6.3.23','The closing sentence prints 6.3.2.3. The proposition proved on these pages is 6.3.23.'),
('OM-SOL-1187',r'\Sym^n_T(v)^*K_n',r'\Sym^n_T(v)^*(u^*K)_n','The target of c_v in the scan omits the pullback u-star applied before forming the n-th torsor. Its source and the preceding construction require (u-star K)_n. The supplied English alternative (u^K) remains malformed, but this task expressly requires record-only.')]:ro(i,p,a,r+' The explicit record-only boundary is respected.')
i='OM-OPUS-0213';decide(i,'confirmed printed misprint',r'd^*K_n',r'\alpha^*K_n','In 6.3.25.4 the displayed pullback has a typewritten d, distinct from the alpha defining the canonical map immediately above and from the alpha in 6.3.25.5. The pullback is along the stated canonical map alpha.',True,'Mark the already-transcribed alpha as a supplied correction to printed d.',True)
for l in ['FR','EN']:patch(i,l,457,r'\alpha^{\ast}K_{n}\simeq \pr^{\ast}_{1}',r'\SGAReview{'+i+r'}{d^{\ast}}{\alpha^{\ast}}K_{n}\simeq \pr^{\ast}_{1}',expected=2 if l=='FR' else 1)
