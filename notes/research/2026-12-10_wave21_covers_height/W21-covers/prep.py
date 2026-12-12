import sys, json
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
from collections import Counter
def prep(q,S,fname):
    G=PG(q); F=G.F; Ss=set(S)
    verts=[]
    for j,l in enumerate(G.L):
        k=len(Ss.intersection(l))
        if k>=2: verts.append((G.P[j],k))
    with open(fname,'w') as f:
        f.write("%d\n"%q)
        for r in F.add: f.write(" ".join(map(str,r))+"\n")
        for r in F.mul: f.write(" ".join(map(str,r))+"\n")
        f.write("%d\n"%len(verts))
        for v,k in verts: f.write("%d %d %d %d\n"%(v[0],v[1],v[2],k))
    prof=Counter(k for v,k in verts)
    # aux lines: points X not in S
    n=len(S); aux=[]
    for X in range(G.N):
        if X in Ss: continue
        w=0
        for j in G.ptlines[X]:
            k=len(Ss.intersection(G.L[j]))
            if k>=2: w+=k
        aux.append(w)
    return prof, max(aux), Counter(aux)
if __name__=="__main__":
    q=int(sys.argv[1]); S=json.load(open(sys.argv[2]))
    if isinstance(S,dict): S=S['points']
    if isinstance(S[0],list): S=S[int(sys.argv[4]) if len(sys.argv)>4 else 0]
    prof,mx,cnt=prep(q,S,sys.argv[3])
    n=len(S)
    print("q",q,"n",n,"profile",dict(prof),"D_H",prof[2]+0.75*prof[3]-n)
    print("aux line max weight",mx,"rich thr >",2*n/3, "n_rich_aux",sum(c for w,c in cnt.items() if w>2*n/3))
    print("conic rich thr >",4*n/3+4)
