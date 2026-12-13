import sys, itertools, math; sys.path.insert(0,'.')
from mypg import *
import numpy as np
def inv3(F,M):
    q=F.q; A=[list(r)+[1 if i==j else 0 for j in range(3)] for i,r in enumerate(M)]
    for c in range(3):
        piv=[r for r in range(c,3) if A[r][c]][0]; A[c],A[piv]=A[piv],A[c]
        iv=F.inv[A[c][c]]; A[c]=[int(F.mul[iv,v]) for v in A[c]]
        for r in range(3):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[int(F.add[A[r][j],F.neg[F.mul[f,A[c][j]]]]) for j in range(6)]
    return [row[3:] for row in A]
def apply(F,M,v):
    return tuple(int(F.add[F.add[F.mul[M[i][0],v[0]],F.mul[M[i][1],v[1]]],F.mul[M[i][2],v[2]]]) for i in range(3))
def graphs_cols(G,S,line,V):
    F=G.F; q=G.q
    lp=[G.P[i] for i in np.nonzero(G.I[line])[0]]
    W=[x for x in lp if x!=G.P[V]][0]; O=[G.P[i] for i in range(G.N) if not G.I[line,i]][0]
    B=[[W[r],G.P[V][r],O[r]] for r in range(3)]
    Bi=inv3(F,B)
    cols={a:[] for a in range(q)}
    for i in S:
        v=apply(F,Bi,G.P[i])
        if v[2]==0: continue
        iz=F.inv[v[2]]; a=int(F.mul[iz,v[0]]); b=int(F.mul[iz,v[1]]); cols[a].append(b)
    return cols

def todig(F,vals):
    p,h=F.p,F.h; r=[]
    for v in vals: r+=[(v//p**t)%p for t in range(h)]
    return np.array(r,dtype=np.int64)
def maxI(G,cols,cap=None):
    F=G.F; q=G.q; p=F.p; best=1
    for n in range(2,q):
        conds=[(i,tot-i) for tot in range(1,n) for i in range(1,tot+1)]
        opts=[]
        for a in range(q):
            vecs=[]
            for b in cols[a]:
                vals=[int(F.mul[(1 if j==0 else F.pw(a,j)),F.pw(b,i)]) for (i,j) in conds]
                vecs.append(todig(F,vals))
            opts.append(vecs)
        # balance halves by log size
        order=sorted(range(q),key=lambda a:len(opts[a]))
        la=[math.log(len(opts[a])) for a in order]; tot=sum(la); acc=0; cut=0
        for idx,a in enumerate(order):
            acc+=la[idx]
            if acc>=tot/2: cut=idx+1; break
        A1=[opts[a] for a in order[:cut]]; A2=[opts[a] for a in order[cut:]]
        def enum(op):
            cur=np.zeros((1,len(conds)*F.h),dtype=np.int64)
            for vs in op:
                cur=np.unique(((cur[:,None,:]+np.array(vs)[None,:,:])%p).reshape(-1,cur.shape[1]),axis=0)
            return cur
        L=enum(A1); R=enum(A2)
        Ls=set(map(bytes,L.astype(np.int8))); found=any(bytes(((-r)%p).astype(np.int8)) in Ls for r in R)
        if found: best=n
        else: break
    return best
def scan(G,S,Vin=True,limit=None):
    x=G.loads(S); res=[]; inS=set(S)
    for V in (S if Vin else [i for i in range(G.N) if i not in inS]):
        for line in np.nonzero(G.I[:,V])[0]:
            cols=graphs_cols(G,S,line,V)
            if any(len(c)==0 for c in cols.values()): continue
            ng=sum(math.log10(len(c)) for c in cols.values())
            res.append((V,int(line),ng))
    return res
if __name__=="__main__":
    import random; random.seed(0)
    S_all,pl=sets()
    want=sys.argv[1:]
    for lab,q,S in S_all:
        if lab not in want: continue
        G=pl(q); pairs=scan(G,S,True)
        Is=[]
        for (V,line,ng) in pairs:
            Is.append(maxI(G,graphs_cols(G,S,line,V)))
        print(lab,q,'V in S: admissible pairs',len(pairs),'maxI',max(Is) if Is else None,'dist',{k:Is.count(k) for k in set(Is)}, 'log10 #graphs range',(round(min(p[2] for p in pairs),1),round(max(p[2] for p in pairs),1)) if pairs else None, 'BG thr', round(2*math.sqrt(q-1)-1.75,2))
