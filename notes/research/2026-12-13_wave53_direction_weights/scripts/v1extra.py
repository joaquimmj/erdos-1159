"""V1 (global polynomial weight rule) for the larger q not covered by run.py. usage: python3 v1extra.py WHICH QMIN QMAX OUT"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import collect
from weights import Instance, dmin_sep, V1

which, qmin, qmax, outf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
with open(outf, "w") as fo:
    for F, fam, name, S in collect(which):
        if not (qmin <= F.q <= qmax):
            continue
        t0 = time.time()
        I = Instance(F, S)
        ds = dmin_sep(I)
        rec = dict(q=F.q, family=fam, name=name, size=len(S[0]) + len(S[1]), V1_D=V1(I).dmin(lo=ds), sec=round(time.time() - t0, 1))
        fo.write(json.dumps(rec) + "\n"); fo.flush()
        print(json.dumps(rec), flush=True)
