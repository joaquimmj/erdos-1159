import sys; sys.path.insert(0,'.')
from indep import *
R='../../../../'
for f,q in [('results/q7_cap4.txt',7),('results/q11_cap4.txt',11)]:
    Fd=F(q); S=readset(R+f,Fd); res=analyse(Fd,S,4)
    top=sorted([r for r in res if r['adm']],key=lambda r:-r['aligned']/r['B'])[:4]
    for r in top: print(f,{k:(round(v,2) if isinstance(v,float) else v) for k,v in r.items()})
