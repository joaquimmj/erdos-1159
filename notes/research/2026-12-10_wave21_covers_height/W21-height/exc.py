import sys,json; sys.dont_write_bytecode=True
from geom import *; from gensat import run
C='/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
for p,f in [(11,'/home/user/erdos-1159/results/q11_cap4.txt'),(11,C+'PG2_11_cap5_s21_1.txt'),(13,C+'PG2_13_cap5_s21_1.txt'),(19,C+'PG2_19_cap5_s45_1.txt')]:
    S=[norm(v,p) for v in load_coords(f)]; lines=mlines(S,p)
    t={}
    for L in lines: t[len(L)]=t.get(len(L),0)+1
    prof=profile(S,p)
    o,tm,npar=run(len(S),lines,p,f.split('/')[-1][:-4])
    o='\n'.join(l for l in o.split('\n') if not l.startswith('//'))
    print('==',f.split('/')[-1],p,len(S),'mlines',t,'profile',prof,'npar',npar,tm); print(o[-700:])
