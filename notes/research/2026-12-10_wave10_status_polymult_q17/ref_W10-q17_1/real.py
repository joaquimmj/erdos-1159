import sys,json,collections
q=int(sys.argv[1]); S=[tuple(map(int,l.split())) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')]
def norm(v):
    for x in v:
        if x%q: inv=pow(x,q-2,q); return tuple(y*inv%q for y in v)
pts=sorted({norm(v) for v in [(a,b,c) for a in range(q) for b in range(q) for c in range(q)] if any(v)})
S=[norm(v) for v in S]; Ss=set(S)
lines=pts
on=lambda P,L: sum(a*b for a,b in zip(P,L))%q==0
lt={L:sum(1 for P in S if on(P,L)) for L in lines}
t=collections.Counter(lt.values()); print('s',len(S),'t',sorted(t.items()))
prof={P:tuple(sum(1 for L in lines if on(P,L) and lt[L]==i) for i in (1,2,3,4)) for P in pts}
X=collections.Counter(prof[P] for P in S); Z=collections.Counter(prof[P] for P in pts if P not in Ss)
W=collections.Counter((lt[L],tuple(sorted(prof[P] for P in S if on(P,L)))) for L in lines)
sol=[[[str(('x',a))],v] for a,v in X.items()]+[[[str(('z',b))],v] for b,v in Z.items()]+[[[str(('w',i,M))],v] for (i,M),v in W.items()]
json.dump({'q':q,'s':len(S),'t':{str(i):t.get(i,0) for i in (1,2,3,4)},'sol':sol},open(sys.argv[3],'w'))
