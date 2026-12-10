import itertools
def pg(q):
    # prime q only
    pts=[]
    for x in range(q):
        for y in range(q): pts.append((x,y,1))
    for x in range(q): pts.append((x,1,0))
    pts.append((1,0,0))
    idx={p:i for i,p in enumerate(pts)}
    lines=[]
    for L in pts:
        lines.append([i for i,p in enumerate(pts) if (p[0]*L[0]+p[1]*L[1]+p[2]*L[2])%q==0])
    return pts,lines
