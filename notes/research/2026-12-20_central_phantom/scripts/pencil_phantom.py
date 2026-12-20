# Exact check: 3 cyclotomic pencils + 1 full red pencil is a weighted line arrangement (weights 1,2)
# with w(P) = 0 mod 3 and w(P) >= 3 at every point off the three sides of the triangle Q1Q2Q3.
import sys
from collections import Counter
def run(p):
    assert p%3==1
    # primitive root and index mod 3
    def order(g):
        x=1
        for k in range(1,p):
            x=x*g%p
            if x==1: return k
    g=next(g for g in range(2,p) if order(g)==p-1)
    ind={}; x=1
    for k in range(p-1):
        ind[x]=k%3; x=x*g%p
    inv=lambda a: pow(a,p-2,p)
    Q4=(1,1,1)
    W={}  # weight of each line, keyed by normalised coefficient vector
    def norm(v):
        for c in v:
            if c%p:
                i=inv(c%p); return tuple(x*i%p for x in v)
    def add(line,wt):
        k=norm(line); W[k]=(W.get(k,0)+wt)%3
    for a in range(1,p): add((0,1,-a),ind[a])          # x2 = a x3   (through Q1)
    for b in range(1,p): add((-b,0,1),ind[b])          # x3 = b x1   (through Q2)
    for c in range(1,p): add((1,-c,0),(ind[c]+2)%3)    # x1 = c x2   (through Q3)
    # full pencil at Q4, weight 1: lines l with l.Q4 = 0
    pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    for l in pts:
        if sum(l)%p==0: add(l,1)
    lines={k:w for k,w in W.items() if w}
    red=sum(1 for w in lines.values() if w==1); blue=sum(1 for w in lines.values() if w==2)
    types=Counter(); bad=0; side=Counter()
    for P in pts:
        r=b=0
        for l,w in lines.items():
            if (l[0]*P[0]+l[1]*P[1]+l[2]*P[2])%p==0:
                if w==1: r+=1
                else: b+=1
        onside = (P[0]*P[1]*P[2])%p==0
        if onside: side[(r+2*b)%3]+=1
        else:
            types[(r,b)]+=1
            if (r+2*b)%3!=0 or r+b==0: bad+=1
    n=sum(types.values())
    print(f"p={p}: red={red} blue={blue} D/p={(red+blue)/p:.3f} b={min(red,blue)/p:.3f} | off-side points {n}, violations {bad}")
    print("   types off sides:", {k:round(v/n,3) for k,v in sorted(types.items())})
    print("   residues of w on the 3 sides:", dict(side))
for p in map(int,sys.argv[1:]): run(p)
