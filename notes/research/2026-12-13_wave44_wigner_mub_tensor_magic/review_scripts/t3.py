import numpy as np, sys
def load(path,p):
    T=[]
    for l in open(path):
        l=l.strip()
        if not l or l[0]=='#': continue
        T.append(tuple(int(t)%p for t in l.split()[:3]))
    return T
def go(path,p):
    T=load(path,p)
    # projective loads: line (l0,l1,l2)
    P=np.array(T)
    lines=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
    L=np.array(lines)
    inc=(P@L.T)%p==0
    ld=inc.sum(0)
    # choose l_inf = z=0 i.e. line (0,0,1)
    aff=[(x*pow(z,-1,p)%p, y*pow(z,-1,p)%p) for (x,y,z) in T if z]
    s=len(aff); w=np.exp(2j*np.pi/p); inv2=pow(2,-1,p)
    R=np.zeros((p,p),complex)
    for (a,b) in aff:
        for x in range(p):
            y=(2*a-x)%p; R[x,y]+=w**((b*(x-y))%p)
    R/=s
    ev=np.linalg.eigvalsh(R)
    print(path.split('/')[-1],p,"loads",ld.min(),ld.max(),"s",s,"tn %.3f"%np.abs(ev).sum(),"RMT %.3f"%(8/(3*np.pi)*p/np.sqrt(s)),"minEig %.3f"%ev.min())
go("results/q11_cap4.txt",11)
go("results/q13_cap5.txt",13)
go("notes/research/2026-12-11_sweep_p41_151/witnesses/p101_K7.txt",101)
go("notes/research/2026-12-11_sweep_p41_151/witnesses/p139_K7.txt",139)
