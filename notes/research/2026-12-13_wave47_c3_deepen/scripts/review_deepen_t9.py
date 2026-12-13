from review_deepen_lem import *
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
RES=os.path.normpath(os.path.join(HERE,'..','..'))   # notes/research
q,A,M,pts,idx,INC=plane(2,[1,1])   # x^2 = 1 + x : same integer encoding as plane.py (a0 + 3 a1)
N=len(pts); INC=INC.astype(np.int64)
assert (INC==INC.T).all()
rC=rank3(INC); print('q=9 rank C',rC)
F=lambda s:(-s*(s-1)+4*s*(q+1)-4*N)//2
INV={a:b for a in range(1,q) for b in range(1,q) if M[a,b]==1}
def norm(p):
    f=[t for t in p if t][0]; return tuple(int(M[INV[f],t]) for t in p)
def check(S,label):
    assert len(set(S))==len(S)
    x=np.zeros(N,dtype=np.int64); x=INC[:,S].sum(1)   # x_L
    loads=sorted(set(x.tolist()))
    v=(1-x)%3
    inC = rank3(np.vstack([INC,v]))==rC
    pen=(INC.T@v)%3
    print(label,'s',len(S),'loads',loads,'wt v',int((v!=0).sum()),'F',F(len(S)),'v in C',inC,'pencil sums',set(pen.tolist()),'1-s mod3',(1-len(S))%3)
# witnesses from wave-42
for l in open(os.path.join(RES,'2026-12-13_wave42_szonyi_weiner_defect','data','deepen_types.jsonl')):
    d=json.loads(l)
    if d['q']==9 and 'points' in d:
        S=[idx[norm(p)] for p in d['points']]
        check(S,d['type'])
for l in open(os.path.join(RES,'2026-12-13_wave47_c3_deepen','data','types_tBBB_cyclic.jsonl')):
    d=json.loads(l)
    if 'points' in d: check([idx[norm(p)] for p in d['points']],'tBBB_cyc')
# Baer subplane: points with coords in F3 ; unital: x^4+y^4+z^4 = 0 (Hermitian x^{q0+1})
B=[i for i,p in enumerate(pts) if all(c in (0,1,2) for c in p)]
check(B,'Baer')
def pw(a,e):
    r=1
    for _ in range(e): r=M[r,a]
    return r
U=[i for i,p in enumerate(pts) if A[A[pw(p[0],4),pw(p[1],4)],pw(p[2],4)]==0]
check(U,'Hermitian')
print('F values 13..28',[F(s) for s in range(13,29)])
