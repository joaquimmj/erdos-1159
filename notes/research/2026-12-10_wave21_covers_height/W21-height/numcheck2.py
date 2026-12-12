import sys,subprocess,itertools,re
sys.dont_write_bytecode=True
import sympy as sp, mpmath as mp
from numcheck import evalconf, det
mp.mp.dps=50
def char0_solutions(singfile,npar):
    txt=open(singfile).read().split('ring rz=')[0]
    txt+='\nideal GQ=std(I); print("GQ"); print(GQ); quit;'
    open('num2.sing','w').write(txt)
    out=subprocess.run(['timeout','600','Singular','-q','num2.sing'],capture_output=True,text=True).stdout
    gq=out.split('GQ\n')[1].strip().replace('\n','').split(',')
    k=max(npar,1); syms=sp.symbols(' '.join(['t%d'%i for i in range(1,k+1)]+['u']))
    polys=[sp.sympify(g.replace('^','**')) for g in gq if g.strip()]
    G=sp.groebner(polys,*syms[::-1],order='lex')  # u > ... > t1 ; last poly univariate in t1
    sols=sp.solve_poly_system(list(G),*syms)
    return sols,syms
def checksols(n,lines,fr,st,npar,sols):
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    out=[]
    for s in sols:
        tv=[mp.mpc(complex(sp.N(x,40))) for x in s[:npar]]
        V=evalconf(fr,st,tv)
        mc=0; mn=mp.mpf(10); bad=[]
        for t in itertools.combinations(range(n),3):
            d=abs(det(V[t[0]],V[t[1]],V[t[2]]))
            if t in coll: mc=max(mc,d)
            else:
                if d<mn: mn=d
                if d<1e-20: bad.append(t)
        out.append(dict(sol=[str(sp.N(x,8)) for x in s],max_coll=float(mc),min_noncoll=float(mn),nbad=len(bad),bad=bad[:5]))
    return out
