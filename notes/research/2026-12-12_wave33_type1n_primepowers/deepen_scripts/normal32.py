from verify_witnesses import convert
F, P, C, S = convert("PG32_c5")
q=F.q; r=F.r; mul=F.mul; inv=F.inv
fib = {}
for i in S:
    x,y,z = P.pts[i]
    if x==1 and z:
        iz=inv[z]; fib.setdefault(iz,set()).add(mul(y,iz))
best=None
for lam in range(1,q):
  for mu in range(1,q):
    for c in range(q):   # also allow a shear y' = mu*y + c*x
      G = {}
      for x,V in fib.items():
          G[mul(lam,x)] = {mul(mu,y) ^ mul(c, x) for y in V}
      # Frobenius invariance and V_x containing span(1,x)
      if all((mul(x,x) in G) and G[mul(x,x)] == {mul(y,y) for y in V} for x,V in G.items()) and \
         all(all((y^1) in V and (y^x) in V for y in V) for x,V in G.items()):
          best=(lam,mu,c,G); break
    if best: break
  if best: break
lam,mu,c,G = best
print("normalising map x'=%d x, y'=%d y + %d x" % (lam,mu,c))
X = sorted(G)
print("X logs:", sorted(F.log[x] for x in X))
for k in range(1,q-1):
    for t in (0,1):
        if all(F.tr(F.pw(x,k))==t for x in X):
            print("X ⊆ {Tr(x^%d)=%d}" % (k,t))
# canonical rep of V_x mod span(1,x): try monomials c x^k
for k in range(q-1):
    for cc in range(q):
        if all((mul(cc, F.pw(x,k)) in G[x]) for x in X):
            print("V_x = c x^k + span(1,x) with c=%d, k=%d" % (cc,k))
import json
json.dump({str(x): sorted(V) for x,V in G.items()}, open("pg32_normal.json","w"))
