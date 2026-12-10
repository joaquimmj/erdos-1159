"""case (k,s) of the repo: max v4 over S equals k. Flag(+poly) + Q, all t3."""
import sys, time
from flag import Flag, tvec
from quad import solve_quad
q,k,s=map(int,sys.argv[1:4]); tl=float(sys.argv[4]) if len(sys.argv)>4 else 60
def kfilter(F):
    pass
for t3 in range(0,3*q*q):
    t=tvec(q,s,t3)
    if not t: continue
    t0=time.time()
    F=Flag(q,s,t,poly=True)
    # restrict: a4<=k on S, and at least one point with a4==k
    for a in F.Pin:
        if a[3]>k: F.eq({F.X[a]:1},0,('kcap',a))
    top=[a for a in F.Pin if a[3]==k]
    if not top: print(q,s,t3,'no top profile'); continue
    F.eq({**{F.X[a]:1 for a in top}, F.var(('slack_k',)):-1},1,('ktop',))
    st,_=F.solve(True,tl)
    qs='-'
    if st=='FEAS': qs,_=solve_quad(F,tl,2)
    print(f'case {k}-{s} t3={t3} t4={t[4]} flag+poly={st} +Q={qs} {time.time()-t0:.1f}s',flush=True)
