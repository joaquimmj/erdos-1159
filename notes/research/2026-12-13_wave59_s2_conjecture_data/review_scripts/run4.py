import sys, os, re; sys.path.insert(0,'.')
from indep import *
R='../../../../'
W3=R+'notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/'
for f in sorted(os.listdir(W3)):
    m=re.search(r'p(\d+)',f) or re.search(r'q(\d+)',f)
    q=int(m.group(1))
    if q>23 or re.match(r'p\d+_C6_s',f): continue
    Fd=F(q); S=readset(W3+f,Fd); ld=loads(Fd,S)
    print(f,q,len(S),min(ld),max(ld),flush=True)
