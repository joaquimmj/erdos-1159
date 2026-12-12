import numpy as np, itertools, json
z=np.exp(2j*np.pi/7)
S=np.diag([z,z**4,z**2]); T=np.array([[0,1,0],[0,0,1],[1,0,0]],dtype=complex)
a,b,c=z-z**6,z**2-z**5,z**4-z**3
R=-1/np.sqrt(-7+0j)*np.array([[a,b,c],[b,c,a],[c,a,b]])
def key(M):
    i=np.argmax(abs(M.ravel())>1e-6); M=M/M.ravel()[i]
    return tuple(np.round(M.ravel(),6))
G={key(np.eye(3)):np.eye(3)}; frontier=[np.eye(3,dtype=complex)]
while frontier:
    nf=[]
    for M in frontier:
        for g in (S,T,R):
            P=g@M; k=key(P)
            if k not in G: G[k]=P; nf.append(P)
    frontier=nf
print("group order (projective)",len(G))
lines=[]
for M in G.values():
    M=M/np.linalg.det(M)**(1/3)  # scale doesnt matter for eigenspaces
    if np.allclose(M@M/ (M@M)[0,0] if abs((M@M)[0,0])>1e-9 else M@M, np.eye(3)) and not np.allclose(M/M[0,0] if abs(M[0,0])>1e-9 else M,np.eye(3)):
        pass
inv=[]
for M in G.values():
    M2=M@M; 
    if np.allclose(M2, M2[np.unravel_index(np.argmax(abs(M2)),M2.shape)]*np.eye(3)/ M2[np.unravel_index(np.argmax(abs(M2)),M2.shape)] * M2[0,0] ) : pass
    w,v=np.linalg.eig(M)
    # involution projectively: eigenvalues {x,x,-x}
    ws=sorted(w,key=lambda t:(t.real,t.imag))
    for i in range(3):
        o=[w[j] for j in range(3) if j!=i]
        if abs(o[0]-o[1])<1e-6 and abs(w[i]+o[0])<1e-6:
            # fixed line = 2-dim eigenspace of o[0]; its normal = eigenvector of M^T for eigenvalue w[i]
            wt,vt=np.linalg.eig(M.T); j=np.argmin(abs(wt-w[i])); l=vt[:,j]; l=l/l[np.argmax(abs(l))]
            inv.append(l)
print("involutions",len(inv))
L=np.array(inv)
# vertices
V=[]
for i,j in itertools.combinations(range(len(L)),2):
    p=np.cross(L[i],L[j]); p=p/p[np.argmax(abs(p))]
    for q in V:
        if abs(abs(np.vdot(q,p))-np.linalg.norm(q)*np.linalg.norm(p))<1e-8 and np.linalg.norm(np.cross(q,p))<1e-8: break
    else: V.append(p)
V=np.array(V)
mult=[int(sum(abs(L@v)<1e-8)) for v in V]
from collections import Counter; print("n=",len(L),"vertex mults",Counter(mult))
np.save('klein_L.npy',L); np.save('klein_V.npy',V); json.dump(mult,open('klein_mult.json','w'))
