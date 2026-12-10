# Generate a Singular script computing the realisation ideal of M(S) (frame fixed, parameters t1..tk)
import sys,itertools
from geom import *; from param import *
FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
def gen(S,p,maxtry=60,tag='x',lines=None):
    if lines is None:
        S=[norm(v,p) for v in S]; n=len(S); lines=mlines(S,p)
    else: n=S
    (npar,dep),fr,st=best_plan(n,lines,maxtry)
    k=max(npar,1)
    out=[]
    out.append('LIB "primdec.lib";')
    out.append('ring r=0,(%s,u),dp; option(redSB);'%','.join('t%d'%i for i in range(1,k+1)))
    out.append('proc cr(vector a, vector b){vector c=[a[2]*b[3]-a[3]*b[2], a[3]*b[1]-a[1]*b[3], a[1]*b[2]-a[2]*b[1]]; if(c==0){ERROR("zero cross");} poly g=gcd(gcd(c[1],c[2]),c[3]); if(g!=0){c=c/g;} c=cleardenom(c); return(c);}')
    out.append('proc dt(vector a, vector b, vector c){return(a[1]*(b[2]*c[3]-b[3]*c[2])-a[2]*(b[1]*c[3]-b[3]*c[1])+a[3]*(b[1]*c[2]-b[2]*c[1]));}')
    for x,v in zip(fr,FR): out.append('vector P%d=[%d,%d,%d];'%(x,*v))
    pi=0
    for s in st:
        if s[0]=='C':
            _,x,(a,b),(c,d)=s; out.append('vector P%d=cr(cr(P%d,P%d),cr(P%d,P%d));'%(x,a,b,c,d))
        elif s[0]=='P':
            _,x,a,b=s; pi+=1; out.append('vector P%d=P%d+t%d*P%d;'%(x,a,pi,b))
        else: raise Exception('free point step not supported')
    coll=[]
    for L in lines:
        for t in itertools.combinations(L,3): coll.append(t)
    out.append('ideal I; int nI=0; poly ff;')
    for t in coll: out.append('ff=dt(P%d,P%d,P%d); if(ff!=0){nI++; I[nI]=ff;}'%t)
    out.append('int ii; nI++; I[nI]=(u*%s-1);'%('*'.join('t%d'%i for i in range(1,k+1)) if npar>0 else '1'))
    # nondegeneracy product handled separately: list noncollinear dets
    return '\n'.join(out),fr,st,npar,lines,S
if __name__=='__main__':
    p=int(sys.argv[1]); f=sys.argv[2]
    txt,fr,st,npar,lines,S=gen(load_coords(f),p)
    print(txt)
    k=max(npar,1); V=','.join('t%d'%i for i in range(1,k+1))
    print('print("npar"); print(%d); print("npolys"); print(size(I)); print("maxdeg"); int md; for(ii=1;ii<=size(I);ii++){if(deg(I[ii])>md){md=deg(I[ii]);}} print(md);'%npar)
    print('ring rz=integer,(%s),dp; option(redSB); ideal J=imap(r,I); ideal G=std(J); for(ii=1;ii<=size(G);ii++){ if(deg(G[ii])==0){ print("CONST"); print(G[ii]); } } print("GZsize"); print(size(G)); if(size(G)<8){print(G);}'%V)
    print('setring r; ideal GQ=std(I); print("dimQ"); print(dim(GQ)); if(size(GQ)<6){print(GQ);} quit;')
