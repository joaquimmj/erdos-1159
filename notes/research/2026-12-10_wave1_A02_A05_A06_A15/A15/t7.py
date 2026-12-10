from t6 import *
for p in [11,13]:
    for k in range(2,p):
        f=[pow(x,k,p) for x in range(p)]
        S=redei_set(f,p); n=len(S); d=n-p-1
        if d<=p-2:
            L=loads(S,p)
            comps,om,d=theta_of(S,p)
            print('p',p,'k',k,'n',n,'d',d,'cap',max(L.values()),'pclosed',pclosed(comps,p)[0])
