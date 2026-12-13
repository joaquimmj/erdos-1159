"""Deepen W39-mixed-order R2: fold dichotomy for C = 4 at the central band 1 <= u <= 6, primes 11 <= p <= PMAX.
For each (p, u, k) with s = 2p+u, T = s-p-1, r = (-T) mod 3, assume min_{Q notin S} e_Q >= r+3k and list the
admissible t3 under successively stronger filters:
  M  : moments (0 <= t3 <= F, t3 = D mod 3, t4 = (D-t3)/3 >= 0, t1 >= 0)
  A  : global averaging  sum_{Q notin S} e_Q = 2F(q-1) - q t3 >= (r+3k)(N-s)
  TL : tangent-line averaging + point-defect bookkeeping (each P in S is heavy, e_P = q+4-u, or lies on a tangent,
       e_P <= (6-r-3k)q + 5u-4-u^2 - t3, e_P = -(s-1) mod 3; sum e_P = 4F - t3)
  Bh : Ball, |U| >= (t+1/2)(p+1) for t = ceil(T/3)+k < p/2
  Bf : Ball Result A form (W37), |U| >= min((t+1/2)(p+1),(t+1)p) for 2 <= t < p
Exact integer arithmetic (everything multiplied by 2 where halves occur)."""
import json, sys
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 and __name__ == "__main__" else 1009
def primes(a, b): return [p for p in range(a, b + 1) if p > 1 and all(p % d for d in range(2, int(p**.5) + 1))]

def tl_ok(q, u, s, F, t3, r, k):
    H = q + 4 - u
    rho = (-(s - 1)) % 3
    emaxL = min((6 - r - 3*k)*q + 5*u - 4 - u*u - t3, H - 3)
    tot = 4*F - t3
    for m in range(0, s):          # m heavy points, s-m >= 1 light points (t1 > 0 forces a tangent)
        R = tot - m*H; n = s - m
        if emaxL < rho: continue
        top = rho + 3*((emaxL - rho)//3)
        if n*rho <= R <= n*top and (R - n*rho) % 3 == 0: return True
    return False

def main():
    global out
    out = []
    for p in primes(11, PMAX):
        q = p; N = q*q + q + 1
        for u in range(1, 7):
            s = 2*q + u; T = s - q - 1; r = (-T) % 3
            F = 2*s*(q+1) - s*(s-1)//2 - 2*N
            D = s*(s-1)//2 - s*(q+1) + N
            M = [t3 for t3 in range(0, F+1) if (D-t3) % 3 == 0 and D-t3 >= 0 and N - F - (D-t3)//3 >= 0]
            for k in (0, 1, 2):
                e0 = r + 3*k
                A = [t3 for t3 in M if 2*F*(q-1) - q*t3 >= e0*(N-s)]
                TL = [t3 for t3 in A if tl_ok(q, u, s, F, t3, r, k)]
                t = (T + r)//3 + k
                U2 = lambda t3: 2*(F + (D-t3)//3)          # 2|U|
                if 2*t < p: Bh = [t3 for t3 in TL if U2(t3) >= (2*t+1)*(p+1)]
                else: Bh = None
                if 2 <= t < p: Bf = [t3 for t3 in TL if U2(t3) >= min((2*t+1)*(p+1), 2*(t+1)*p)]
                else: Bf = None
                out.append(dict(p=p, u=u, r=r, k=k, F=F, nM=len(M), nA=len(A), nTL=len(TL),
                                maxA=max(A) if A else None, maxTL=max(TL) if TL else None,
                                nBh=None if Bh is None else len(Bh), maxBh=(max(Bh) if Bh else None) if Bh is not None else 'na',
                                nBf=None if Bf is None else len(Bf), maxBf=(max(Bf) if Bf else None) if Bf is not None else 'na'))
    json.dump(out, open('../data/deepen_fold_lemma.json', 'w'))
    # summaries
    def summ(k, cond=lambda d: True):
        rows = [d for d in out if d['k'] == k and cond(d)]
        return dict(pairs=len(rows), killed_by_A=sum(d['nA'] == 0 for d in rows),
                    killed_by_TL=sum(d['nA'] > 0 and d['nTL'] == 0 for d in rows),
                    survive_TL=sum(d['nTL'] > 0 for d in rows),
                    Bh_applicable=sum(d['nBh'] is not None for d in rows),
                    killed_by_Bh_only=sum(d['nTL'] > 0 and d['nBh'] == 0 for d in rows),
                    survive_Bh=sum(bool(d['nBh']) for d in rows),
                    killed_by_Bf_only=sum(d['nTL'] > 0 and d['nBf'] == 0 for d in rows),
                    survive_Bf=sum(bool(d['nBf']) for d in rows),
                    survive_all=sum(d['nTL'] > 0 and not (d['nBh'] == 0 or d['nBf'] == 0) for d in rows))
    for k in (2, 1):
        print('k =', k, summ(k))
        for r in (0, 1, 2): print('   r =', r, summ(k, lambda d: d['r'] == r))
    print('k=2 survivors after TL (should be none):', [(d['p'], d['u'], d['r']) for d in out if d['k'] == 2 and d['nTL']])
    print('k=2 killed by TL but not A:', [(d['p'], d['u'], d['r'], d['maxA']) for d in out if d['k'] == 2 and d['nA'] and not d['nTL']])
    print('k=1, r=2 pairs killed (by anything):', [(d['p'], d['u'], 'A' if not d['nA'] else 'TL' if not d['nTL'] else 'Bh' if d['nBh'] == 0 else 'Bf')
          for d in out if d['k'] == 1 and d['r'] == 2 and (not d['nTL'] or d['nBh'] == 0 or d['nBf'] == 0)])
    print('k=1 examples (p,u,r,F,maxA,maxTL,maxBh,maxBf):')
    for d in out:
        if d['k'] == 1 and d['p'] in (13, 101, 1009):
            print('  ', d['p'], d['u'], d['r'], d['F'], d['maxA'], d['maxTL'], d['maxBh'], d['maxBf'])
    print('k=0 survivors everywhere?', all(d['nTL'] > 0 for d in out if d['k'] == 0))

if __name__ == "__main__":
    main()
