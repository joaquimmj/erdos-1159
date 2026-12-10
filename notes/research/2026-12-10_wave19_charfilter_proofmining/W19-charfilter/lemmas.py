import sys, json, glob, itertools
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from gf import PG, normalize, factor
from collections import Counter, defaultdict
def char(q): return factor(q)[0]
def load_all():
    sets=defaultdict(set)
    from load import allsets
    A=allsets()
    for p in A:
        for S in A[p]: sets[p].add(tuple(sorted(S)))
    Gs={}
    for fn,q in [('/home/user/erdos-1159/results/q7_cap4.txt',7),('/home/user/erdos-1159/results/q11_cap4.txt',11)]+[(f,7) for f in glob.glob('/home/user/erdos-1159/results/test_sets/q7*.txt')]:
        G=Gs.setdefault(q,PG(q)); S=[]
        for line in open(fn):
            if line.startswith('#') or not line.strip(): continue
            v=tuple(int(t)%q for t in line.split()); S.append(G.idx[normalize(G.F,v)])
        sets[q].add(tuple(sorted(S)))
    for fn in glob.glob('sets_q*.json'):
        q=int(fn[6:-5])
        for S in json.load(open(fn)): sets[q].add(tuple(S))
    # explicit q=9 (1,4)-sets
    G=Gs.setdefault(9,PG(9)); F=G.F
    baer=[i for i,v in enumerate(G.P) if all(c<3 for c in v)]
    def pw(x,k):
        r=1
        for _ in range(k): r=F.mul[r][x]
        return r
    unital=[i for i,v in enumerate(G.P) if F.add[F.add[pw(v[0],4)][pw(v[1],4)]][pw(v[2],4)]==0]
    sets[9].add(tuple(sorted(baer))); sets[9].add(tuple(sorted(unital)))
    return sets
def is_minimal(G,S,ld):
    Ss=set(S)
    return all(any(ld[j]==1 for j in G.ptlines[P]) for P in S)
class Ctx:
    def __init__(self,G,S):
        self.G=G; self.S=S; self.Ss=set(S); self.s=len(S); self.q=G.q; self.p=char(G.q)
        self.ld=G.loads(S); self.t=Counter(self.ld)
        self.v={}
        for P in range(G.N):
            c=Counter(self.ld[j] for j in G.ptlines[P]); self.v[P]=c
        self.minimal=is_minimal(G,S,self.ld)
