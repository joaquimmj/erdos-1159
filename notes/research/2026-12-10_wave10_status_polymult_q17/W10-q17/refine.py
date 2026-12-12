# iterate: restrict off-profiles to the support of the previous witness, rebuild filter, re-solve; save if stable
import sys,json,ast
import flagx
from flagx import Flag,tvec
from win import make_filter
f=sys.argv[1]; d=json.load(open(f)); q,s=d['q'],d['s']; t={int(k):v for k,v in d['t'].items()}
sol={ast.literal_eval(k[0]):v for k,v in d['sol']}
supp=set(k[1] for k in sol if k[0]=='z')
orig=flagx.profiles
for it in range(6):
    def prof(q_,target,t_,minimal_in=False,_S=frozenset(supp)):
        P=orig(q_,target,t_,minimal_in)
        return P if minimal_in or target!=s-q-1 else [b for b in P if b in _S]
    flagx.profiles=prof
    F=Flag(q,s,t,mfilter=make_filter(q,t))
    st,so=F.solve(True,time_limit=600)
    print('iter',it,'Pout',len(F.Pout),st,flush=True)
    if not so: break
    ns=set(k[1] for k in so if k[0]=='z')
    if ns==supp:
        json.dump({'q':q,'s':s,'t':t,'sol':[[list(map(str,[k])),v] for k,v in so.items()]},open(f.replace('.json','_ref.json'),'w')); print('stable'); break
    supp=ns
