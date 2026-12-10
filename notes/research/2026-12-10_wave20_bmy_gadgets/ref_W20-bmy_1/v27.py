import sys,json,itertools,numpy as np
sys.path.insert(0,'scratch/atk/W19-charfilter')
from gf import PG
q=27;G=PG(q);L=[set(l) for l in G.L]
N=q*q+q+1
assert len(L)==N and all(len(l)==q+1 for l in L)
# check plane axiom: each pair of lines meet in exactly 1 point
cnt=np.zeros((N,N),int)
inc=np.zeros((N,N),bool)
for i,l in enumerate(L): inc[i,list(l)]=True
M=inc.astype(int)@inc.T.astype(int); assert (M[~np.eye(N,dtype=bool)]==1).all()
S=json.load(open('scratch/atk/W19-charfilter/sets_q27.json'))[0]
n=len(S);pos={s:i for i,s in enumerate(S)}
ld=inc[:,S].sum(1);print('n',n,'min/max load',ld.min(),ld.max())
from collections import Counter;t=Counter(ld.tolist());print(sorted(t.items()))
pts=[[pos[x] for x in L[i] if x in pos] for i in range(N) if ld[i]>=2]
r2=np.zeros(n);r3=np.zeros(n)
for on in pts:
  for i in on:
    if len(on)==2:r2[i]+=1
    if len(on)==3:r3[i]+=1
DH=t[2]+.75*t[3]-n;rho=r2+r3/2;w2=((rho-rho.mean())**2).sum()
print('DH',DH,'Delta2',r2.max(),'w2',w2,'err',w2/(n-4*r2.max()-4))
# exact min of G over a=abar+x for quadratic (b optimal => squares zero if allowed) : compute min eigen of quadratic form Q(a) excluding squares
Q=-np.eye(n)
for on in pts:
  k=len(on)
  if k==2: i,j=on;Q[i,j]+=.5;Q[j,i]+=.5
  else:
    for i,j in itertools.combinations(on,2):
      Q[i,i]+=.25;Q[j,j]+=.25;Q[i,j]-=.25;Q[j,i]-=.25
    for i in on:Q[i,i]+=(4-k)/4
one=np.ones(n);print('uniform Q(1)=',one@Q@one)
# min of a^T Q a subject to mean(a)=1
P=np.eye(n)-np.outer(one,one)/n
ev=np.linalg.eigvalsh(P@Q@P+1e6*np.outer(one,one)/n)
print('min eig on sum-zero subspace',ev.min())
# exact constrained min: a=1+x, x sum zero: Q(1)+2*1^TQx+x^TQx
B=np.linalg.svd(P)[0][:,:n-1]
H=B.T@Q@B;g=B.T@Q@one
if np.linalg.eigvalsh(H).min()>0:
  x=np.linalg.solve(H,-g);print('exact min G/abar^2 (squares dropped)',one@Q@one+g@x)
