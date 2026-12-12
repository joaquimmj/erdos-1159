# Exact check for small q (3∤q): for every cap-4 integer profile with t2+t3>=q-1 and every (b,c) with mu>=0
# (finite range forced by R < N(N+1)), every k/dir: does the two-valued multiplicity argument refute it?
import math, sys
from corB import profiles
def refutes(q,s,t):
    N=q*q+q+1
    n=[0]+list(t)  # n[j]=t_j
    bmax=q+2
    for b in range(0,bmax+1):
        cmin=-b
        cmax=int(math.isqrt(N*(N+1)//max(s,1)))+2
        for c in range(cmin,cmax+1):
            if b==0 and c==0: continue
            R=N*b*(b+1)+s*c*(2*b+c+1)
            if R>=N*(N+1): 
                if c>0: break
                continue
            D=(math.isqrt(4*R+1)-1)//2+1
            # lines with V_L>=D
            x=sum(n[j] for j in range(1,5) if b*(q+1)+c*j>=D)
            if x>=D: return (b,c,D,x)
    return None
hits=[]
for q in range(5,int(sys.argv[1])):
    if q%3==0: continue
    for s in range(q+2,3*(q+1)+2):
        for t in profiles(q,s):
            if t[1]+t[2]<q-1: continue
            r=refutes(q,s,t)
            if r: hits.append((q,s,t,r))
    print(q,len(hits),flush=True)
print(hits)
