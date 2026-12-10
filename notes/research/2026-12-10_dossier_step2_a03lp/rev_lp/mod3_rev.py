from fractions import Fraction as Fr
import re
# base-LP infeasible set from summary.txt vs. analytic: identities + t>=0 (real t2 in [0,D]) + mod-3 covering
def analytic_infeas(q,s):
    N=q*q+q+1; D=Fr(-(s*s-(4*q+5)*s+4*N),2)
    # t as affine in t2 (from identities): t3=D-t2; 12t4 = s(s-1)-2t2-6t3 ; t1 = N-D-t4
    import itertools
    # LP in one var t2 on [0,D]: collect linear constraints a*t2 >= b
    cons=[]
    def t4(t2): return (Fr(s*(s-1))-2*t2-6*(D-t2))/12
    def t1(t2): return N-D-t4(t2)
    def lin(f):  # f affine -> (slope, intercept)
        c=f(Fr(0)); return (f(Fr(1))-c, c)
    cons.append(lin(lambda x:x)); cons.append(lin(lambda x:D-x)); cons.append(lin(t4)); cons.append(lin(t1))
    r=(s-1)%3; ro=(s-q-1)%3
    if r==1: cons.append(lin(lambda x:2*x+Fr(3,2)*(D-x)-s))
    if r==2: cons.append(lin(lambda x:x+3*(D-x)-s))
    if ro==1: cons.append(lin(lambda x:(q-1)*x+Fr(q-2,2)*(D-x)-(N-s)))
    if ro==2: cons.append(lin(lambda x:Fr(q-1,2)*x+(q-2)*(D-x)-(N-s)))
    lo,hi=Fr(-10**9),Fr(10**9)
    for a,c in cons:  # a x + c >= 0
        if a>0: lo=max(lo,-c/a)
        elif a<0: hi=min(hi,-c/a)
        elif c<0: return True
    return lo>hi
mism=[]
for l in open('scratch/dos/a03lp/summary.txt'):
    m=re.match(r'(\d+) +p? +\((\d+), (\d+)\) \((\d+), (\d+)\) \[(.*?)\]',l)
    if not m: continue
    q=int(m[1]); W=range(int(m[2]),int(m[3])+1); lo,hi=int(m[4]),int(m[5]); holes=set(int(x) for x in m[6].split(',') if x.strip())
    inf={s for s in W if not(lo<=s<=hi) or s in holes}
    ana={s for s in W if analytic_infeas(q,s)}
    if inf!=ana: mism.append((q,sorted(inf-ana),sorted(ana-inf)))
print('mismatches (q, LP-only, analytic-only):',mism)
