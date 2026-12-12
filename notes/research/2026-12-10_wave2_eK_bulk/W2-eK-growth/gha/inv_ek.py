# Upper bounds on e_K(PG(2,p)) via sets invariant under G = <translation by N/d (order d), [multiplier p]>.
# usage: inv_ek.py p K d mult(0/1) time_per_call total_time outfile
import sys, time, threading
from singer import singer
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.solvers import Solver
p,K,d,mult=map(int,sys.argv[1:5]); tcall=float(sys.argv[5]); ttot=float(sys.argv[6]); out=sys.argv[7]
N,D=singer(p); assert N%d==0
h=N//d
par=list(range(N))
def find(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
def uni(a,b):
    a,b=find(a),find(b)
    if a!=b: par[a]=b
gens=[lambda x:(x+h)%N]
if mult: gens.append(lambda x:(p*x)%N)
for x in range(N):
    for g in gens: uni(x,g(x))
# same action on line indices j (L_j=D+j): translation j->j+h, multiplier j->pj
roots=sorted(set(find(x) for x in range(N)))
vid={r:i+1 for i,r in enumerate(roots)}; m=len(roots)
orbsize={r:0 for r in roots}
for x in range(N): orbsize[find(x)]+=1
# line orbits: same partition of Z_N
lineorb=roots
top=m; cl=[]; evars=[]; wts=[]
for j in lineorb:
    L=[vid[find((dd+j)%N)] for dd in D]
    e=top+1; top+=1; evars.append(e); wts.append(orbsize[j])
    cl.append(list(set(L))+[e])   # e true allowed if line empty
    enc=CardEnc.atmost(lits=L,bound=K,top_id=top,encoding=EncType.seqcounter); top=enc.nv; cl+=enc.clauses
# weights: all orbits of size d or d*3/... ; use weighted via repeated literals in totalizer
lits=[]
for e,w in zip(evars,wts): lits+= [e]*1
# assume uniform weights mostly; handle general by repeating e w//wmin times
wmin=min(wts)
lits=[]
for e,w in zip(evars,wts): lits+=[e]*(w//wmin)
tot=ITotalizer(lits=lits,ubound=len(lits),top_id=top); cl+=tot.cnf.clauses
s=Solver(name='g4',bootstrap_with=cl)
t0=time.time(); best=None; bestS=None; lo=0
ub=len(lits)
while True:
    if time.time()-t0>ttot: break
    asm=[-tot.rhs[ub]] if ub<len(lits) else []
    timer=threading.Timer(tcall,lambda: s.interrupt()); timer.start()
    r=s.solve_limited(assumptions=asm,expect_interrupt=True); timer.cancel(); s.clear_interrupt()
    if r is True:
        mod=set(l for l in s.get_model() if 0<l<=m)
        S=[x for x in range(N) if vid[find(x)] in mod]
        Ss=set(S); loads=[sum(((dd+j)%N) in Ss for dd in D) for j in range(N)]
        assert max(loads)<=K
        e=sum(1 for l in loads if l==0)
        best=e; bestS=S
        print(f"p={p} K={K} d={d} mult={mult} m={m} SAT empty={e} size={len(S)} t={time.time()-t0:.1f}",flush=True)
        if e==0: lo=0; break
        ub=e//wmin-1
        if ub<0: break
    elif r is False:
        lo=(ub+1)*wmin
        print(f"p={p} K={K} d={d} mult={mult} UNSAT for empty<={ub*wmin} => invariant optimum={best}",flush=True); break
    else:
        print(f"p={p} K={K} d={d} mult={mult} TIMEOUT at empty<={ub*wmin}; best={best}",flush=True); break
if bestS is not None:
    open(out,'w').write(" ".join(map(str,bestS))+"\n")
print("RESULT",p,K,d,mult,"best",best,"proved_invariant_opt" if (best is not None and lo>0) or best==0 else "")
