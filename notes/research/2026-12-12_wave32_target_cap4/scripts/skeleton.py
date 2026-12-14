"""General-q skeleton of the PG(2,13) case analysis (paper/pg13 Sec. 2) and the applicability
ranges of the hand lemmas, as functions of q.  Pure arithmetic (no plane needed).
Usage: python3 skeleton.py [q ...]"""
import sys, math

def cases(q):
    N = q*q+q+1
    out = []
    for s in range(1, 4*(q+1)):
        if s*s - (4*(q+1)+1)*s + 4*N > 0: continue          # moment bound (Prop. quad, C=4)
        A = s*s - (3*q+4)*s + 3*N                           # t2 = 3 t4 - A
        B2 = s*s - (2*q+3)*s + 2*N                          # t3 = B2/2 - 3 t4
        C2 = s*s - (4*q+5)*s + 6*N                          # t1 = C2/2 - t4
        L = max(0, -(-A // 3)); U = min(B2 // 6, C2 // 2)
        if B2 % 2 or C2 % 2: continue
        for k in range(0, q+2):
            if not (1+3*k <= s <= 1+3*k+2*(q-k)): continue
            hi = min(U, (k*s)//4)
            if L <= hi: out.append((k, s, L, hi))
    return out

def ranges(q):
    """s-ranges (inclusive) where each tool is non-vacuous / applicable (C=4, minimal sets)."""
    r = {}
    r['window_moment'] = [s for s in range(1, 4*q+5) if (2*s-4*q-5)**2 <= 24*q+9]
    r['window_T1'] = [s for s in r['window_moment'] if (2*s-4*q-5)**2 <= 16*q+17]
    # Lemma P: P1 nonvacuous iff 2q+1-s >= 2 (beyond the one tangent of minimality);
    # P2 nonvacuous iff e = s-q-1 < floor((s-1)/2); P3 iff e-1 < floor((s-1)/3)
    r['P1'] = [s for s in r['window_moment'] if 2*q+1-s >= 2]
    r['P2'] = [s for s in r['window_moment'] if s-q-1 < (s-1)//2]
    r['P3'] = [s for s in r['window_moment'] if s-q-2 < (s-1)//3]
    # Lemma Delta: some w in 1..4 with 2 <= s-w-q <= q-2 and s < 3q+3-2w
    r['Delta'] = [s for s in r['window_moment'] if any(2 <= s-w-q <= q-2 and s < 3*q+3-2*w for w in range(1, 5))]
    # Delta not implied by point counting: (q+1-w)*floor(2e/3) > e(e-1) for some admissible w
    r['Delta_eff'] = [s for s in r['window_moment'] if any(2 <= s-w-q <= q-2 and s < 3*q+3-2*w
                      and (q+1-w)*((2*(s-w-q))//3) > (s-w-q)*(s-w-q-1) for w in range(1, 5))]
    # Lemma T: some w with s-w-q = 3f, 1 <= f, 3f <= q-2
    r['T'] = [s for s in r['window_moment'] if any((s-w-q) >= 3 and (s-w-q) % 3 == 0 and s-w-q <= q-2 for w in range(1, 5))]
    # Ball t-fold bound on U = lines of load >= 2 (W28-p6): s <= 2q+1
    r['BallU'] = [s for s in r['window_moment'] if s <= 2*q+1]
    return r

def fmt(L):
    return '[%d,%d]' % (L[0], L[-1]) if L else '[]'

if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 101, 211, 1009]
    print('q | #cases(k,s) | k-range | moment window | T1 window | P1 | P2 | P3 | Delta | Delta_eff | T | BallU | core_up = T1 window minus all tools')
    for q in qs:
        c = cases(q); ks = sorted({k for k, *_ in c})
        r = ranges(q)
        tools = set(r['P1']) | set(r['P2']) | set(r['P3']) | set(r['Delta']) | set(r['T']) | set(r['BallU'])
        core = [s for s in r['window_T1'] if s not in tools]
        print(q, len(c), fmt(ks), fmt(r['window_moment']), fmt(r['window_T1']), fmt(r['P1']), fmt(r['P2']),
              fmt(r['P3']), fmt(r['Delta']), fmt(r['Delta_eff']), fmt(r['T']), fmt(r['BallU']), fmt(core), 'len', len(core), sep=' | ')
    if 13 in qs:
        c = cases(13)
        print('q=13 cases:', ' '.join('%d-%d:[%d,%d]' % x for x in c))
