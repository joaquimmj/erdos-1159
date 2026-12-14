import numpy as np, random
R='../../../../'
def load(path,p):
    P=[]
    for line in open(R+path):
        line=line.strip()
        if not line or line[0]=='#': continue
        P.append(np.array([int(x)%p for x in line.split()[:3]]))
    return np.array(P)
def gap(P,p,M):
    Q=(P@M.T)%p
    A=np.zeros((p,p))
    for v in Q:
        if v[2]%p:
            iv=pow(int(v[2]),p-2,p); A[(v[0]*iv)%p,(v[1]*iv)%p]+=1
    F=np.abs(np.fft.fft2(A))**2
    gs=[]
    for n in [(1,m) for m in range(p)]+[(0,1)]:
        vals=np.array([F[(s*n[0])%p,(s*n[1])%p] for s in range(1,p)])
        gs.append(np.log(vals.mean())-np.log(vals).mean())
    return np.mean(gs)
rng=np.random.default_rng(0)
for path,p in [("notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p31_K5_octa.txt",31),("notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt",41),("notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt",59),("results/q19_cap5.txt",19)]:
    P=load(path,p)
    out=[gap(P,p,np.eye(3,dtype=int))]
    for k in range(4):
        while True:
            M=rng.integers(0,p,(3,3))
            if round(np.linalg.det(M))%p: break
        out.append(gap(P,p,M))
    # random set same affine size control
    print(p,len(P),'std %.2f'%out[0],'random charts',' '.join('%.2f'%x for x in out[1:]))
print('---p41 per-chart line')
rng=np.random.default_rng(0)
p=41; P=load("notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt",41)
for path,pp in [(1,31)]:
    for k in range(4):
        while True:
            M=rng.integers(0,pp,(3,3))
            if round(np.linalg.det(M))%pp: break
for k in range(4):
    while True:
        M=rng.integers(0,p,(3,3))
        if round(np.linalg.det(M))%p: break
    l=M[2]; ld=int(sum(1 for v in P if (v@l)%p==0))
    print(l, 'load',ld, 'gap %.2f'%gap(P,p,M))
# loads of coordinate lines
for l in [np.array([1,0,0]),np.array([0,1,0]),np.array([0,0,1])]:
    print('coord line',l,int(sum(1 for v in P if (v@l)%p==0)))
