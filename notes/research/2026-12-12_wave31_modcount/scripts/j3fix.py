"""Regular unipotent (J3) elements of PGL(3,p): Fix(J3) = number of J3-invariant (1..C)-sets.
Formula (derived in memo, Lemma 3): Fix = #{A subset F_p, 1<=|A|<=C-1 : for all w,
  1 <= sum_{a in A} (1 + chi(w-a)) <= C }  (chi(0)=0).
Part 1: cross-check formula vs direct DFS (./count with J3 cycles as blocks) for p=5,7,11.
Part 2: scan primes to find the last prime with Fix(J3)>0, for C=4,5,6 (orbit-reduced search:
  A ~ A+t and A ~ sA for s a nonzero square give the same answer)."""
import sys, os, subprocess, itertools
from plane import plane, perm_of
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")

def chi_table(p):
    sq = {(x * x) % p for x in range(1, p)}
    return [0 if w == 0 else (1 if w in sq else -1) for w in range(p)]

def valid(A, p, C, ch):
    for w in range(p):
        s = sum(1 + ch[(w - a) % p] for a in A)
        if s < 1 or s > C: return False
    return True

def fix_formula(p, C):
    ch = chi_table(p); cnt = 0
    for k in range(1, C):
        for A in itertools.combinations(range(p), k):
            if valid(A, p, C, ch): cnt += 1
    return cnt

def fix_direct(p, C):
    P, lines, idx, Ad, M = plane(p)
    g = perm_of([[1, 1, 0], [0, 1, 1], [0, 0, 1]], p, P, idx, Ad, M)
    n = len(P); sn = [False] * n; cs = []
    for i in range(n):
        if not sn[i]:
            c = []; j = i
            while not sn[j]: sn[j] = True; c.append(j); j = g[j]
            cs.append(c)
    fn = os.path.join(DATA, f"tmp_j3_{p}")
    with open(fn, "w") as f:
        f.write(f"{len(cs)}\n")
        for c in cs: f.write(f"{len(c)} " + " ".join(map(str, c)) + "\n")
    with open(os.path.join(DATA, f"tmp_j3_{p}.inc"), "w") as f:
        f.write(f"{n}\n")
        for l in lines: f.write(f"{len(l)} " + " ".join(map(str, l)) + "\n")
    out = subprocess.run([os.path.join(HERE, "count"), os.path.join(DATA, f"tmp_j3_{p}.inc"), str(C), fn],
                         capture_output=True, text=True).stdout
    return int(out.split()[1])

def exists_reduced(p, C):
    """Any valid A? WLOG 0 in A; and if |A|>=2, second element in {1, nonsquare rep}."""
    ch = chi_table(p)
    nonsq = next(x for x in range(2, p) if ch[x] == -1) if p > 2 else None
    for k in range(1, C):
        if k == 1:
            if valid((0,), p, C, ch): return (0,)
            continue
        for b in (1, nonsq):
            rest = [x for x in range(1, p) if x != b]
            for R in itertools.combinations(rest, k - 2):
                A = (0, b) + R
                if valid(A, p, C, ch): return A
    return None

if __name__ == "__main__":
    for p, C in [(5, 4), (7, 4), (7, 5), (7, 6), (11, 4), (11, 5), (11, 6), (13, 5)]:  # C < p only
        print(f"p={p} C={C} Fix(J3): formula {fix_formula(p, C)}  direct {fix_direct(p, C)}", flush=True)
    primes = [x for x in range(5, 260) if all(x % d for d in range(2, int(x ** .5) + 1))]
    for C, pmax in [(4, 260), (5, 260), (6, 140)]:  # Weil makes p>=61 (C=4), p>=419 (C=5) automatic; see j3scan5.py
        last = None; out = []
        for p in primes:
            if p <= C or p > pmax: continue
            A = exists_reduced(p, C)
            out.append((p, A is not None))
            if A is not None: last = (p, A)
        print(f"C={C}: primes with a J3-invariant (1..C)-set: {[p for p, e in out if e]}; last witness {last}", flush=True)
