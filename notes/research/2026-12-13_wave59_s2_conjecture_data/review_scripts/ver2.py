import sys; sys.path.insert(0,'.')
from indep import *
W3='../../../../notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/'
for f,q in [('hesse_p7_C4.txt',7),('hesse_p13_C5.txt',13),('A5_p11_C5.txt',11)]:
    Fd=F(q); S=readset(W3+f,Fd); ld=loads(Fd,S); C=max(ld)
    res=analyse(Fd,S,C)
    top=sorted([r for r in res if r['adm']],key=lambda r:-r['aligned']/r['B'])[:3]
    for r in top: print(f,C,{k:(round(float(v),3) if isinstance(v,float) else v) for k,v in r.items()})
