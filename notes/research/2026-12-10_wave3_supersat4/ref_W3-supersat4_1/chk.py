import glob,re,os,json,itertools,random
from fractions import Fraction as F
W='/home/user/erdos-1159/notes/research/2026-12-10_wave2_eK_bulk/W2-eK-growth'
def D(p):
    t=open(f'{W}/D{p}.txt').read().split(); N=int(t[1]); d=list(map(int,t[2:]))
    assert N==p*p+p+1 and len(d)==p+1
    diffs=sorted((a-b)%N for a in d for b in d if a!=b); assert diffs==list(range(1,N)), p
    return N,d
def check(p,S,N,d):
    Ss=set(S); s=len(Ss); loads=[sum(((x+j)%N) in Ss for x in d) for j in range(N)]
    # each Singer line L_j = d+j; check incidences sum
    t=[loads.count(i) for i in range(max(loads)+1)]
    assert sum(t)==N and sum(i*c for i,c in enumerate(t))==s*(p+1) and sum(i*(i-1)*c for i,c in enumerate(t))==s*(s-1)
    return s,t
best={}
fs=glob.glob(f'{W}/sets/inv_p*_K4_*.txt')+glob.glob(f'{W}/ls_out/ls_p*_K4_*.txt')
for f in sorted(fs):
    p=int(re.search(r'_p(\d+)_',f).group(1)); N,d=D(p)
    L=[l for l in open(f).read().strip().split('\n') if l.strip() and l.strip()[0].isdigit()]
    if not L: continue
    s,t=check(p,list(map(int,L[-1].split())),N,d)
    if max(i for i,c in enumerate(t) if c)>4: print('cap>4',f,t); continue
    t+=[0]*(5-len(t)); q=p; Phi=s*s-(4*q+5)*s+4*N; bad=t[0]+t[2]+t[3]
    assert 6*t[0]==Phi+2*bad and 4*t[0]==Phi+2*(t[2]+t[3])
    T3=t[3]+4*t[4]; assert F(s*(s-1),3)-T3==F(2,3)*t[2]+t[3]
    if p not in best or t[0]<best[p][0]: best[p]=(t[0],s,bad,os.path.basename(f))
for p in sorted(best):
    N=p*p+p+1; t0,s,bad,f=best[p]; print(p,N,s,t0,round(t0/N,3),bad,round(bad/p/p,3),f)
