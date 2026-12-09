#!/usr/bin/env python3
"""CLI-level soundness test of gen826all.py with the run.sh option set (written by a reviewer agent, 2026-12-08).
On real cap-4 blocking sets (q = 11, 7 test sets of src/test_cube.py): random normal forms (P0 with v4 = k, tangent L0,
4-secants L1, L2, Q1, R, tangent M1) are mapped by the collineation, and the image must satisfy the CNF printed by
`gen826all.py p k s --p0type .. --l1 t --l2 Z --pencil .. --p0 M` (unit propagation + check of all clauses);
the same CNF with a wrong t or a wrong Z must reject it (non-vacuity).
usage (repo root): python3 compute/c929_all/testcli929.py   (~30 s)"""
import sys, os, itertools, random, subprocess
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')); sys.path.insert(0, REPO+'/src')
from gen_cube import plane, norm
from test_cube import find_T, apply, load
GEN=REPO+'/compute/c929_all/gen826all.py'
def sat_dimacs(text, xs):
    cl=[]; n=None
    for l in text.split('\n'):
        if not l or l[0]=='c': continue
        if l.startswith('p cnf'): n=int(l.split()[2]); continue
        c=list(map(int,l.split())); assert c[-1]==0; cl.append(c[:-1])
    val={i+1:b for i,b in enumerate(xs)}
    ch=True
    while ch:
        ch=False
        for c in cl:
            if any(val.get(abs(x))==(x>0) for x in c): continue
            fr=[x for x in c if abs(x) not in val]
            if len(fr)==1: val[abs(fr[0])]=fr[0]>0; ch=True
    for v in range(1,n+1): val.setdefault(v,False)
    bad=[c for c in cl if not any(val[abs(x)]==(x>0) for x in c)]
    return not bad
def gen(args):
    return subprocess.run([sys.executable,GEN]+list(map(str,args)),capture_output=True,text=True,check=True).stdout
def run(fname,p,nsamp,seed=1):
    S=set(load(fname,p)); pts,idx,lines=plane(p); Lp=[set(pts[i] for i in L) for L in lines]
    sec=lambda L: len(L&S); v=lambda P,i: sum(1 for L in Lp if P in L and sec(L)==i)
    assert all(1<=sec(L)<=4 for L in Lp)
    f={P:v(P,4) for P in pts}; k=max(f[P] for P in S); s=len(S)
    minimal=all(v(P,1)>0 for P in S)
    print(fname,'p',p,'s',s,'k',k,'minimal',minimal, 'P0 types',sorted({(v(P,1),v(P,2),v(P,3),f[P]) for P in S if f[P]==k}))
    rnd=random.Random(seed); ok=0; rej=0
    P0s=[P for P in S if f[P]==k]
    for _ in range(nsamp):
        P0=rnd.choice(P0s); typ=(v(P0,1),v(P0,2),v(P0,3))
        tans=[L for L in Lp if P0 in L and sec(L)==1]
        if not tans: continue
        L0=rnd.choice(tans)
        four=[L for L in Lp if P0 in L and sec(L)==4]; L1,L2=rnd.sample(four,2)
        Q1,R=rnd.sample(sorted((L1&S)-{P0}),2)
        M1s=[L for L in Lp if Q1 in L and sec(L)==1]
        if not M1s: continue
        M1=rnd.choice(M1s)
        T=find_T(p,P0,next(P for P in L0 if P!=P0),Q1,R,next(P for P in M1 if P!=Q1),next(P for P in L2 if P!=P0))
        TS={apply(T,P,p) for P in S}; xs=[P in TS for P in pts]
        t=next(P[2] for P in TS if P[1]==0 and P[0]==1 and P[2] not in (0,1))
        Z=sorted(P[2] for P in TS if P[0]==1 and P[1]==1 and P[2]!=0); assert len(Z)==3
        pen={m:sum(1 for P in TS if P[0]==1 and P[1]==m)+1 for m in range(p)}
        assert pen[0]==4 and pen[1]==4
        part=lambda sz: ','.join(str(m) for m in range(2,p) if pen[m]==sz) or '-'
        M=part(4)
        base=[p,k,s,'--p0type',','.join(map(str,typ))]
        args=base+['--l1',t,'--l2',','.join(map(str,Z)),'--pencil',f'{part(4)};{part(1)};{part(2)};{part(3)}']
        if M!='-': args+=['--p0',M]
        assert sat_dimacs(gen(args),xs),(fname,args); ok+=1
        # non-vacuity: wrong t, wrong Z must be rejected
        tw=next(z for z in range(2,p) if z!=t)
        a2=list(args); a2[a2.index('--l1')+1]=tw; assert not sat_dimacs(gen(a2),xs); rej+=1
        Zw=sorted(set(Z)^{Z[0]}|{next(z for z in range(1,p) if z not in Z)}); a3=list(args); a3[a3.index('--l2')+1]=','.join(map(str,Zw)); assert not sat_dimacs(gen(a3),xs); rej+=1
        a4=[p,k,s+1]+args[3:]; assert not sat_dimacs(gen(a4),xs); rej+=1
        a5=[p,k-1,s]+args[3:]
    print('  accepted',ok,'normal forms; rejected',rej,'wrong variants')
for fn in sorted(os.listdir(REPO+'/results/test_sets')): run(REPO+'/results/test_sets/'+fn,7,12)
run(REPO+'/results/q7_cap4.txt',7,12)
run(REPO+'/results/q11_cap4.txt',11,12)
print('ALL CLI SOUNDNESS CHECKS PASSED')
