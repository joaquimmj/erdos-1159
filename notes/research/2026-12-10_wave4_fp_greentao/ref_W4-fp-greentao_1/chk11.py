import itertools,sys
from collections import Counter
p=11
f=open('scratch/atk/W4-fp-greentao/ksttg_p11_19.txt').read().split('\n')
R=[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
print(len(R),len(set(R)))
def norm(v):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            iv=pow(v[i],p-2,p);return tuple(x*iv%p for x in v)
# all lines
L=[]
for a in range(p):
  for b in range(p): L.append((a,b,1))
for a in range(p): L.append((a,1,0))
L.append((1,0,0))
print('lines',len(L))
ld=Counter(sum(1 for P in R if sum(x*y for x,y in zip(P,l))%p==0) for l in L)
print('loads',sorted(ld.items()))
def mono(P):
    x,y,z=P;return [x**3%p,y**3%p,z**3%p,x*x*y%p,x*x*z%p,y*y*x%p,y*y*z%p,z*z*x%p,z*z*y%p,x*y*z%p]
V=[mono(P) for P in R]
def rank(rows):
    M=[r[:] for r in rows];r=0
    for c in range(10):
        pr=next((i for i in range(r,len(M)) if M[i][c]),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r];iv=pow(M[r][c],p-2,p);M[r]=[x*iv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f_=M[i][c];M[i]=[(a-f_*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
print('rank all',rank(V))
for k in (11,12):
    cnt=0
    for S in itertools.combinations(range(19),k):
        if rank([V[i] for i in S])<10:
            cnt+=1
            if k==11: break
    print(k,'subsets on a cubic:',cnt)
