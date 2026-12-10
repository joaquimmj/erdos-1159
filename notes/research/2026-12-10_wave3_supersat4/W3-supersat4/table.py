# For each p: best (min t0) cap-4 witness among existing repo files; verify identities 4t0=Phi+2(t2+t3), 6t0=Phi+2bad,
# and the corollary beta-3q-9/8 <= 3 t0 <= 3 bad.
import subprocess,re,collections
from fractions import Fraction as F
rows=collections.defaultdict(list)
for l in subprocess.run(['python3','analyze.py'],capture_output=True,text=True).stdout.splitlines():
    p=int(re.search(r'p=\s*(\d+)',l).group(1)); s=int(re.search(r's=\s*(\d+)',l).group(1))
    t=list(map(int,re.search(r't=\[([^\]]*)\]',l).group(1).split(',')))
    rows[p].append((t[0],s,t,l.split()[-1]))
print(" p    N   s  t0  t2+t3 bad  Phi  t0/N   bad/p^2  3q+9/8")
for p in sorted(rows):
    t0,s,t,f=min(rows[p]); q=p; N=q*q+q+1; Phi=s*s-(4*q+5)*s+4*N; bad=t[0]+t[2]+t[3]
    assert 6*t0==Phi+2*bad and 4*t0==Phi+2*(t[2]+t[3])
    assert F(bad)-3*q-F(9,8) <= 3*t0 <= 3*bad
    print(f"{p:3d} {N:5d} {s:3d} {t0:4d} {t[2]+t[3]:5d} {bad:5d} {Phi:5d} {t0/N:.4f}  {bad/p/p:.3f}   {3*q+9/8:.1f}  {f}")
