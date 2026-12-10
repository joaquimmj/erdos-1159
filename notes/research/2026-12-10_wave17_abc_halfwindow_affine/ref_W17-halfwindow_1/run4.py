from mine import *
A=LD.allsets()
for p in (5,7):
    P=pts(p); Ls=lines_of(p,P); ctx=flint.nmod_mpoly_ctx.get(('T','M'),modulus=p)
    for S in A[p]:
        if len(S)<=2*p: continue
        for r in analyze(p,S,P,Ls,ctx):
            f=r['G'].factor()
            sq=[(g,int(e)) for g,e in f[1] if int(e)>1]
            if not sq: continue
            print(p,len(S),'sq factors',[(str(g),e) for g,e in sq], 'tdeg',r['G'].total_degree())
            for g,e in sq:
                dd=g.to_dict(); al=(-int(dd.get((0,1),0)))%p; be=(-int(dd.get((0,0),0)))%p
                Q=(-al%p,be)
                inS = Q in set(r['aff'])
                # e on lines through Q
                es=[r['fib'][m].get((be-m*(-al))%p,0) for m in range(p)]
                print('  Q',Q,'inS',inS,'e per direction',es)
