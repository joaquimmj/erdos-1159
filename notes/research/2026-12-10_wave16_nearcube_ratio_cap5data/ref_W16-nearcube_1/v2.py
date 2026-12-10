from v import *
import sympy as sp
from collections import Counter
f='/home/user/erdos-1159/notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/klein_q11_repo.txt'
pts=[tuple(map(int,l.split())) for l in open(f) if l.strip() and not l.startswith('#')]; p=11
aff,G,T,M=redeiG(p,pts)
s=len(pts); d=s-1-p
Gp=sp.Poly(G,T,M,modulus=p)
print('d',d,'totdeg',Gp.total_degree(),'degT',Gp.degree(T), 'LC_T', sp.Poly(G,T).LC())
mass=0; ok=True; cubes=0
for m in range(p):
    cnt=Counter((b+a*m)%p for a,b in aff)  # line T + a m - b =0 -> T = b - a m
    cnt=Counter((b-a*m)%p for a,b in aff)
    Gm=sp.Poly(G.subs(M,m),T,modulus=p)
    pred=sp.Poly(sp.prod([(T-c)**(cnt[c]-1) for c in range(p) if cnt[c]>0]),T,modulus=p)
    ok&=(Gm==pred)
    mass+=sum((cnt[c]-1)%3 for c in range(p))
    cubes+= all((cnt[c]-1)%3==0 for c in range(p))
print('spec ok',ok,'defect mass',mass,'p*d',p*d,'clean dirs',cubes)
# squarefree / factor
import flint
ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
Gf=ctx.from_dict({k:int(c) for k,c in sp.Poly(G,T,M).terms()})
print('flint factor',[(g.total_degree(),e) for g,e in Gf.factor()[1]])
# discriminant: integer lift resultant then mod p
Gi=sp.Poly(G,T,M)  # coefficients already 0..p-1 ints? ensure
Res=sp.resultant(Gi.as_expr(),sp.diff(Gi.as_expr(),T),T)
Rp=sp.Poly(Res,M,modulus=p)
print('deg Res',Rp.degree(),'d(d-1)',d*(d-1))
GM=sp.diff(G,M)
tot=0;mis=0
for m in range(p):
    q=Rp; o=0; lin=sp.Poly(M-m,M,modulus=p)
    while not q.is_zero and q.eval(m)%p==0: q=q.quo(lin); o+=1
    cnt=Counter((b-a*m)%p for a,b in aff)
    pr=sum(max(cnt[c]-2,0) for c in range(p))
    lam0=[c for c in range(p) if cnt[c]>=3 and sp.Poly(GM,T,M,modulus=p).eval({T:c,M:m})%p==0]
    tot+=o; mis+=(o!=pr)
    if o!=pr: print(' mismatch m',m,o,pr,'lam0',lam0)
print('ord total',tot,'mismatches',mis)
