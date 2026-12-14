import json, sys, os
from fractions import Fraction as Fr
import numpy as np
D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out') + os.sep
def stirling2(n,k):
    # S(n,k)
    S=[[0]*(n+1) for _ in range(n+1)]; S[0][0]=1
    for i in range(1,n+1):
        for j in range(1,i+1): S[i][j]=j*S[i-1][j]+S[i-1][j-1]
    return S[n][k]
def mono_to_fall(mono):
    # x^n = sum_k S(n,k) (x)_k
    d=len(mono)-1; c=[Fr(0)]*(d+1)
    for nn,a in enumerate(mono):
        for k in range(nn+1): c[k]+=a*stirling2(nn,k)
    return c
def gmax(c,a,b):
    # max over [a,b] of sum c_i mu^i
    pc=[float(x) for x in c]
    P=np.polynomial.Polynomial(pc)
    cand=[float(a),float(b)]+[r.real for r in P.deriv().roots() if abs(r.imag)<1e-12 and float(a)<=r.real<=float(b)]
    return max(P(x) for x in cand)
out=[]
for C in range(4,15):
    d=json.load(open(D+f'j0_certificate_C{C}.json'))
    fam=[[Fr(x) for x in f['mono']] for f in d['family']]
    kap=1e9; P1=0; bad=0
    cov=sorted((Fr(c['a']),Fr(c['b'])) for c in d['cells'])
    assert cov[0][0]==1 and cov[-1][1]==C and all(cov[i][1]==cov[i+1][0] for i in range(len(cov)-1))
    for cell in d['cells']:
        a,b=Fr(cell['a']),Fr(cell['b']); mono=fam[cell['F']]
        # validity
        for x in range(1,C+1):
            if sum(m*x**i for i,m in enumerate(mono))<0: bad+=1
        c=mono_to_fall(mono)
        m=-gmax(c,a,b)
        if m<=0: bad+=1
        B=1.001*float(b)
        Psi=sum(abs(float(c[i]))*5*(i+4)*B**i for i in range(2,len(c)))
        Psip=sum(abs(float(c[i]))*i*B**i for i in range(2,len(c)))
        kap=min(kap,m/(2*Psi)); P1=max(P1,2*Psip/m+1)
        deg=len(c)-1
        if deg>d['j0']: bad+=1
    out.append((C,d['j0'],kap,P1,bad))
    print(C,d['j0'],'%.5g'%kap,'%.6g'%P1,'violations',bad)
