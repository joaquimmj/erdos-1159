# Build realization ideal over Z via constructive parametrisation; run Singular; report ideal ∩ Z and std over F_p.
import sys, itertools, subprocess, json
import sympy as sp
def build(n,lines,name):
    same={}
    for l in lines:
        for a,b in itertools.combinations(l,2): same[frozenset((a,b))]=frozenset(l)
    def col(a,b,c): k=frozenset((a,b)); return k in same and c in same[k]
    frame=next(F for F in itertools.combinations(range(n),4) if not any(col(*t) for t in itertools.combinations(F,3)))
    E=[sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1]),sp.Matrix([1,1,1])]
    pos={v:E[i] for i,v in enumerate(frame)}; params=[]; eqs=[]
    rest=[v for v in range(n) if v not in pos]
    while rest:
        best=None
        for v in rest:
            L=set()
            for a,b in itertools.combinations(list(pos),2):
                if col(a,b,v): L.add(same[frozenset((a,b))])
            if best is None or len(L)>best[0]: best=(len(L),v,L)
        k,v,L=best; L=list(L)
        if k>=2:
            def lineof(Ls):
                pts=[u for u in Ls if u in pos][:2]; return pos[pts[0]].cross(pos[pts[1]])
            P=lineof(L[0]).cross(lineof(L[1]))
        elif k==1:
            pts=[u for u in L[0] if u in pos][:2]; lam=sp.Symbol('l%d'%len(params)); params.append(lam)
            P=pos[pts[1]]+lam*pos[pts[0]]
        else:
            x,y=sp.symbols('x%d y%d'%(len(params),len(params))); params+= [x,y]
            P=sp.Matrix([x,y,1])  # chart: free point; NOTE only z!=0 chart
            print('WARNING free point chart',file=sys.stderr)
        pos[v]=sp.expand(P); rest.remove(v)
    dets=[]; nondeg=[]
    for t in itertools.combinations(range(n),3):
        d=sp.expand(sp.Matrix.hstack(pos[t[0]],pos[t[1]],pos[t[2]]).det())
        if col(*t):
            if d!=0: eqs.append(d)
        else:
            nondeg.append(d)
    return params,eqs,nondeg
def singular(params,eqs,nondeg,name):
    t=sp.Symbol('tt'); prod=sp.Integer(1)
    for d in nondeg: prod*=d
    if any(d==0 for d in nondeg): return 'degenerate nondeg=0 -> not realizable (identically)'
    vars_=[str(p) for p in params]+['tt']
    gens=[str(e) for e in eqs]+['tt*('+str(prod)+')-1']
    script='ring r=integer,(%s),dp;\noption(redSB);\nideal I=%s;\nideal G=std(I);\nG;\nquit;\n'%(','.join(vars_),','.join(g.replace('**','^') for g in gens))
    open('sing_%s.sing'%name,'w').write(script)
    out=subprocess.run(['Singular','-q','sing_%s.sing'%name],capture_output=True,text=True,timeout=600).stdout
    return out
if __name__=='__main__':
    cfgs={
     'fano':(7,[[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6],[4,5,6]]),
     'nonfano':(7,[[0,1,4],[2,3,4],[0,2,5],[1,3,5],[0,3,6],[1,2,6]]),
     'maclane8':(8,None),
     'ag23_minus_pt_plus_inf9':(9,[[1, 4, 7], [6, 7, 8], [2, 4, 6], [1, 5, 6], [3, 4, 5, 8], [2, 3, 7], [0, 3, 6], [0, 5, 7], [0, 1, 2, 8]]),
     'hesse_plus_concurrent10':(10,[[2, 5, 8], [1, 4, 7], [6, 7, 8, 9], [2, 4, 6], [1, 5, 6], [3, 4, 5, 9], [2, 3, 7], [1, 3, 8], [0, 3, 6], [0, 5, 7], [0, 4, 8], [0, 1, 2, 9]]),
     'hesse9':(9,None),
    }
    # AG(2,3) labels (i,j)->3i+j
    ag=[]
    for d in [(0,1),(1,0),(1,1),(1,2)]:
        for b in range(3):
            pts=set()
            for t in range(3):
                # line: base point varies
                pass
    pts=[(i,j) for i in range(3) for j in range(3)]
    L=set()
    for a,b in itertools.combinations(pts,2):
        d=((b[0]-a[0])%3,(b[1]-a[1])%3)
        L.add(frozenset(((a[0]+k*d[0])%3*3+(a[1]+k*d[1])%3) for k in range(3)))
    hesse=[sorted(l) for l in L]
    cfgs['hesse9']=(9,hesse)
    cfgs['maclane8']=(8,[[x for x in l if x!=8] for l in hesse if 8 not in l])
    which=sys.argv[1:] or list(cfgs)
    for nm in which:
        n,lines=cfgs[nm]
        params,eqs,nondeg=build(n,lines,nm)
        print('==',nm,'params',params,'#eqs',len(eqs),flush=True)
        print(singular(params,eqs,nondeg,nm))
