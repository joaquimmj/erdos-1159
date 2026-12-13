"""Measure spectral and moment quantities on every coordinate witness file of the repo with p prime <= 101,
plus the characteristic-3 two-graph sets at q = 9, 27 and size-matched uniformly random sets.
usage (from scripts/):  python3 run_witnesses.py <repo_root> <file_list> > ../out/witness_spectral.tsv
file_list: one repo-relative path per line (generated with find over witness directories)."""
import sys, os, re, hashlib
import numpy as np
import pg, sets, measure

root, flist = sys.argv[1], sys.argv[2]
PMAX = 101
KEYS = ["size", "Lmin", "Lmax", "skew", "r3", "r4", "r5", "r6", "std_ratioF", "std_ex_max", "std_ex_ord", "std_Ebig",
        "std_Ebig_ord", "T_ratioF", "T_ex_max", "T_ex_ord", "T_Ebig", "T_Ebig_ord", "T_Ebig_rand", "T_menergy",
        "T_menergy_rand", "T_nlarge", "A_maxA", "A_flatA", "maxS", "sing_ex", "sing_ord", "sing_E", "regdist"]
rx = re.compile(r'(?:^|[_/])(?:p|q|PG2_|hesse_p|hesse_sub_p|torus_p)(\d+)')


def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


cands = {}
for rel in open(flist):
    rel = rel.strip()
    base = os.path.basename(rel)
    mm = rx.search(base) or rx.search(rel.replace(os.sep, '_'))
    if not mm:
        continue
    p = int(mm.group(1))
    if not isprime(p) or p > PMAX or p < 5:
        continue
    cands.setdefault(p, []).append(rel)

print("\t".join(["label", "q", "C"] + KEYS))
rng = np.random.default_rng(12345)


def emit(label, P, S, C, lab):
    r = measure.full_report(P, S, rng, R=20, lab=lab)
    L, m = measure.moments(P, S)
    V = measure.region(C, len(S), P.q)
    r["regdist"] = measure.polydist(m[2] / m[0] ** 3, m[3] / m[0] ** 4, V)
    row = [label, str(P.q), str(C)] + [("%.4g" % r[k]) if isinstance(r[k], (float, np.floating)) else str(r[k]) for k in KEYS]
    print("\t".join(row), flush=True)


seen = set()
for p in sorted(cands):
    P = pg.Plane(p)
    lab = pg.singer_labels(P)
    for rel in sorted(cands[p]):
        try:
            S = sets.load_witness(P, os.path.join(root, rel))
        except Exception:
            S = None
        if not S or len(S) < 3:
            continue
        L = P.loads(S)
        if L.min() < 1:
            continue
        h = hashlib.sha1((str(p) + str(S)).encode()).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        C = int(L.max())
        emit(rel, P, S, C, lab)
        R = sorted(int(x) for x in rng.choice(P.N, len(S), replace=False))
        emit("RANDOM_size_of:" + os.path.basename(rel), P, R, C, lab)

for q in (9, 27):
    P = pg.Plane(q)
    lab = pg.singer_labels(P)
    g = next(x for x in range(2, q) if P.F.log[x] % 2 == 1)
    for k in ((1,) if q == 9 else (1, 2)):
        S = sets.twograph(P, k, g)
        emit(f"twograph_q{q}_sigma3^{k}", P, S, int(P.loads(S).max()), lab)
    R = sorted(int(x) for x in rng.choice(P.N, len(S), replace=False))
    emit(f"RANDOM_q{q}", P, R, 4, lab)
