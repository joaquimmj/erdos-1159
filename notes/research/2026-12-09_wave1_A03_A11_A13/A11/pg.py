import itertools
def points(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0)); return P
def lines(p): return points(p)  # same coords, line u: u.x=0
def inc(p):
    P=points(p); idx={v:i for i,v in enumerate(P)}
    L=[[i for i,v in enumerate(P) if (u[0]*v[0]+u[1]*v[1]+u[2]*v[2])%p==0] for u in P]
    return P,L
