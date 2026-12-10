import sys,glob,re,itertools,random
from collections import Counter
def pts(p):
    P=[]
    for a in range(p):
        for b in range(p): P.append((1,a,b))
    for b in range(p): P.append((0,1,b))
    P.append((0,0,1)); return P
def norm(v,p):
    for x in v:
        if x%p:
            inv=pow(x,p-2,p); return tuple((y*inv)%p for y in v)
def cross(a,b,c,d,p):
    # points as vectors on a line; use 2x2 dets in a coordinate pair with nonzero det
    def det(u,v):
        for i,j in ((0,1),(0,2),(1,2)):
            D=(u[i]*v[j]-u[j]*v[i])%p
            if D: return i,j
        return None
    i,j=det(a,b)
    dd=lambda u,v:(u[i]*v[j]-u[j]*v[i])%p
    num=dd(a,c)*dd(b,d)%p; den=dd(a,d)*dd(b,c)%p
    return num*pow(den,p-2,p)%p
def special(l,p):
    h={p-1,2,(p+1)//2}
    e={x for x in range(2,p) if (x*x-x+1)%p==0}
    return l in h, l in e
def analyse(S,p):
    P=pts(p); Sset=set(S)
    lines={}
    for a,b in itertools.combinations(S,2):
        L=norm(tuple((a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3])%p for k in range(3)),p)
        lines.setdefault(L,set()).update([a,b])
    H=E=T=0
    for L,ps in lines.items():
        if len(ps)>=4:
            for q in itertools.combinations(sorted(ps),4):
                h,e=special(cross(*q,p),p); H+=h;E+=e;T+=1
    return H,E,T
p_uniform=lambda p:(3/(p-2), (2/(p-2) if p%3==1 else 0))
res={}
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    m=re.search(r'p(?:G2_)?(\d+)',f.replace('PG2_','p')); 
    m=re.search(r'_p?(\d+)_',f.split('/')[-1].replace('PG2','x'))
    try: p=int(re.search(r'(?:PG2_|ls_p|g_p)(\d+)',f.split('/')[-1]).group(1))
    except: continue
    S=[]
    for line in open(f):
        if line.startswith('#') or not line.strip(): continue
        v=tuple(int(x)%p for x in line.split()[:3]); S.append(norm(v,p))
    if not S: continue
    H,E,T=analyse(S,p)
    # control: random set of same size
    rH=rE=rT=0
    P=pts(p)
    for _ in range(3):
        R=random.sample(P,len(S)); a,b,c=analyse(R,p); rH+=a;rE+=b;rT+=c
    k=(p,f.split('/')[-2])
    r=res.setdefault(k,[0,0,0,0,0,0,0]); 
    for i,x in enumerate((H,E,T,rH,rE,rT,1)): r[i]+=x
for (p,src),(H,E,T,rH,rE,rT,n) in sorted(res.items()):
    uh,ue=p_uniform(p)
    print(f"p={p:3d} {src:5s} n={n:3d} 4-subsets={T:6d} harm={H/T if T else 0:.3f} equi={E/T if T else 0:.3f} | random harm={rH/max(rT,1):.3f} equi={rE/max(rT,1):.3f} | uniform harm={uh:.3f} equi={ue:.3f}")
