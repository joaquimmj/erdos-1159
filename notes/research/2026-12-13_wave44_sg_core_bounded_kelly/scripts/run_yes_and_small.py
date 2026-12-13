"""Step 1: reproduce SGcore on q = 9, 27 YES sets, random sets, and small-prime cap-4/5 witnesses."""
import sys, os, random, json
sys.dont_write_bytecode = True
from pg2 import GF, line_loads, read_triples, all_points, spectrum
from sgcore import core, maxload
import constructions as K
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
random.seed(7)
out = []

def rep(name, F, P, tl=60.0, nrand=2):
    ll = line_loads(F, P)
    c = core(F, P, tl)
    rs = []
    for _ in range(nrand):
        Q = random.sample(all_points(F), len(P))
        rs.append(core(F, Q, 20.0)["value"])
    print(f"{name:34s} |S|={len(P):4d} loads {ll.min()}..{ll.max()}  SGcore={c['value']} (bound {c['bound']}, {c['status']}) "
          f"T-spectrum {c['spec']}  random same size: {rs}", flush=True)
    out.append(dict(name=name, n=len(P), lo=int(ll.min()), hi=int(ll.max()), core=c['value'], bound=c['bound'],
                    status=c['status'], spec=c['spec'], random=rs))

F9, F27 = GF(3, 2), GF(3, 3)
rep("q9 Baer subplane", F9, K.baer9(F9))
rep("q9 Hermitian unital", F9, K.unital9(F9))
rep("q9 gamma {(x,x^3)} (not blocking)", F9, K.gamma(F9))
rep("q27 two-graph + ideal pt", F27, K.twograph(F27))
W = os.path.join(R, "results")
for f, p in [("q11_cap4.txt", 11), ("q13_cap5.txt", 13), ("q17_cap5.txt", 17), ("q19_cap5.txt", 19)]:
    F = GF(p); rep(f"p{p} {f}", F, read_triples(os.path.join(W, f), p))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "yes_and_small.json"), "w"), indent=1, default=str)
