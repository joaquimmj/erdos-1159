"""Mine a verified VeriPB (format 2.0) cutting-planes proof produced by RoundingSat + wrap_proof.py.

usage: python3 mine.py base.opb proof.pbp q C out.json
 - builds the dependency DAG (pol references, rup hints), extracts the core (ancestors of the
   UNSAT conclusion);
 - re-evaluates every core constraint exactly (integers, VeriPB normal form: positive coefficients
   on literals x / ~x, rounding up on division) and checks it against the rup lines' stated constraints;
 - records every division step (divisor, coefficient/rhs before rounding, whether the rounding
   changed anything), every saturation that changed the constraint, and the rounding depth
   (depth = max depth of inputs, +1 for each effective division/saturation inside the pol line;
   rup lines: max depth of hints, +1 unless the rup constraint is a nonnegative sum of unit hints).
Depth is an upper bound on the CG/CP rank certified by this proof only under the rup convention
stated above (see memo)."""
import sys, json, re, collections
base_fn, proof_fn, q, C, out_fn = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]

def parse_terms(toks):
    d = {}
    i = 0
    while i < len(toks):
        if toks[i] in (">=",):
            return d, int(toks[i + 1])
        a = int(toks[i]); l = toks[i + 1]; i += 2
        d[l] = d.get(l, 0) + a
    raise ValueError

def var(l): return l[1:] if l[0] == "~" else l
def neg(l): return l[1:] if l[0] == "~" else "~" + l

def normalize(terms, rhs):
    # terms: dict literal -> int (may be negative); return dict var->(lit,coef>0), rhs
    acc = {}  # var -> signed coef on positive var
    for l, a in terms.items():
        v = var(l)
        if l[0] == "~":   # a*~x = a - a*x
            rhs -= a; acc[v] = acc.get(v, 0) - a
        else:
            acc[v] = acc.get(v, 0) + a
    res = {}
    for v, a in acc.items():
        if a > 0: res[v] = a
        elif a < 0: res["~" + v] = -a; rhs += -a
    return res, rhs

def add(c1, c2):
    t = dict(c1[0]); 
    for l, a in c2[0].items(): t[l] = t.get(l, 0) + a
    return normalize(t, c1[1] + c2[1])

base = []
with open(base_fn) as f:
    for line in f:
        if line.startswith("*") or not line.strip(): continue
        toks = line.replace(";", "").split()
        t, r = parse_terms(toks)
        base.append(normalize(t, r))
nbase = len(base)

lines = {}   # id -> (kind, text)
deps = {}
nid = None
concl = None
with open(proof_fn) as f:
    for line in f:
        s = line.split()
        if not s: continue
        k = s[0]
        if k == "f":
            nid = int(s[1]); assert nid == nbase
        elif k in ("p", "pol"):
            nid += 1
            toks = s[1:]
            ds = []
            for j, tk in enumerate(toks):
                if tk.isdigit() and not (j + 1 < len(toks) and toks[j + 1] in ("*", "d")):
                    ds.append(int(tk))
            lines[nid] = ("p", toks); deps[nid] = ds
        elif k in ("rup", "u"):
            nid += 1
            body, _, hints = line.partition(";")
            toks = body.split()[1:]
            hs = [int(h) for h in hints.split()]
            lines[nid] = ("rup", toks); deps[nid] = hs
        elif k == "conclusion":
            concl = int(s[-1])
        elif k in ("del", "output", "end", "pseudo-Boolean"):
            pass
        else:
            raise ValueError(line[:80])
total_derived = len(lines)
# core
core = set(); stack = [concl]
while stack:
    i = stack.pop()
    if i in core or i <= nbase: continue
    core.add(i); stack.extend(deps[i])
core_ids = sorted(core)

