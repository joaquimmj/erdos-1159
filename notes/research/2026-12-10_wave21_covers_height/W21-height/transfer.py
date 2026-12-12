# realise M(S) over F_m (m prime power) by brute force over the parameter, then compute profile in PG(2,m)
import sys,itertools; sys.dont_write_bytecode=True
from geom import norm, mlines, load_coords
from param import best_plan
from gf_repo import GF, PG
def run(S,p,m):
    S=[norm(v,p) for v in S]; n=len(S); lines=mlines(S,p)
    (npar,dep),fr,st=best_plan(n,lines,60)
    G=PG(m); F=G.F
    mul=F.mul; add=F.add; sub=F.sub
    def cr(a,b): return (sub(mul[a[1]][b[2]],mul[a[2]][b[1]]), sub(mul[a[2]][b[0]],mul[a[0]][b[2]]), sub(mul[a[0]][b[1]],mul[a[1]][b[0]]))
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    found=[]
    for tv in itertools.product(range(m),repeat=npar):
        V={x:v for x,v in zip(fr,FR)}; ok=True; pi=0
        for s in st:
            if s[0]=='C':
                _,x,(a,b),(c,d)=s; P=cr(cr(V[a],V[b]),cr(V[c],V[d]))
            else:
                _,x,a,b=s; t=tv[pi]; pi+=1; P=tuple(add[V[a][i]][mul[t][V[b][i]]] for i in range(3))
            if not any(P): ok=False; break
            V[x]=P
        if not ok: continue
        pts=[G.idx[tuple(__import__('gf_repo').normalize(F,V[x]))] for x in range(n)]
        if len(set(pts))<n: continue
        # check matroid exactly
        Sset=set(pts); good=True
        lin=[frozenset(i for i in range(n) if pts[i] in L) for L in G.Lset]
        ml=set(l for l in lin if len(l)>=2)
        if ml!=set(frozenset(L) for L in lines): continue
        prof={}
        for l in lin: prof[len(l)]=prof.get(len(l),0)+1
        found.append((tv,prof))
    return n,npar,found
C='/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
for p,f,ms in [(11,'/home/user/erdos-1159/results/q11_cap4.txt',[9,11,23,25]),(11,C+'PG2_11_cap5_s21_1.txt',[9,11,19]),(13,C+'PG2_13_cap5_s21_1.txt',[7,13,16]),(19,C+'PG2_19_cap5_s45_1.txt',[25,19])]:
    for m in ms:
        try: n,npar,found=run(load_coords(f),p,m)
        except KeyError as e: print('no GF',m); continue
        print(f.split('/')[-1],'p',p,'s',n,'-> m',m,'(s-1-p=%d)'%(n-1-p),'#real.',len(found),'profiles',[sorted(x[1].items()) for x in found[:2]],flush=True)
