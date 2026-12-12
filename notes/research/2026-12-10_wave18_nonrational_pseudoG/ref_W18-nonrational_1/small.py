import sys,json
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from load import allsets
from chk import *
A=allsets()
for p in (5,7,11):
    P=points(p); L=lines_of(p,P)
    out=Counter(); npairs=0; c4fail=0
    for S in A[p]:
        Ss=set(S); ld=[len(Ss.intersection(l)) for l in L]
        tang=[i for i in range(len(L)) if ld[i]==1]
        for li in tang:
            P0=[j for j in L[li] if j in Ss][0]
            aff=coords(p,P,S,P[li],P0)
            d=len(S)-1-p
            # corollary 2 counting check (cheap) for all pairs
            cnt=Counter()
            for m in range(p):
                for (a,b) in aff: cnt[(m,(b-m*a)%p)]+=1
            tk=Counter(cnt[(m,c)] for m in range(p) for c in range(p))
            N=sum(v for k,v in tk.items() if k>=2)
            na=Counter(a for a,b in aff); V=sum(n*(n-1) for n in na.values()); dl=d-p
            npairs+=1
            if not (2*(tk[2]+tk[3])==2*p+dl+V-dl*dl and 3*(N-d*(p+1-d))==p*p+(4*dl-1)*p+2*dl*dl-2*dl+V-tk[3]): c4fail+=1
            if d>=p: out[('d>=p',len(S))]+=1; continue
            if p==11 and out[('n11',)]>=40: continue
            if p==11: out[('n11',)]+=1
            r=analyse(p,aff)
            Esq=all(e==1 for _,e in r['Efac'])
            out[(r['s'],r['d'],'Dinf',r['Dinf'],'eps',r['eps'],'Edeg',r['Edeg'],'slack',r['slack'],r['ident'],'Esq',Esq,'rs',r['ratsing'],r['loc_ok'],r['topsq']==(r['Dinf']==0))]+=1
    print('p',p,'sets',len(A[p]),'pairs',npairs,'cor2 fails',c4fail)
    for k,v in sorted(out.items(),key=str): print('  ',k,v)
