"""Moment window for (1..4)-sets in PG(2,p) and the cuts given by black-box prime-plane bounds
applied to derived dual objects.  Usage: python3 window.py [pmax]"""
import sys, math
from sympy import isprime

def types(p, s):
    """all integer (t1,t2,t3,t4) >= 0 satisfying the three standard equations"""
    N = p*p+p+1
    two_f = 6*p-4+5*(s-2*p)-(s-2*p)**2   # 2(t2+t3)
    if two_f < 0 or two_f % 2: return []
    f = two_f//2
    out = []
    for t3 in range(f+1):
        t2 = f-t3
        num = s*(s-1)-2*t2-6*t3
        if num < 0 or num % 12: continue
        t4 = num//12
        t1 = N-t2-t3-t4
        if t1 < 0: continue
        if t1+2*t2+3*t3+4*t4 != s*(p+1): continue
        out.append((t1,t2,t3,t4))
    return out

def analyse(p, verbose=False):
    N = p*p+p+1
    res = {}
    for s in range(p, 3*p+5):
        ts = types(p, s)
        if not ts: continue
        f = ts[0][1]+ts[0][2]
        caseA = (s % 3) == ((1-p) % 3)
        # cut 1 (W1-A05 Thm 2, known): case A => D is a dual blocking set => f >= 3(p+1)/2 (Blokhuis) unless D contains a dual line
        cut1 = caseA and 2*f < 3*(p+1)
        # cut 2 (this memo): U = lines of load >= 2 is a t-fold dual blocking set, t = ceil((s-p-1)/3);
        # Ball: |U| >= (t+1/2)(p+1) if U has no dual line (S minimal, s <= 2p+1)
        t = -(-(s-p-1)//3)
        surv = []
        for (t1,t2,t3,t4) in ts:
            U = t2+t3+t4
            ok = True
            if s <= 2*p+1 and 0 < t < p/2 and 2*U < (2*t+1)*(p+1):
                ok = False
            if ok: surv.append((t1,t2,t3,t4))
        res[s] = dict(f=f, caseA=caseA, cut1=cut1, nt=len(ts), nsurv=len(surv), t=t,
                      Umax=max(a[1]+a[2]+a[3] for a in ts), ball=(t+0.5)*(p+1))
    return res

if __name__ == '__main__':
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    print("p  window[s]  survivors-after-cut1  survivors-after-cut1+cut2  (sizes)")
    for p in range(5, pmax+1):
        if not isprime(p): continue
        r = analyse(p)
        W = sorted(r)
        a1 = [s for s in W if not r[s]['cut1']]
        a2 = [s for s in a1 if r[s]['nsurv'] > 0]
        cut2only = [s for s in a1 if r[s]['nsurv'] == 0]
        print(p, (W[0], W[-1]), len(W), len(a1), len(a2), "range", (a2[0], a2[-1]) if a2 else None,
              "cut2 kills", cut2only)
