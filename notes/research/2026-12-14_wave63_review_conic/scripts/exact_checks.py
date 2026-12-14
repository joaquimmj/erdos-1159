"""Exact (finite-q) checks of the non-asymptotic statements in the external notes
defect_support.md and defect_deletion.md (research/alteration, fc1a5e3).

Generates many (1..4)-blocking sets of PG(2,q) by SAT (pysat, cardinality encodings),
for q = 4, 5, 7, 8, 11, 16 (3 does not divide q) and q = 9 as a characteristic-3 control,
and checks on each set:
  E1  8D = 24q+9-(2s-4q-5)^2                                 (identity (2))
  E2  pencil residues; class A/B/C; Z empty in A, Z subset S in B
  E3  B with Z empty  =>  D >= 5s/6
  E4  defect_deletion A:  D >= 2q-2  or  (q=1 mod 3, t3=0, D>=s)
  E5  defect_deletion B:  D < 2q-E  =>  q=1 mod 3 and t2=0
  E6  relation (3): sum_{P in Z} F(P) G(P) = 0 for every monomial G of degree 2q-2-D
  E7  private point bound (H = 1 when Z empty; else H = a min-degree curve through Z, prime q)
  E8  aggregate component bound e(2q-D-e) <= |Z| when k >= e-1 (prime q, Z nonempty)
Usage: python3 -B exact_checks.py [max_solutions_per_size]
"""
import sys, itertools, random
import numpy as np
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from plane import PG

random.seed(1)
BUDGET = 60000


def gen_sets(G, sizes, per):
    N = G.N
    out = []
    for s in sizes:
        pool = IDPool(start_from=N + 1)
        cls = []
        for l in range(N):
            lits = [int(i) + 1 for i in G.Lpts[l]]
            cls.append(lits)
            cls += CardEnc.atmost(lits, 4, vpool=pool, encoding=EncType.seqcounter).clauses
        cls += CardEnc.equals(list(range(1, N + 1)), s, vpool=pool, encoding=EncType.seqcounter).clauses
        found = 0
        with Solver(name='cd15', bootstrap_with=cls) as sol:
            # symmetry is not broken; diversity from random phases
            for it in range(per):
                ph = [v if random.random() < s / N else -v for v in range(1, N + 1)]
                sol.set_phases(ph)
                sol.conf_budget(BUDGET)
                r = sol.solve_limited()
                if r is not True:
                    if r is None:
                        print(f"  q={G.q} s={s}: budget exhausted (UNKNOWN)", flush=True)
                    break
                m = sol.get_model()
                S = [v - 1 for v in m[:N] if v > 0]
                out.append(S); found += 1
                sol.add_clause([-(v + 1) for v in S])
        print(f"  q={G.q} s={s}: {found} sets", flush=True)
    return out


def monomials(d):
    return [(i, j, d - i - j) for i in range(d + 1) for j in range(d + 1 - i)]


def powtab(F, x, e):
    r = 1
    for _ in range(e):
        r = F.mul[r, x]
    return r


def eval_mono(F, pts, mono):
    vals = []
    for (a, b, c) in pts:
        r = F.mul[F.mul[powtab(F, a, mono[0]), powtab(F, b, mono[1])], powtab(F, c, mono[2])]
        vals.append(r)
    return vals


def nullspace_modp(M, p):
    """rows = constraints; returns basis of kernel (mod prime p)."""
    M = M.copy() % p; r, c = M.shape
    piv = []; row = 0
    for col in range(c):
        pr = None
        for i in range(row, r):
            if M[i, col]:
                pr = i; break
        if pr is None:
            continue
        M[[row, pr]] = M[[pr, row]]
        M[row] = M[row] * pow(int(M[row, col]), -1, p) % p
        for i in range(r):
            if i != row and M[i, col]:
                M[i] = (M[i] - M[i, col] * M[row]) % p
        piv.append(col); row += 1
        if row == r:
            break
    free = [j for j in range(c) if j not in piv]
    basis = []
    for f in free:
        v = np.zeros(c, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i, f]) % p
        basis.append(v)
    return basis


