import json,sys
from pgp import *
from redei import normalize
def affine(S,p,P,Lines):
    ld=loads(S,Lines)
    for Qi in S:
        tls=[li for li,L in enumerate(Lines) if ld[li]==1 and Qi in L]
        if tls: break
    return normalize(S,P,Lines,p,Qi,tls[0]), ld
def sing_script(aff,p,extra=""):
    lines=["ring r=%d,(T,m),dp;"%p,"poly H=1;"]
    for a,b in aff: lines.append("H=H*(T+%d*m-%d);"%(a,b))
    lines+=["ideal I=T^%d-T,m^%d-m;"%(p,p),
     "list L=division(H,I); matrix Q=L[1]; poly G=Q[1,1]; poly K=Q[2,1];",
     "if(L[2][1]!=0){\"ERR remainder\";}",
     "poly v1=-K; poly v2=G;",
     "proc der(poly f){return(v1*diff(f,T)+v2*diff(f,m));}",
     "poly w1=T; poly w2=m; int i; for(i=1;i<=%d;i++){w1=der(w1);w2=der(w2);}"%p,
     "poly D=v1*w2-v2*w1;",
     "\"s d degD:\"; size(%d); deg(G); deg(K); deg(D);"%len(aff),
     ]
    return "\n".join(lines)+"\n"+extra
