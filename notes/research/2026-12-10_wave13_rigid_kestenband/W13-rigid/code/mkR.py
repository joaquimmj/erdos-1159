import sys,random
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave12_otherfamily_kahn_alon32/W12-alon32/code')
from gf import pg
q=int(sys.argv[1]); s=int(sys.argv[2])
pts,L=pg(q); n=len(pts)
rng=random.Random(7777*q+s); R=[i for i in range(n) if rng.random()<0.5]
open(f'pgB{q}.txt','w').write(f"{q} {n}\n"+"\n".join(' '.join(map(str,l)) for l in L)+"\n")
Rs=set(R); open(f'R{q}_{s}.txt','w').write(' '.join('1' if i in Rs else '0' for i in range(n)))
print(len(R))
