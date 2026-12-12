import glob,re,os
exec(open('chk.py').read().split('best={}')[0])
W='/home/user/erdos-1159/notes/research/2026-12-10_wave2_eK_bulk/W2-eK-growth'
best={}
for f in sorted(glob.glob(f'{W}/**/*K4*',recursive=True)):
    m=re.search(r'_p(\d+)_',os.path.basename(f))
    if not m or os.path.isdir(f): continue
    p=int(m.group(1))
    try: N,d=D(p)
    except Exception: continue
    L=[l for l in open(f).read().strip().split('\n') if l.strip() and l.strip()[0].isdigit()]
    if not L: continue
    try: S=list(map(int,L[-1].split()))
    except: continue
    if not S or max(S)>=N: print('skip',f); continue
    s,t=check(p,S,N,d)
    if len(t)>5: continue
    if p not in best or t[0]<best[p][0]: best[p]=(t[0],s,f.replace(W,''))
for p in sorted(best): print(p,best[p])
