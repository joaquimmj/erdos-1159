#!/usr/bin/env python3
"""Exhaustive search for (0,1,4)-sets S with >=2 blocks, |S|<=vmax, in PG(2,q) (q prime or q in {4,8,9,16,25,27}).
WLOG S contains a block B on the line at infinity with directions {inf,0,1,lam};
S'=S minus B is affine: lines in those 4 directions meet S' in 0 or 3, other lines in 0,1,4.
Normalisation: (0,0) in S' and (0,1) in S' (homothety+translation fix all directions).
For prime q optional lex-leader: B has minimal j-invariant among blocks.
usage: dfs014.py q vmax [lam ...]"""
import sys, itertools
from math import comb
q=int(sys.argv[1]); vmax=int(sys.argv[2])
# field
def make_field(q):
    import sympy
    f=sympy.factorint(q); (p,h),=f.items()
    if h==1:
        add=[[ (a+b)%p for b in range(q)] for a in range(q)]
        mul=[[ (a*b)%p for b in range(q)] for a in range(q)]
        return p,add,mul
    # find irreducible poly of degree h over F_p
    from itertools import product
    def polymulmod(a,b,mod):
        r=[0]*(2*h)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
        for d in range(2*h-1,h-1,-1):
            c=r[d]
            if c:
                for k in range(h+1): r[d-h+k]=(r[d-h+k]-c*mod[k])%p
        return r[:h]
    for tail in product(range(p),repeat=h):
        mod=list(tail)+[1]
        if mod[0]==0: continue
        # irreducible check: x^(p^h) = x and no smaller field via brute: check no root-subfield by order of x
        elts=list(product(range(p),repeat=h))
        ok=True
        # check field: every nonzero has inverse
        enc=lambda e: sum(c*p**i for i,c in enumerate(e))
        M=[[enc(polymulmod(list(a),list(b),mod)) for b in elts] for a in elts]
        for a in range(1,q):
            if 1 not in M[a]: ok=False;break
        if ok:
            A=[[enc([(x+y)%p for x,y in zip(a,b)]) for b in elts] for a in elts]
            return p,A,M
p,ADD,MUL=make_field(q)
NEG=[next(b for b in range(q) if ADD[a][b]==0) for a in range(q)]
INV=[None]+[next(b for b in range(q) if MUL[a][b]==1) for a in range(1,q)]
def sub(a,b): return ADD[a][NEG[b]]
# affine points idx=x*q+y ; directions: slope m in 0..q-1, vertical = q
NP=q*q
lines=[]; ldir=[]; lid={}
for m in range(q):
    for c in range(q):
        pts=[x*q+ADD[MUL[m][x]][c] for x in range(q)]
        lid[(m,c)]=len(lines); lines.append(pts); ldir.append(m)
for c in range(q):
    lid[('v',c)]=len(lines); lines.append([c*q+y for y in range(q)]); ldir.append(q)
NL=len(lines)
ptlines=[[] for _ in range(NP)]
for l,pts in enumerate(lines):
    for x in pts: ptlines[x].append(l)
LP=[[None]*NP for _ in range(NP)]
for l,pts in enumerate(lines):
    for a in pts:
        for b in pts:
            if a!=b: LP[a][b]=l
def proj(i):  # affine point -> projective (x,y,1)
    return (i//q,i%q,1)
dirpt=lambda d: (0,1,0) if d==q else (1,d,0)
def det2(a,b,k):
    # bracket using coordinates other than k
    i,j=[t for t in range(3) if t!=k]
    return sub(MUL[a[i]][b[j]],MUL[a[j]][b[i]])
def jinv(pts):
    # 4 collinear projective points; choose k such that brackets nondegenerate
    for k in range(3):
        br=lambda a,b: det2(a,b,k)
        a,b,c,d=pts
        num=MUL[br(a,c)][br(b,d)]; den=MUL[br(a,d)][br(b,c)]
        if den and num and br(a,b):
            l=MUL[num][INV[den]]
            l2=sub(MUL[l][l],l); n=ADD[l2][1]; n3=MUL[MUL[n][n]][n]
            dd=MUL[l2][l2]
            return MUL[n3][INV[dd]] if dd else None
    return None
found=[]
def run(lam):
    D={q,0,1,lam}
    tgt=[3 if ldir[l] in D else 4 for l in range(NL)]
    j0=jinv([(0,1,0),(1,0,0),(1,1,0),(1,lam,0)]) if p==q else None
    cnt=[0]*NL; inS=[False]*NP; S=[]
    stats={'nodes':0}
    def blockok(l):
        if j0 is None: return True
        pts=[proj(i) for i in lines[l] if inS[i]]
        if ldir[l] in D: pts.append(dirpt(ldir[l]))
        return jinv(pts)>=j0
    def add(x):
        inS[x]=True; S.append(x); ok=True
        for l in ptlines[x]:
            cnt[l]+=1
            if cnt[l]>tgt[l]: ok=False
        return ok
    def rem(x):
        inS[x]=False; S.pop()
        for l in ptlines[x]: cnt[l]-=1
    def forbidden(x):
        for l in ptlines[x]:
            if cnt[l]>=tgt[l]: return True
        return False
    def dfs():
        stats['nodes']+=1
        if len(S)>vmax-4: return
        # find incomplete lines
        best=None;bc=None
        for l in set(L for s in S for L in ptlines[s]):
            c=cnt[l]
            if c==0 or c==tgt[l]: continue
            if tgt[l]==4 and c==1: continue
            need=tgt[l]-c
            av=[x for x in lines[l] if not inS[x] and not forbidden(x)]
            nc=comb(len(av),need)
            if nc==0: return
            if bc is None or nc<bc: best=(l,av,need); bc=nc
        if best is None:
            # closed: check all blocks j
            found.append((lam,len(S)+4,sorted(S))); print('FOUND',q,lam,len(S)+4,sorted(S),flush=True); return
        if len(S)+best[2]>vmax-4: return
        l,av,need=best
        for comb_ in itertools.combinations(av,need):
            ok=True; added=[]
            for x in comb_:
                if forbidden(x): ok=False;break
                added.append(x)
                if not add(x): ok=False;break
            if ok:
                # check newly full blocks for j
                for x in comb_:
                    for L in ptlines[x]:
                        if cnt[L]==tgt[L] and not blockok(L): ok=False;break
                    if not ok: break
            if ok: dfs()
            for x in reversed(added): rem(x)
    add(0); add(1)  # (0,0),(0,1)
    dfs()
    return stats['nodes']
lams=[int(a) for a in sys.argv[3:]]
if not lams:
    if p==q:
        seen={}
        for l in range(2,q):
            jj=jinv([(0,1,0),(1,0,0),(1,1,0),(1,l,0)]); seen.setdefault(jj,l)
        lams=sorted(seen.values())
    else: lams=list(range(2,q))
import time
for lam in lams:
    t=time.time(); n=run(lam); print('q',q,'lam',lam,'nodes',n,'time %.1f'%(time.time()-t),flush=True)
print('TOTAL found',len(found), sorted(set(f[1] for f in found)))
