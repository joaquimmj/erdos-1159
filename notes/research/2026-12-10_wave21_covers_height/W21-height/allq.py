import sys,json,re; sys.dont_write_bytecode=True
from gf_repo import PG
from gensat import run
from qpow import lines_of
D='/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/'
q=int(sys.argv[1]); G=PG(q); sets=json.load(open(D+'sets_q%d.json'%q))
for k,idx in enumerate(sets):
    S=set(idx); prof={}
    for L in G.L:
        c=sum(1 for x in L if x in S); prof[c]=prof.get(c,0)+1
    lines=lines_of(G,idx)
    o,tm,npar=run(len(idx),lines,q,'q%d_%d'%(q,k))
    o=[l for l in o.split('\n') if not l.startswith('//')]
    gz=o[o.index('GZ')+1:] if 'GZ' in o else o[-5:]
    info=[l for l in o if l.startswith('iter') or 'GENUINE' in l]
    print(json.dumps(dict(q=q,k=k,n=len(idx),prof=prof,npar=npar,info=info,GZ=' '.join(gz)[:300],t=tm)),flush=True)
