from type1j4 import check
import sympy
for q in sympy.primerange(5,400):
    W=lambda s: 2*s*(q+1)-2*(q*q+q+1)-s*(s-1)/2
    for j in (2,3):
        sv=[s for s in range(q+2,4*q+5) if (r:=check(q,s,j)) and r[0] is True]
        sn=[s for s in range(q+2,4*q+5) if (r:=check(q,s,j,False)) and r[0] is True]
        if q<60 or q%50<4: print(q,q%3,j,len(sv),len(sn), (min(sv),max(sv)) if sv else None, (min(sn),max(sn)) if sn else None)
