# independent check of Lemma M: N0 = #lines missing all F_q-points of k distinct smooth cubics vs 3^-k (q^2+q+1)
import random, itertools, sys
import numpy as np
def gf(q):
    # returns add, mul tables for GF(q), q=p or p^r small
    for p in range(2,q+1):
        r=0;n=1
        while n<q: n*=p;r+=1
        if n==q and all(p%d for d in range(2,p)): break
    if r==1:
        A=np.add.outer(np.arange(q),np.arange(q))%q; M=np.multiply.outer(np.arange(q),np.arange(q))%q; return p,A,M
    # find irreducible monic poly of degree r over F_p
    def polymulmod(a,b,mod):
        res=[0]*(2*r-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): res[i+j]=(res[i+j]+x*y)%p
        for d in range(len(res)-1,r-1,-1):
            c=res[d]
            if c:
                for i in range(r+1): res[d-r+i]=(res[d-r+i]-c*mod[i])%p
        return res[:r]
    for coeffs in itertools.product(range(p),repeat=r):
        mod=list(coeffs)+[1]
        # irreducible if no roots and (r<=3) suffices
        if all(sum(c*pow(x,i,p) for i,c in enumerate(mod))%p for x in range(p)): break
    els=list(itertools.product(range(p),repeat=r))
    ix={e:i for i,e in enumerate(els)}
    A=np.array([[ix[tuple((a+b)%p for a,b in zip(x,y))] for y in els] for x in els])
    M=np.array([[ix[tuple(polymulmod(list(x),list(y),mod))] for y in els] for x in els])
    return p,A,M
def run(q,mode,ks,trials,seed=1):
    p,A,M=gf(q); rng=random.Random(seed)
    zero=0; one=[i for i in range(q) if all(M[i,j]==j for j in range(q))][0]
    pts=[(one,y,z) for y in range(q) for z in range(q)]+[(0,one,z) for z in range(q)]+[(0,0,one)]
    P=np.array(pts)
    n=len(pts)
    def mul(a,b): return M[a,b]
    def add(a,b): return A[a,b]
    # incidence: line L (same coords) contains point P iff sum L_i P_i = 0
    inc=np.zeros((n,n),bool)
    for i,l in enumerate(pts):
        s=add(add(M[l[0],P[:,0]],M[l[1],P[:,1]]),M[l[2],P[:,2]]); inc[i]=(s==0)
    # monomials of cubic
    mons=[(a,b,3-a-b) for a in range(4) for b in range(4-a)]
    def powv(v,e):
        r=np.full_like(v,one)
        for _ in range(e): r=M[r,v]
        return r
    monv=[M[M[powv(P[:,0],a),powv(P[:,1],b)],powv(P[:,2],c)] for a,b,c in mons]
    def evalc(co):
        s=np.zeros(n,int)
        for c,m in zip(co,monv): s=A[s,M[c,m]]
        return s
    # singular check: gradient vanishing at a point over F_q only (approximation: no F_q singular point) -- for primes use Hesse
    def partials_zero(co):
        # numeric derivative via formal: d/dx of x^a y^b z^c = a x^(a-1)...
        g=[]
        for var in range(3):
            s=np.zeros(n,int)
            for c,(a,b,cc) in zip(co,mons):
                e=[a,b,cc]
                if e[var]==0: continue
                coef=c
                for _ in range(e[var]-1): coef=A[coef,c] if False else coef
                # multiply coefficient by integer e[var] (mod p) via repeated addition
                cm=0
                for _ in range(e[var]%p): cm=A[cm,c]
                e2=e.copy(); e2[var]-=1
                term=M[M[powv(P[:,0],e2[0]),powv(P[:,1],e2[1])],powv(P[:,2],e2[2])]
                s=A[s,M[cm,term]]
            g.append(s)
        return g
    out={}
    for k in ks:
        rs=[]
        for t in range(trials):
            curves=[];seen=set()
            while len(curves)<k:
                if mode=='hesse':
                    tt=rng.randrange(q)
                    if tt in seen or (tt**3-27)%q==0: continue
                    seen.add(tt)
                    # x^3+y^3+z^3 - tt xyz : coefficients order mons
                    co=[0]*len(mons)
                    for i,(a,b,c) in enumerate(mons):
                        if (a,b,c) in [(3,0,0),(0,3,0),(0,0,3)]: co[i]=1
                        if (a,b,c)==(1,1,1): co[i]=(-tt)%q
                    v=evalc(co)
                else:
                    co=[rng.randrange(q) for _ in mons]
                    if tuple(co) in seen: continue
                    v=evalc(co)
                    g=partials_zero(co)
                    if np.any((v==0)&(g[0]==0)&(g[1]==0)&(g[2]==0)): continue  # F_q-singular point
                    if (v==0).sum()==0: continue
                    seen.add(tuple(co))
                curves.append(v==0)
            on=np.zeros(n,bool)
            for c in curves: on|=c
            miss=(~(inc[:,on].any(1))).sum()
            rs.append(miss/(n*3.0**-k))
        out[k]=(np.mean(rs),np.std(rs)/np.sqrt(trials),len(rs))
    return out
if __name__=="__main__":
    q=int(sys.argv[1]);mode=sys.argv[2];tr=int(sys.argv[3])
    o=run(q,mode,[1,2,3,4],tr)
    print(q,mode,{k:("%.3f±%.3f"%(m,s)) for k,(m,s,n) in o.items()})
