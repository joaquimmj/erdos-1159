"""S1 (W42): the Newton-trivial (g = 0) cofactor alignment and the Klein set.

For every witness set over a prime field and every line l meeting S (V = first point of S on l):
  * build pi_j(Y) = sum_{(a,b) in A} (b - aY)^j (exact polynomials in Y), and by Newton
    i e_i = sum_{j=1}^i (-1)^{j-1} e_{i-j} pi_j  (i <= min(e, p-1))
    the polynomial Phi_0(X,Y) = sum_i (-1)^i e_i(Y) X^{e-i}, monic, coefficient of X^{e-i} of degree <= i;
  * check Phi_0(X,m) == E_m * Psi_m^k for every clean direction m (Theorem K);
  * record the cofactor degrees u_m = f_m (= number of C-secants) and the A2* bound at g = 0,
    B0 = e p / mean(sigma_m) (Prop B with g = 0), and check B0 >= p.
Also: the collineation stabiliser of the Klein set in PGL(3,11) (order, orbits on lines and off-points) and the
per-orbit direction profiles.  Output: data/s1_newton_trivial.json."""
import json, os, itertools
import ff

OUT = os.path.join(ff.HERE, '..', 'data')


def ypoly_eval(F, P, m):
    r = 0
    for c in reversed(P):
        r = F.A[F.M[r][m]][c]
    return r


def ypadd(F, P, Q):
    n = max(len(P), len(Q)); P = P + [0] * (n - len(P)); Q = Q + [0] * (n - len(Q))
    return [F.A[a][b] for a, b in zip(P, Q)]


def ypmul(F, P, Q):  # low -> high coefficient lists in Y
    out = [0] * (len(P) + len(Q) - 1)
    for i, x in enumerate(P):
        if x:
            for j, y in enumerate(Q):
                out[i + j] = F.A[out[i + j]][F.M[x][y]]
    return out


def ypscal(F, s, P):
    return [F.M[s][x] for x in P]


def newton_phi0(P, jmax):
    """e_i(Y), i = 0..jmax (needs jmax <= p-1), from pi_j(Y) of the pencil data P."""
    F = P['F']
    lin = [[b, F.N[a]] for a, b in P['A']]  # b - aY, low -> high
    pis = [None]
    pw = [[1] for _ in lin]
    for j in range(1, jmax + 1):
        pw = [ypmul(F, w, L) for w, L in zip(pw, lin)]
        s = [0]
        for w in pw:
            s = ypadd(F, s, w)
        if j % (F.p - 1) == 0:      # sum_c c^j = -1 for (p-1) | j: power sum of N_m is pi_j + 1
            s = ypadd(F, s, [1])
        pis.append(s)
    e = [[1]]
    for i in range(1, jmax + 1):
        acc = [0]
        for j in range(1, i + 1):
            t = ypmul(F, e[i - j], pis[j])
            acc = ypadd(F, acc, t if j % 2 == 1 else ypscal(F, F.N[1], t))
        e.append(ypscal(F, F.I[F.of_int(i)], acc))
    return e


def check_line(lab, q, S, C, l, V, w):
    P = ff.pencil(q, S, l, V, C)
    F, e, k = P['F'], P['e'], P['k']
    p = F.p
    rec = dict(line=l, w=P['w'], e=e, ndirs=len(P['dirs']), nclean=sum(d['clean'] for d in P['dirs']))
    clean = [d for d in P['dirs'] if d['clean']]
    dd = [ff.defect_data(P, d) for d in clean]
    rec['profile'] = sorted([(x['dm'], x['fm']) for x in dd])
    if q != p or e > p - 1 or e < 0:
        rec['newton'] = 'n/a'
        return rec
    eis = newton_phi0(P, e)
    ok = 0
    for d, x in zip(clean, dd):
        target = ff.pmul(F, x['E'], ff.ppow(F, ff.from_roots(F, x['Fm']), k))
        phi = [ypoly_eval(F, eis[i], d['m']) if i % 2 == 0 else F.N[ypoly_eval(F, eis[i], d['m'])]
               for i in range(e + 1)]
        ok += (phi == target)
    rec['newton'] = f'{ok}/{len(clean)}'
    rec['admissible'] = e <= p - 2
    for umax in (1, 2):
        sel = [x for x in dd if x['fm'] <= umax]
        if sel:
            sig = sum(x['sigma'] for x in sel) / len(sel)
            rho = sum(x['rho'] for x in sel) / len(sel); ub = sum(x['fm'] for x in sel) / len(sel)
            h = e  # g = 0: D = e, h = (e + (k-1)e)/k
            B_cor = h * (p + e - h) / (e - rho - (k - 1) * ub)   # A2* corollary formula
            B_g = e * p / sig                                      # Prop B, g = 0 (C = 4 form)
            rec[f'aligned_umax{umax}'] = len(sel)
            rec[f'B0_umax{umax}'] = round(B_cor, 3)
            rec[f'B0g_umax{umax}'] = round(B_g, 3)
    return rec


