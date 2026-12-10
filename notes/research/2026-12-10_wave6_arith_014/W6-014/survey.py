from window import analyze
from sympy import primerange, factorint
def is_pp(n):
    f=factorint(n); return len(f)==1
def status(q):
    res={}
    rows={r[0]:r for r in analyze(q)}
    for v,ok,t0,amin,amax,why,tight,m in rows.values():
        if not ok: continue
        if v==13: res[v]='char3'; continue
        if v==16: res[v]='char2'; continue
        if tight:
            k=tight[0]; z0=q+1-v+3*k
            res[v]='tight a in{%d,%d} z in{%d,%d} t0=%d'%(k,k+1,z0,z0+3,t0)
            if z0==1:
                if t0 in rows and rows[t0][1]==False: res[v]+=' -> Z* (0,1,4) of size t0 excluded by counting'
                elif t0 in (13,16): res[v]+=' -> Z* (0,1,4) size %d excluded by char'%t0
            continue
        res[v]='OPEN t0=%d amin=%d'%(t0,amin)
    return res
qs=[q for q in range(5,260) if q%2 and q%3 and is_pp(q)]
for q in qs:
    s=status(q)
    open_=[v for v in s if 'OPEN' in s[v] or ('tight' in s[v] and 'excluded' not in s[v])]
    print(q, 'FULLY EXCLUDED (Desarg.)' if not open_ else 'open v: %s'%open_[:12], {v:s[v] for v in s if v in (13,16) or 'tight' in s[v]} if q<60 else '')
