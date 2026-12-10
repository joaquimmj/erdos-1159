import numpy as np, itertools, sys
q=int(sys.argv[1]); p=q  # prime only
pts=[]
for x in range(p):
  for y in range(p): pts.append((x,y,1))
for x in range(p): pts.append((x,1,0))
pts.append((1,0,0))
N=len(pts); idx={v:i for i,v in enumerate(pts)}
def norm(v):
  v=[a%p for a in v]
  for a in reversed(v):
    if a: inv=pow(a,p-2,p); return tuple(c*inv%p for c in v)
lines=[]
for l in pts:
  lines.append(frozenset(i for i,v in enumerate(pts) if sum(a*b for a,b in zip(l,v))%p==0))
lineof={}
for L in lines:
  for a,b in itertools.combinations(sorted(L),2): lineof[(a,b)]=L
def ln(a,b): return lineof[(min(a,b),max(a,b))]
D=(24*q+9)**.5
for s in [(4*q+5-D)/2,(4*q+5+D)/2]:
  K=s*(s-1)/N
  y1=s/N; y2=K/(N-1); y3c=2*K/((q+1)*q*(q-1)); y3t=K*(s-4)/(q**3*(q+1))
  y4c=2*K/((q+1)*q*(q-1)*(q-2)); y31=2*K*(s-4)/((q+1)*q**3*(q-1)); yQ=K*(s-4)*(s-9)/(q**3*(q+1)*(q-1)**2)
  def y(T):
    T=list(T); k=len(T)
    if k==0: return 1.
    if k==1: return y1
    if k==2: return y2
    if k==3: return y3c if T[2] in ln(T[0],T[1]) else y3t
    # k==4: count collinear triples
    c=sum(1 for a,b,c_ in itertools.combinations(T,3) if c_ in ln(a,b))
    if c==4: return y4c
    if c==1: return y31
    if c==0: return yQ
    raise
  idxs=[()]+[(i,) for i in range(N)]+list(itertools.combinations(range(N),2))
  n=len(idxs); M=np.empty((n,n))
  cache={}
  for i,I in enumerate(idxs):
    for j in range(i,n):
      T=tuple(sorted(set(I)|set(idxs[j])))
      v=cache.get(T)
      if v is None: v=y(T); cache[T]=v
      M[i,j]=M[j,i]=v
  ev=np.linalg.eigvalsh(M)
  print(q,round(s,4),'min eig',ev[0],'max',ev[-1])
  # SA on all 4-subsets types & smaller via samples
  bad=0
  import random
  for B in [tuple(random.sample(range(N),k)) for k in (1,2,3,4) for _ in range(3000)]+[tuple(sorted(list(lines[0]))[:4]),tuple(sorted(list(lines[0]))[:3])+(next(i for i in range(N) if i not in lines[0]),)]:
    for r in range(len(B)+1):
      for Tt in itertools.combinations(B,r):
        rest=[b for b in B if b not in Tt]; val=0
        for m in range(len(rest)+1):
          for U in itertools.combinations(rest,m): val+=(-1)**m*y(tuple(sorted(Tt+U)))
        if val< -1e-12: bad+=1
  print(' SA violations',bad)
