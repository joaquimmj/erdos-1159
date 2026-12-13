import sys; sys.path.insert(0,'.')
from gf import *
F=GF(3,[2,2,0,1])  # x^3+2x+2
pts,idx,norm,inc=plane(F); N=len(pts); print('q',F.q,'N',N, 'g',F.g)
def pw(a,e):
    r=1
    for _ in range(e): r=F.mul[r,a]
    return r
g=F.g
for variant in ['torus','full']:
    S=set()
    for x in range(F.q):
        if variant=='torus' and x==0: continue
        S.add(idx[(x,pw(x,3),1)]); S.add(idx[(x,F.mul[g,pw(x,3)],1)])
    S.add(idx[(1,0,0)]); S.add(idx[(0,1,0)] if (0,1,0) in idx else idx[norm((0,1,0))])
    v=np.zeros(N,bool); v[list(S)]=True
    L=inc[:,v].sum(1); print(variant,len(S),'loads',np.bincount(L,minlength=5))
    if variant!='torus': continue
    # H_{s,t}: diag(a^s,a^t,1)
    for (s,t) in [(1,3),(1,2),(1,5),(2,3),(1,9)]:
        perms=[]
        for a in range(1,F.q):
            perm=np.array([idx[norm((int(F.mul[pw(a,s),P[0]]),int(F.mul[pw(a,t),P[1]]),P[2]))] for P in pts])
            perms.append(perm)
        H=len(set(tuple(p) for p in perms))
        E=np.mean([ (v & v[np.argsort(p)]).sum() for p in perms])/len(S)
        # line action: line l -> h l; compute L(h l) via image of point sets
        Fr=[]
        for p in perms:
            # line j image: points perm[pts on j]; find line index via inc
            Lh=np.array([ L[np.where(inc[:,p[np.where(inc[j])[0][:2]]].all(1))[0][0]] for j in range(N)])
            Fr.append((Lh!=L).mean())
        print((s,t),'|H|',H,'E',round(E,4),'F',round(np.mean(Fr),4))
