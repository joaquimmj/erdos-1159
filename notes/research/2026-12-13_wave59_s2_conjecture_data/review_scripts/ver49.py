import sys; sys.path.insert(0,'.')
from indep import *
R='../../../../notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/p23_C6_s49.txt'
Fd=F(23); S=readset(R,Fd)
res=analyse(Fd,S,6)
hits=[r for r in res if r['adm'] and r['aligned']>=13]
print(len(hits)); 
for r in hits[:5]: print(r)
import json; json.dump([list(map(int,r['line'])) for r in hits],open('hits49.json','w'))
