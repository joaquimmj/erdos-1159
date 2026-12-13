"""(iii) CP-SAT model for the pair (U, F), written in the original plane: U = set of lines (dual points),
F = set of points (dual lines P*).  Levels:
  R0 (the proposed relaxation): every point lies on >= t lines of U (t-fold) and on <= p (line-free);
     |U| in the exact moment range for s; |F| = s; every line meets F (dual blocking family);
     every P in F lies on >= r = ceil((s-1)/3) lines of U (richness).
  R1 = R0 + every line of U meets F in >= 2 points + every line meets F in <= 4 points.
  R2 = R1 + every line not in U meets F in <= 1 point (U = {lines of load >= 2}: the full problem).
Usage: python3 relax.py p s level secs [seed]; prints status, and verifies any solution independently."""
import sys
from ortools.sat.python import cp_model
from common import PG, U_range

def solve(G, s, level, secs, seed=0, extra_rich=None):
    p = G.q; N = G.N
    Umin, Umax, t, Emin, Emax = U_range(p, s)
    r = -(-(s-1)//3) if extra_rich is None else extra_rich
    m = cp_model.CpModel()
    u = [m.NewBoolVar(f"u{j}") for j in range(N)]
    f = [m.NewBoolVar(f"f{i}") for i in range(N)]
    for Q in range(N):
        c = sum(u[j] for j in G.ptlines[Q])
        m.Add(c >= t); m.Add(c <= p)
        m.Add(c >= r).OnlyEnforceIf(f[Q])
    for j in range(N):
        load = sum(f[i] for i in G.L[j])
        m.Add(load >= 1)
        if level >= 1:
            m.Add(load >= 2).OnlyEnforceIf(u[j]); m.Add(load <= 4)
        if level >= 2:
            m.Add(load <= 1).OnlyEnforceIf(u[j].Not())
    m.Add(sum(f) == s)
    m.Add(sum(u) >= Umin); m.Add(sum(u) <= Umax)
    # symmetry breaking (mild): fix one point of F (PGL is transitive on points)
    m.Add(f[0] == 1)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.parameters.random_seed = seed
    st = sv.Solve(m)
    name = sv.StatusName(st)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [j for j in range(N) if sv.Value(u[j])]; F = [i for i in range(N) if sv.Value(f[i])]
        sol = (U, F)
        assert verify(G, s, level, U, F, t, r, Umin, Umax)
    return name, sol, dict(t=t, r=r, Umin=Umin, Umax=Umax, Emin=Emin, Emax=Emax, wall=sv.WallTime())

def verify(G, s, level, U, F, t, r, Umin, Umax):
    p = G.q; Us = set(U); Fs = set(F)
    if len(F) != s or not (Umin <= len(U) <= Umax): return False
    for Q in range(G.N):
        c = sum(1 for j in G.ptlines[Q] if j in Us)
        if c < t or c > p: return False
        if Q in Fs and c < r: return False
    for j in range(G.N):
        load = len(Fs.intersection(G.L[j]))
        if load < 1: return False
        if level >= 1 and (load > 4 or (j in Us and load < 2)): return False
        if level >= 2 and j not in Us and load > 1: return False
    return True

if __name__ == '__main__':
    p, s, level, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    G = PG(p)
    name, sol, info = solve(G, s, level, secs, seed)
    extra = ''
    if sol:
        U, F = sol
        Fs = set(F); x = [len(Fs.intersection(l)) for l in G.L]
        Us = set(U)
        extra = (f" |U|={len(U)} E={len(U)-info['t']*(p+1)} F-loads hist={[x.count(k) for k in range(0, max(x)+1)]}"
                 f" lines of load>=2 not in U={sum(1 for j in range(G.N) if x[j]>=2 and j not in Us)}"
                 f" U-lines of load<=1={sum(1 for j in U if x[j]<=1)}")
    print(f"p={p} s={s} a={s-2*p:+d} level=R{level} t={info['t']} r={info['r']} |U| in [{info['Umin']},{info['Umax']}]"
          f" E in [{info['Emin']},{info['Emax']}] -> {name} ({info['wall']:.1f}s){extra}", flush=True)
