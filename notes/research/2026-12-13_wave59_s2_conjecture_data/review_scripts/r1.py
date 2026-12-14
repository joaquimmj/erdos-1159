import sys; sys.path.insert(0,'.')
from ind import *
R='../../../../'
for f,p in [('results/q11_cap4.txt',11),('results/q13_cap5.txt',13),('results/q17_cap5.txt',17),('results/q19_cap5.txt',19)]:
    P=read(R+f,p); print(f,len(P),len(set(P)),spec(P,p),core(P,p,60),flush=True)
