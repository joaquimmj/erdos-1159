import numpy as np, os, sys, glob, json
from ind import rank_mod
R='../../../../notes/research/'
def lines(p):
    L=[(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)]
    return np.array(L,dtype=np.int64)
def read(path,p):
    P=[]
    for ln in open(path):
        t=ln.split('#')[0].split()
        if len(t)>=3: P.append([int(x)%p for x in t[:3]])
    return np.array(P,dtype=np.int64)
def check(path,p):
    S=read(path,p); n=len(S)
    assert len({tuple((v*pow(int(v[np.nonzero(v)[0][0]]),p-2,p))%p) for v in S})==n
    I=((lines(p)@S.T)%p==0)
    ld=I.sum(1); C=int(ld.max())
    M=I[ld>=3].astype(np.int64)
    free=int((M.sum(0)==0).sum())
    G=(M.T@M)%p
    rg=rank_mod(G,p)
    rp=rg if rg==n else rank_mod((np.random.default_rng(5).integers(0,p,size=(n+30,len(M)))@M)%p,p)
    return dict(f=os.path.basename(path),p=p,n=n,lo=int(ld.min()),C=C,rows=len(M),free=free,gram_rank_p=rg,rank_p=rp)
jobs=[]
D=R+'2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
jobs+=[(D+f,int(f.split('_')[1])) for f in sorted(os.listdir(D))]
for f,p in [("q7_cap4.txt",7),("q11_cap4.txt",11),("q13_cap5.txt",13),("q17_cap5.txt",17),("q19_cap5.txt",19)]:
    jobs.append((R+'2026-12-12_wave32_mobius_helfgott/data/'+f,p))
jobs.append((R+'2026-12-11_sweep_p41_151/witnesses/p41_K5.txt',41))
jobs.append((R+'2026-12-12_wave32_mobius_helfgott/data/PG2_47_cap6_129pts.txt',47))
for f in glob.glob(R+'2026-12-11_sweep_p41_151/witnesses/*K7*'): jobs.append((f,int(os.path.basename(f)[1:].split('_')[0])))
for f in glob.glob(R+'2026-12-12_wave24_kcensus/witnesses/*K8*'): jobs.append((f,int(os.path.basename(f)[1:].split('_')[0])))
print(len(jobs),file=sys.stderr)
bad=0; gramfull=0; out=[]
jobs=[j for j in jobs if j[1]<=47]
for path,p in jobs:
    r=check(path,p); out.append(r); print(r['f'],r['n'],r['rank_p'],r['gram_rank_p'],r['free'],flush=True)
    if not(r['rank_p']==r['n'] and r['free']==0 and r['lo']>=1 and r['C']<p): bad+=1; print('BAD',r)
    gramfull+=r['gram_rank_p']==r['n']
print('sets',len(out),'bad',bad,'gram-certified',gramfull,'Cs',sorted({r['C'] for r in out}),'max',max(out,key=lambda r:r['n']))
json.dump(out,open('t2_out.json','w'))
