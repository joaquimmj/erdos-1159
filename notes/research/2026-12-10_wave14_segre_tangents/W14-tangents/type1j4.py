# feasibility of point-profile moment system for sets of type (1,j,4), j in {2,3}, in any plane of order q
from fractions import Fraction as F
import sys, math
def ap_minmax(n, total, r, lo, hi):
    # n integers v_i ≡ r mod 3, lo<=v_i<=hi, sum = total; return (min sum sq, max sum sq) or None
    # shift: v = r0 + 3k, r0 = smallest >= lo with residue r
    r0 = lo + ((r - lo) % 3)
    if r0 > hi: return None
    kmax = (hi - r0)//3
    rem = total - n*r0
    if rem % 3: return None
    K = rem//3
    if K < 0 or K > n*kmax: return None
    # min: balanced
    a, b = divmod(K, n)
    mn = sum((r0+3*k)**2 * c for k,c in ((a, n-b),(a+1,b)))
    # max: as many kmax as possible
    f, m = divmod(K, kmax) if kmax>0 else (0,0)
    if kmax==0: mx = n*r0*r0
    else:
        mx = f*(r0+3*kmax)**2 + (r0+3*m)**2*(1 if f<n else 0) + (n-f-(1 if f<n else 0))*r0*r0
    return mn, mx
def check(q, s, j, minimal=True):
    N = q*q+q+1
    # solve t1,tj,t4
    # t1+tj+t4=N ; t1+j tj+4t4 = s(q+1) ; C(j,2) tj + 6 t4 = C(s,2)
    # subtract: (j-1)tj + 3 t4 = s(q+1)-N
    A = s*(q+1)-N; B = s*(s-1)//2 if s*(s-1)%2==0 else None
    cj = j*(j-1)//2
    # (j-1)tj + 3t4 = A ; cj tj + 6 t4 = B  -> tj*(2(j-1) - cj) = 2A - B
    den = 2*(j-1)-cj
    if (2*A-B) % den: return None
    tj = (2*A-B)//den
    if (A-(j-1)*tj) % 3: return None
    t4 = (A-(j-1)*tj)//3; t1 = N-tj-t4
    if min(tj,t4,t1) < 0 or tj==0: return None
    # S points: a_j ≡ ? : (j-1)a_j + 3a4 = s-1 ; a1 = q+1-a_j-a4
    # off: (j-1)b_j + 3b4 = s-q-1
    def cls(c, n, total, need1):
        # values u with (j-1)u ≡ c mod 3, a4=(c-(j-1)u)/3>=0, a1 = q+1-u-a4 >= need1
        res = [u for u in range(0,q+2) if (c-(j-1)*u)%3==0 and (c-(j-1)*u)>=0 and q+1-u-(c-(j-1)*u)//3 >= need1]
        if not res: return None
        r = res[0]%3; lo=min(res); hi=max(res)
        assert all(u%3==r for u in res) and len(res)==(hi-lo)//3+1
        return ap_minmax(n, total, r, lo, hi)
    xs = cls(s-1, s, j*tj, 1 if minimal else 0)
    ys = cls(s-q-1, N-s, (q+1-j)*tj, 0)
    if xs is None or ys is None: return None
    T = tj*(tj-1) + (q+1)*tj
    # consistency from t4 pair equation: compute required x+y
    # sum over all u4(u4-1) = t4(t4-1), u4 = (c-(j-1)u)/3
    # 9 sum u4^2 = sum c^2 - 2(j-1) sum c u + (j-1)^2 (x+y)
    Sc2 = (s-1)**2*s + (s-q-1)**2*(N-s)
    Scu = (s-1)*j*tj + (s-q-1)*(q+1-j)*tj
    sum_u4 = 4*t4*1 + 0  # placeholder
    lhs_needed = 9*(t4*(t4-1) + (4*t4 + (q-3)*t4))  # 9*sum u4^2 ; sum u4 = 4t4 (S) + (q+1-4) t4 (off) = (q+1) t4
    XY = F(lhs_needed - Sc2 + 2*(j-1)*Scu, (j-1)**2)
    if XY != T: return ('inconsistent', XY, T)
    ok = xs[0]+ys[0] <= T <= xs[1]+ys[1]
    return ok, (t1,tj,t4), xs, ys, T
if __name__=="__main__":
    for q in [int(a) for a in sys.argv[1:]]:
        for j in (2,3):
            out=[]
            for s in range(q+2, 4*q+5):
                r = check(q,s,j)
                if r and r[0] is True: out.append((s, r[1]))
                elif r and r[0]=='inconsistent': print('INCONS',q,s,j,r)
            print(q, (1,j,4), out)
