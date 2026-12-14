from math import comb
def excluded(p,C,n,L):
    # coefficient of T^m in (T^p-1)^C (T-1)^{-n}: (T-1)^{-n} = (-1)^n sum_m comb(m+n-1,n-1) T^m
    for m in range(C*p-n+1, C*p-n+1+L):
        c=0
        for k in range(C+1):
            mm=m-k*p
            if mm<0: continue
            c+=comb(C,k)*(-1)**(C-k)*(-1)**n*comb(mm+n-1,n-1)
        if c%(p*p): return True
    return False
for p,C in [(11,4),(13,4),(11,5),(13,6)]:
    ex=[n for n in range(1,C*p+1) if excluded(p,C,n,3*p*p)]
    print(p,C,'excluded n:',(min(ex),max(ex)) if ex else None,'count',len(ex),'expected [(C-1)p+2, Cp] =',((C-1)*p+2,C*p), 'contiguous',ex==list(range(min(ex),max(ex)+1)) if ex else None)
