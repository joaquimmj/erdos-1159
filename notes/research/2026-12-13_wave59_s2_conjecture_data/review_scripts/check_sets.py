import sys, glob, itertools, json, re
import numpy as np
def norm(v,p):
    v=[x%p for x in v]
    for i in range(3):
        if v[i]: inv=pow(v[i],p-2,p); return tuple((x*inv)%p for x in v)
def allpts(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0)); return np.array(P,dtype=np.int64)
res=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    m=re.search(r'p(\d+)_C(\d+)',f); p=int(m.group(1)); C=int(m.group(2))
    S=[norm(list(map(int,l.split())),p) for l in open(f) if l.strip() and not l.startswith('#')]
    assert len(set(S))==len(S)
    S=np.array(S,dtype=np.int64); L=allpts(p)  # lines as dual points
    inc=(S@L.T)%p==0  # s x lines
    load=inc.sum(0)
    ok=load.min()>=1 and load.max()<=C
    # point signature: histogram of loads through point; refine once with neighbour signature multiset via pair lines
    sig=[tuple(np.bincount(load[inc[i]],minlength=C+1)) for i in range(len(S))]
    # refinement: for each point, multiset of (load of joining line, sig of other point)
    ids={k:i for i,k in enumerate(sorted(set(sig)))}; col=[ids[k] for k in sig]
    for it in range(2):
        new=[]
        for i in range(len(S)):
            ms=[]
            for j in range(len(S)):
                if j==i: continue
                ln=np.cross(S[i],S[j])%p
                ms.append((int(((S@ln)%p==0).sum()),col[j]))
            new.append((col[i],tuple(sorted(ms))))
        ids={k:i for i,k in enumerate(sorted(set(new)))}; col=[ids[k] for k in new]
        cnt={}
        for c in col: cnt[c]=cnt.get(c,0)+1
        uniq=[i for i in range(len(S)) if cnt[col[i]]==1]
        if len(uniq)>=4: break
    def det(a,b,c): return int(round(np.linalg.det(np.array([a,b,c],dtype=float))))%p
    # find 4 uniquely-coloured points in general position
    frame=None
    for q in itertools.combinations(uniq[:40],4):
        if all(det(*[S[t] for t in tr]) for tr in itertools.combinations(q,3)): frame=q;break
    res.append((f.split('/')[-1],p,C,len(S),int(load.min()),int(load.max()),ok,len(uniq),frame is not None))
    print(res[-1],flush=True)
