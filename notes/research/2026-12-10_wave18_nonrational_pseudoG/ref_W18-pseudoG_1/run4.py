import json
from chk import *
def G_from_fibres(E,p):
    d=sum(E[0].values())
    coefs=[]
    for m in range(p):
        c=[1]
        for r,e in E[m].items():
            for _ in range(e):
                nc=[0]*(len(c)+1)
                for i,x in enumerate(c): nc[i]=(nc[i]-r*x)%p; nc[i+1]=(nc[i+1]+x)%p
                c=nc
        coefs.append(c)  # low->high
    G={}
    for i in range(d+1):
        vals=[coefs[m][i] for m in range(p)]
        # interpolate
        cc=[vals[0]]+[(-sum(vals[m]*pow(m,p-1-j,p) for m in range(p)))%p for j in range(1,p)]
        for j,x in enumerate(cc):
            if x: G[(i,j)]=x
    return G,d
for fn,p in [('level1_p5.json',5),('level1_p5_hi1.json',5),('level1_p7_hi2.json',7)]:
    W=json.load(open('scratch/atk/W18-pseudoG/'+fn))
    w={tuple(map(int,k.split(','))):v for k,v in W.items()}
    # line sums: nonvertical y=mx+c (ideal pt weight 0), vertical x=a (+P0 weight1), linf=1
    E=[]; loads=[]
    for m in range(p):
        e={}
        for c in range(p):
            L=sum(w[(x,(m*x+c)%p)] for x in range(p)); loads.append(L)
            if L-1: e[c]=L-1
        E.append(e)
    vl=[sum(w[(a,b)] for b in range(p))+1 for a in range(p)]
    loads+=vl+[1]
    s=sum(w.values())+1
    Ex=sum(v*(v-1) for v in w.values())
    print(fn,'s',s,'loads range',min(loads),max(loads),'vals',sorted(set(w.values())),'E',Ex,'sumL(L-1)-s(s-1)',sum(L*(L-1) for L in loads)-s*(s-1),'pE',p*Ex)
    G,d=G_from_fibres(E,p)
    res=G_only_analysis(G,p,4)
    print('  d',d,'R',res['R'],'S',res['S'],'V',res.get('V'),'ii_excess',res.get('ii_excess'),'recon==w',res.get('w')==w)
