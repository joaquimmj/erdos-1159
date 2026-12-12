import json,sys,ast,collections
for f in sys.argv[1:]:
    d=json.load(open(f)); q=d['q']; s=d['s']; t={int(k):v for k,v in d['t'].items()}
    N=q*q+q+1
    X=collections.Counter();Z=collections.Counter();other=collections.Counter()
    for keys,val in d['sol']:
        k=ast.literal_eval(keys[0])
        if k[0]=='x': X[tuple(k[1])]+=val
        elif k[0]=='z': Z[tuple(k[1])]+=val
        else: other[k[0]]+=1
    ok=[]
    ok.append(sum(t.values())==N)
    ok.append(sum(i*t[i] for i in t)==s*(q+1))
    ok.append(sum(i*(i-1)//2*t[i] for i in t)==s*(s-1)//2)
    ok.append(sum(X.values())==s); ok.append(sum(Z.values())==N-s)
    for p,c in X.items():
        ok.append(sum(p)==q+1 and sum(i*p[i-1] for i in range(1,5))-sum(p)==s-1)
    for p,c in Z.items():
        ok.append(sum(p)==q+1 and sum(i*p[i-1] for i in range(1,5))==s)
    for i in range(1,5):
        ok.append(sum(c*p[i-1] for p,c in X.items())==i*t[i])
        ok.append(sum(c*p[i-1] for p,c in Z.items())==(q+1-i)*t[i])
        for j in range(1,5):
            tot=sum(c*p[i-1]*p[j-1] for D in (X,Z) for p,c in D.items())
            want=t[i]*t[j] if i!=j else t[i]*t[i]-t[i]+t[i]  # sum n_i^2 = t_i(t_i-1)+ sum n_i = t_i^2 - t_i + (q+1)t_i
            if i==j: want=t[i]*(t[i]-1)+(q+1)*t[i]
            ok.append(tot==want)
    print(f, all(ok), len(ok), 'xtypes',len(X),'ztypes',len(Z), dict(other))
