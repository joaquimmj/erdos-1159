import sys
from fractions import Fraction as Fr
sys.path.insert(0,'scratch/atk/W8-flag')
import os; os.chdir('scratch/atk/W8-flag')
from flag import Flag, tvec
import importlib.util
def load(fn):
    src=open(fn).read().split('\nfor r in range(int(sys.argv[1])')[0]
    g={}; exec(src,g); return g
ga=load('famcheck.py'); gb=load('famcheck134.py')
def analyze(sol, q, offidx):
    # offidx: function profile->index m in {0,1,2}
    Z={}; cls={}
    for k,v in sol.items():
        if k[0]=='z': Z[offidx(k[1])]=v
        if k[0]=='w': cls.setdefault((k[1],k[2]),{'w':v,'u':[0,0,0]})
    for k,v in sol.items():
        if k[0]=='u': cls[(k[1],k[2])]['u'][offidx(k[3])]+=v
    S=dict(wd2=0,wsig2=0,wdsig=0,du2=0,sigu2=0,u0=0,u1=0,u2=0)
    rows=[]
    for (i,M),c in cls.items():
        w=c['w']; u0,u1,u2=c['u']; o=q+1-i
        assert u0+u1+u2==w*o
        sig=Fr(u1+2*u2,w); d=o-sig
        assert sig.denominator==1,(i,M,sig)
        S['wd2']+=w*d*d; S['wsig2']+=w*sig*sig; S['wdsig']+=w*d*sig; S['du2']+=d*u2; S['sigu2']+=sig*u2
        S['u0']+=u0; S['u1']+=u1; S['u2']+=u2
        rows.append((i,len(M),w,o,sig,u2, Fr(u2,w)))
    Z0,Z1,Z2=Z.get(0,0),Z.get(1,0),Z.get(2,0)
    Q={}
    Q['22']=Z2*(Z2-1)+S['u2']
    Q['00']=Z0*(Z0-1)+S['u0']-S['wd2']-2*S['du2']
    Q['11']=Fr(Z1*(Z1-1)+S['u1']-S['wsig2']+4*S['sigu2'],4)
    Q['02']=Z0*Z2-S['du2']
    Q['01']=Fr(S['wdsig']-2*S['du2']+S['sigu2']-Z0*Z1,2)
    Q['12']=Fr(S['sigu2']-Z1*Z2,2)
    # lower bound for Q: sum over classes of w*(u2/w)^2 (convexity), int-rounded
    lb=0
    for (i,m,w,o,sig,u2,avg) in rows:
        a=u2//w; rem=u2-a*w; lb+=(w-rem)*a*a+rem*(a+1)**2
    # upper bound: n2<= min(o?, sig//2, ) and n0>=0 => n2>=sig-o ; maximize sum n2^2 -> extreme
    ub=0
    for (i,m,w,o,sig,u2,avg) in rows:
        hi=min(sig//2, o); lo=max(0, sig-o)
        # put as many at hi as possible
        rem=u2-w*lo; k=0; val=0
        nhi=(rem)//(hi-lo) if hi>lo else 0
        nhi=min(nhi,w); left=rem-nhi*(hi-lo)
        val=nhi*hi*hi + (1 if (left and nhi<w) else 0)*(lo+left)**2 + (w-nhi-(1 if (left and nhi<w) else 0))*lo*lo
        ub+=val
    return Q, lb, ub, rows
for r in [3,4,5,6,7,8]:
    q=3*r+1; sol,x,z=ga['family'](r)
    beta=lambda b:(2*r+1-2*b,3*b,0,r+1-b)
    idx=lambda p:[beta(0),beta(1),beta(2)].index(p)
    Q,lb,ub,rows=analyze(sol,q,idx); print('a r',r,{k:str(v) for k,v in Q.items()},'lb',lb,'ub',ub)
for r in [11,13,15]:
    q=3*r+2; sol=gb['family'](r)
    off=lambda m:(2*r+3-m,0,3*m,r-2*m)
    idx=lambda p:[off(0),off(1),off(2)].index(p)
    Q,lb,ub,rows=analyze(sol,q,idx); print('b r',r,{k:str(v) for k,v in Q.items()},'lb',lb,'ub',ub)
print('---detail r=5')
r=5;q=16;sol,x,z=ga['family'](r);beta=lambda b:(2*r+1-2*b,3*b,0,r+1-b)
Q,lb,ub,rows=analyze(sol,q,lambda p:[beta(0),beta(1),beta(2)].index(p))
for row in rows: print(row)
print('Z',z)
print('---detail b r=11')
r=11;q=35;sol=gb['family'](r);off=lambda m:(2*r+3-m,0,3*m,r-2*m)
Q,lb,ub,rows=analyze(sol,q,lambda p:[off(0),off(1),off(2)].index(p))
for row in rows: print(row)
print({k:v for k,v in sol.items() if k[0]=='z'})
