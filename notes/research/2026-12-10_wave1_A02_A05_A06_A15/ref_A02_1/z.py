from pg import *
def chk(fn,p,C):
    S=[norm(x,p) for x in load(fn)]; Ss=set(S); Ls=lines(p); s=len(S); k=s-p
    out=[]
    for P in S:
        thr=[M for M in Ls.values() if P in M]
        tang=sum(1 for M in thr if len(M&Ss)==1); z=len(thr)-tang
        lo=max(p-k+2,(p+k-1)/(C-1))
        out.append((z,tang>0,lo<=z<=k))
    print(fn.split('/')[-1],'s',s,'k',k,'lo',max(p-k+2,(p+k-1)/(C-1)),sorted(set(out)))
R='/home/user/erdos-1159/results/'
chk(R+'q13_cap5_illes_pisinger24.txt',13,5)
chk(R+'q7_cap4.txt',7,4); chk(R+'q11_cap4.txt',11,4)
