"""Real (1..4)-sets: core K = {lines of load 3,4}, its multiplicity on the dual lines P* (P in S), the exact demand
ceil((s-1-n2)/3) and the brief's r - n2, |K| against the moment range, the excess of |K| over the counting bound,
and K's fold on dual lines Q* for Q off S (is K a full dual blocking set?)."""
from kcommon import *
load_controls = c2common.load_controls

seen = set()
for q, lab, S in load_controls():
    G = PG(q); s = len(S)
    x, prof = profile(G, S)
    key = (q, s, tuple(sorted(x.count(k) for k in range(5))))
    tt = [x.count(k) for k in range(max(x)+1)]
    mr = moment_K_range(q, s)
    Ss = set(S)
    mult = []; ex_d = []; br_d = []; slack = []
    for P in S:
        c = prof[P] + [0]*5
        m = c[3] + c[4]
        d_ex, d_br = kdemand(s, c)
        mult.append(m); ex_d.append(d_ex); br_d.append(d_br); slack.append(m - d_ex)
        assert 3*m == s - 1 - c[2] + c[3]          # exact identity 3|P*∩K| = s-1-n2+n3
    off = [prof[Q][3] + prof[Q][4] if len(prof[Q]) > 4 else sum(prof[Q][3:5]) for Q in range(G.N) if Q not in Ss]
    K = tt[3] + tt[4]
    cnt = sum(ex_d)/4                                   # ceiling demands m_P = ceil((s-1-n2)/3)
    cnt_nc = sum((s - 1 - (prof[P] + [0]*5)[2])/3 for P in S)/4   # non-ceiling demands (s-1-n2)/3
    t3 = tt[3] if len(tt) > 3 else 0
    assert abs((K - cnt_nc) - t3/2) < 1e-9             # Prop K2: non-ceiling excess = t3/2 exactly
    print(f"{lab:14s} q={q:2d} s={s:3d} types(t1..t4)={tt[1:5]} f={mr['f']} |K|={K} Krange=[{mr['Kmin']},{mr['Kmax']}]"
          f" |P*∩K| in [{min(mult)},{max(mult)}] exact-demand in [{min(ex_d)},{max(ex_d)}] min slack={min(slack)}"
          f" brief-demand max={max(br_d)} | |K|-sum(ceil demand)/4={K-cnt:.2f}"
          f" |K|-sum(non-ceil demand)/4={K-cnt_nc:.2f} t3/2={t3/2:.2f} f/2={mr['f']/2:.2f}"
          f" | K-fold on Q* (Q off S): min={min(off)} max={max(off)}" + ("  dup" if key in seen else ""))
    seen.add(key)
