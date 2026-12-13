"""Upper half of the C = 4 window in PG(2,p), p prime: exact window, and what known (k,4)-arc bounds and
prime blocking-type bounds remove.  Usage: python3 window_upper.py [pmax]

Notation: s = |S| = 2p + a, N = p^2+p+1, f = t2+t3, T = s-p-1.
Moment window (loads in 1..4):  8f = 24p+9-(2s-4p-5)^2  (f >= 0).
T1 window (repo W1-A03-T1, 3 does not divide q): f >= p-1, i.e. |2s-4p-5| <= sqrt(16p+17).
Upper half: s >= 2p+3 (strictly above the centre 2p+2.5).

Cuts tested on the upper half (S minimal, so every point of S is on a tangent):
 cutArc : s > m4 bound.  Ball 1996: m_n(2,p) <= (n-1)p+1 for n <= (p+3)/2, so m_4(p) <= 3p+1 (p >= 5).
          Exact values for small q from Ball-Hirschfeld / Kurz tables (m_4(5)=16, m_4(7)=22, m_4(11)=32).
 cutD   : W1-A05 Thm 2 corrected for the upper half.  Case A (s = 1-p mod 3): the defect lines form a dual
          blocking set.  Blokhuis: f >= 3(p+1)/2 unless the dual set contains a dual line, i.e. a point Q
          (necessarily off S in a minimal set) all of whose lines have load 2 or 3; then g3(Q) = a-2,
          g2(Q) = p+3-a, hence t2 >= p+3-a, t3 >= a-2.
 cutU   : W28 Prop 3 extended.  U = lines of load >= 2 is t-fold, t = ceil(T/3).  If t < p/2 (Ball's range,
          stated for t <= (p+1)/2) and U has no dual line, |U| >= (t+1/2)(p+1).  If U contains a dual line
          there is Q off S with no tangent: g2+g3+g4 = p+1, g3+2g4 = a-2, so t2 >= g2 >= p+3-a; moreover
          U contains a line, so |U| >= (t+1)p - t + 2 (Bruen, affine (t-1)-fold bound).
A type (t1..t4) survives iff it satisfies every applicable cut in at least one of its branches.
"""
import sys, math
from sympy import isprime

M4_EXACT = {5: 16, 7: 22, 11: 32}   # Kurz 1808.02702 Table 1/2 (exact values)
M4_LOWER = {13: 38, 17: 48, 19: 52, 23: 58, 29: 70, 31: 75}  # same tables (lower bounds; upper = 3p+1)

def types(p, s):
    N = p*p+p+1
    two_f = 24*p+9-(2*s-4*p-5)**2
    if two_f < 0 or two_f % 8: return []
    f = two_f//8
    out = []
    for t3 in range(f+1):
        t2 = f-t3
        num = s*(s-1)-2*t2-6*t3
        if num < 0 or num % 12: continue
        t4 = num//12
        t1 = N-t2-t3-t4
        if t1 < 0: continue
        if t1+2*t2+3*t3+4*t4 != s*(p+1): continue
        out.append((t1, t2, t3, t4))
    return out

def survive(p, s, ty):
    t1, t2, t3, t4 = ty
    a = s-2*p; f = t2+t3; T = s-p-1; t = -(-T//3); U = t2+t3+t4
    caseA = (s % 3) == ((1-p) % 3)
    # branch "no special point Q": both Blokhuis (case A) and Ball apply
    ok_noQ = True
    if caseA and 2*f < 3*(p+1): ok_noQ = False
    if 0 < t < p/2 and 2*U < (2*t+1)*(p+1): ok_noQ = False
    # branch "a point Q off S with no tangent" (needed by either failure)
    ok_Q = (t2 >= p+3-a) and (U >= (t+1)*p-t+2)
    # if the D-failure is the one used, Q has only loads 2,3 (t3 >= a-2): this is a sub-case of ok_Q
    return ok_noQ or ok_Q

def analyse(p):
    lo = math.ceil((4*p+5-math.sqrt(16*p+17))/2); hi = math.floor((4*p+5+math.sqrt(16*p+17))/2)
    mlo = math.ceil((4*p+5-math.sqrt(24*p+9))/2); mhi = math.floor((4*p+5+math.sqrt(24*p+9))/2)
    upper = [s for s in range(2*p+3, hi+1) if types(p, s)]
    lower = [s for s in range(lo, 2*p+3) if types(p, s)]
    m4ub = M4_EXACT.get(p, 3*p+1)
    cutArc = [s for s in upper if s > m4ub]
    cutBl = [s for s in upper if s <= m4ub and not any(survive(p, s, ty) for ty in types(p, s))]
    surv = [s for s in upper if s <= m4ub and s not in cutBl]
    return dict(mom=(mlo, mhi), T1=(lo, hi), nlow=len(lower), nup=len(upper), cutArc=cutArc, cutBl=cutBl,
                surv=surv, m4ub=m4ub)

if __name__ == '__main__':
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print("p | moment window | T1 window | #lower-half sizes (s<=2p+2) | #upper-half sizes | m4 upper bound | "
          "removed by m4 | removed by blocking cuts | upper survivors (min..max) | known m4 lower bound")
    tot_up = tot_cut = 0
    for p in range(5, pmax+1):
        if not isprime(p): continue
        r = analyse(p)
        tot_up += r['nup']; tot_cut += len(r['cutArc'])+len(r['cutBl'])
        sv = (min(r['surv']), max(r['surv'])) if r['surv'] else None
        print(p, r['mom'], r['T1'], r['nlow'], r['nup'], r['m4ub'], r['cutArc'], r['cutBl'], sv,
              M4_EXACT.get(p, M4_LOWER.get(p, '-')))
    print("total upper-half sizes", tot_up, "removed", tot_cut)
