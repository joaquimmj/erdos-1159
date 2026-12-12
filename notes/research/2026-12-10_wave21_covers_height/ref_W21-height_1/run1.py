import sys; sys.dont_write_bytecode=True
from ff import *
R='/home/user/erdos-1159/'
C=R+'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
jobs=[(11,C+'PG2_11_cap5_s21_1.txt',[9,11,19]),(13,C+'PG2_13_cap5_s21_1.txt',[7,13,4]),(19,C+'PG2_19_cap5_s45_1.txt',[19,25,9]),(5,R+'drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt',[3,4,5,7,9,11])]
for p,f,ms in jobs:
    S,lines=mlines_prime(load(f),p); n=len(S)
    t={}
    for L in lines: t[len(L)]=t.get(len(L),0)+1
    print('==',f.split('/')[-1],'p',p,'s',n,'t',dict(sorted(t.items())),'profile in PG(2,%d)'%p,profile(F(p),S),flush=True)
    for m in ms:
        if m*m+m+1<n: continue
        Fm=F(m); sols=embed(n,lines,Fm,maxsol=1)
        if not sols: print('   m',m,'no realisation'); continue
        ok,pts=check_exact(n,lines,Fm,sols[0])
        pr=profile(Fm,pts)
        print('   m',m,'exact',ok,'profile',pr,'U=',pr.get(0,0),'pred U_m-U_n=',(m-p)*(m+p+1-n),flush=True)
