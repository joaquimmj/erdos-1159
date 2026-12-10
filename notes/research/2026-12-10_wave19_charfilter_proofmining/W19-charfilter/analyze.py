import json,sys
from fractions import Fraction as Fr
def interp(xs,ys):
    # Lagrange -> evaluator
    def f(x):
        s=Fr(0)
        for i,(xi,yi) in enumerate(zip(xs,ys)):
            t=Fr(yi)
            for j,xj in enumerate(xs):
                if j!=i: t*=Fr(x-xj,xi-xj)
            s+=t
        return s
    return f
D={}
for fn in sys.argv[1:]: D.update(json.load(open(fn)))
fitq=[5,7,11,13,17,19,23,25]; 
for k,v in D.items():
    n=int(k.split('_')[0]); deg=max(0,2*(n-4)) if v['nfix']==4 else 2*(n-3)+2  # degree bound
    c={int(a):Fr(b)*((int(a)-1)**2 if v['nfix']==3 else 1) for a,b in v['counts'].items()}
    xs=fitq[:deg+1]; f=interp(xs,[c[x] for x in xs])
    bad={q:(str(c[q]),str(f(q))) for q in c if f(q)!=c[q]}
    print(k,v['lines'],'deg<=',deg,'fit on',xs[-1],'MISMATCH' if bad else 'ok',bad if bad else '', 'q=13:',c[13])
