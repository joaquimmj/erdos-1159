"""S2 (W42): exact maximum cofactor-aligned direction sets, by fibre degree g, against a null model and the
level-wise generic count.

Setting (W40 notation, k = C-1).  Line l, V in S cap l, clean directions m with E_m (defect polynomial, degree d_m)
and f_m C-secants.  Level D = e - k g (g >= 0 integer).  A direction is eligible at level D if
u_m := f_m - g = (D - d_m)/k lies in [0, umax].  Candidates for Phi(X,m): E_m * U^k, U monic of degree u_m over F_q
(all U, not only split ones).  M' is aligned iff one Phi (monic in X, coefficient of X^{D-i} of degree <= i in Y)
matches one candidate on every m in M'; level i is a polynomial of degree <= i through the |M'| level-i values.
Search: exact DFS; the first i+1 chosen directions fix level i; later directions are looked up by prefix.
Admissibility (A2*): D <= p-2 and h = e - (k-1) g <= p-2.

For each maximum found: classification "divisor type" (U_m | Psi_m for all m in M', so by Thm F the C-secant
subsets Psi_m/U_m are fibres of one dual curve L of degree g) or "rational type".
Null model: E_m redrawn (same multiplicity profile, random distinct intercepts), same u_m.
Prediction (prime fields, p not dividing k): largest M with sum over u-compositions of prod C(N_u,a_u) p^{-kappa} >= 1,
kappa = sum_{i=1}^{D} (n_i - i - 1)_+, n_i = #{m : u_m < i}  (level-wise count, Section 4 of the memo).
A2* bound at fibre degree g (Prop B): B(g) = (e-(k-1)g)(p+(k-1)g)/(mean sigma + (k-1)g).
Output: data/s2_search_{small,u2,char3}.jsonl (one record per set, line, g); run as  python3 s2_search.py small|u2|char3."""
import json, os, sys, time, random, math
from math import comb
import ff

OUT = os.path.join(ff.HERE, '..', 'data')


def lagrange_all(F, xs, ys, allx):
    """values at allx of the polynomial of degree < len(xs) through (xs, ys)."""
    out = []
    n = len(xs)
    # barycentric-free direct Lagrange (small n)
    ws = []
    for j in range(n):
        d = 1
        for l in range(n):
            if l != j:
                d = F.M[d][F.S[xs[j]][xs[l]]]
        ws.append(F.M[ys[j]][F.I[d]])
    for x in allx:
        v = 0
        for j in range(n):
            t = ws[j]
            for l in range(n):
                if l != j:
                    t = F.M[t][F.S[x][xs[l]]]
            v = F.A[v][t]
        out.append(v)
    return out


def max_aligned(F, ms, cands, D, tlimit=60.0):
    """ms: direction values; cands[j]: list of coefficient tuples (c_1..c_D).  Returns (size, witness, complete)."""
    n = len(ms)
    if D == 0:
        return n, [(j, 0) for j in range(n)], True
    LM = min(D, n)
    pref = []
    for j in range(n):
        dj = [None]
        for L in range(1, LM + 1):
            d = {}
            for ci, c in enumerate(cands[j]):
                d.setdefault(c[:L], []).append(ci)
            dj.append(d)
        pref.append(dj)
    best = [0, []]
    t0 = time.time(); state = {'complete': True}

    def rec(start, chosen, preds):
        t = len(chosen)
        if t > best[0]:
            best[0] = t; best[1] = list(chosen)
        if time.time() - t0 > tlimit:
            state['complete'] = False; return
        L = min(t - 1, D)
        for j in range(start, n):
            if t + (n - j) <= best[0]:
                return
            if L <= 0:
                opts = range(len(cands[j]))
            else:
                key = tuple(preds[i][j] for i in range(1, L + 1))
                opts = pref[j][L].get(key, [])
            for ci in opts:
                ch = chosen + [(j, ci)]
                np_ = preds
                if 1 <= t <= D:  # level t is now determined by the t+1 chosen points
                    xs = [ms[a] for a, _ in ch]; ys = [cands[a][b][t - 1] for a, b in ch]
                    np_ = preds + [lagrange_all(F, xs, ys, ms)]
                rec(j + 1, ch, np_)
                if not state['complete']:
                    return

    rec(0, [], [None])
    return best[0], best[1], state['complete']


def cand_list(F, E, u, k, D, Ucache):
    if u not in Ucache:
        Ucache[u] = [ff.ppow(F, U, k) for U in ff.all_monic(F, u)]
    out = []
    for Uk in Ucache[u]:
        c = ff.pmul(F, E, Uk)
        assert len(c) == D + 1
        out.append(tuple(c[1:]))
    return out


def poly_divides(F, A, B):
    """does monic A divide B (coefficient lists, leading first)?"""
    B = list(B)
    da, db = len(A) - 1, len(B) - 1
    if da > db:
        return False
    for i in range(db - da + 1):
        c = B[i]
        if c:
            for j in range(1, da + 1):
                B[i + j] = F.S[B[i + j]][F.M[c][A[j]]]
    return all(x == 0 for x in B[db - da + 1:])


def predict(p, D, us, k, char_k):
    """largest M with expected number of aligned M-subsets >= 1 (level-wise count)."""
    from collections import Counter
    Nu = Counter(us); ulist = sorted(Nu)
    best = 0
    Ntot = len(us)
    for M in range(1, Ntot + 1):
        tot = 0.0
        def comps(i, rem, acc):
            if i == len(ulist):
                if rem == 0:
                    yield list(acc)
                return
            for a in range(0, min(rem, Nu[ulist[i]]) + 1):
                acc.append(a); yield from comps(i + 1, rem - a, acc); acc.pop()
        for a in comps(0, M, []):
            kap = 0
            for i in range(1, D + 1):
                if char_k:
                    ni = sum(ai for uu, ai in zip(ulist, a) if not (i % k == 0 and i <= k * uu))
                else:
                    ni = sum(ai for uu, ai in zip(ulist, a) if uu < i)
                kap += max(ni - i - 1, 0)
            w = 1.0
            for uu, ai in zip(ulist, a):
                w *= comb(Nu[uu], ai)
            tot += w * p ** (-kap)
        if tot >= 1:
            best = M
    return best


