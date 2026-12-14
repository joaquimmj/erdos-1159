import sys; sys.path.insert(0,'../../../../notes/research/2026-12-13_wave47_loweredge_decay/scripts')
from gsweep import gens_for
import groups3, numpy as np
def norm(v,p):
    v=[int(x)%p for x in v]
    for x in v:
        if x: i=pow(x,p-2,p); return tuple(y*i%p for y in v)
for (f,p,spec) in [('wit_p71_C7_icosa_s147.txt',71,'icosa'),('wit_p43_C8_octa_s81.txt',43,'octa'),('wit_p53_C8_octa_s105.txt',53,'octa'),('wit_p43_C7_octa_s89.txt',43,'octa')]:
    S=set(norm(l.split(),p) for l in open('../data/'+f) if not l.startswith('#'))
    gens=gens_for(spec,p)
    G=groups3.closure([np.array(g)%p for g in gens],p) if hasattr(groups3,'closure') else None
    ok=all(set(norm(np.array(g).dot(np.array(v))%p,p) for v in S)==S for g in gens)
    print(f,'gens',len(gens),'|G|',None if G is None else len(G),'invariant',ok)