val = {i + 1: base[i] for i in range(nbase)}
depth = {i + 1: 0 for i in range(nbase)}
divs = []   # (id, divisor, depth_after, changed, support, rhs_before)
sats = 0
div_examples = {}
rup_nonsum = 0
for i in core_ids:
    kind, toks = lines[i]
    if kind == "p":
        st = []
        j = 0
        while j < len(toks):
            tk = toks[j]
            if tk.isdigit() and j + 1 < len(toks) and toks[j + 1] in ("*", "d"):
                m = int(tk); op = toks[j + 1]; c, dp = st.pop()
                if op == "*":
                    st.append(((({l: a * m for l, a in c[0].items()}), c[1] * m), dp))
                else:
                    nc = {l: -(-a // m) for l, a in c[0].items()}
                    nr = -(-c[1] // m)
                    exact = all(a % m == 0 for a in c[0].values()) and c[1] % m == 0
                    newdp = dp + (0 if exact else 1)
                    divs.append((i, m, newdp, not exact, len(c[0]), c[1]))
                    if not exact and len(div_examples.setdefault(m, [])) < 4:
                        div_examples[m].append(dict(id=i, before=sorted(c[0].items(), key=lambda t: -t[1]), rhs=c[1]))
                    st.append(((nc, nr), newdp))
                j += 2; continue
            if tk.isdigit():
                st.append((val[int(tk)], depth[int(tk)]))
            elif tk[0] in "x~":
                st.append((({tk: 1}, 0), 0))
            elif tk == "+":
                b, db = st.pop(); a, da = st.pop(); st.append((add(a, b), max(da, db)))
            elif tk == "s":
                c, dp = st.pop()
                r = c[1]
                if r > 0 and any(a > r for a in c[0].values()):
                    sats += 1
                    st.append((({l: min(a, r) for l, a in c[0].items()}, r), dp + 1))
                else:
                    st.append((c, dp))
            elif tk == "w":
                c, dp = st.pop(); lit, _ = st.pop()  # VeriPB 2.0: "<var> w" weakens var
                v = var(list(lit[0].keys())[0])
                t = dict(c[0]); r = c[1]
                for l in (v, "~" + v):
                    if l in t: r -= t.pop(l)
                st.append(((t, r), dp))
            else:
                raise ValueError(tk)
            j += 1
        assert len(st) == 1, toks
        val[i], depth[i] = st[0]
    else:
        t, r = parse_terms(toks)
        c = normalize(t, r)
        val[i] = c
        hs = deps[i]
        # is c a nonnegative combination (sum with multiplicity) of unit hints? test: all lits of c are
        # unit hints and rhs <= sum of coefs
        unit_lits = {}
        for h in hs:
            hc = val[h]
            if len(hc[0]) == 1:
                (l, a), = hc[0].items()
                if hc[1] >= a: unit_lits[l] = max(unit_lits.get(l, 0), depth[h])
        if c[1] <= 0 or (all(l in unit_lits for l in c[0]) and c[1] <= sum(c[0].values())):
            depth[i] = max([unit_lits.get(l, 0) for l in c[0]] + [0])
        else:
            rup_nonsum += 1
            depth[i] = max([depth[h] for h in hs] + [0]) + 1
fin = val[concl]
assert fin[1] > sum(fin[0].values()), ("conclusion not contradictory", fin)
dh = collections.Counter(m for (_, m, _, ch, _, _) in divs if ch)
dh_all = collections.Counter(m for (_, m, _, _, _, _) in divs)
# divisor 3 steps: details
div3 = [d for d in divs if d[1] == 3 and d[3]]
res = dict(q=q, C=C, nbase=nbase, derived_total=total_derived, core_size=len(core_ids),
           core_pol=sum(1 for i in core_ids if lines[i][0] == "p"),
           core_rup=sum(1 for i in core_ids if lines[i][0] == "rup"),
           rup_not_unit_sum=rup_nonsum,
           divisions_in_core=len(divs), effective_divisions=sum(1 for d in divs if d[3]),
           effective_saturations=sats,
           divisor_hist_effective=dict(sorted(dh.items())), divisor_hist_all=dict(sorted(dh_all.items())),
           max_depth=max(depth[i] for i in core_ids), concl_depth=depth[concl],
           depth_hist=dict(sorted(collections.Counter(depth[i] for i in core_ids).items())),
           n_div3_effective=len(div3))
# support statistics of core constraints
sup = collections.Counter(len(val[i][0]) for i in core_ids)
res["core_support_max"] = max(sup)
res["core_support_hist_top"] = sorted(sup.items())[-8:]
res["preamble_rows_in_core"] = sorted(set(h for i in core_ids for h in deps[i] if nbase < h <= nbase + 2 + int(base[-1][0] and 0) + 10**9 and h not in lines))
res["preamble_used"] = sorted(set(h for i in core_ids for h in deps[i] if h in lines and lines[h][0] == "p" and h <= nbase + 2 + (q*q+q+1)))
res["div_examples"] = {str(k): v for k, v in div_examples.items()}
Nv = q * q + q + 1
rhs_c = collections.Counter(val[i][1] for i in core_ids)
res["core_rhs_max"] = max(rhs_c); res["core_rhs_hist_top"] = sorted(rhs_c.items())[:12]
res["core_support_ge_half_N"] = sum(1 for i in core_ids if 2 * len(val[i][0]) >= Nv)
div_rhs = collections.Counter(d[5] for d in divs if d[3])
res["div_rhs_before_max"] = max(div_rhs) if div_rhs else None
top = sorted(core_ids, key=lambda i: -len(val[i][0]))[:3]
res["top_support_constraints"] = [dict(id=i, depth=depth[i], rhs=val[i][1], coef_hist=sorted(collections.Counter(val[i][0].values()).items()), n_neg=sum(1 for l in val[i][0] if l[0] == '~')) for i in top]
eq = [i for i in core_ids if len(val[i][0]) >= 6 and len(set(val[i][0].values())) == 1]
res["core_equal_coef_constraints_support_ge6"] = len(eq)
res["equal_coef_examples"] = [dict(support=len(val[i][0]), coef=next(iter(val[i][0].values())), rhs=val[i][1], n_neg=sum(1 for l in val[i][0] if l[0] == '~')) for i in eq[:6]]
import random
random.seed(1)
samp = random.sample(core_ids, min(400, len(core_ids)))
json.dump([[sorted(val[i][0].items()), val[i][1], depth[i], lines[i][0]] for i in samp],
          open(out_fn.replace('.json', '_sample.json'), 'w'))
json.dump(res, open(out_fn, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('depth_hist', 'div_examples')}))
