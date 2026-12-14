import sys, os, collections; sys.path.insert(0,'.')
from ind import *
D='../../../../notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
fs=sorted(os.listdir(D)); ps=[int(a) for a in sys.argv[1].split(',')]
H=collections.defaultdict(collections.Counter)
for f in fs:
    p=int(f.split('_')[1])
    if p not in ps: continue
    P=read(D+f,p); st,v,b,sp=core(P,p,float(sys.argv[2]))
    H[p][(v,st[0])]+=1
    if v>9 or st!='OPTIMAL': print(f,len(P),st,v,b,sp,flush=True)
for p in H: print(p,dict(H[p]),flush=True)
