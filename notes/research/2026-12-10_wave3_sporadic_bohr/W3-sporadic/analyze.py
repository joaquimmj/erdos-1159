import json, sys, itertools, collections
import numpy as np
from pg import coords, incid, index_of
def det3(a,b,c,p):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p
def inv3(M,p):
    M=[[int(x)%p for x in r] for r in M]
    d=det3(M[0],M[1],M[2],p); di=pow(d,p-2,p)
    adj=[[ (M[(j+1)%3][(i+1)%3]*M[(j+2)%3][(i+2)%3]-M[(j+1)%3][(i+2)%3]*M[(j+2)%3][(i+1)%3])%p for j in range(3)] for i in range(3)]
    return [[(adj[i][j]*di)%p for j in range(3)] for i in range(3)]
def frame_matrix(P,p):
    # columns: scaled so that P0,P1,P2 -> e_i and P3 -> (1,1,1): matrix A with A e_i = l_i P_i, A(1,1,1)=P3
    B=[[P[j][i] for j in range(3)] for i in range(3)]  # columns P0 P1 P2
    Bi=inv3(B,p); lam=[sum(Bi[i][k]*P[3][k] for k in range(3))%p for i in range(3)]
    if 0 in lam: return None
    return [[(B[i][j]*lam[j])%p for j in range(3)] for i in range(3)]
def stabilizer(p,S,co):
    Sset=set(S); s=len(S)
    _,M=incid(p); x=np.zeros(len(co),bool); x[S]=True; L=M[x].sum(0)
    prof={P:tuple(sorted(L[M[P]])) for P in S}
    # choose base frame
    base=None
    for q in itertools.permutations(S,4):
        if all(det3(co[a],co[b],co[c],p) for a,b,c in itertools.combinations(q,3)): base=q;break
    A=frame_matrix([co[i] for i in base],p); Ai=inv3(A,p)
    cand=[[Q for Q in S if prof[Q]==prof[b]] for b in base]
    G=[]
    Sco=np.array([co[i] for i in S]).T
    for q in itertools.product(*cand):
        if len(set(q))<4: continue
        if not all(det3(co[a],co[b],co[c],p) for a,b,c in itertools.combinations(q,3)): continue
        Bm=frame_matrix([co[i] for i in q],p)
        if Bm is None: continue
        g=(np.array(Bm)@np.array(Ai))%p
        img=(g@Sco)%p
        ok=True
        for v in img.T:
            if index_of(v,p) not in Sset: ok=False;break
        if ok: G.append(g)
    return G
def report(p,S,name=''):
    co=coords(p); _,M=incid(p)
    x=np.zeros(len(co),bool); x[S]=True; L=M[x].sum(0)
    spec=collections.Counter(L.tolist())
    print(f'== {name} p={p} |S|={len(S)} cap={L.max()} spectrum={dict(sorted(spec.items()))}')
    tang=[P for P in S if ((L==1)&M[P]).any()]
    print('  minimal:',len(tang)==len(S))
    C=L.max()
    for thr in sorted(set([C,C-1])):
        rich=np.nonzero(L>=thr)[0]
        pts_on=collections.Counter()
        for l in rich:
            for P in np.nonzero(M[:,l]&x)[0]: pts_on[P]+=1
        deg=collections.Counter(pts_on[P] for P in S)
        # intersections of rich lines: in S or not
        inS=0; out=0
        for a,b in itertools.combinations(rich,2):
            P=np.nonzero(M[:,a]&M[:,b])[0][0]
            if x[P]: inS+=1
            else: out+=1
        print(f'  rich(load>={thr}): {len(rich)} lines; point rich-degree dist {dict(sorted(deg.items()))}; rich pairs meeting in S {inS}, outside {out}')
    G=stabilizer(p,list(S),co)
    print('  |stabilizer in PGL(3,p)| =',len(G))
    return G
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=json.load(open(f)); report(d['p'],d['points'],f.split('/')[-1])
