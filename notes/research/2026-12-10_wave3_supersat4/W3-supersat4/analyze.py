import sys,glob,re,os
W='/home/user/erdos-1159/notes/research/2026-12-10_wave2_eK_bulk/W2-eK-growth'
def singer(p):
    t=open(f'{W}/D{p}.txt').read().split(); N=int(t[1]); D=list(map(int,t[2:])); return N,D
def stats(p,S):
    N,D=singer(p); Ss=set(S); s=len(Ss)
    loads=[sum(((d+j)%N) in Ss for d in D) for j in range(N)]
    t=[loads.count(i) for i in range(max(loads)+1)]
    return s,t,loads
res={}
files=glob.glob(f'{W}/sets/inv_p*_K4_*.txt')+glob.glob(f'{W}/ls_out/ls_p*_K4_*.txt')
for f in sorted(files):
    p=int(re.search(r'_p(\d+)_',f).group(1))
    lines=[l for l in open(f).read().strip().split('\n') if l.strip() and l.strip()[0].isdigit()]
    if not lines: continue
    S=list(map(int,lines[-1].split()))
    s,t,_=stats(p,S)
    if len(t)>5: continue
    t+= [0]*(5-len(t)); q=p; N=q*q+q+1
    Phi=s*s-(4*q+5)*s+4*N
    assert 4*t[0]==Phi+2*(t[2]+t[3]), (f,t,Phi)
    bad=t[0]+t[2]+t[3]
    print(f"p={p:3d} s={s:4d} s/p={s/p:.3f} t={t} Phi={Phi:6d} bad={bad:5d} t0/N={t[0]/N:.4f} bad/N={bad/N:.4f} {os.path.basename(f)}")
