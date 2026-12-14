import sys, random; sys.path.insert(0,'.')
from indep import *
from run1 import summ
R='../../../../'
W3=R+'notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/'
jobs=[('results/q13_cap5.txt',13),('results/q17_cap5.txt',17),('results/q19_cap5.txt',19)]
jobs+=[(W3[len(R):]+f,int(f.split('_')[0][1:])) for f in ['p19_C6_s31_mine.txt','p23_C6_s48.txt','p23_C6_s49.txt','p23_C6_s50.txt','p23_C6_s51.txt','p23_C6_s52.txt']]
for f,q in jobs:
    Fd=F(q); summ(f.split('/')[-1],Fd,readset(R+f,Fd),nullrng=random.Random(2))
