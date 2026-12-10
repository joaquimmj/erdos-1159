# AG(2,4): find quadrangle with no parallel sides; check diagonal points affine & collinear
import itertools
# F4 = {0,1,2,3} with 2=w,3=w^2; addition = xor; multiplication table
mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
pts=[(x,y) for x in range(4) for y in range(4)]
def line_through(P,Q):
    return frozenset(R for R in pts if collinear(P,Q,R))
def collinear(P,Q,R):
    # det of [[x,y,1]...] over F4
    a=(Q[0]^P[0],Q[1]^P[1]); b=(R[0]^P[0],R[1]^P[1])
    return mul[a[0]][b[1]]^mul[a[1]][b[0]]==0
lines={line_through(P,Q) for P,Q in itertools.combinations(pts,2)}
assert len(lines)==20 and all(len(L)==4 for L in lines)
found=None
for quad in itertools.combinations(pts,4):
    if any(collinear(*t) for t in itertools.combinations(quad,3)): continue
    a,b,c,d=quad; diag=[]
    for (P,Q),(R,T) in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]:
        I=line_through(P,Q)&line_through(R,T)
        if len(I)!=1: break
        diag.append(next(iter(I)))
    else:
        if collinear(*diag): found=(quad,diag); break
print("quadrangle",found[0],"diagonal points",found[1],"collinear in AG(2,4)")
