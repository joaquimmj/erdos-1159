import sys, lp_o as L
p=L.p
variants={'P_only':dict(P=True,D1=False,Dw=False),'BB_only':dict(P='BB',D1=False,Dw=False),'D1_only':dict(P=False,D1=True,Dw=False),'Dw_only':dict(P=False,D1=False,Dw=True),'P+D1':dict(P=True,D1=True,Dw=False),'P+Dw':dict(P=True,D1=False,Dw=True)}
orig_lemmaP, orig_delta = L.lemmaP, L.delta_ok
cases=[(int(a),int(b)) for a,b in (x.split('-') for x in sys.argv[2].split(','))]
for name,cfg in variants.items():
    def lemmaP(s,v,cfg=cfg):
        if cfg['P'] is False: return True
        if cfg['P']=='BB': return v[1]+v[2]+v[3]<=s-p
        return orig_lemmaP(s,v)
    def delta_ok(s,w,cfg=cfg):
        if w==1 and not cfg['D1']: return False
        if w>1 and not cfg['Dw']: return False
        return orig_delta(s,w)
    L.lemmaP, L.delta_ok = lemmaP, delta_ok
    res=[]
    for k,s in cases:
        alive=[t[3] for t in L.tv(s) if 4*t[3]<=k*s and L.feasible(s,t,k,False) and L.feasible(s,t,k,True)]
        res.append(f'{k}-{s}:{alive}')
    print(name, ' '.join(res), flush=True)
