import itertools, random
def points(p):
    P=[]
    for x in range(p):
        for y in range(p): P.append((x,y,1))
    for x in range(p): P.append((x,1,0))
    P.append((1,0,0))
    return P
def build(p):
    P=points(p); idx={pt:i for i,pt in enumerate(P)}
    Lines=[]
    for l in P:  # same normalized coords for lines
        Lines.append([i for i,pt in enumerate(P) if (l[0]*pt[0]+l[1]*pt[1]+l[2]*pt[2])%p==0])
    return P,idx,Lines
def loads(S,Lines):
    s=set(S); return [sum(1 for i in L if i in s) for L in Lines]
