CASEC=False
exec(open('chk_a1core.py').read().split('tot_new=0')[0])
from fractions import Fraction as Fr
def w1(p,s,D):
    if (s-(1-p))%3==0: return 2*D>=3*(p+1)          # case A, Thm 2
    if (s-1)%3==0: return D*(p-1) >= p*p+p+1-s       # case B, Thm 1(B)
    if CASEC and (s-(p+1))%3==0: return 3*D >= 4*p-4           # case C, Thm 1(C)
    return True
cnt=0; cnt397=0; byr={0:0,1:0,2:0}; ex={}
for p in primerange(13,1010):
    for s in range(2*p+1,3*p+3):
        sp=spectra(p,s)
        if not sp: continue
        D=sp[0][1]+sp[0][2]
        if not w1(p,s,D): continue
        T=s-p-1;t=-(-T//3)
        a1=[x for x in sp if not(2<=t<p and sum(x[1:])<ballB(t,p))]
        if not a1:
            cnt+=1; r=3*t-T; byr[r]+=1
            if p<=397: cnt397+=1
            ex.setdefault(p,[]).append(s)
print('new vs full W1-A05 (Thm1 A/B/C + Thm2), s>=2p+1:',cnt,'p<=397:',cnt397,'by r',byr)
for p in (13,23,397,1009): print(p,ex.get(p))
