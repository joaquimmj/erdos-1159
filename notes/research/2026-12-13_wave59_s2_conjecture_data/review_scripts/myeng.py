import numpy as np, itertools, sys
R='../../../../notes/research/'
def wfile(p):
    return R+('2026-12-11_sweep_p41_151/witnesses/p%d_K7.txt'%p if p<150 else '2026-12-12_wave24_kcensus/witnesses/p%d_K8_kr_3.txt'%p)
def readS(p):
    S=set()
    for ln in open(wfile(p)):
        t=ln.split()
        if len(t)<3 or t[0].startswith('#'): continue
        v=[int(a)%p for a in t[:3]]
        for k in (2,1,0):
            if v[k]:
                iv=pow(v[k],-1,p); v=tuple(a*iv%p for a in v); break
        S.add(v)
    return sorted(S)
def load(S,p):
    # independent: loop over lines explicitly
    h=np.zeros((p,p),int); vert=np.zeros(p,int); inf=0
    for (x,y,z) in S:
        for m in range(p):
            # line -m x + y - b z = 0 ; dual coordinates (m,b)
            if z==0:
                if (y-m*x)%p==0: h[m,:]+=1
            else:
                b=(y-m*x)%p  # z=1 normalised
                h[m,b]+=1
        if z: vert[x]+=1
        else:
            inf+=1
            if x==0: vert+=1
    return h,vert,inf
def U3raw(f):
    # sum_{x,h1,h2,h3} prod = sum_{h1,h2} (sum_x D_{h1h2} f)^2 ; via autocorrelation of g=f f_{h1}
    p=f.shape[0]; tot=0.0
    for a in range(p):
        for c in range(p):
            g=f*np.roll(f,(-a,-c),(0,1))
            Gh=np.fft.fft2(g)
            ac=np.real(np.fft.ifft2(np.abs(Gh)**2))   # ac[h2]=sum_x g(x) g(x+h2) (up to sign of h2)
            tot+=float((ac**2).sum())
    return tot
def U3raw_1d(rows):
    p=rows.shape[1]; tot=0.0
    for k in range(p):
        g=rows*np.roll(rows,-k,1)
        ac=np.real(np.fft.ifft(np.abs(np.fft.fft(g,axis=1))**2,axis=1))
        tot+=float((ac**2).sum())
    return tot
def pen(f):
    p=f.shape[0]; tot=0.0
    dirs=[(1,t) for t in range(p)]+[(0,1)]
    for (d0,d1) in dirs:
        # coset reps: choose complement
        if d0==1: reps=[(0,c) for c in range(p)]
        else: reps=[(c,0) for c in range(p)]
        rows=np.array([[f[(r0+j*d0)%p,(r1+j*d1)%p] for j in range(p)] for (r0,r1) in reps])
        tot+=U3raw_1d(rows)
    return tot-p*float((f**8).sum())
def N3(h):
    p=h.shape[0]; f=h-h.mean(); v=(f**2).mean(); G=p*p
    Tf=U3raw(f); Tp=pen(f)
    n=lambda T: G*(T/G**4)/v**4
    return n(Tf),n(Tp),n(Tf-Tp)
def brute(f):
    p=f.shape[0]; pts=[(a,b) for a in range(p) for b in range(p)]
    tot=0; totp=0
    par=lambda u,w:(u[0]*w[1]-u[1]*w[0])%p==0
    for x in pts:
        for H in itertools.product(pts,repeat=3):
            pr=1.0
            for e in itertools.product((0,1),repeat=3):
                pr*=f[(x[0]+sum(e[i]*H[i][0] for i in range(3)))%p,(x[1]+sum(e[i]*H[i][1] for i in range(3)))%p]
            tot+=pr
            nz=[u for u in H if u!=(0,0)]
            if all(par(u,w) for u in nz for w in nz): totp+=pr
    return tot,totp
