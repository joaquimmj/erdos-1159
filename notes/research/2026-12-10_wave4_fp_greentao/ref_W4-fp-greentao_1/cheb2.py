import random,sys
from collections import Counter
p=int(sys.argv[1]); rnd=random.Random(int(sys.argv[2]))
pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
def cub():
    return [rnd.randrange(p) for _ in range(10)]
def ev(c,P):
    x,y,z=P; m=[x**3,y**3,z**3,x*x*y,x*x*z,y*y*x,y*y*z,z*z*x,z*z*y,x*y*z]
    return sum(a*b for a,b in zip(c,m))%p
def grad_zero(c,P):
    # singular check via numeric partials
    x,y,z=P
    a=c
    fx=(3*a[0]*x*x+2*a[3]*x*y+2*a[4]*x*z+a[5]*y*y+a[7]*z*z+a[9]*y*z)%p
    fy=(3*a[1]*y*y+a[3]*x*x+2*a[5]*x*y+2*a[6]*y*z+a[8]*z*z+a[9]*x*z)%p
    fz=(3*a[2]*z*z+a[4]*x*x+a[6]*y*y+2*a[7]*x*z+2*a[8]*y*z+a[9]*x*y)%p
    return fx==0 and fy==0 and fz==0
def smooth_pts(c):
    S=[P for P in pts if ev(c,P)==0]
    if any(grad_zero(c,P) for P in S): return None
    return set(S)
while True:
    E=smooth_pts(cub())
    if E and len(E)>p//2: break
while True:
    G=smooth_pts(cub())
    if G and len(G)>p//2 and G!=E: break
lines=pts
inc=Counter()
both=0; eE=Counter(); eG=Counter(); joint=Counter()
for l in lines:
    a=sum(1 for P in E if sum(x*y for x,y in zip(P,l))%p==0)
    b=sum(1 for P in G if sum(x*y for x,y in zip(P,l))%p==0)
    eE[a]+=1; eG[b]+=1; joint[(a,b)]+=1
N=len(lines)
print('p',p,'#E',len(E),'#G',len(G),'|E&G|',len(E&G))
print('frac E split',eE[3]/N,'G split',eG[3]/N,'both',joint[(3,3)]/N,'1/36=',1/36)
