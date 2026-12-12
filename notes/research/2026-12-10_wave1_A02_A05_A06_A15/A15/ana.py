from t4 import *
import json,sys
def analyze(S,p,verbose=True):
    S=minimalize([norm(s,p) for s in S],p)
    L=loads(S,p); n=len(S); d=n-p-1
    res={'n':n,'d':d,'cap':max(L.values()),'types':sorted(collections.Counter(L.values()).items())}
    tau=[sum(1 for l in L if L[l]==1 and (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0) for s in S]
    res['tau']=sorted(collections.Counter(tau).items())
    if d<p:
        comps,om,d=theta_of(S,p)
        g=sp.gcd(sp.gcd(om[0],om[1]),om[2])
        res['sat']=g.total_degree()==0
        res['pclosed']=pclosed(comps,p)[0]
    return res
if __name__=="__main__":
    for fn in sys.argv[1:]:
        D=json.load(open(fn)); p=D['p']
        for S in D['sols']:
            print(fn,analyze([tuple(s) for s in S],p),flush=True)
