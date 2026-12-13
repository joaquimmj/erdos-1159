"""E2: S_r = {y = x^3} u {y = -x^3} (torus points) u {3 vertices} in PG(2, 3^r).
(a) brute force over ALL lines of PG(2,q) (direct incidence), q = 3^r, r = 1..5;
(b) for r = 7 (q = 2187): generic loads from the counting function of x -> c x^3 - alpha x, all (alpha, beta);
(c) the F_3-linear prediction: #{x : c x^3 - alpha x = beta} is 1 if alpha/c is a non-square, else 0 or 3."""
import collections, sys
from ff import GF

def brute_all_lines(F):
    q = F.q
    pts = set()
    for x in range(1, q):
        x3 = F.pw(x, 3)
        pts.add((x, x3, 1)); pts.add((x, F.neg(x3), 1))
    pts |= {(1, 0, 0), (0, 1, 0), (0, 0, 1)}
    # lines [A:B:C] : A x + B y + C z = 0, normalised
    lines = [(1, b, c) for b in range(q) for c in range(q)] + [(0, 1, c) for c in range(q)] + [(0, 0, 1)]
    loads = collections.Counter()
    for (A, B, Cc) in lines:
        cnt = 0
        for (x, y, z) in pts:
            if F.add(F.add(F.mul(A, x), F.mul(B, y)), F.mul(Cc, z)) == 0:
                cnt += 1
        loads[cnt] += 1
    return len(pts), dict(sorted(loads.items())), len(lines)

def generic_by_counting(F):
    q = F.q; law = collections.Counter(); pred_ok = True
    cubes = [F.pw(x, 3) for x in range(q)]
    for al in range(1, q):
        tot = [0] * q
        for c in (1, F.neg(1)):
            cnt = [0] * q
            for x in range(1, q):
                cnt[F.sub(F.mul(c, cubes[x]), F.mul(al, x))] += 1
            sq = F.is_square(F.mul(al, F.inv(c)))
            for be in range(1, q):
                if (cnt[be] == 1) == sq or cnt[be] not in (0, 1, 3):
                    pred_ok = False
                tot[be] += cnt[be]
        for be in range(1, q):
            law[tot[be]] += 1
    return dict(sorted(law.items())), pred_ok

if __name__ == "__main__":
    for r in range(1, 6):
        F = GF(3, r)
        npts, loads, nl = brute_all_lines(F)
        gl, ok = generic_by_counting(F)
        print(f"q=3^{r}={F.q}: |S|={npts} (2q+1={2*F.q+1}); all {nl} lines, load law {loads}; "
              f"generic law {gl}; F3-linear prediction holds: {ok}; (1..4)-set: {min(loads)>=1 and max(loads)<=4}")
        sys.stdout.flush()
    F = GF(3, 7)
    gl, ok = generic_by_counting(F)
    print(f"q=3^7=2187: generic law {gl}; F3-linear prediction holds: {ok}")