def klein_group(S, q=11):
    """projectivities of PG(2,11) fixing S: map one ordered frame of S onto all ordered frames of S."""
    G = ff.plane(q); F = ff.Field(q); Ss = set(S)
    P = {x: [int(t) for t in G.P[x]] for x in S}

    def det(a, b, c):
        return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) % q

    def gen(t):
        return all(det(*[P[x] for x in c]) for c in itertools.combinations(t, 3))

    frame = next(t for t in itertools.permutations(S, 4) if gen(t))

    def mat(t):  # matrix with columns lambda_i * P_i, sum lambda_i P_i = P_4
        Mc = [[P[t[j]][i] for j in range(3)] for i in range(3)]
        Mi = ff._inv3(F, Mc)
        lam = ff._mv(F, Mi, P[t[3]])
        return [[F.M[Mc[i][j]][lam[j]] for j in range(3)] for i in range(3)]

    M0i = ff._inv3(F, mat(frame))
    els = []
    for t in itertools.permutations(S, 4):
        if not gen(t):
            continue
        M1 = mat(t)
        T = [[sum(M1[i][r] * M0i[r][j] for r in range(3)) % q for j in range(3)] for i in range(3)]
        good = True
        for x in S:
            y = G.idx[G.normalize(tuple(ff._mv(F, T, P[x])))]
            if y not in Ss:
                good = False; break
        if good:
            els.append(T)
    return els


def orbits(G, els, objs, act):
    seen, orbs = set(), []
    for o in objs:
        if o in seen:
            continue
        orb = {act(T, o) for T in els}
        seen |= orb; orbs.append(sorted(orb))
    return orbs


def main():
    res = {}
    for lab, q, S, C in ff.witnesses():
        if q not in (7, 11, 13, 17, 19):
            continue
        recs = [check_line(lab, q, S, C, l, V, w) for l, V, w in ff.line_reps(q, S)]
        res[lab] = recs
        adm = [r for r in recs if r.get('admissible')]
        nfail = sum(1 for r in recs if r.get('newton') not in ('n/a',) and r['newton'].split('/')[0] != r['newton'].split('/')[1])
        print(lab, 'lines', len(recs), 'newton-checked', sum(r.get('newton') != 'n/a' for r in recs),
              'failures', nfail, 'admissible (e<=p-2)', len(adm),
              'min B0/p over admissible', min([r['B0_umax2'] / q for r in adm if 'B0_umax2' in r], default=None))
    # Klein details
    lab = 'q11_cap4_Klein'
    S = next(s for l_, q, s, C in ff.witnesses() if l_ == lab)
    byw = {}
    for r in res[lab]:
        byw.setdefault(r['w'], []).append(r)
    kl = {}
    for w, rs in sorted(byw.items()):
        profs = {json.dumps(r['profile']) for r in rs}
        kl[w] = dict(lines=len(rs), e=sorted({r['e'] for r in rs}), distinct_profiles=len(profs),
                     profile=json.loads(sorted(profs)[0]), newton=sorted({r['newton'] for r in rs}),
                     aligned_u1=sorted({r.get('aligned_umax1') for r in rs}), aligned_u2=sorted({r.get('aligned_umax2') for r in rs}),
                     B0_u1=sorted({r.get('B0_umax1') for r in rs}), B0g_u1=sorted({r.get('B0g_umax1') for r in rs}))
        print('Klein w =', w, kl[w])
    els = klein_group(S)
    G = ff.plane(11); F = ff.Field(11)
    def actp(T, x):
        return G.idx[G.normalize(tuple(ff._mv(F, T, [int(t) for t in G.P[x]])))]
    Sset = set(S)
    off = [x for x in range(G.N) if x not in Sset]
    porb = orbits(G, els, off, actp)
    lines = [frozenset(int(x) for x in G.Lpts[l]) for l in range(G.N)]
    lidx = {L: i for i, L in enumerate(lines)}
    def actl(T, l):
        return lidx[frozenset(actp(T, x) for x in lines[l])]
    lorb = orbits(G, els, list(range(G.N)), actl)
    lo = [dict(size=len(o), w=len(lines[o[0]] & Sset)) for o in lorb]
    # off-point orbits: number of 4-secants through a point of each orbit
    po = []
    for o in porb:
        x = o[0]
        ls = [l for l in range(G.N) if x in lines[l]]
        po.append(dict(size=len(o), loads=sorted(len(lines[l] & Sset) for l in ls)))
    kl['group_order'] = len(els); kl['line_orbits'] = lo; kl['offpoint_orbits'] = po
    print('Klein stabiliser order', len(els)); print('line orbits', lo); print('off-point orbits', po)
    res['klein_summary'] = {str(k): v for k, v in kl.items()}
    json.dump(res, open(os.path.join(OUT, 's1_newton_trivial.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
