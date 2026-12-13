"""Lemma T check: Teichmueller base lift vs naive integer base lift give the same ob (zero / nonzero)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hj import *
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
import random
files=[(11,"results/q11_cap4.txt"),(11,"notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_11_cap5_s21_1.txt"),
       (13,"notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/PG2_13_cap5_s21_1.txt"),(13,"results/q13_cap5.txt"),
       (41,"notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt")]
for p,f in files:
    out=[]
    for naive in (False,True):
        F=GF(p); F.naive=naive
        pts=sorted(set(read_points(os.path.join(R,f),p)))
        st=obstruction(F,pts,want_rank=True)
        out.append((st["ob_zero"],st.get("rankJ_Fp"),st.get("dimH1_Fq")))
    print(p, os.path.basename(f), "teich:",out[0]," naive:",out[1])
# random small sets: agreement test
agree=0; tot=0; zeros=0
for p in (7,11,13):
    F=GF(p)
    allp=[(x,y,1) for x in range(p) for y in range(p)]+[(1,m,0) for m in range(p)]+[(0,1,0)]
    for seed in range(40):
        rng=random.Random(seed); n=rng.randint(8,16); pts=rng.sample(allp,n)
        a=obstruction(F,pts)["ob_zero"]; F.naive=True; b=obstruction(F,pts)["ob_zero"]; F.naive=False
        tot+=1; agree+=(a==b); zeros+=a
print("random sets p=7,11,13 n=8..16: agreement %d/%d, ob=0 in %d"%(agree,tot,zeros))
