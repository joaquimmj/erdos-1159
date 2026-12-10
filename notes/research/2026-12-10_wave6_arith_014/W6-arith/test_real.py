import sys, json
from plane import pg, read_set, stats
from model import Model, tvec
p=int(sys.argv[1]); path=sys.argv[2]
P=pg(p)
if path.endswith('.json'):
    sets=json.load(open(path))
else:
    sets=[read_set(path,P[1],p)]
for S in sets[:int(sys.argv[3]) if len(sys.argv)>3 else 3]:
    st=stats(p,S,P)
    s=st['s']; t=tvec(p,s,st['t'][3]); assert t=={i:st['t'][i] for i in (1,2,3,4)}, (t,st['t'])
    M=Model(p,s,t)
    val=M.assignment(st)
    bad=M.check(val)
    print('p',p,'s',s,'t',t,'vars',len(M.vars),'eqs',len(M.eqs),'violations',len(bad),bad[:5])
