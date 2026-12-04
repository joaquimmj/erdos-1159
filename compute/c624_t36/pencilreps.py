"""Canonical pencil types at P0 (type c = (5,1,2,6): 5 tangents, one 2-, two 3-, six 4-secants through P0).
Lines through P0 = PG(1,13): slope mu in 0..12 (line y = mu x) and INF (= L0, x = 0).
A frame = (L0, L1, L2) with tau(L0) = 1, tau(L1) = tau(L2) = 4; the Moebius map sending L0, L1, L2 to INF, 0, 1 is the
pencil action of a collineation fixing P0 (ENCODING.md §5 steps 1, 2, 5 reach every frame). We keep tau (with
tau(INF)=1, tau(0)=tau(1)=4) iff its string (tau(2), ..., tau(12)) is lexicographically minimal over all frames.
Every pencil type then has a representative kept. usage: python3 pencilreps.py > reps.txt  (lines: 'M T B2 B3')"""
import itertools
p = 13; INF = p
def mob(a, b, c, d, x):  # x -> (a x + b)/(c x + d) on PG(1,p), x in 0..p-1 or INF
    if x == INF: return INF if c == 0 else a * pow(c, -1, p) % p
    num, den = (a*x + b) % p, (c*x + d) % p
    return INF if den == 0 else num * pow(den, -1, p) % p
def frame_map(L0, L1, L2):  # Moebius f with f(L0)=INF, f(L1)=0, f(L2)=1: f(x) = [(x-L1)(L2-L0)]/[(x-L0)(L2-L1)] (cross ratio)
    # as matrix; handle INF by generic search over PGL(2,p) would be slow, so use the cross-ratio formula with care
    def f(x):
        def cr(x):
            vals = []
            # (x-L1)/(x-L0) * (L2-L0)/(L2-L1), with INF conventions
            def diff(u, v):  # returns (num) with INF treated symbolically: diff(INF, v) = 'I'
                return 'I' if INF in (u, v) else (u - v) % p
            n1, d1, n2, d2 = diff(x, L1), diff(x, L0), diff(L2, L0), diff(L2, L1)
            # terms containing INF cancel in pairs (each of x, L0, L1, L2 appears once in numerator and once in denominator)
            num = [n1, n2]; den = [d1, d2]
            numv = 1; denv = 1; ni = sum(v == 'I' for v in num); di = sum(v == 'I' for v in den)
            for v in num:
                if v != 'I': numv = numv * v % p
            for v in den:
                if v != 'I': denv = denv * v % p
            if ni > di: return INF
            if di > ni: return 0
            if denv == 0: return INF
            return numv * pow(denv, -1, p) % p
        return cr(x)
    return f
pts = list(range(p)) + [INF]
def string(tau, L0, L1, L2):
    f = frame_map(L0, L1, L2); img = {f(x): tau[x] for x in pts}
    assert len(img) == p + 1 and img[INF] == 1 and img[0] == 4 and img[1] == 4
    return tuple(img[m] for m in range(2, p))
reps = []; total = 0
for M in itertools.combinations(range(2, p), 4):
    rest = [m for m in range(2, p) if m not in M]
    for T in itertools.combinations(rest, 4):
        r2 = [m for m in rest if m not in T]
        for B2 in r2:
            B3 = tuple(m for m in r2 if m != B2)
            tau = {INF: 1, 0: 4, 1: 4}
            for m in M: tau[m] = 4
            for m in T: tau[m] = 1
            tau[B2] = 2
            for m in B3: tau[m] = 3
            total += 1
            own = tuple(tau[m] for m in range(2, p))
            ok = True
            for L0 in [x for x in pts if tau[x] == 1]:
                for L1, L2 in itertools.permutations([x for x in pts if tau[x] == 4], 2):
                    if string(tau, L0, L1, L2) < own: ok = False; break
                if not ok: break
            if ok: reps.append((M, T, B2, B3))
for M, T, B2, B3 in reps: print(','.join(map(str, M)), ','.join(map(str, T)), B2, ','.join(map(str, B3)))
import sys; print(f'{len(reps)} canonical of {total} pencil types', file=sys.stderr)
