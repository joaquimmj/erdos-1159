import sys, json, math
from model import Model, tvec
q=int(sys.argv[1]); layers=tuple(sys.argv[2]); s_list=[int(x) for x in sys.argv[3].split(',')]
out={}
for s in s_list:
    N=q*q+q+1; D=-(s*s-(4*q+5)*s+4*N)//2
    for t3 in range(D+1):
        t=tvec(q,s,t3)
        if t is None: continue
        M=Model(q,s,t,layers); r=M.solve_highs(True,120)
        if r.status!=0: continue
        val={v:int(round(r.x[M.vidx[v]])) for v in M.vars}
        bad=M.check(val)
        if bad: print('rounding failure',s,t3,bad[:3]); continue
        xin={str(a):val[v] for a,v in M.X.items() if val[v]}
        zout={str(a):val[v] for a,v in M.Z.items() if val[v]}
        print(f"q={q} s={s} D={D} t={t} EXACT integer witness OK ({len(M.vars)} vars,{len(M.eqs)} eqs). in-profiles {xin}  out-profiles {zout}",flush=True)
        out[s]=dict(t3=t3,t=t,sol={str(v):val[v] for v in M.vars if val[v]})
        break
    else:
        print(f"q={q} s={s}: no witness")
json.dump(out,open(f'witness_q{q}_{"".join(layers)}.json','w'))
