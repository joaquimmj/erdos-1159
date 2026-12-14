"""(iii) Column splittings of a two-graph witness.  Input: a line 'cols=[[y1,y2],...] T=[...]' from cb_sat.py
(or a q = 9 witness via --gf).  For each slope m build the multigraph Gamma_m on F_p (vertices = lines of slope m,
edge e_x = {y1 - m x, y2 - m x} for each column x).  Facts used (solid):
  * slope m is bijective for some splitting f (one point per column) iff every component of Gamma_m has
    #edges = #vertices (unicyclic), and then exactly 2^{#components} splittings work;
  * m is bijective for both f and g = the complementary splitting iff Gamma_m is 2-regular (every line of
    slope m carries exactly 2 affine points of S).
Max |D_f| over all splittings is computed exactly: the condition for m is a system of GF(2) equations
s_x + s_y = pi_x + pi_y inside components; a set of slopes is simultaneously achievable iff the union system
is consistent; we enumerate subsets of the candidate slopes (few) from large to small.
Also reports Lemma-2-of-c1 bookkeeping: #non-vertical lines with load 2 or 3 (if C = 4: must be 2p)."""
import sys, json, re, itertools

def analyse(p, cols, T, add=None, mul=None, neg=None):
    if add is None:
        add = lambda u, v: (u + v) % p; mul = lambda u, v: (u * v) % p; neg = lambda u: (-u) % p
    res = {}
    cand = {}
    two_reg = []
    for m in range(p):
        par = list(range(p))
        def find(u):
            while par[u] != u:
                par[u] = par[par[u]]; u = par[u]
            return u
        ends = []
        deg = [0] * p
        for x in range(p):
            u = add(cols[x][0], neg(mul(m, x))); v = add(cols[x][1], neg(mul(m, x)))
            ends.append((u, v)); deg[u] += 1; deg[v] += 1
            par[find(u)] = find(v)
        comp_v, comp_e = {}, {}
        for u in range(p): comp_v[find(u)] = comp_v.get(find(u), 0) + 1
        for (u, v) in ends: comp_e[find(u)] = comp_e.get(find(u), 0) + 1
        uni = all(comp_e.get(r, 0) == comp_v[r] for r in comp_v)
        if all(d == 2 for d in deg): two_reg.append(m)
        if uni:
            # orientation: each vertex gets exactly one edge; pi_x = 0 if f(x) = cols[x][0] works
            # find one orientation by peeling leaves then walking cycles
            assign = [None] * p
            inc = [[] for _ in range(p)]
            for x, (u, v) in enumerate(ends): inc[u].append(x); inc[v].append(x)
            used = [False] * p; taken = [False] * p
            dg = [len(inc[u]) for u in range(p)]
            stack = [u for u in range(p) if dg[u] == 1]
            while stack:
                u = stack.pop()
                if taken[u]: continue
                xs = [x for x in inc[u] if not used[x]]
                if len(xs) != 1: continue
                x = xs[0]; used[x] = True; taken[u] = True
                assign[x] = 0 if ends[x][0] == u else 1
                w = ends[x][1] if ends[x][0] == u else ends[x][0]
                dg[w] -= 1
                if dg[w] == 1 and not taken[w]: stack.append(w)
            for u in range(p):
                if taken[u]: continue
                # walk the cycle through u
                cur = u
                while not taken[cur]:
                    x = next(x for x in inc[cur] if not used[x])
                    used[x] = True; taken[cur] = True
                    assign[x] = 0 if ends[x][0] == cur else 1
                    cur = ends[x][1] if ends[x][0] == cur else ends[x][0]
            # tree edges (removed by peeling) are forced; cycle edges flip together per component
            tree = set()
            dg2 = [len(inc[u]) for u in range(p)]; alive = [True] * p
            st = [u for u in range(p) if dg2[u] == 1]
            while st:
                u = st.pop()
                if not alive[u] or dg2[u] != 1: continue
                alive[u] = False
                x = next(x for x in inc[u] if x not in tree)
                tree.add(x)
                w = ends[x][1] if ends[x][0] == u else ends[x][0]
                dg2[w] -= 1
                if dg2[w] == 1: st.append(w)
            comps = {}
            for x, (u, v) in enumerate(ends):
                if x in tree: comps.setdefault(('t', x), []).append(x)
                else: comps.setdefault(find(u), []).append(x)
            cand[m] = (assign, [c for k, c in comps.items() if k[0] != 't' or isinstance(k, int)] if False else comps)
    # GF(2) consistency of a set of slopes: unknown s_x; for each (m, comp): s_x + pi_x constant on comp
    def consistent(ms):
        par = list(range(2 * p))  # node x with parity: use union-find with parity
        rank = {}
        P = list(range(p + 1)); Pp = [0] * (p + 1)   # node p = the constant 0
        def f(x):
            if P[x] == x: return x, 0
            r, q = f(P[x]); P[x] = r; Pp[x] ^= q; return r, Pp[x]
        for m in ms:
            pi, comps = cand[m]
            for key, comp in comps.items():
                if isinstance(key, tuple):      # forced tree edge: s_x + s_zero = pi_x
                    pairs = [(comp[0], p, pi[comp[0]])]
                else:
                    pairs = [(x, comp[0], pi[x] ^ pi[comp[0]]) for x in comp[1:]]
                for x, x0, need in pairs:
                    r1, a1 = f(x); r0, a0 = f(x0)
                    if r1 == r0:
                        if a1 ^ a0 != need: return False
                    else:
                        P[r1] = r0; Pp[r1] = a1 ^ a0 ^ need
        return True
    cs = sorted(cand)
    best = 0
    for r in range(len(cs), 0, -1):
        if any(consistent(sub) for sub in itertools.combinations(cs, r)):
            best = r; break
        if r > 12 and len(cs) > 16: break
    return {'cand_slopes': cs, 'max_Df': best, 'two_regular_slopes': two_reg}

if __name__ == '__main__':
    for line in open(sys.argv[1]):
        mm = re.search(r'p=(\d+) C=(\d+): SAT.*cols=(\[.*\]) T=(\[.*\])', line)
        if not mm: continue
        p, C = int(mm.group(1)), int(mm.group(2)); cols = json.loads(mm.group(3)); T = json.loads(mm.group(4))
        r = analyse(p, cols, T)
        # defect count
        loads = []
        for m in range(p):
            for b in range(p):
                loads.append(sum(1 for x in range(p) if (m * x + b) % p in cols[x]) + (m in T))
        d23 = sum(1 for l in loads if l in (2, 3))
        print(f"p={p} C={C} |T|={len(T)} T={T}: slopes bijective for some splitting {r['cand_slopes']} "
              f"(non-T: {[m for m in r['cand_slopes'] if m not in T]}); max |D_f| = {r['max_Df']}; "
              f"slopes with D_f n D_g possible (2-regular) {r['two_regular_slopes']}; "
              f"non-vertical lines of load 2 or 3: {d23} (2p = {2*p}); load histogram "
              f"{ {j: loads.count(j) for j in sorted(set(loads))} }")
