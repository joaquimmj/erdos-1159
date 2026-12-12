import sys, os, json, numpy as np
from scan import divisors, orbits_frob, groups
from scan2 import rows, LO, HI
RS = int(os.environ.get('RS', '40'))
def frob_reps(p):
    N = p*p+p+1; i = np.arange(N, dtype=np.int64)
    a = i; b = i*p % N; c = b*p % N
    rep = np.minimum(np.minimum(a, b), c)
    reps = np.nonzero(rep == i)[0]
    fixed = reps[(b[reps] == reps)]; triple = reps[(b[reps] != reps)]
    return fixed, triple
def rand_D(p, fixed, triple, rng):
    N = p*p+p+1; k = (p+1)//3; r = (p+1) - 3*k
    t = rng.choice(triple, k, replace=False)
    D = np.concatenate([t, t*p % N, t*p*p % N, rng.choice(fixed, r, replace=False) if r else np.array([], np.int64)])
    assert len(np.unique(D)) == p+1
    return D
def run(p):
    N = p*p+p+1; rng = np.random.default_rng(1000+p); out = []
    subs = []
    for d in divisors(N):
        m = N//d
        if m == 1: continue
        if LO*p <= d <= HI*p: subs.append((d, m, 0, None))
        if p % m != 1:
            orbs = orbits_frob(m, p)
            sel = [o for o in orbs if LO*p <= len(o)*d <= HI*p]
            if sel: subs.append((d, m, 1, sel))
    if not subs: return []
    fixed, triple = frob_reps(p)
    caps = {(d, f): [] for d, m, f, s in subs}
    for _ in range(RS):
        D = rand_D(p, fixed, triple, rng)
        for d, m, f, sel in subs:
            L = np.bincount(D % m, minlength=m).astype(np.int16)
            if f == 0: caps[(d, f)].append(int(L.max()) if L.min() >= 1 else 99)
            else:
                A = rows(L, sel, m); ok = A.min(1) >= 1
                caps[(d, f)].append(int(A.max(1)[ok].min()) if ok.any() else 99)
    return [dict(p=p, d=d, f=f, caps=caps[(d, f)]) for d, m, f, s in subs]
if __name__ == '__main__':
    from multiprocessing import Pool
    ps = sorted([q for q in range(3, 2004) if groups.isprime(q)], key=lambda q: -q)
    with Pool(3) as pool, open('symrand.jsonl', 'w') as fo:
        for recs in pool.imap_unordered(run, ps):
            for r in recs: fo.write(json.dumps(r) + '\n')
