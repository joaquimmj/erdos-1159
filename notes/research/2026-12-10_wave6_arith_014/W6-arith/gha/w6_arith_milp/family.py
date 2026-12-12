"""Explicit integer solution of the full point-profile system (P, plus minimality a1>=1 on S)
for q = 1 mod 3, q>=13, s=2q+3, t=(2N/3-3q-1, 3q+1, 0, N/3)."""
import sys
from collections import Counter
def build(q):
    assert q%3==1 and q>=13
    N=q*q+q+1; s=2*q+3; t={1:2*N//3-3*q-1,2:3*q+1,3:0,4:N//3}
    T=N*(q*q+4*q+1)//9; S1=4*N//3; R1=(q-3)*N//3
    def flat(n,S):
        m=S//n; r=S-m*n; return Counter({m:n-r,m+1:r}) if r else Counter({m:n})
    yin=flat(s,S1); zout=flat(N-s,R1)
    sq=lambda C: sum(v*v*c for v,c in C.items())
    k2=T-sq(yin)-sq(zout); assert k2>=0 and k2%2==0, k2
    k=k2//2
    # spread k disjoint pairs of the most frequent out-value v: (v,v)->(v-1,v+1), +2 each
    v=max(zout,key=lambda u:zout[u]); assert zout[v]>=2*k, (zout[v],k)
    zout[v]-=2*k; zout[v-1]+=k; zout[v+1]+=k
    xin=Counter(); zo=Counter()
    for y,c in yin.items():
        a=(2*y-q-1,2*q+2-3*y,0,y); assert a[0]>=1 and a[1]>=0; xin[a]+=c
    for z,c in zout.items():
        if c==0: continue
        a=(2*z-1,q+2-3*z,0,z); assert a[0]>=0 and a[1]>=0 and z>=0; zo[a]+=c
    return N,s,t,xin,zo
def check(q,N,s,t,xin,zo):
    assert sum(xin.values())==s and sum(zo.values())==N-s
    for a in list(xin)+list(zo): assert sum(a)==q+1
    for a in xin: assert a[1]+2*a[2]+3*a[3]==s-1
    for a in zo: assert a[1]+2*a[2]+3*a[3]==s-q-1
    for i in range(4):
        assert sum(a[i]*c for a,c in xin.items())==(i+1)*t[i+1]
        assert sum(a[i]*c for a,c in zo.items())==(q-i)*t[i+1]
        for j in range(i,4):
            lhs=sum(a[i]*a[j]*c for a,c in list(xin.items())+list(zo.items()))
            assert lhs==t[i+1]*t[j+1]+(q*t[i+1] if i==j else 0),(i,j)
    return True
if __name__=='__main__':
    lim=int(sys.argv[1]); n=0
    for q in range(13,lim,3):
        check(q,*build(q)); n+=1
    print('verified explicit integer P-layer witnesses for all q=1 mod 3, 13<=q<',lim,':',n,'values')
    N,s,t,xin,zo=build(13); print('q=13',s,t,dict(xin),dict(zo))
