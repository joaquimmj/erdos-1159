import sys,json,subprocess
from core import *
from fint import first_int
def ps(Pd): return "+".join("%d*T^%d*m^%d"%(c,i,j) for (i,j),c in Pd.items())
p=int(sys.argv[1]);P,Lines=build(p); S=json.load(open(sys.argv[2]))[int(sys.argv[3])]; Dg=int(sys.argv[4])
aff=affine(S,p,P,Lines); G,K=redei(aff,p)
f=first_int(G,K,p,Dg)[0]
lines="*".join("(T+%d*m-%d)"%(a,b) for a,b in aff)
scr=f"""ring r={p},(T,m),dp; poly f={ps(f)}; 
int c; list L; int i; string s;
for(c=0;c<{p};c++){{ L=factorize(f-c); s="c="+string(c)+": ";
  for(i=1;i<=size(L[1]);i++){{ s=s+" [deg "+string(deg(L[1][i]))+"^"+string(L[2][i])+"]"; }} print(s); }}
quit;"""
open('fib.sing','w').write(scr)
print(subprocess.run(['Singular','-q','fib.sing'],capture_output=True,text=True).stdout)
