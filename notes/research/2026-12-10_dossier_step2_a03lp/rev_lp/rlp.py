"""Independent rebuild of the A03 local-profile LP (reviewer). Exact data, float solve, exact checks."""
from fractions import Fraction as Fr
import itertools, math
import numpy as np

# ---------- planes: prime q via mod arithmetic; q=4,8,9 via small field tables ----------
def field(q):
    if all(q % d for d in range(2, q)):
        return list(range(q)), (lambda a,b:(a+b)%q), (lambda a,b:(a*b)%q)
    p = {4:2,8:2,9:3}[q]; n = {4:2,8:3,9:2}[q]
    poly = {4:[1,1,1], 8:[1,1,0,1], 9:[1,0,1]}[q]  # x^2+x+1, x^3+x+1, x^2+1 (low->high coeffs, monic)
    els = list(itertools.product(range(p), repeat=n))
    def add(a,b): return tuple((x+y)%p for x,y in zip(a,b))
    def mul(a,b):
        r=[0]*(2*n-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
        for k in range(2*n-2, n-1, -1):
            c=r[k]
            if c:
                r[k]=0
                for i in range(n): r[k-n+i]=(r[k-n+i]-c*poly[i])%p
        return tuple(r[:n])
    return els, add, mul

def plane(q):
    els, add, mul = field(q)
    zero = els[0] if isinstance(els[0], tuple) else 0
    one = tuple([1]+[0]*(len(els[0])-1)) if isinstance(els[0], tuple) else 1
    pts = [(one,a,b) for a in els for b in els] + [(zero,one,a) for a in els] + [(zero,zero,one)]
    assert len(pts) == q*q+q+1
    def dot(u,v):
        r = zero
        for x,y in zip(u,v): r = add(r, mul(x,y))
        return r
    lines = [[i for i,P in enumerate(pts) if dot(P,l)==zero] for l in pts]
    for L in lines: assert len(L)==q+1
    return pts, lines

def profiles(q, r):
    return [a for a in itertools.product(range(q+2), repeat=4) if sum(a)==q+1 and a[1]+2*a[2]+3*a[3]==r]

def tvecs(q, s):
    """all integer t>=0 with the three identities (brute force over t2,t3,t4)"""
    N=q*q+q+1; out=[]
    for t4 in range(N+1):
        for t3 in range(N+1-t4):
            # 2 t2 + 6 t3 + 12 t4 = s(s-1) -> t2
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0: break
            if r % 2: continue
            t2 = r//2; t1 = N - t2 - t3 - t4
            if t1 < 0: continue
            if t1 + 2*t2 + 3*t3 + 4*t4 != s*(q+1): continue
            out.append((t1,t2,t3,t4))
    return out

def build(q, s, t=None, pairs=False):
    """rows as dict label->(coeff vector over columns), rhs. Columns: S-profiles, O-profiles, [t1..t4 if t is None]."""
    N=q*q+q+1
    cols = [('S',a) for a in profiles(q,s-1)] + [('O',a) for a in profiles(q,s-q-1)]
    if t is None: cols += [('t',i) for i in range(4)]
    R=[]; B=[]; lab=[]
    def add(name, f, rhs): lab.append(name); R.append([f(c) for c in cols]); B.append(Fr(rhs))
    add('nS', lambda c: int(c[0]=='S'), s)
    add('nO', lambda c: int(c[0]=='O'), N-s)
    for i in range(4):
        for cls, m in (('S', i+1), ('O', q-i)):
            if t is None:
                add(('inc',cls,i), lambda c,i=i,cls=cls,m=m: c[1][i] if c[0]==cls else (-m if c==('t',i) else 0), 0)
            else:
                add(('inc',cls,i), lambda c,i=i,cls=cls: c[1][i] if c[0]==cls else 0, m*t[i])
    if t is None:
        add('id0', lambda c: int(c[0]=='t'), N)
        add('id1', lambda c: c[1]+1 if c[0]=='t' else 0, s*(q+1))
        add('id2', lambda c: (c[1]+1)*c[1] if c[0]=='t' else 0, s*(s-1))
    if pairs:
        for i in range(4):
            for j in range(i,4):
                if i==j: add(('pp',i,j), lambda c,i=i: c[1][i]*(c[1][i]-1)//2 if c[0]!='t' else 0, Fr(t[i]*(t[i]-1),2))
                else: add(('pp',i,j), lambda c,i=i,j=j: c[1][i]*c[1][j] if c[0]!='t' else 0, t[i]*t[j])
    return lab, R, B, cols

def farkas_ok(R, B, y):
    m=len(R); n=len(R[0]) if R else 0
    for j in range(n):
        if sum(y[i]*R[i][j] for i in range(m) if R[i][j]) < 0: return False
    return sum(y[i]*B[i] for i in range(m)) < 0

def feas_float(R, B):
    import highspy
    from scipy.optimize import linprog
    if not R[0]: return all(b==0 for b in B)
    A=np.array(R,float); b=np.array([float(v) for v in B])
    res=linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    return res.status==0, res
