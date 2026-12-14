import numpy as np, itertools
exec(open('field.py').read().split('F9=')[0])
q,exp,add,zero,neg=gf3(3,[2,0,1]); n=q-1
log=np.full(q,-1); log[exp]=np.arange(n)
def mul(a,b):
    a=np.asarray(a); b=np.asarray(b)
    r=np.where((a==0)|(b==0),0,exp[(log[a]+log[b])%n]); return r
pts=[]
for x in range(q):
    for y in range(q): pts.append((x,y,1))
for x in range(q): pts.append((x,1,0))
pts.append((1,0,0)); P=np.array(pts)
def inc(Lv):  # bool over pts
    s=mul(P[:,0],Lv[0]); s=add[s,mul(P[:,1],Lv[1])]; s=add[s,mul(P[:,2],Lv[2])]; return s==0
I=np.array([inc(l) for l in pts])  # lines same param as points (duality)
idx={tuple(p):i for i,p in enumerate(pts)}
def S(t):
    s=[idx[(exp[k],exp[(t*k+off)%n],1)] for k in range(n) for off in (0,n//2)]
    s+= [idx[(0,0,1)],idx[(1,0,0)],idx[(0,1,0)]]
    return np.array(sorted(set(s)))
for t in (3,5):
    s=S(t); m=np.zeros(len(pts),bool); m[s]=True
    loads=I[:,m].sum(1)
    prof=sorted(tuple(sorted(loads[I[:,i]].tolist())) for i in s)
    from collections import Counter
    print(t,len(s),"line loads",dict(Counter(loads.tolist())),"point-profile classes",Counter(prof).most_common(4)[:4] if False else len(set(prof)), hash(tuple(prof)))