def check_set(G, S, stats):
    q = G.q; F = G.F; N = G.N
    inS = np.zeros(N, bool); inS[S] = True
    load = G.I[:, inS].sum(axis=1)
    assert load.min() >= 1 and load.max() <= 4
    s = len(S); t2 = int((load == 2).sum()); t3 = int((load == 3).sum()); D = t2 + t3
    # E1
    assert 8 * D == 24 * q + 9 - (2 * s - 4 * q - 5) ** 2, "E1"
    defect = np.nonzero((load == 2) | (load == 3))[0]
    a = G.I[load == 2].sum(axis=0); b = G.I[load == 3].sum(axis=0)
    covered = (a + b) > 0
    Z = np.nonzero(~covered)[0]
    if q % 3 == 0:
        cls = 'char3'
    else:
        cls = 'A' if (s - (1 - q)) % 3 == 0 else ('B' if (s - 1) % 3 == 0 else 'C')
    key = (q, cls)
    st = stats.setdefault(key, {'n': 0, 'fail': {}, 'Dmin': 10 ** 9, 'Zne': 0})
    st['n'] += 1; st['Dmin'] = min(st['Dmin'], D)
    if len(Z):
        st['Zne'] += 1

    def fail(tag, info=''):
        st['fail'].setdefault(tag, []).append((s, D, t2, t3, len(Z), info))
    # E2 residues
    res = (a + 2 * b) % 3
    exp = np.where(inS, (s - 1) % 3, (s - 1 - q) % 3)
    if not (res == exp).all():
        fail('E2-residue')
    if cls == 'A' and len(Z):
        fail('E2-Z-nonempty-in-A')
    if cls == 'B' and not inS[Z].all():
        fail('E2-Z-not-in-S')
    if cls == 'char3' and len(Z) and not inS[Z].all():
        st['fail'].setdefault('(control) char3: Z not inside S', []).append((s, D, t2, t3, len(Z)))
    # E3
    if cls == 'B' and len(Z) == 0 and 6 * D < 5 * s:
        fail('E3')
    # E4 / E5
    if cls == 'A':
        if not (D >= 2 * q - 2 or (q % 3 == 1 and t3 == 0 and D >= s)):
            fail('E4')
    if cls == 'B':
        E = next(j for j in range(0, 10 ** 6) if (j + 2) * (j + 1) // 2 > s)
        if D < 2 * q - E and not (q % 3 == 1 and t2 == 0):
            fail('E5', f'E={E}')
    if q % 3 == 0:
        # report what the deletion lemma would claim, as a control
        for c2 in ('A', 'B'):
            pass
    # E6: relation (3)
    d = 2 * q - 2 - D
    if len(Z) and d >= 0 and q % 3 != 0:
        Zp = G.P[Z]
        Fv = np.ones(len(Z), dtype=int)
        for l in defect:
            lv = G.linval(l, Z)
            Fv = F.mul[Fv, lv]
        assert (Fv != 0).all()
        for mono in monomials(d):
            mv = eval_mono(F, Zp, mono)
            tot = F.sumv(F.mul[Fv, np.array(mv)])
            if tot != 0:
                fail('E6', str(mono)); break
        st['E6tested'] = st.get('E6tested', 0) + 1
    # E7 private point bound, H = 1 (Z empty)
    if len(Z) == 0 and q % 3 != 0:
        m = len(defect)
        cover = G.I[defect].sum(axis=0)
        for l in defect:
            priv = int(((cover == 1) & G.I[l]).sum())
            if priv > 0 and priv < 2 * q + 1 - m:
                fail('E7', f'priv={priv}')
        st['E7tested'] = st.get('E7tested', 0) + 1
    # E7/E8 with min-degree H, prime q
    if len(Z) and q == G.F.p and q % 3 != 0 and d >= 0:
        Zp = G.P[Z]
        for e in range(0, 40):
            mons = monomials(e)
            M = np.array([[int(np.prod([pow(int(x), k, q) for x, k in zip(P, mo)]) % q) for mo in mons] for P in Zp])
            ker = nullspace_modp(M, q)
            if ker:
                break
        H = ker[0]
        # H values at all points
        Hv = np.array([sum(int(c) * int(np.prod([pow(int(x), k, q) for x, k in zip(P, mo)])) for c, mo in zip(H, mons)) % q
                       for P in G.P])
        onH = (Hv == 0)
        m = len(defect)
        cover = G.I[defect].sum(axis=0)
        assert ((cover > 0) | onH).all()
        for l in defect:
            priv = int(((cover == 1) & G.I[l] & ~onH).sum())
            if priv > 0 and priv < 2 * q + 1 - m - e:
                fail('E7H', f'priv={priv},e={e}')
        k = (d - e + 1) // 2
        if k >= e - 1:
            if e * (2 * q - D - e) > len(Z):
                fail('E8', f'e={e}')
            st['E8tested'] = st.get('E8tested', 0) + 1
        st.setdefault('e_hist', {}).setdefault(e, 0)
        st['e_hist'][e] += 1


def main():
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    stats = {}
    qs = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [4, 5, 7, 8, 9, 11, 16]
    for q in qs:
        G = PG(q)
        lo = int(np.ceil((4 * q + 5 - np.sqrt(24 * q + 9)) / 2)); hi = int((4 * q + 5 + np.sqrt(24 * q + 9)) / 2)
        sizes = range(max(lo, q + 1), hi + 1)
        pq = per if q <= 11 else max(3, per // 8)
        print(f"q={q}: sizes {list(sizes)}", flush=True)
        sets = gen_sets(G, sizes, pq)
        if q == 7:
            S0 = [G.idx[G.normalize(tuple(map(int, l.split())))] for l in open('/home/user/erdos-1159/results/q7_cap4.txt') if l.strip() and l[0] != '#']
            sets.append(S0)
        if q == 11:
            S0 = [G.idx[G.normalize(tuple(map(int, l.split())))] for l in open('/home/user/erdos-1159/results/q11_cap4.txt') if l.strip() and l[0] != '#']
            sets.append(S0)
        for S in sets:
            check_set(G, S, stats)
    print("\nSUMMARY (q, class): #sets, min D, #Z nonempty, tests, failures")
    for k in sorted(stats):
        st = stats[k]
        print(k, st['n'], 'Dmin', st['Dmin'], 'Zne', st['Zne'], 'E6', st.get('E6tested', 0), 'E7', st.get('E7tested', 0),
              'E8', st.get('E8tested', 0), 'e_hist', st.get('e_hist', {}),
              'FAIL' if st['fail'] else 'ok', {t: v[:3] for t, v in st['fail'].items()}, {t: len(v) for t, v in st['fail'].items()})


if __name__ == '__main__':
    main()
