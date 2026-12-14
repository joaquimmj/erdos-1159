"""Upper half: known cuts (T1 window; W1-A05 Thm 1: case A f >= min(2p-2, p+sqrt(p)+1) [the 2p-2 pencil branch is
valid in the upper half, review R2], case B f >= (N-s)/(p-1), case C f >= (4p-4)/3; W1-A05 Thm 2: case A
f >= 3(p+1)/2 [review R4]) versus the new combination (Ball on U + Blokhuis on D, with Lemma Q at full strength,
f >= 2p-3-floor((a-2)/2), for the branch where a point off S has no tangent [review R3]). Minimal sets.
Prints every size removed.  Usage: python3 baseline_vs_new.py pmax"""
import sys, math
from sympy import isprime
from window_upper import types

def known_ok(p, s, f):
    N = p*p+p+1
    A = (s % 3) == ((1-p) % 3); B = (s % 3) == 1; C = (s % 3) == ((p+1) % 3)
    if A and f < min(2*p-2, p+math.sqrt(p)+1): return False   # W1-A05 Thm 1(A)
    if A and 2*f < 3*(p+1): return False                       # W1-A05 Thm 2 (case A), valid in the upper half
    if B and f*(p-1) < N-s: return False                       # Thm 1(B)
    if C and 3*f < 4*p-4: return False                         # Thm 1(C)
    return True

def new_ok(p, s, ty):
    t1, t2, t3, t4 = ty
    a = s-2*p; f = t2+t3; T = s-p-1; t = -(-T//3); U = t2+t3+t4
    A = (s % 3) == ((1-p) % 3); B = (s % 3) == 1
    noQ = not (A and 2*f < 3*(p+1)) and not (0 < t < p/2 and 2*U < (2*t+1)*(p+1))
    Qb = t2 >= p+3-a and U >= (t+1)*p-t+2
    if (A or B) and f < 2*p-3-(a-2)//2: Qb = False            # Lemma Q (as proved, p >= 7)
    return noQ or Qb

def main():
    pmax = int(sys.argv[1])
    nup = nk = nn = 0
    for p in range(7, pmax+1):
        if not isprime(p): continue
        hi = math.floor((4*p+5+math.sqrt(16*p+17))/2)
        ups = [s for s in range(2*p+3, hi+1) if types(p, s)]
        kk = [s for s in ups if not any(known_ok(p, s, ty[1]+ty[2]) for ty in types(p, s))]
        rest = [s for s in ups if s not in kk]
        nw = [s for s in rest if not any(new_ok(p, s, ty) for ty in types(p, s))]
        nup += len(ups); nk += len(kk); nn += len(nw)
        if kk or nw or p < 50:
            print(p, "upper", (ups[0], ups[-1]), len(ups), "known-removed", kk, "new-removed", nw,
                  "f(top)", (24*p+9-(2*ups[-1]-4*p-5)**2)//8)
    print("primes 7..%d: upper-half sizes %d, removed by known W1-A05 Thm 1+2: %d, additionally by Ball+Lemma Q: %d" % (pmax, nup, nk, nn))

if __name__ == '__main__':
    main()
