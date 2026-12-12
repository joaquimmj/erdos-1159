import json
from core import *
from pcl import add, der
def vp(G,K,p):
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    w1={(1,0):1}; w2={(0,1):1}
    for _ in range(p): w1=der(w1,v1,v2,p); w2=der(w2,v1,v2,p)
    return v1,v2,w1,w2
if __name__=="__main__":
  p=7;P,Lines=build(p)
  S=json.load(open('hesse7.json'))[0]; aff=affine(S,p,P,Lines); G,K=redei(aff,p)
  v1,v2,w1,w2=vp(G,K,p)
  print('hesse: v^p == c v for const c?', [c for c in range(p) if w1=={k:c*x%p for k,x in v1.items() if c*x%p} and w2=={k:c*x%p for k,x in v2.items() if c*x%p}], 'deg w1',max(i+j for i,j in w1))
def ratios_all(aff,p):
    W=tpt(p); out=Counter()
    for P0 in aff:
        F=F_P(aff,P0,p); phi=F%W; c=(F-phi)//W; dphi=phi.derivative()
        for f,e in phi.factor()[1]:
            if f.degree()==1: continue
            cf=c%f; df=dphi%f
            g,s,t=df.xgcd(f); r=(cf*s)%f
            out[(f.degree(), int(r[0]) if r.degree()<=0 else 'nonconst')]+=1
    return out
D='/home/user/erdos-1159/notes/research/2026-12-10_wave2_pclosed/W2-pclosed-test/'
for p,fn,i in [(11,'A11_cap4_p11.json',0),(7,'A11_c4_p7_s13.json',0),(7,'A11_c4_p7_s13.json',1),(5,'A11_cap4_p5.json',0)]:
    P,Lines=build(p); S=json.load(open(D+fn))[i]; aff=affine(S,p,P,Lines)
    print(p,len(S),'nonrational sing pts (deg of field, ratio):',dict(ratios_all(aff,p)))