def run_set(lab, q, S, C, umax, nlines, seed, tlimit, rng_null):
    G = ff.plane(q); F = ff.Field(q); p = F.p; k = C - 1
    reps = ff.line_reps(q, S)
    rng = random.Random(seed)
    if nlines and len(reps) > nlines:
        reps = rng.sample(reps, nlines)
    Ucache = {}
    recs = []
    for l, V, w in reps:
        P = ff.pencil(q, S, l, V, C)
        e = P['e']
        clean = [d for d in P['dirs'] if d['clean']]
        dd = [ff.defect_data(P, d) for d in clean]
        g = 0
        while e - k * g >= 0:
            D = e - k * g; h = e - (k - 1) * g
            if D <= q - 2 and h <= q - 2 and D <= 14:
                el = [(d, x) for d, x in zip(clean, dd) if 0 <= x['fm'] - g <= umax]
                if el:
                    ms = [d['m'] for d, _ in el]; us = [x['fm'] - g for _, x in el]
                    cands = [cand_list(F, x['E'], u, k, D, Ucache) for (_, x), u in zip(el, us)]
                    size, wit, comp = max_aligned(F, ms, cands, D, tlimit)
                    # classify witness
                    divtype = None
                    if wit:
                        divtype = True
                        for j, ci in wit:
                            x = el[j][1]; u = us[j]
                            if u == 0:
                                continue
                            U = ff.all_monic(F, u)[ci]
                            if not poly_divides(F, U, ff.from_roots(F, x['Fm'])):
                                divtype = False; break
                    # null model
                    nulls = []
                    for _ in range(2):
                        ncands = []
                        for (d, x), u in zip(el, us):
                            prof = []
                            for c, n in enumerate(d['n']):
                                prof.append((n - 1) % k)
                            eps = [t for t in prof if t]
                            pos = rng_null.sample(range(q), len(eps))
                            roots = []
                            for c, t in zip(pos, eps):
                                roots += [c] * t
                            ncands.append(cand_list(F, ff.from_roots(F, roots), u, k, D, Ucache))
                        nulls.append(max_aligned(F, ms, ncands, D, tlimit)[0])
                    sig = sum(x['sigma'] for _, x in el) / len(el)
                    B = (e - (k - 1) * g) * (q + (k - 1) * g) / (sig + (k - 1) * g)
                    pred = predict(p, D, us, k, char_k=(p == k or k % p == 0)) if D > 0 else len(el)
                    rec = dict(set=lab, q=q, line=l, w=P['w'], e=e, g=g, D=D, h=h, n_elig=len(el),
                               u_hist={str(u): us.count(u) for u in sorted(set(us))}, max=size, complete=comp,
                               null=nulls, pred=pred, B=round(B, 2), divisor_type=divtype)
                    recs.append(rec)
            g += 1
    return recs


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'small'
    rng_null = random.Random(4242)
    plan = {
        'small': [('q7_cap4', 2, 0, 5), ('q7_cap4_k5_s16', 2, 0, 5), ('q7_cap4_k5_s17', 2, 0, 5),
                  ('q7_cap4_k6_s19', 2, 0, 5), ('q7_cap4_k6_s20', 2, 0, 5),
                  ('q11_cap4_Klein', 1, 0, 10), ('q13nm_arc28_4external', 1, 0, 10),
                  ('q13nm_set29_one_8secant', 1, 0, 10), ('q13_cap5', 1, 60, 10),
                  ('q17_nm_s36_seed1', 1, 0, 10), ('q17_cap5', 1, 0, 10), ('q19_cap5', 1, 0, 10),
                  ('q19_nm_s41_seed1', 1, 0, 10)],
        'u2': [('q11_cap4_Klein', 2, 30, 20), ('q13nm_arc28_4external', 2, 20, 20)],
        'char3': [('q9_set0', 1, 0, 10), ('q9_set6', 1, 0, 10), ('q9_set10', 1, 0, 10), ('q9_set20', 1, 0, 10),
                  ('q27_54set', 1, 8, 20)],
    }[which]
    W = {lab: (q, S, C) for lab, q, S, C in ff.witnesses()}
    fn = os.path.join(OUT, f's2_search_{which}.jsonl')
    with open(fn, 'w') as fh:
        for lab, umax, nlines, tl in plan:
            q, S, C = W[lab]
            t0 = time.time()
            recs = run_set(lab, q, S, C, umax, nlines, 7, tl, rng_null)
            for r in recs:
                r['umax'] = umax
                fh.write(json.dumps(r) + '\n')
            fh.flush()
            # summary by g
            byg = {}
            for r in recs:
                b = byg.setdefault(r['g'], [0, 0, 0, 0, 1e9])
                b[0] = max(b[0], r['max']); b[1] = max(b[1], max(r['null'])); b[2] = max(b[2], r['pred']); b[3] += 1
                b[4] = min(b[4], r['B'])
            inc = sum(not r['complete'] for r in recs)
            print(lab, f'umax={umax}', f'{time.time() - t0:.0f}s', 'incomplete', inc,
                  ' '.join(f'g{g}:max{v[0]}/null{v[1]}/pred{v[2]}/minB{v[4]:.1f}({v[3]})' for g, v in sorted(byg.items())),
                  flush=True)


if __name__ == '__main__':
    main()
