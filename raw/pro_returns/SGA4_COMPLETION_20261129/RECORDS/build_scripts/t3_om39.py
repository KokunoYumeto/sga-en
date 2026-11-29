from t3_scan_records import *
def ro(i,p,a,r):decide(i,'record-only; explicit task restriction',p,a,r,False,'Supplied English editorial material retained under the record-only instruction.',True)
i='OM-SOL-1149';decide(i,'confirmed printed misprint','finis sur S',"finis sur S'",'The scan prints S in the definition evaluated at an arbitrary S-scheme S-prime. These divisors lie on the base-changed curve X-prime and must be finite of the specified degree over S-prime.',True,'Apply the same missing-prime correction in the functor definition.',True)
patch(i,'FR',437,r'qui sont \emph{finis} sur $S$ et',r"qui sont \emph{finis} sur $\SGAReview{"+i+r"}{S}{S'}$ et",expected=2)
patch(i,'EN',437,r'\emph{finite} over $S$ and of degree',r"\emph{finite} over $\SGAReview{"+i+r"}{S}{S'}$ and of degree",expected=1)
ro('OM-SOL-1150','6.3.11','6.3.11.1','The scan refers to 6.3.11 in the verification paragraph. Preserve the supplied more specific proposition reference under the record-only instruction.')
ro('OM-SOL-1151','à fibres quasi-finies','à supports quasi-finis','The corollary prints quasi-finite fibers when speaking of coherent modules. The property concerns their supports, as the next sentence makes explicit. The supplied wording change remains record-only.')
ro('OM-SOL-1153','j','T','The first paragraph prints j after replacing phi by 1+T phi. The surrounding occurrence of T and the stated polynomial base change identify the indeterminate as T. Preserve the record-only pair.')
