import itertools,random
from fractions import Fraction as F
p=11
def norm(v):
    for c in v:
        if c%p:
            inv=pow(c,-1,p); return tuple((x*inv)%p for x in v)
P=sorted({norm(v) for v in itertools.product(range(p),repeat=3) if any(v)})
idx={v:i for i,v in enumerate(P)}
inc=[[j for j,q in enumerate(P) if sum(a*b for a,b in zip(u,q))%p==0] for u in P]  # line u -> points
ptl=[[] for _ in P]
for li,l in enumerate(inc):
    for j in l: ptl[j].append(li)
random.seed(7)
viol=0;checks=0;idfail=0;bigE=0
for trial in range(150):
    S=set(range(len(P))); ld=[p+1]*len(P); order=list(S); random.shuffle(order)
    while True:
        cand=[q for q in S if all(ld[l]>=2 for l in ptl[q])]
        if not cand: break
        mx=max(max(ld[l] for l in ptl[q]) for q in cand)
        c2=[q for q in cand if max(ld[l] for l in ptl[q])==mx]
        q=random.choice(c2); S.remove(q)
        for l in ptl[q]: ld[l]-=1
    if max(ld)>4: continue
    s=len(S)
    for li in range(len(P)):
        w=ld[li]; e=s-w-p
        if e<0 or s>=3*p+3-2*w: continue
        R=[r for r in inc[li] if r not in S]
        lhs=0
        for r in R:
            per=sum(max(ld[l]-2,0) for l in ptl[r] if l!=li)
            b1=sum(1 for l in ptl[r] if ld[l]==1)
            if per!=s-2*p-2+b1-max(w-2,0): idfail+=1
            lhs+=per
        checks+=1
        if e>=p-1: bigE+=1
        if lhs>e*(e-1): viol+=1; print("VIOL",s,w,e,lhs)
        if lhs> (p+1-w)*(F(2,3)*(s-p-1)-max(w-2,0)): print("boundfail")
print("checks",checks,"e>=p-1",bigE,"viol",viol,"idfail",idfail)
