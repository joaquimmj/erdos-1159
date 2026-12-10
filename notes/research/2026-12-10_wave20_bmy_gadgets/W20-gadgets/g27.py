import sys,json,random,collections,time
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
from gsearch import search,minimize,sub,core
from sympy import primerange
q=int(sys.argv[1]); fn=sys.argv[2]; tries=int(sys.argv[3])
G=PG(q)
sets=json.load(open(fn))
S=sorted(sets[0]); Ss=set(S)
Lfull=[]
for l in G.L:
    m=[x for x in l if x in Ss]
    if len(m)>=3: Lfull.append(tuple(m))
# check cap
cnt=collections.Counter(len([x for x in l if x in Ss]) for l in G.L); print('profile',sorted(cnt.items()),'s',len(S))
Q=[r for r in primerange(11,140)][:24]
rng=random.Random(1); res=[]
for t in range(tries):
    T=search(S,3,Lfull,rng,Q)
    if T is None: res.append(None); continue
    M=minimize(T,S,3,Lfull,Q,rng); C=sub(S,3,M,Lfull)
    res.append(len(M)); print(json.dumps({'min':len(M),'prof':dict(collections.Counter(len(l) for l in C.L)),'pts':M,'lines':C.L}),flush=True)
print('SUMMARY q',q,'mins',res)
