import sys, math
from plane import *
def check(q,lines,S,label=""):
    load,t,ptl,W=analyze(q,lines,S); s=len(S); N=q*q+q+1; S=set(S)
    assert max(load)<=4 and min(load)>=1, "not cap4"
    f=t[2]+t[3]
    fB=-(s*s-(4*q+5)*s+4*N)//2
    errs=[]
    if f!=fB: errs.append(("boros",f,fB))
    for P in range(N):
        r=(s-1) if P in S else (s-1-q)
        if (W[P]-r)%3: errs.append(("lemma0",P))
    cov=[any(load[j] in (2,3) for j in ptl[P]) for P in range(N)]
    D=[j for j in range(N) if load[j] in (2,3)]
    pencil=any(all(load[j] in (2,3) for j in ptl[P]) for P in range(N))
    case=None
    if (s-(1-q))%3==0:
        case='A'
        if not all(cov): errs.append("A-cover")
        if pencil and f<2*q-2: errs.append(("A-pencil",f))
        if f< min(2*q-2, q+math.sqrt(q)+1): errs.append(("A-bound",f))
    elif (s-1)%3==0:
        case='B'
        if not all(cov[P] for P in range(N) if P not in S): errs.append("B-cover")
        if f*(q-1) < N-s: errs.append(("B-bound",f))
        if t[2]>=1 and t[2]+t[3]/2<q and q%3==1: errs.append(("B-local",t))
    else:
        case='C'
        if not all(cov[P] for P in S): errs.append("C-cover")
        for P in range(N):
            if P not in S:
                k=sum(load[j] in (2,3) for j in ptl[P])
                if k==1: errs.append(("C-out1",P))
        if 3*f<4*q-4: errs.append(("C-bound",f))
        if t[3]==0 and f<2*q-1: errs.append(("C-t3=0",f))
        if t[2]==0 and f<2*q-3: errs.append(("C-t2=0",f))
        if t[2]>=1 and q-1>t[3]+(t[2]-1)/2: errs.append(("C-loc1",t))
        if t[3]>=1 and q-2>t[2]+(t[3]-1)/2: errs.append(("C-loc2",t))
    if f<q-1: errs.append(("f<q-1",f))
    if abs(s-(2*q+2.5))>0.5*math.sqrt(16*q+17): errs.append("window")
    return case,s,t[1:5],f,pencil,errs
