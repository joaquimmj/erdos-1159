import json,sys,time
from chk import *
p=11
S=json.loads(open('/home/user/erdos-1159/notes/research/2026-12-09_wave1_A03_A11_A13/A11/cap4_p11.txt').read().strip())
P=points(p); L=lines_of(p,P); Ss=set(S)
ld=[len(Ss.intersection(l)) for l in L]
print('s',len(S),'load dist',Counter(ld))
tang=[i for i in range(len(L)) if ld[i]==1]
print('tangents',len(tang))
out=Counter(); t0=time.time()
for k,li in enumerate(tang):
    P0=[j for j in L[li] if j in Ss][0]
    aff=coords(p,P,S,P[li],P0)
    r=analyse(p,aff,full=(k<3))
    na=Counter(a for a,b in aff); V=sum(n*(n-1) for n in na.values()); dl=r['d']-p; t2=r['tk'].get(2,0); t3=r['tk'].get(3,0)
    c1= 2*(t2+t3)==2*p+dl+V-dl*dl
    c2= 3*r['slack']==p*p+(4*dl-1)*p+2*dl*dl-2*dl+V-t3
    if k<3: print(r, 'V',V,c1,c2)
    out[(r['d'],r['N'],r['Dinf'],r['eps'],r['Edeg'],r['slack'],r['ident'],tuple(r['Efac']),r['ratsing'],r['loc_ok'],r['topsq'],c1,c2)]+=1
for k,v in out.items(): print(k,v)
print('time',time.time()-t0)
