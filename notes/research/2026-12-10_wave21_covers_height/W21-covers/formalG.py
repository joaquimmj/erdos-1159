# formal G for (lines + auxiliary conics) from F_q incidence data, generic assumption on non-vertex intersections
import sys, json, itertools, numpy as np
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
from collections import Counter
from scipy.optimize import minimize
def load(q,S,richfile,wmin):
    G=PG(q); F=G.F; Ss=set(S); n=len(S)
    verts=[]; 
    for j,l in enumerate(G.L):
        k=len(Ss.intersection(l))
        if k>=2: verts.append((G.P[j],k,j))
    def ev(c,v):
        a,b,d,e,g,f=c; x,y,z=v; M=F.mul; A=F.add
        terms=[M[a][M[x][x]],M[b][M[y][y]],M[d][M[x][y]],M[e][M[y][z]],M[g][M[x][z]],M[f][M[z][z]]]
        r=0
        for t in terms: r=A[r][t]
        return r
    conics=[]
    for line in open(richfile):
        p=line.split(); w=int(p[1].split('=')[1]); c=tuple(map(int,p[3:9]))
        if w<wmin: continue
        on=[i for i,(v,k,j) in enumerate(verts) if ev(c,v)==0]
        assert sum(verts[i][1] for i in on)==w
        conics.append(on)
    return n,verts,conics
def formal_G(n,verts,conics,DH,a,c):
    # c: array of weights per conic ; returns G (with optimal clipped b at all vertices)
    N=len(conics); G=a*a*DH
    k=np.array([v[1] for v in verts])
    Cp=np.zeros(len(verts))
    for j,on in enumerate(conics):
        Im=k[on].sum(); Is=2*n-Im; beta=len(on)
        G+=c[j]*(6+a*(Is-Im/2)) + c[j]**2*(-4+0.75*beta)
        Cp[on]+=c[j]
    sets=[set(o) for o in conics]
    for i in range(N):
        for j in range(i+1,N):
            s=len(sets[i]&sets[j]); G+=c[i]*c[j]*((4-s)-0.5*s)
    W=a*k+Cp
    b=np.clip(2-W/2,0,1)
    blown=(k>=3)|(Cp>0)
    G+=(((b+W/2-2)**2)*blown).sum()
    # subtract base squares already inside a^2 DH? base squares are zero only if 2-ka/2 in [0,1]
    return G

if __name__=="__main__":
    q=int(sys.argv[1]); S=json.load(open(sys.argv[2]))
    if isinstance(S,dict): S=S['points']
    if isinstance(S[0],list): S=S[0]
    wmin=int(sys.argv[4])
    n,verts,conics=load(q,S,sys.argv[3],wmin)
    prof=Counter(v[1] for v in verts); DH=prof[2]+0.75*prof[3]-n
    print("n",n,"DH",DH,"#conics",len(conics),Counter(sum(verts[i][1] for i in o) for o in conics))
    per=Counter(i for o in conics for i in o); print("conics per vertex (k=4):",Counter(per[i] for i,v in enumerate(verts) if v[1]==4))
    # single best conic
    best=None
    for a in np.linspace(0,1,51):
        for c in np.linspace(0,1,51):
            g=formal_G(n,verts,conics[:1],DH,a,[c])
            if best is None or g<best[0]: best=(g,a,c)
    print("single conic: min G",best)
    # uniform weight on all conics
    best=None
    for a in np.linspace(0,1,51):
        for c in np.linspace(0,0.3,61):
            g=formal_G(n,verts,conics,DH,a,[c]*len(conics))
            if best is None or g<best[0]: best=(g,a,c)
    print("all conics uniform: min G",best)
    # local optimisation of nonuniform weights
    def f(x):
        a=x[0]; c=x[1:]
        return formal_G(n,verts,conics,DH,a,c)
    import random
    bestv=None
    for trial in range(4):
        x0=np.concatenate([[random.uniform(0.5,1)],np.random.uniform(0,0.2,len(conics))])
        r=minimize(f,x0,bounds=[(0,1)]*(len(conics)+1),method='L-BFGS-B')
        if bestv is None or r.fun<bestv.fun: bestv=r
    print("nonuniform local min G",bestv.fun,"a",bestv.x[0],"nonzero c",int((bestv.x[1:]>1e-4).sum()))
