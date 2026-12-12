# exact e*(k)(PG(2,p)) = min #lines F such that no cap-k set T (all lines <= k) meets every line of F.
# = transversal number of hypergraph {E(T)}: implicit hitting set (HiGHS ILP + SAT oracle), Singer-shift symmetric cuts.
import sys, time, numpy as np, highspy
sys.path.insert(0,'scratch/atk/W2-eK-growth')
from singer import singer
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
p,k,TT=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
N,D=singer(p); lines=[[(d+j)%N for d in D] for j in range(N)]
ptl=[[] for _ in range(N)]
for j,L in enumerate(lines):
    for x in L: ptl[x].append(j)
top=N; hard=[]
for L in lines:
    enc=CardEnc.atmost(lits=[x+1 for x in L],bound=k,top_id=top,encoding=EncType.seqcounter); top=enc.nv; hard+=enc.clauses
sel=[top+1+j for j in range(N)]
s=Solver(name='cd19',bootstrap_with=hard)
for j,L in enumerate(lines): s.add_clause([-sel[j]]+[x+1 for x in L])
h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('threads',1)
for j in range(N): h.addVar(0,1)
h.changeColsCost(N,np.arange(N,dtype=np.int32),np.ones(N))
h.changeColsIntegrality(N,np.arange(N,dtype=np.int32),np.array([highspy.HighsVarType.kInteger]*N))
inf=highspy.kHighsInf
def maximal(T):
    T=set(T); load=[sum(x in T for x in L) for L in lines]
    for x in range(N):
        if x not in T and all(load[j]<k for j in ptl[x]):
            T.add(x)
            for j in ptl[x]: load[j]+=1
    return T,[j for j in range(N) if load[j]==0]
seen=set(); ncuts=0; t0=time.time()
def addcuts(E):
    global ncuts
    mults=[1]; m=p
    while m!=1: mults.append(m); m=(m*p)%N
    for mu in mults:
        for t in range(N):
            # image of line j under x->mu*x+t' : line index transforms; use shift only on sets of indices (lines L_j=D+j, mu*D=D)
            Ei=tuple(sorted(((mu*j)+t)%N for j in E))
            if Ei in seen: continue
            seen.add(Ei); h.addRow(1,inf,len(Ei),np.array(Ei,dtype=np.int32),np.ones(len(Ei))); ncuts+=1
it=0
while time.time()-t0<TT:
    it+=1
    h.run(); sol=h.getSolution().col_value; F=[j for j in range(N) if sol[j]>0.5]
    lb=h.getInfo().objective_function_value
    r=s.solve_limited(assumptions=[sel[j] for j in F]) if True else None
    if r is False:
        print(f"p={p} k={k} e*={len(F)} EXACT (ILP lb={lb:.0f}) iters={it} cuts={ncuts} t={time.time()-t0:.1f}"); print("F",*F); break
    T=[x for x in range(N) if s.get_model()[x]>0]
    T,E=maximal(T); addcuts(E)
    if it%20==0: print(f"it={it} lb={lb:.0f} |F|={len(F)} cuts={ncuts} t={time.time()-t0:.1f}",flush=True)
else: print(f"p={p} k={k} timeout; lower bound e*>={lb:.0f}")
