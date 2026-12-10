# Level-0 family: G_p = prod_{x in F_p^*} (T + xM - x^2). Check (R),(S) with mult<=2, vertical residues, (V) integer sum, (ii).
from core import *
from pipeline import full_check
import random
for p in [5,7,11,13,17,19,23,29,31]:
    E=[]
    for m in range(p):
        Em={}
        for x in range(1,p):
            c=(x*x-x*m)%p
            Em[c]=Em.get(c,0)+1
        E.append(Em)
    res=full_check(E,p,'level0')
    # also check the polynomial directly: r_k of the explicit product has deg<=k (true by construction) -- compare
    print({k:res[k] for k in ('p','d','s','maxmult','R','W','V')} if p<=7 else {k:res[k] for k in ('p','d','s','maxmult','R','V')}, 'sumW=',sum(res['W']))
# negative control: random multisets of size d fail (R)
random.seed(1)
for p in [7,11]:
    d=p
    E=[]
    for m in range(p):
        Em={}
        for _ in range(d):
            c=random.randrange(p); Em[c]=Em.get(c,0)+1
        E.append(Em)
    d_,r=G_from_E(E,p); print('random control p',p,'R holds?',check_R(r,p))
