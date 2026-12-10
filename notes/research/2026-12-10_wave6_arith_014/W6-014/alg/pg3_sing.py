# realization ideal of PG(2,3) design; expect integer 3
import itertools
# PG(2,3) points: normalized vectors over F3
pts=[]
for a in range(3):
    for b in range(3): pts.append((a,b,1))
for a in range(3): pts.append((a,1,0))
pts.append((1,0,0))
def coll(u,v,w):
    d=(u[0]*(v[1]*w[2]-v[2]*w[1])-u[1]*(v[0]*w[2]-v[2]*w[0])+u[2]*(v[0]*w[1]-v[1]*w[0]))%3
    return d==0
# frame: choose 4 points no three collinear
frame=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
others=[p for p in pts if p not in frame]
names=[]; coords={}
coords[(1,0,0)]='1,0,0'; coords[(0,1,0)]='0,1,0'; coords[(0,0,1)]='0,0,1'; coords[(1,1,1)]='1,1,1'
# generic coordinates with chart by known structure: use 3 unknowns each + normalization via Rabinowitsch-free trick:
# simpler: unknown (x_i,y_i,z_i) and later saturate; we fix scaling by requiring a random linear form =1
eqs=[]
for i,p in enumerate(others):
    x,y,z='x%d'%i,'y%d'%i,'z%d'%i; names+= [x,y,z]; coords[p]='%s,%s,%s'%(x,y,z)
    eqs.append('%s+2*%s+5*%s-1'%(x,y,z))   # scaling (may miss points with this form 0; see note)
def det(a,b,c): return 'det(matrix([%s;%s;%s]))'%(coords[a],coords[b],coords[c])
