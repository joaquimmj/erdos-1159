import numpy as np, scipy.sparse as sp, clarabel

def svec_idx(n):
    I, J = [], []
    for j in range(n):
        for i in range(j + 1):
            I.append(i); J.append(j)
    I, J = np.array(I), np.array(J)
    scale = np.where(I == J, 1.0, np.sqrt(2.0))
    return I, J, scale

def blocks_of(m):
    out = []
    for name, ents, Ls, Us in m.psd:
        F = {}
        for e, Li in zip(ents, Ls):
            for k, c in e.items():
                F[k] = F.get(k, 0) + c * Li
        F = {k: (v + v.T) / 2 for k, v in F.items()}
        for bi, U in enumerate(Us):
            out.append((name + '/b%d' % bi, {k: U.T @ v @ U for k, v in F.items()}))
    return out

def solve(m, objective='min_s', extra_ge=(), extra_eq=(), obj_vec=None, verbose=False, settings=None, extra_keys=()):
    """returns status, value, y dict, and the solver solution object"""
    tl = list(m.types) + list(extra_keys)
    idx = {t: i for i, t in enumerate(tl)}
    n = len(tl)
    def row(e):
        r = np.zeros(n)
        for k, c in e.items(): r[idx[k]] += c
        return r
    rows_eq = [row({m.cn(frozenset()): 1})]; b_eq = [1.0]
    for e in list(m.lin_eq) + list(extra_eq):
        if e: rows_eq.append(row(e)); b_eq.append(0.0)
    rows_ge = [np.eye(n)[i] for i in range(n)]
    for e in list(m.lin_ge) + list(extra_ge):
        if e: rows_ge.append(row(e))
    A_blocks = [np.array(rows_eq), -np.array(rows_ge)]
    b = [np.array(b_eq), np.zeros(len(rows_ge))]
    cones = [clarabel.ZeroConeT(len(rows_eq)), clarabel.NonnegativeConeT(len(rows_ge))]
    m.blocks = blocks_of(m)
    for name, F in m.blocks:
        d = next(iter(F.values())).shape[0]
        I, J, sc = svec_idx(d)
        Ab = np.zeros((len(I), n))
        for k, v in F.items():
            Ab[:, idx[k]] -= v[I, J] * sc
        A_blocks.append(Ab); b.append(np.zeros(len(I)))
        cones.append(clarabel.PSDTriangleConeT(d))
    A = sp.csc_matrix(np.vstack(A_blocks))
    bb = np.concatenate(b)
    c = np.zeros(n)
    s1 = idx[m.cn(frozenset([0]))]
    if obj_vec is not None:
        c = row(obj_vec)
    elif objective == 'min_s': c[s1] = m.N
    elif objective == 'max_s': c[s1] = -m.N
    P = sp.csc_matrix((n, n))
    st = clarabel.DefaultSettings()
    st.verbose = verbose
    st.max_iter = 500
    if settings:
        for k, v in settings.items(): setattr(st, k, v)
    sol = clarabel.DefaultSolver(P, c, A, bb, cones, st).solve()
    y = {t: sol.x[i] for i, t in enumerate(tl)}
    m._sol = sol; m._idx = idx; m._A = A; m._b = bb; m._cones = cones; m._c = c
    return str(sol.status), sol.obj_val, y
