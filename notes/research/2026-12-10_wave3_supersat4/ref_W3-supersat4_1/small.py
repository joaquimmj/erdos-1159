import itertools,random
def pg(q,add,mul,elems,zero,one):
    pts=[]
    for a in elems:
        for b in elems: pts.append((a,b,one))
    for a in elems: pts.append((a,one,zero))
    pts.append((one,zero,zero))
    lines=pts[:]  # dual coords
    def dot(x,y):
        r=zero
        for i in range(3): r=add(r,mul(x[i],y[i]))
        return r
    inc=[[i for i,P in enumerate(pts) if dot(P,L)==zero] for L in lines]
    return pts,inc
def stats(inc,S,q):
    Ss=set(S); loads=[sum(x in Ss for x in L) for L in inc]; N=len(inc); s=len(Ss)
    t=[loads.count(i) for i in range(max(loads)+1)]
    assert sum(t)==N and sum(i*c for i,c in enumerate(t))==s*(q+1) and sum(i*(i-1)*c for i,c in enumerate(t))==s*(s-1)
    if len(t)<=5:
        t+=[0]*(5-len(t)); Phi=s*s-(4*q+5)*s+4*N
        assert 6*t[0]==Phi+2*(t[0]+t[2]+t[3]) and 4*t[0]==Phi+2*(t[2]+t[3])
        assert t[0]+t[2]+t[3]-3*q-9/8 <= 3*t[0]
    return s,t
def prime(p):
    E=list(range(p)); return pg(p,lambda a,b:(a+b)%p,lambda a,b:a*b%p,E,0,1)
# local search for cap-4 blocking (t0=0, max<=4)
def ls(q,inc,seed,iters=200000):
    rnd=random.Random(seed); N=len(inc)
    ptl=[[] for _ in range(N)]
    for j,L in enumerate(inc):
        for x in L: ptl[x].append(j)
    S=set(rnd.sample(range(N),2*q)); load=[sum(x in S for x in L) for L in inc]
    cost=lambda l:(1 if l==0 else 0)+max(0,l-4)*3
    C=sum(cost(l) for l in load)
    for it in range(iters):
        if C==0: return sorted(S)
        x=rnd.randrange(N); d=-1 if x in S else 1
        dc=sum(cost(load[j]+d)-cost(load[j]) for j in ptl[x])
        if dc<=0 or rnd.random()<0.05:
            for j in ptl[x]: load[j]+=d
            S.symmetric_difference_update({x}); C+=dc
    return None
for p in (5,7,11):
    pts,inc=prime(p)
    for seed in range(20):
        S=ls(p,inc,seed)
        if S: print('p',p,'found cap4 t0=0',stats(inc,S,p)); break
    else: print('p',p,'not found')
# repo q=11 set
pts,inc=prime(11)
P=[tuple(map(int,l.split())) for l in open('/home/user/erdos-1159/results/q11_cap4.txt') if l.strip() and not l.startswith('#')]
def norm(v,p):
    for c in reversed(v):
        if c%p: inv=pow(c,p-2,p); return tuple(x*inv%p for x in v)
idx={norm(P_,11):i for i,P_ in enumerate(pts)}
S=[idx[norm(v,11)] for v in P]; print('repo q11 set',stats(inc,S,11))
# GF(9) = F3[i]/(i^2+1)
E=[(a,b) for a in range(3) for b in range(3)]
add=lambda x,y:((x[0]+y[0])%3,(x[1]+y[1])%3)
mul=lambda x,y:((x[0]*y[0]-x[1]*y[1])%3,(x[0]*y[1]+x[1]*y[0])%3)
z,o=(0,0),(1,0)
pts,inc=pg(9,add,mul,E,z,o)
sub=[i for i,P in enumerate(pts) if all(c[1]==0 for c in P)]
print('Baer',stats(inc,sub,9))
conj=lambda x:(x[0],(-x[1])%3)
def herm(P):
    r=z
    for c in P: r=add(r,mul(c,conj(c)))  # x^4 = x*conj(x) ... norm x^{q0+1}
    return r
U=[i for i,P in enumerate(pts) if herm(P)==z]
print('Unital',stats(inc,U,9))
for seed in range(5):
    S=ls(9,inc,seed)
    if S: print('q9 ls',stats(inc,S,9)); break
