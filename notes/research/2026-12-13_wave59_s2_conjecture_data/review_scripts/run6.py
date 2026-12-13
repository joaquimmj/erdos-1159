import sys; sys.path.insert(0,'.')
from indep import *
for q in (27,25):
    Fd,S=S_A(q); ld=loads(Fd,S); C=max(ld); print(q,'C',C,'minload',min(ld),'s',len(S),flush=True)
    res=analyse(Fd,S,C)
    b=max(res,key=lambda r:(r['aligned'] if r['d0']>0 else 0))
    print({k:(round(float(v),2) if isinstance(v,float) else v) for k,v in b.items()}, 'any truly admissible:', any(r['adm'] for r in res),flush=True)
