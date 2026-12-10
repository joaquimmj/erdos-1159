import itertools
from collections import Counter
def line_through(pl,a,b):
    s=set(pl[a])&set(pl[b]); assert len(s)==1; return s.pop()
def canon(clause, lines, pl, fpts, flines, plabel=None, frame=True):
    """clause: list of lits (var = point index+1). fpts: dict name->point idx, flines: dict name->line idx.
    Returns canonical key for config up to relabelling of clause points (respecting in/out colour)."""
    A=[-l-1 for l in clause if l<0]; B=[l-1 for l in clause if l>0]
    K=A+B; col=['i']*len(A)+['o']*len(B)
    if plabel: col=[c+str(plabel(x)) for c,x in zip(col,K)]
    fp=fpts if frame else {}; fl=flines if frame else {}
    # frame point identities hitting K
    kfp=[[nm for nm,v in fp.items() if v==x] for x in K]
    col=[c+''.join(sorted(n)) for c,n in zip(col,kfp)]
    o=sorted(range(len(K)),key=lambda i:col[i]); K=[K[i] for i in o]; col=[col[i] for i in o]
    allpts=K+[v for v in fp.values() if v not in K]
    names=['k%d'%i for i in range(len(K))]+[nm for nm,v in fp.items() if v not in K]
    # lines: spanned by >=2 of allpts, plus frame lines
    Ls={}
    for i,j in itertools.combinations(range(len(allpts)),2):
        Ls.setdefault(line_through(pl,allpts[i],allpts[j]),set())
    for nm,l in fl.items(): Ls.setdefault(l,set())
    lname={l:nm for nm,l in fl.items()}
    inc=[]
    for l in Ls:
        mem=frozenset(names[i] for i,x in enumerate(allpts) if x in lines_set[l])
        if len(mem)>=2 or l in lname:
            inc.append((lname.get(l,''),mem))
    m=len(K); best=None
    for perm in itertools.permutations(range(m)):
        if any(col[perm[i]]!=col[i] for i in range(m)): continue
        ren={('k%d'%perm[i]):('k%d'%i) for i in range(m)}
        rep=tuple(sorted((ln,tuple(sorted(ren.get(x,x) for x in mem))) for ln,mem in inc))
        if best is None or rep<best: best=rep
    return (tuple(col),best)
lines_set=None
def setup(lines):
    global lines_set; lines_set=[set(L) for L in lines]
