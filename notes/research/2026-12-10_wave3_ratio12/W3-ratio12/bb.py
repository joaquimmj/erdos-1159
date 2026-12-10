# Check char-p Baum-Bott: sum over all singular points (in Fbar_p) of tr^2/det == (d+2)^2 mod p
import sys,json,subprocess,random
from core import *
def polystr(Pd,vx,vy):
    return "+".join("%d*%s^%d*%s^%d"%(c,vx,i,vy,j) for (i,j),c in Pd.items()) or "0"
def bbcheck(G,K,p,seed=0):
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    d=max(i+j for (i,j) in list(v1)+list(v2))
    rnd=random.Random(seed)
    for attempt in range(20):
        M=[[rnd.randrange(p) for _ in range(3)] for _ in range(3)]
        if det3(M,p): break
    import sympy
    Mi=[[int(x)%p for x in row] for row in sympy.Matrix(M).inv_mod(p).tolist()]
    s=f'''LIB "linalg.lib"; ring r=({p}^{5 if p==7 else 4},a),(X,Y,Z,x,y),dp;
poly A0=homog({polystr(v1,'X','Y')}+0*Z,Z); poly A1=homog({polystr(v2,'X','Y')}+0*Z,Z);
A0=A0*Z^({d}-deg(A0)); A1=A1*Z^({d}-deg(A1)); poly A2=0;
matrix Mi[3][3]={",".join("(%d+%d*a)"%(M[i][j],rnd.randrange(p)) for i in range(3) for j in range(3))};
matrix Minv=inverse(Mi);
// A'(X')=M A(M^-1 X'), X'=(x,y,1)
map f=r,Minv[1,1]*x+Minv[1,2]*y+Minv[1,3], Minv[2,1]*x+Minv[2,2]*y+Minv[2,3], Minv[3,1]*x+Minv[3,2]*y+Minv[3,3],x,y;
poly B0=f(A0); poly B1=f(A1); poly B2=f(A2);
poly a0=Mi[1,1]*B0+Mi[1,2]*B1+Mi[1,3]*B2; poly a1=Mi[2,1]*B0+Mi[2,2]*B1+Mi[2,3]*B2; poly a2=Mi[3,1]*B0+Mi[3,2]*B1+Mi[3,3]*B2;
ring s=({p}^{5 if p==7 else 4},a),(x,y),dp;
poly a0=imap(r,a0); poly a1=imap(r,a1); poly a2=imap(r,a2);
poly f1=a0-x*a2; poly f2=a1-y*a2;
ideal I=std(ideal(f1,f2)); int N=vdim(I);
poly tr=diff(f1,x)+diff(f2,y); poly dt=diff(f1,x)*diff(f2,y)-diff(f1,y)*diff(f2,x);
ideal J=I; J[ncols(I)+1]=dt;
matrix Tm=lift(J,1);
poly h=Tm[ncols(I)+1,1];
poly g=reduce(tr^2*h,I);
ideal B=kbase(I); number sm=0; int i; poly rr; poly t;
for(i=1;i<=ncols(B);i++){{ rr=reduce(g*B[i],I); t=rr; while(t!=0){{ if(leadmonom(t)==B[i]){{sm=sm+leadcoef(t);}} t=t-lead(t);}} }}
print("RES "+string(N)+"/"+string(vdim(std(J)))); print(sm);
quit;
'''
    open('bb%d.sing'%p,'w').write(s)
    out=subprocess.run(['Singular','-q','bb%d.sing'%p],capture_output=True,text=True)
    line=[l for l in out.stdout.split('\n') if l.startswith('RES')]
    if not line: return ('err',out.stdout[-500:]+out.stderr[-500:])
    N=line[0].split()[1]; sm=out.stdout.split('\n')[out.stdout.split('\n').index(line[0])+1].strip()
    return N,sm,d,(d*d+d+1),((d+2)**2)%p
if __name__=="__main__":
    p=int(sys.argv[1]);P,Lines=build(p)
    from pcl import pstatus
    for fn in sys.argv[3:]:
        for S in json.load(open(fn))[:int(sys.argv[2])]:
            if len(S)-p-1>=p: continue
            aff=affine(S,p,P,Lines);G,K=redei(aff,p)
            print(len(S),max(loads(S,Lines)),pstatus(G,K,p),bbcheck(G,K,p))
