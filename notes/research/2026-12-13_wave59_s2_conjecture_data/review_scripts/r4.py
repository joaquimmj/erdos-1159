import sys; sys.path.insert(0,'.')
from ind import *
D='../../../../notes/research/2026-12-11_sweep_p41_151/witnesses/'
P=read(D+'p113_K7.txt',113); print(len(P),flush=True)
print('k=21',core(P,113,150,k=21),flush=True)
print('k=22',core(P,113,150,k=22),flush=True)
