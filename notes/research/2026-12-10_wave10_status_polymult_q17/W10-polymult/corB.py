# Corollary B check: cap-4 profiles (t1..t4 >=0 integers, standard eqs) with T1 constraint t2+t3>=q-1 (3 does not divide q).
# For each family (k,dir) compute max x over integer profiles and compare with Theorem-A threshold
#   need x > X - 1 - q(q+1)/(2X) for the multiplicity method to possibly refute.
import math, sys
def profiles(q,s):
    N=q*q+q+1
    # param by t4: t3 = ?, from eqs: t1+t2+t3+t4=N, t1+2t2+3t3+4t4=s(q+1), t2+3t3+6t4 = s(s-1)/2
    E1=N; E2=s*(q+1); E3=s*(s-1)
    if E3%2: return
    E3//=2
    # subtract: (2)-(1): t2+2t3+3t4 = E2-E1 =: A ; (3): t2+3t3+6t4 = E3 ; => t3+3t4 = E3-A
    A=E2-E1; Bv=E3-A
    for t4 in range(0, Bv//3+1):
        t3=Bv-3*t4; t2=A-2*t3-3*t4; t1=E1-t2-t3-t4
        if min(t1,t2,t3)>=0: yield (t1,t2,t3,t4)
def check(q, useT1=True):
    N=q*q+q+1; worst=None; nprof=0
    for s in range(q+2, 3*(q+1)+2):
        mbar=s*(q+1)/N; var=q*s*(N-s)/N**2
        for t in profiles(q,s):
            if useT1 and t[1]+t[2] < q-1: continue
            nprof+=1
            for k in range(1,5):
                for up in (True,False):
                    r=(k-mbar) if up else (mbar-k)
                    if r<=0: continue
                    X=N*var/(var+r*r)
                    x=sum(t[j-1] for j in range(1,5) if ((j>=k) if up else (j<=k)))
                    margin = x-(X-1-q*(q+1)/(2*X))
                    if worst is None or margin>worst[0]: worst=(margin,s,k,up,t,round(X,2))
    return nprof,worst
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    bad=[]
    for q in range(lo,hi):
        if q%3==0: continue
        n,w=check(q)
        if w and w[0]>0: bad.append((q,w))
        if q%100==0 or q<30: print(q,n,w,flush=True)
    print("q with possible bite (margin>0):",bad[:20],len(bad))
