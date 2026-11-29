import sys
sys.path.insert(0,'SGA4_COMPLETION/build_scripts')
from t3_scan_records import *
def corr(id,printed,adopted,reason,en='Use the same printed/corrected distinction in English.'):
 decide(id,'confirmed print misprint',printed,adopted,reason,True,en,True)
corr('OM-SOL-0840',r"\widetilde U=\widetilde X'-\widetilde X\times_{\PP^1}Y'_\infty",r"\widetilde U=\widetilde X'-\widetilde X'\times_{\PP^1}Y'_\infty",'The scan omits the prime on the second factor X tilde. The closed inverse image removed from X tilde prime must be formed with that same strictly local scheme; the preceding sentence defines only X tilde prime.')
patch('OM-SOL-0840','FR',165,r"\fprod{\widetilde{X}}{Y'_{\infty}}{\PP^{1}}",r"\fprod{\SGAReview{OM-SOL-0840}{\widetilde{X}}{\widetilde{X}'}}{Y'_{\infty}}{\PP^{1}}")
patch('OM-SOL-0840','EN',165,r"\fprod{\widetilde X'}{Y'_\infty}{\PP^1}",r"\fprod{\SGAReview{OM-SOL-0840}{\widetilde X}{\widetilde X'}}{Y'_\infty}{\PP^1}",1)
corr('OM-SOL-0841',"données X', f, U",'données X, f, U','The scan uses X prime only in the first introduction of the data, then consistently X for the strictly local scheme in this proof and on the following page. Remove that isolated prime to follow the proof notation.','English had normalized later occurrences to X prime; restore those ordinary translations to printed X and mark the initial X prime/X distinction.')
patch('OM-SOL-0841','FR',166,"Soient les données $X'$, $f$, $U$",r"Soient les données $\SGAReview{OM-SOL-0841}{X'}{X}$, $f$, $U$")
patch('OM-SOL-0841','EN',166,"Let $X'$, $f$, and",r"Let $\SGAReview{OM-SOL-0841}{X'}{X}$, $f$, and",1)
patch('OM-SOL-0841','EN',166,"$X'$ is the strict localization",'$X$ is the strict localization',1)
patch('OM-SOL-0841','EN',166,"Then $X'$ is the inverse limit",'Then $X$ is the inverse limit',1)
patch('OM-SOL-0841','EN',167,r"The morphism $X'\rightarrow X_0$",r'The morphism $X\rightarrow X_0$',1)
patch('OM-SOL-0841','EN',167,"since $X'$ is",'since $X$ is',1)
corr('OM-SOL-0842',r'H^n(U,F)',r"H^n(U'',F)",'The printed Hochschild–Serre abutment is H^n(U,F), although the preceding paragraph constructs the geometric base change of U double prime over K and uses the sequence to bound its cohomological dimension. The abutment is H^n(U double prime,F).','The exact supplied English U/U double prime pair already records the correction and remains unchanged.')
patch('OM-SOL-0842','FR',167,r'\Longrightarrow H^{n}(U,F)',r"\Longrightarrow H^{n}(\SGAReview{OM-SOL-0842}{U}{U''},F)")
for id,letter,base in [('OM-OPUS-0185','y','Y'),('OM-OPUS-0186','n',r'\NN')]:
 corr(id,letter+' '+base,letter+r'\in '+base,'The scan leaves a blank between the variable and its ambient set. The sentence quantifies a point of Y or a natural number, respectively; restore the omitted membership sign and retain the visible blank in the diplomatic reading.')
 old='$'+letter+r' \in '+base+'$';new=r'$\SGAReview{'+id+'}{'+letter+r'\,'+base+'}{'+letter+r'\in '+base+'}$'
 patch(id,'FR',172,old,new)
 old='$'+letter+r'\in'+(' ' if base=='Y' else '')+base+'$'
 patch(id,'EN',172,old,new,1)
