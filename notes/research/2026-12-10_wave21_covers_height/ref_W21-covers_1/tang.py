import sys, json, itertools, numpy as np
sys.path.insert(0,'../W21-covers')
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
from formalG import load
from collections import Counter
S=json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))[0]
G=PG(27);F=G.F;M=F.mul;A=F.add
n,verts,conics=load(27,S,'../W21-covers/q27_rich.txt',85)
coefs=[tuple(map(int,l.split()[3:9])) for l in open('../W21-covers/q27_rich.txt') if 'w=85' in l]
def norm(v):
    for x in v:
        if x: 
            inv=[j for j in range(27) if M[x][j]==1][0]; return tuple(M[inv][y] for y in v)
    return None
def grad(c,v):
    a,b,d,e,g,f=c;x,y,z=v; two=A[1][1]
    s=lambda *t: __import__('functools').reduce(lambda r,u:A[r][u],t,0)
    return norm((s(M[two][M[a][x]],M[d][y],M[g][z]), s(M[two][M[b][y]],M[d][x],M[e][z]), s(M[e][y],M[g][x],M[two][M[f][z]])))
common=set.intersection(*[set(o) for o in conics]); print("common vertices",[(verts[i][1]) for i in common])
p=list(common)[0]; v=verts[p][0]
tl=[grad(c,v) for c in coefs]; print("distinct tangents at p0",len(set(tl)))
# lines of arrangement through p0: arrangement lines = points of S; vertex = line of PG; arrangement line P passes through vertex j iff P in G.L[j]
# tangent to an arrangement line? arrangement line through vertex (as point of arrangement plane) ... check tangent line equals arrangement line coordinates
# count tangency between pairs at other shared vertices
tang_pairs=0
for i,j in itertools.combinations(range(26),2):
    for t in set(conics[i])&set(conics[j]):
        if grad(coefs[i],verts[t][0])==grad(coefs[j],verts[t][0]): tang_pairs+=1
print("tangent (pair,shared vertex) incidences",tang_pairs)
