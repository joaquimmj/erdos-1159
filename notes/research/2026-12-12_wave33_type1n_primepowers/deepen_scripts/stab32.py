from verify_witnesses import convert
F, P, C, S = convert("PG32_c5")
q=F.q; r=F.r
fib = {}
for i in S:
    x,y,z = P.pts[i]
    if x==1 and z:
        iz=F.inv[z]; fib.setdefault(iz,set()).add(F.mul(y,iz))
X = set(fib)
X0 = X | {0}
print("X ∪ {0} closed under +:", all((a^b) in X0 for a in X0 for b in X0))
print("Tr on X:", sorted(F.tr(x) for x in X))
w = 15
print("w in all U_x:", all(((min(V)^w) in V) and all((v^w) in V for v in V) for V in fib.values()), "log w =", F.log[w], "Tr(w)=", F.tr(w))
found = []
for i in range(r):
    s = 1 << i
    for a in range(1, q):
        img = {F.mul(a, F.pw(x, s)) for x in X}
        if img != X: continue
        for b in range(1, q):
            for c in range(q):
                for d in range(q):
                    ok = True
                    for x, V in fib.items():
                        xs = F.pw(x, s)
                        x2 = F.mul(a, xs)
                        tgt = fib[x2]
                        for y in V:
                            if (F.mul(b, F.pw(y, s)) ^ F.mul(c, xs) ^ d) not in tgt:
                                ok = False; break
                        if not ok: break
                    if ok: found.append((i, a, b, c, d))
print("stabiliser elements (i,a,b,c,d) for (x,y)->(a x^(2^i), b y^(2^i)+c x^(2^i)+d):", len(found))
for f in found: print(f, "log a=%d log b=%d" % (F.log[f[1]], F.log[f[2]]))
