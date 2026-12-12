import random, itertools
def run(q,trials,dens,seed):
  random.seed(seed)
  inv=lambda a:pow(a,q-2,q)
  def norm(v):
    for x in v:
      if x%q: i=inv(x); return tuple(y*i%q for y in v)
  pts=sorted({norm(v) for v in itertools.product(range(q),repeat=3) if any(v)})
  lines=pts
  # random reps
  prep={P:tuple(random.randrange(1,q)*1 and (lambda c:tuple(c*x%q for x in P))(random.randrange(1,q))) for P in pts}
  lrep={L:(lambda c:tuple(c*x%q for x in L))(random.randrange(1,q)) for L in lines}
  dot=lambda l,P:sum(a*b for a,b in zip(l,P))%q
  cross=lambda u,v:((u[1]*v[2]-u[2]*v[1])%q,(u[2]*v[0]-u[0]*v[2])%q,(u[0]*v[1]-u[1]*v[0])%q)
  def line(P,Q): return lrep[norm(cross(P,Q))]
  cnt=bad=0
  for t in range(trials):
    S=[prep[P] for P in pts if random.random()<dens]
    Sn={norm(P):P for P in S}; s=len(S)
    nl={L:sum(1 for P in S if dot(L,P)==0) for L in lines}
    nl={lrep[L]:v for L,v in nl.items()}
    def D(A,X,n0):
      r=1
      for L in lrep.values():
        if dot(L,A)==0 and dot(L,X)!=0:
          e=nl[L]-n0; r=r*pow(dot(L,X),e%(q-1),q)%q
      return r
    def lam(P,V,l):
      c=cross(P,V)
      for a,b in zip(c,l):
        if b: return a*inv(b)%q
    def E(l,V):
      r=1
      for P in S:
        if dot(l,P)==0 and norm(P)!=norm(V): r=r*lam(P,V,l)%q
      return r
    def F(A,X,n0): return D(A,X,n0)*inv(E(line(A,X),A))%q
    for _ in range(300):
      A,B,C=random.sample(S,3)
      if dot(norm(cross(A,B)),C)==0: continue
      n0=nl[line(A,B)]
      if nl[line(B,C)]!=n0 or nl[line(C,A)]!=n0: continue
      L=F(A,C,n0)*F(B,A,n0)*F(C,B,n0)%q; R=F(A,B,n0)*F(B,C,n0)*F(C,A,n0)%q
      sg=1 if (s+1)%2==0 else q-1
      cnt+=1; bad+= (L!=sg*R%q)
  print(q,cnt,bad)
run(7,30,0.3,1); run(11,20,0.25,2); run(5,40,0.35,3); run(13,10,0.2,4)
