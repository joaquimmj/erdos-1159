"""Shape statistics of (1..C)-sets: for each external point R, the number of lines through R with load >= 3
(two-graph shape B0 needs 0 such affine lines, i.e. R is a 'two-graph centre').  Also the Prop D defect
delta_1 = #{lines with load != 1} against the Prop D lower bound and the Szonyi-Weiner threshold sqrt(q/2)(q+1)."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import lines_of, loads, field
from math import sqrt
def analyse(q, C, S, name, F=None):
    Ls = lines_of(q, F); ld = loads(S, Ls); N = len(Ls); b = len(S)
    pl = {P: [] for P in range(N)}
    for i, l in enumerate(Ls):
        for P in l: pl[P].append(i)
    best = min(sum(1 for i in pl[R] if ld[i] >= 3) for R in range(N) if R not in S)
    d1 = sum(1 for x in ld if x != 1)
    k = 1; boundD = ((b - k*(q+1))**2 + q*(b - k*k)) / C**2
    print('%-28s q=%d C=%d |S|=%d  min_R #(lines>=3 through R)=%d   delta_1=%d  PropD>=%.0f  SW-threshold=%.0f'
          % (name, q, C, b, best, d1, boundD, sqrt(q/2)*(q+1)))
if __name__ == '__main__':
    for fn in sys.argv[1:]:
        q = int(fn.split('_p')[1].split('_')[0]); C = int(fn.split('_C')[1].split('_')[0])
        S = set(int(x) for x in open(fn).read().split())
        analyse(q, C, S, os.path.basename(fn))
    # char-3 control
    for q in (9, 27):
        F = field(q); M = F.mul
        cube = [M[M[x][x]][x] for x in range(q)]
        sq = set(M[x][x] for x in range(1, q)); nu = next(a for a in range(1, q) if a not in sq)
        S = set(x*q + cube[x] for x in range(q)) | set(x*q + M[nu][cube[x]] for x in range(q)) | {q*q + q}
        analyse(q, 4, S, 'char3 S_A', F)

def from_homog(fn, p):
    """homogeneous 'a b c' -> index (affine (x,y) -> x*p+y, (1:m:0) -> p*p+m, (0:1:0) -> p*p+p)."""
    S = set()
    for line in open(fn):
        if line.startswith('#') or not line.strip(): continue
        a, b, c = (int(t) % p for t in line.split()[:3])
        if c: ic = pow(c, p-2, p); S.add(((a*ic) % p)*p + (b*ic) % p)
        elif a: S.add(p*p + (b*pow(a, p-2, p)) % p)
        else: S.add(p*p + p)
    return S
