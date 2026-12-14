"""Shared helpers (W42-coresecant-partial-blocking). PG(2,q) from the wave-19 field code and the wave-34 c2
loaders/generators, both imported read-only via relative paths."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', '..')
C2 = os.path.join(RES, '2026-12-12_wave34_c2_linefree_ball_rich', 'scripts')
import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m); return m
sys.path.insert(0, C2)
c2common = _load('c2common', os.path.join(C2, 'common.py'))   # wave-34 c2 helpers (read-only)
sys.modules['common'] = c2common                                # so c2's relaxF.py imports resolve
PG = c2common.PG

def Nq(p): return p*p + p + 1

def moment_K_range(p, s):
    """exact moment data for a (1..4)-set of size s: Q2, Q3, f, t4 range, |K| = t3+t4 range, |U| range."""
    N = Nq(p)
    Q3 = s*s - (3*p+4)*s + 3*N
    Q2n = s*s - (2*p+3)*s + 2*N
    assert Q2n % 2 == 0
    Q2 = Q2n // 2
    two_f = 6*p - 4 + 5*(s-2*p) - (s-2*p)**2
    # t2 = 3 t4 - Q3 >= 0, t3 = Q2 - 3 t4 >= 0, t1 = N - Q2 + Q3 - t4 ... integrality: s(s-1) = 2t2+6t3+12t4
    t4lo = max(0, -(-Q3 // 3)); t4hi = Q2 // 3
    feas = []
    for t4 in range(t4lo, t4hi+1):
        t2 = 3*t4 - Q3; t3 = Q2 - 3*t4; t1 = N - t2 - t3 - t4
        if t1 < 0 or t2 < 0 or t3 < 0: continue
        if t1 + 2*t2 + 3*t3 + 4*t4 != s*(p+1) or 2*t2 + 6*t3 + 12*t4 != s*(s-1): continue
        feas.append((t1, t2, t3, t4))
    if not feas: return None
    K = [a[2]+a[3] for a in feas]; U = [a[1]+a[2]+a[3] for a in feas]
    return dict(Q2=Q2, Q3=Q3, f=two_f//2 if two_f >= 0 else None, types=feas,
                Kmin=min(K), Kmax=max(K), Umin=min(U), Umax=max(U))

def profile(G, S):
    """per-point load profile n_k(P) for P in S and for Q off S; line loads x"""
    Ss = set(S); x = [len(Ss.intersection(l)) for l in G.L]
    prof = {}
    for P in range(G.N):
        c = [0]*(max(x)+1)
        for j in G.ptlines[P]: c[x[j]] += 1
        prof[P] = c
    return x, prof

def kdemand(s, c):
    """exact K-demand at P in S (from sum_{L∋P}(x_L-1) = s-1): ceil((s-1-n2)/3); also the brief's r - n2"""
    n2 = c[2] if len(c) > 2 else 0
    r = -(-(s-1)//3)
    return -(-(s-1-n2)//3), r - n2
