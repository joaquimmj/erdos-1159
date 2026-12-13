import sys,itertools; sys.path.insert(0,'.')
from chk_a3 import *
def Idirect(F,f):
    q=F.q
    for tot in range(1,q):
        for i in range(0,tot+1):
            j=tot-i; acc=0
            for a in range(q):
                xj=1 if j==0 else F.pw(a,j); acc=int(F.add[acc,F.mul[xj,F.pw(f[a],i)]])
            if acc: return tot
    return q
S_all,pl=sets()
for lab,q,S in S_all:
    if lab not in sys.argv[1:]: continue
    G=pl(q); F=G.F
    for (V,line,ng) in scan(G,S,True):
        cols=graphs_cols(G,S,line,V)
        best=max(Idirect(F,[c[a] for a in range(q)]) for c in [dict(zip(range(q),t)) for t in itertools.product(*[cols[a] for a in range(q)])])
        print(lab,V,line,'direct max I',best,'mitm',maxI(G,cols))