R={}
def rec(name,status): R.setdefault(name,Counter())[status]+=1
def evaluate(G,S):
    c=Ctx(G,S); q,s,p,t=c.q,c.s,c.p,c.t; N=G.N; out={}
    # 1 standard equations
    ok = sum(t.values())==N and sum(i*t[i] for i in t)==s*(q+1) and sum(i*(i-1)*t[i] for i in t)==s*(s-1)
    out['STD']= 'holds' if ok else 'FAILS'
    # 2 M3 congruences
    C2=s*(s-1)//2
    ok=(t[2]-C2)%3==0 and (t[3]-2*(s*(q+1)-N-C2))%3==0
    out['M3']='holds' if ok else 'FAILS'
    # 3 O14 conclusion: defect lines exist
    out['O14:t2+t3>=1']='holds' if t[2]+t[3]>=1 else 'FAILS'
    # 4 Lemma0: defect lines exist and not all concurrent
    D=[j for j in range(N) if c.ld[j] in (2,3)]
    if not D: out['W16-Lemma0']='FAILS(no defect)'
    else:
        common=set(G.L[D[0]])
        for j in D[1:]: common&=G.Lset[j]
        out['W16-Lemma0']='holds' if not common else 'FAILS(concurrent)'
    # 5 Blokhuis 3(q+1)/2 (minimal)
    if c.minimal: out['Blokhuis s>=3(q+1)/2']='holds' if 2*s>=3*(q+1) else 'FAILS'
    else: out['Blokhuis s>=3(q+1)/2']='n/a'
    # 6 Szonyi 1 mod p for minimal s<3(q+1)/2
    if c.minimal and 2*s<3*(q+1):
        out['Szonyi 1 mod p']='holds' if all((k-1)%p==0 for k in c.ld) else 'FAILS'
    else: out['Szonyi 1 mod p']='n/a'
    # 7 BB86 P1, P2, P3 (literal q and char p versions)
    if c.minimal:
        e=s-q-1
        f1=f2q=f2p=f3q=f3p=0
        for P in S:
            v=c.v[P]
            if v[1] < 2*q+1-s: f1+=1
            def P2(mod):
                if e%mod: return v[3]+v[4]<=e
                return v[3]+v[4]<=e-1 or v[2]==0
            def P3(mod):
                if (e*(e-1))%mod: return v[4]<=e-1
                return v[4]<=e-2 or v[3]==0
            f2q+= not P2(q); f2p+= not P2(p); f3q+= not P3(q); f3p+= not P3(p)
        out['P1(BB86)']='holds' if f1==0 else 'FAILS'
        out['P2 lit(q∤e)']='holds' if f2q==0 else 'FAILS'
        out['P2 char(p∤e)']='holds' if f2p==0 else 'FAILS'
        out['P3 lit(q∤e(e-1))']='holds' if f3q==0 else 'FAILS'
        out['P3 char(p∤e(e-1))']='holds' if f3p==0 else 'FAILS'
    else:
        for k in ['P1(BB86)','P2 lit(q∤e)','P2 char(p∤e)','P3 lit(q∤e(e-1))','P3 char(p∤e(e-1))']: out[k]='n/a'
    # 8 Lemma Delta (minimal), literal e<=q-2 and char e<=p-2
    for key,bound in (('Delta lit(e<=q-2)',q-2),('Delta char(e<=p-2)',p-2)):
        if not c.minimal: out[key]='n/a'; continue
        app=0; fail=0
        for j in range(N):
            w=c.ld[j]; e=s-w-q
            if not (0<=e<=bound and s<3*q+3-2*w): continue
            app+=1
            lhs=0
            for R_ in G.L[j]:
                if R_ in c.Ss: continue
                for jj in G.ptlines[R_]:
                    if jj!=j: lhs+=max(0,c.ld[jj]-2)
            if lhs>e*(e-1): fail+=1
        out[key]='n/a' if app==0 else ('holds' if fail==0 else 'FAILS(%d/%d lines)'%(fail,app))
    # 9 Lemma T literal: lines with |S\l| = q+3f, f>=1, 3f<=q-2
    app=0; fail=0
    for j in range(N):
        A=s-c.ld[j]; f=(A-q)//3
        if A-q<3 or (A-q)%3 or 3*f>q-2 or c.ld[j]==0: continue
        cubes=[]
        for R_ in G.L[j]:
            if R_ in c.Ss: continue
            if all(c.ld[jj] in (1,4) for jj in G.ptlines[R_] if jj!=j): cubes.append(R_)
        if len(cubes)<=f: continue  # trivially fine
        app+=1
        Flines=[[jj for jj in G.ptlines[R_] if jj!=j and c.ld[jj]==4] for R_ in cubes]
        cnt=Counter(); 
        for fl in Flines:
            for jj in fl:
                for Q in G.L[jj]:
                    if Q not in G.Lset[j]: cnt[Q]+=1
        centres=[Q for Q in cnt if cnt[Q]==len(cubes)]
        bad = len(centres)>f or any(cnt[Q]>f for Q in cnt if Q not in centres)
        fail+=bad
    out['LemmaT(T2) lit']='n/a' if app==0 else ('holds' if fail==0 else 'FAILS(%d/%d)'%(fail,app))
    # 10 W16 Cor B: s<=2q, tangent l at P0: #clean points of l\{P0} <= s-q-1
    if s<=2*q:
        nonclean=set()
        for j in D: nonclean|=G.Lset[j]
        fail=0; app=0
        for j in range(N):
            if c.ld[j]!=1: continue
            app+=1
            P0=[X for X in G.L[j] if X in c.Ss][0]
            clean=sum(1 for X in G.L[j] if X!=P0 and X not in nonclean)
            if clean>s-q-1: fail+=1
        out['W16-CorB']='holds' if fail==0 else 'FAILS(%d/%d tangents)'%(fail,app)
    else: out['W16-CorB']='n/a'
    # 11 type (1,2,4) and size 2q+3 => q≡1 mod 3 (W7 L1)
    if t[3]==0 and s==2*q+3: out['W7-L1']='holds' if q%3==1 else 'FAILS'
    else: out['W7-L1']='n/a'
    # 12 (1,4)-type existence check (W5 pseudo-(1,4) realized?)
    out['is (1,4)-set']='yes' if set(c.ld)<= {1,4} else 'no'
    return out,c
if __name__=='__main__':
    sets=load_all(); table={}
    for q in sorted(sets):
        G=PG(q); agg=defaultdict(Counter); sizes=Counter(); nmin=0
        for S in sets[q]:
            o,c=evaluate(G,list(S)); sizes[len(S)]+=1; nmin+=c.minimal
            for k,v in o.items(): agg[k][v.split('(')[0] if v.startswith('FAILS') else v]+=1
        table[q]={k:dict(v) for k,v in agg.items()}
        print('q=%d: %d sets (%d minimal), sizes %s'%(q,len(sets[q]),nmin,dict(sorted(sizes.items()))))
        for k,v in agg.items(): print('   %-24s %s'%(k,dict(v)))
    json.dump(table,open('lemma_table.json','w'),indent=1)
