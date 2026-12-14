# Independent Lemma E check: partitions + explicit moment-matching virtual distribution on {1,2,3,4}
from fractions import Fraction as Fr
import sys
def parts(total, n, lo, hi):
    # nondecreasing sequences of length n, values in [lo,hi], sum total
    if n == 0:
        if total == 0: yield ()
        return
    for v in range(lo, hi+1):
        if v*n > total: break
        if total - v > (n-1)*hi: continue
        for rest in parts(total-v, n-1, v, hi):
            yield (v,)+rest
def solve4(m):  # Vandermonde solve: b on nodes 1..4 with sum b_l l^k = m_k, k=0..3
    A=[[Fr(l**k) for l in (1,2,3,4)]+[Fr(m[k])] for k in range(4)]
    for c in range(4):
        piv=next(r for r in range(c,4) if A[r][c]!=0); A[c],A[piv]=A[piv],A[c]
        for r in range(4):
            if r!=c and A[r][c]!=0:
                f=A[r][c]/A[c][c]; A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return [A[i][4]/A[i][i] for i in range(4)]
def t1(ms): n=len(ms); S=sum(ms); return n<=S<=4*n
def t2(ms): return t1(ms) and sum((v-1)*(4-v) for v in ms)>=0
def t3(ms):
    m=[sum(v**k for v in ms) for k in range(4)]
    return all(b>=0 for b in solve4(m))
for q in [int(a) for a in sys.argv[1:]]:
    row=[]
    for d,t in ((1,t1),(2,t2),(3,t3)):
        r=[]
        ex=[]
        for xP in (0,1):
            c=0
            for ms in parts(2*q+q*xP, q, 1 if xP else 0, q+1):
                if all(1<=v<=4 for v in ms): continue
                if t(ms): c+=1; ex.append(ms) if d==3 else None
            r.append(c)
        row.append((d,r, ex[:3] if d==3 else ''))
    print(q,row,flush=True)
