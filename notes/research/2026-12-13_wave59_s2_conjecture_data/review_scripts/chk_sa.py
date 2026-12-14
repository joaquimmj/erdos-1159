from myplane import *
from collections import Counter
for h,red in ((2,[1,1]),(3,[1,1,0])):
    q,add,mul=gf(h,red); pts,idx,lines,dot=pg(q,add,mul)
    sq={mul[a][a] for a in range(1,q)}
    nu=next(a for a in range(1,q) if a not in sq)
    inu=next(b for b in range(1,q) if mul[nu][b]==1)
    S=set()
    for x in range(q):
        c=mul[mul[x][x]][x]; S.add(idx[(x,c,1)]); S.add(idx[(x,mul[c][inu],1)])
    S.add(idx[(0,1,0)])
    for name,T in (('SA',S),('SA+B',S|{idx[(1,0,0)]})):
        ld=[len(T&set(L)) for L in lines]
        C=[idx[(0,0,1)],idx[(0,1,0)],idx[(1,0,0)]]
        cnt=Counter()
        for L,x in zip(lines,ld):
            on=tuple(c in L for c in C); cnt[(on,x)]+=1
        print(q,name,len(T),sorted(set(ld)),[c in T for c in C]); print('  ',sorted(cnt.items()))
