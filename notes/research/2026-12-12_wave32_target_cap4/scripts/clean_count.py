"""Clean-point count: Lemma T* (extended cube-direction lemma) against the mod-3 lower bound.
Case s = p+1 (mod 3).  X = off-S points all of whose lines have load 1 or 4.
 LB: every non-clean off-S point lies on >= 2 lines of load 2 or 3 (mod-3 identity), so
     |X| >= N - s - (t2 (p-1) + t3 (p-2)) / 2.
 UB (Lemma T*, prime p): each line of load w in {1,4} carries <= (p+2f_w)/3 clean points, 3 f_w = s-w-p, so
     |X| (p+1-f1) <= t1 (p+2 f1)/3   and   |X| f1 <= t4 (p+2 f4)/3.
 Reports, per p, the s (and t4) where LB > UB (exclusion), and the ratio LB/UB at the window ends and centre."""
import sys
from skeleton import cases

def analyse(p):
    N = p*p+p+1; res = []
    seen = {}
    for (k, s, L, U) in cases(p):
        seen.setdefault(s, set()).update(range(L, U+1))
    for s, t4s in sorted(seen.items()):
        if (s - p - 1) % 3: continue
        f1 = (s-p-1)//3; f4 = (s-p-4)//3
        if f1 < 1 or f4 < 1 or f1 > p-2: continue
        worst = None
        for t4 in sorted(t4s):
            t2 = 3*t4 - (s*s-(3*p+4)*s+3*N)
            t3 = (s*s-(2*p+3)*s+2*N)//2 - 3*t4
            t1 = (s*s-(4*p+5)*s+6*N)//2 - t4
            LB = N - s - (t2*(p-1) + t3*(p-2))/2
            UB = min(t1*(p+2*f1)/3/(p+1-f1), t4*(p+2*f4)/3/f1)
            r = LB/UB
            if worst is None or r < worst[0]: worst = (r, t4, LB, UB)
        res.append((s, s-2*p, worst))
    return res

if __name__ == '__main__':
    ps = [int(x) for x in sys.argv[1:]] or [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 53, 101, 211, 503, 1009, 2003]
    for p in ps:
        res = analyse(p)
        excl = [s for s, d, w in res if w[0] > 1]
        best = max(res, key=lambda x: x[2][0])
        print('p=%d  sizes(s=p+1 mod 3)=%d  excluded(all t4)=%s  best ratio LB/UB=%.3f at s=%d (delta=%d)' %
              (p, len(res), excl, best[2][0], best[0], best[1]))
