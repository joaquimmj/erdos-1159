from base import *
A=allsets(); bad=0; tot=0
for p in (5,7,11):
    P,L=inc(p)
    for S in A[p]:
        ld=loads(p,S); s=len(S)
        for li in [i for i in range(len(L)) if ld[i]==1][:4]:
            aff,ctx,R,G,H=setup(p,S,li,P,L)
            d=s-1-p; dl=d-p
            na=Counter(a for a,b in aff); V=sum(n*(n-1) for n in na.values())
            t,cnt=secstats(p,aff)
            N=t[2]+t[3]+t[4]
            ok1 = 2*(t[2]+t[3]) == 2*p+dl+V-dl*dl
            ok2 = 3*(N-d*(p+1-d)) == p*p+(4*dl-1)*p+2*dl*dl-2*dl+V-t[3]
            tot+=1; bad+= not(ok1 and ok2)
print('checked',tot,'failures',bad)
