# Copied verbatim (apart from this header line) from notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/gf.py (same point indexing as the sets_q*.json files).
# Finite field GF(q) and PG(2,q) incidence. Elements are ints 0..q-1 (poly coeffs base p).
import itertools
CONWAY={2:[1,1],3:[1,2],4:[1,1,1],5:[1,2],7:[1,4],8:[1,1,0,1],9:[1,2,2],11:[1,9],13:[1,11],16:[1,1,0,0,1],
        17:[1,14],19:[1,17],23:[1,18],25:[1,4,2],27:[1,2,0,1],29:[1,27],31:[1,28]}
# reducing polys: x^h + ... given as coefficient list low->high of the monic poly WITHOUT leading 1? we use explicit
IRRED={4:[1,1,1],8:[1,1,0,1],16:[1,1,0,0,1],9:[2,2,1],25:[2,4,1],27:[1,2,0,1]}  # low->high incl leading
def factor(q):
    for p in range(2,q+1):
        if q%p==0:
            h=0;r=q
            while r%p==0: r//=p;h+=1
            assert r==1; return p,h
class GF:
    def __init__(self,q):
        self.q=q; p,h=factor(q); self.p=p; self.h=h
        def tovec(a): return [(a//p**i)%p for i in range(h)]
        def toint(v): return sum(c*p**i for i,c in enumerate(v))
        self.add=[[toint([(x+y)%p for x,y in zip(tovec(a),tovec(b))]) for b in range(q)] for a in range(q)]
        if h==1:
            self.mul=[[a*b%p for b in range(q)] for a in range(q)]
        else:
            f=IRRED[q]
            def pm(a,b):
                A=tovec(a);B=tovec(b);C=[0]*(2*h-1)
                for i in range(h):
                    for j in range(h): C[i+j]=(C[i+j]+A[i]*B[j])%p
                for d in range(2*h-2,h-1,-1):
                    c=C[d]
                    if c:
                        for i in range(h+1): C[d-h+i]=(C[d-h+i]-c*f[i])%p
                return toint(C[:h])
            self.mul=[[pm(a,b) for b in range(q)] for a in range(q)]
        self.neg=[next(b for b in range(q) if self.add[a][b]==0) for a in range(q)]
        self.inv=[None]+[next(b for b in range(q) if self.mul[a][b]==1) for a in range(1,q)]
        # check field: mult group cyclic & no zero divisors
        for a in range(1,q):
            assert self.inv[a] is not None
    def sub(self,a,b): return self.add[a][self.neg[b]]
def pg_points(F):
    q=F.q;P=[]
    for x in range(q):
        for y in range(q): P.append((x,y,1))
    for x in range(q): P.append((x,1,0))
    P.append((1,0,0)); return P
def normalize(F,v):
    for i in (2,1,0):
        if v[i]:
            iv=F.inv[v[i]]; return tuple(F.mul[iv][c] for c in v)
    raise ValueError
class PG:
    def __init__(self,q):
        F=self.F=GF(q); self.q=q
        self.P=pg_points(F); self.idx={v:i for i,v in enumerate(self.P)}
        N=len(self.P); self.N=N
        def dot(u,v):
            a=F.mul[u[0]][v[0]]; a=F.add[a][F.mul[u[1]][v[1]]]; return F.add[a][F.mul[u[2]][v[2]]]
        self.dot=dot
        self.L=[[i for i,v in enumerate(self.P) if dot(u,v)==0] for u in self.P]  # line u = dual coords
        self.Lset=[frozenset(l) for l in self.L]
        self.ptlines=[[] for _ in range(N)]
        for j,l in enumerate(self.L):
            for i in l: self.ptlines[i].append(j)
        self.join={}
    def line_through(self,a,b):
        k=(a,b) if a<b else (b,a)
        if k in self.join: return self.join[k]
        s=set(self.ptlines[a])&set(self.ptlines[b]); j=s.pop(); self.join[k]=j; return j
    def loads(self,S):
        Ss=set(S); return [len(Ss.intersection(l)) for l in self.L]
