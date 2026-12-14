"""Shared helpers: PG(2,q) (field code of the wave-19 directory, imported read-only), moment types,
derived dual set U = {lines of load >= 2}, branch tests."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
W19 = os.path.join(HERE, '..', '..', '2026-12-10_wave19_charfilter_proofmining', 'W19-charfilter')
sys.path.insert(0, W19)
from gf import PG  # noqa: E402

def types(p, s):
    """all integer (t1,t2,t3,t4) >= 0 with sum t = N, sum k t_k = s(p+1), sum k(k-1) t_k = s(s-1)"""
    N = p*p+p+1
    out = []
    for t4 in range(0, N+1):
        # t2 + 2 t3 = s(p+1) - N - 3 t4 ... solve with the two other equations
        pass
    two_f = 6*p-4+5*(s-2*p)-(s-2*p)**2
    if two_f < 0 or two_f % 2: return []
    f = two_f//2
    for t3 in range(f+1):
        t2 = f-t3
        num = s*(s-1)-2*t2-6*t3
        if num < 0 or num % 12: continue
        t4 = num//12; t1 = N-t2-t3-t4
        if t1 < 0 or t1+2*t2+3*t3+4*t4 != s*(p+1): continue
        out.append((t1, t2, t3, t4))
    return out

def U_range(p, s):
    """exact range of |U| = t2+t3+t4 over moment-feasible types, fold t, and excess range"""
    ts = types(p, s)
    if not ts: return None
    Us = [a[1]+a[2]+a[3] for a in ts]
    t = -(-(s-p-1)//3)
    return min(Us), max(Us), t, min(Us)-t*(p+1), max(Us)-t*(p+1)

def load_controls():
    """(q, label, point list) for the stored (1..4)-sets: q = 9 (wave 19, 24 sets), q = 27 (54-set),
    p = 11 (results/q11_cap4.txt), p = 7 (results/q7_cap4.txt if present)"""
    out = []
    for q in (9, 27):
        sets = json.load(open(os.path.join(W19, f'sets_q{q}.json')))
        for k, S in enumerate(sets): out.append((q, f'w19_q{q}_{k}', list(S)))
    root = os.path.join(HERE, '..', '..', '..', '..', 'results')
    for q in (7, 11):
        fn = os.path.join(root, f'q{q}_cap4.txt')
        if not os.path.exists(fn): continue
        G = PG(q); S = []
        for line in open(fn):
            line = line.strip()
            if not line or line.startswith('#'): continue
            v = tuple(int(c) for c in line.split()[:3])
            S.append(G.idx[normalize(G, v)])
        out.append((q, f'results_q{q}', S))
    return out

def normalize(G, v):
    F = G.F
    for i in (2, 1, 0):
        if v[i] % G.q:
            iv = F.inv[v[i]]; return tuple(F.mul[iv][c] for c in v)

def analyse(G, S):
    """loads, U, fold, line-freeness, branch flags, richness of the dual lines P* (P in S)"""
    q = G.q; N = G.N; Ss = set(S); s = len(S)
    x = [len(Ss.intersection(l)) for l in G.L]
    U = [j for j in range(N) if x[j] >= 2]; Uset = set(U)
    T = s-q-1; t = -(-T//3)
    # dual: point L* (line j) ; dual line P* = set of lines through P (G.ptlines[P])
    fold_off = min(sum(1 for j in G.ptlines[Q] if j in Uset) for Q in range(N) if Q not in Ss)
    rich = [sum(1 for j in G.ptlines[P] if j in Uset) for P in S]
    # dual lines contained in U: points with no tangent
    notan = [Q for Q in range(N) if all(x[j] >= 2 for j in G.ptlines[Q])]
    notan_S = [Q for Q in notan if Q in Ss]
    minimal = len(notan_S) == 0  # every point of S on a tangent <=> S minimal blocking
    linefree = len(notan) == 0
    tt = [x.count(k) for k in range(1, 5)]
    return dict(q=q, s=s, a=s-2*q, types=tuple(tt), U=len(U), t=t, E=len(U)-t*(q+1), fold_off=fold_off,
                rich_min=min(rich), rich_max=max(rich), rich_bound=-(-(s-1)//3), notan=len(notan),
                notan_S=len(notan_S), minimal=minimal, linefree=linefree, maxload=max(x), minload=min(x))
