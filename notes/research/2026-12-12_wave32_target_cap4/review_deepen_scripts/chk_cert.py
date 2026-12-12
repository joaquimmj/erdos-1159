import json,sys
from fractions import Fraction as F
sys.path.insert(0,'.')
from indep_lp import spectrum,build,cuts
for line in open(sys.argv[1]):
    d=json.loads(line); p,k,s=d['p'],d['k'],d['s']; t=d['t']
    t4=t[3]; assert spectrum(p,s,t4)==t
    cols,R,b=build(p,s,k,t); C=cuts(p,s,t,cols); ws=sorted(C)
    z=[F(x) for x in d['y']]; m=len(b); y=z[:m]; muk=z[m]; muw=z[m+1:]
    assert len(muw)==len(ws), (len(muw),ws)
    ok=muk>=0 and all(x>=0 for x in muw)
    for j,c in enumerate(cols):
        val=sum(F(R[j][i])*y[i] for i in range(m)) - muk*(1 if c[0] and c[1][3]==k else 0) + sum(muw[a]*C[w][1][j] for a,w in enumerate(ws))
        if val<0: ok=False;break
    obj=sum(F(b[i])*y[i] for i in range(m)) - muk + sum(muw[a]*C[w][2] for a,w in enumerate(ws))
    print(p,k,s,t4,d.get('exact_ok'),'indep:',ok and obj<0, obj)
