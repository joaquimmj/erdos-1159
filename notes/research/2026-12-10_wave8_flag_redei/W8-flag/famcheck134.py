"""Exact check of the q=3r+2 (r odd >= 11) type-(1,3,4) flag+pair family, s=2q-1, inside the full Flag model."""
import sys
from fractions import Fraction as Fr
from flag import Flag, tvec
exec(open('pc.py').read())
def family(r):
    assert r%2==1 and r>=11
    q=3*r+2
    C=(r+1,0,4,2*r-2); E=(r,0,7,2*r-4); off=lambda m:(2*r+3-m,0,3*m,r-2*m)
    x={C:5*r+6,E:r-3}
    z={off(0):(3*r*r+5*r+14)//2, off(1):6*(r*r+2*r-1), off(2):(r-3)*(3*r-2)//2}
    cls={'TC':(1,(C,)),'TE':(1,(E,)),'CCC':(3,(C,C,C)),'CEE':(3,(C,E,E)),'CCCC':(4,(C,C,C,C)),'CCCE':(4,(C,C,C,E)),'CCEE':(4,(C,C,E,E))}
    w={'TC':(r+1)*(5*r+6),'TE':r*(r-3),'CCC':Fr(11*r+23,2),'CEE':Fr(7*(r-3),2),'CCCC':Fr(3*r*r+2*r+9,2),'CCCE':(r+7)*(r-3),'CCEE':Fr((r-3)*(r-11),2)}
    R=r
    u={('TC',0):Fr(3*R**3+45*R**2-84*R+270,2),('TC',1):12*R**3+13*R**2+157*R-240,('TC',2):Fr(3*R**3+15*R**2-150*R+234,2),
       ('TE',0):Fr(3*R**3-26*R**2+127*R-228,2),('TE',1):23*R**2-145*R+228,('TE',2):Fr(3*R**3-34*R**2+151*R-228,2),
       ('CCC',1):Fr((2*R+3)*(11*R+23),2),('CCC',2):Fr((R-3)*(11*R+23),2),
       ('CEE',1):Fr(7*(R-3)*(2*R+5),2),('CEE',2):Fr(7*(R-5)*(R-3),2),
       ('CCCC',0):Fr(3*R**3-11*R**2+58*R+12,2),('CCCC',1):Fr(3*R**3+37*R**2-83*R+3,2),('CCCC',2):Fr(3*R**3-23*R**2+50*R-24,2),
       ('CCCE',0):5*R**2+20*R-105,('CCCE',1):3*R**3+6*R**2-87*R+126,('CCCE',2):0,
       ('CCEE',0):3*R**2-42*R+99,('CCEE',1):Fr(3*R**3-49*R**2+197*R-231,2),('CCEE',2):0}
    sol={}
    for a,v in x.items(): sol[('x',a)]=v
    for b,v in z.items(): sol[('z',b)]=v
    for c,(i,M) in cls.items():
        assert w[c]>=0 and Fr(w[c]).denominator==1, (c,w[c])
        if w[c]: sol[('w',i,M)]=int(w[c])
    for (c,m),v in u.items():
        assert v>=0 and Fr(v).denominator==1, (r,c,m,v)
        if v: sol[('u',cls[c][0],cls[c][1],off(m))]=int(v)
    return sol
for r in range(int(sys.argv[1]),int(sys.argv[2]),2):
    q=3*r+2; s=2*q-1; t=tvec(q,s,3*q-5); assert t[2]==0
    sol0=family(r); F=Flag(q,s,t)
    canon=lambda M: tuple(sorted(M,key=F.Pin.index))
    sol={(k[0],k[1],canon(k[2]))+k[3:] if k[0] in 'wu' else k:v for k,v in sol0.items()}
    print('r',r,'q',q,'t',t,'missing',[k for k in sol if k not in F.vidx][:2],'linear viol',F.check(sol)[:3],'pair viol',pairs_check(F,sol),flush=True)
