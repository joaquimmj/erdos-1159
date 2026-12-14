from verify_witnesses import convert
F, P, C, S = convert("PG32_c5")
q=F.q
aff = {}
inf = []
for i in S:
    x,y,z = P.pts[i]
    if z == 0 and x==0: inf.append(("vert",))
    elif x==1 and z==0: inf.append(("dir", y))
    else:
        # pts (1,y,z) with z!=0 -> affine (1/z, y/z); here pts are (1,y,z): affine x = 1/z, y = y/z
        iz = F.inv[z]; aff.setdefault(iz, []).append(F.mul(y, iz))
print("infinite:", inf)
print("number of x-values:", len(aff))
def logs(v): return F.log[v] if v else '-'
for x in sorted(aff):
    ys = sorted(aff[x])
    # check F2-affine: closed under sum of three
    s = set(ys); closed = all((a^b^c) in s for a in ys for b in ys for c in ys)
    print("x=%2d (log %s, Tr=%d): ys=%s  affine-subspace=%s  ys/x^2 logs=%s" % (x, logs(x), F.tr(x), ys, closed,
          [logs(F.mul(y, F.inv[F.mul(x,x)])) for y in ys]))
