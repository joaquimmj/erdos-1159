import json
from pg2 import GF2r
from verify_witnesses import convert
F, P, C, S = convert("PG32_c5")
mul=F.mul; q=F.q
G = {int(k): v for k,v in json.load(open("pg32_normal.json")).items()}
def L(x,y):
    u = mul(y,y)^y
    return mul(u,u) ^ mul(mul(x,x)^x, u)
H = {}
for x,V in G.items():
    hs = {L(x,y) for y in V}; assert len(hs)==1; H[x]=hs.pop()
print("h(x) logs:", {F.log[x]: (F.log[h] if h else '-') for x,h in sorted(H.items(), key=lambda t:F.log[t[0]])})
for k in range(q-1):
    for c in range(1,q):
        if all(H[x]==mul(c,F.pw(x,k)) for x in H): print("h = c x^k: c=%d k=%d"%(c,k))
# u = y^2+y ranges over ker Tr ; equation u^2 + (x^2+x) u = h(x)
for x in sorted(H, key=lambda t:F.log[t]):
    xx = mul(x,x)^x
    print("x log %2d  Tr(x)=%d  h/(x^2+x)^2 log=%s Tr(h/(x^2+x)^2)=%d" % (F.log[x], F.tr(x),
          F.log[mul(H[x], F.inv[mul(xx,xx)])], F.tr(mul(H[x], F.inv[mul(xx,xx)]))))
