import random,itertools
D='../../../../notes/research/2026-12-12_wave32_target_cap4/data/'
def plane(p):
    pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    lines=[[i for i,P in enumerate(pts) if sum(x*y for x,y in zip(L,P))%p==0] for L in pts]
    return pts,lines
def check(p,S,C,pts,lines):
    N=len(pts); idx={P:i for i,P in enumerate(pts)}
    Si={idx[P] for P in S}; ld=[len(Si&set(L)) for L in lines]
    assert min(ld)>=1 and max(ld)<=C, (min(ld),max(ld))
    s=len(Si); var=(s*p/N)*(1-s/N)
    w=min(N-ld.count(j) for j in range(1,C+1))
    print(f'p={p} C={C} s={s} min_j wt(w_j)=N-max t_j={w} ({w/N:.3f}N) bound N*Var/(C-1)^2={N*var/(C-1)**2:.1f} Var={var:.3f}')
for p,f in ((7,'q7_cap4.txt'),(11,'q11_cap4.txt'),(7,'q7_cap4_k6_s20.txt')):
    S=[tuple(map(int,l.split())) for l in open(D+f) if l.strip() and not l.startswith('#')]
    pts,lines=plane(p); check(p,S,4,pts,lines)
# Complement test for s > N/2: complement of projective triangle at p=7, C=p
for p in (5,7,11):
    pts,lines=plane(p); idx={P:i for i,P in enumerate(pts)}
    # projective triangle: points (0,1,-a^2)? use standard: on sides of triangle, coordinates squares
    sq={(a*a)%p for a in range(1,p)}
    B=set()
    for a in sq:
        B|={(0,1,(-a)%p) if True else None}
    B={P for P in pts if (P[0]==0 and (P[2]==0 or (-P[2]*pow(P[1],-1,p))%p in sq if P[1] else True)) }
    # simpler: brute-force check generic construction not needed; use random minimal blocking from S complement? skip
