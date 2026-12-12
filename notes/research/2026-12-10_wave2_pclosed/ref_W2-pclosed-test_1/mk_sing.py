import json,random,sys
from indep import *
D='scratch/atk/W2-pclosed-test/'
def poly(P): return '+'.join(f'{c}*T^{i}*m^{j}' for (i,j),c in P.items()) or '0'
def script(p,S,seed=5):
    pts,lines=pg(p); rng=random.Random(seed)
    Qi,tl=rng.choice(tangents(S,lines))
    A,B=foliation(p,S,pts,lines,Qi,tl,rng)
    return f'''LIB "primdec.lib";
ring r={p},(T,m),dp;
poly A={poly(A)}; poly B={poly(B)};
ideal I=A,B; ideal J=std(I); "vdim"; vdim(J);
ideal R=radical(I); R=std(R); "npts"; vdim(R);
poly tr=diff(A,T)+diff(B,m); poly de=diff(A,T)*diff(B,m)-diff(A,m)*diff(B,T);
poly pr=1; int k; for(k=1;k<{p};k++){{pr=pr*(k*tr^2-(1+k)^2*de);}}
list L=minAssGTZ(I); int i; int nrat=0; int nnr=0; int bad=0; int degen=0;
for(i=1;i<=size(L);i++){{ ideal Pp=std(L[i]); int dg=vdim(Pp);
  if(dg==1){{nrat++;}} else {{nnr=nnr+dg;}}
  if(reduce(de,Pp)==0){{degen=degen+dg;}}
  else {{ if(reduce(pr,Pp)!=0){{bad=bad+dg;}} }}
  kill dg; kill Pp;}}
"components rational, nonrational points, degenerate pts, ratio-not-in-Fp pts"; nrat; nnr; degen; bad;
quit;
'''
if __name__=='__main__':
  p=int(sys.argv[1]); fn=sys.argv[2]; k=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 5
  S=json.load(open(D+fn))[k] if fn.endswith('.json') else json.loads(open(D+fn).readlines()[k])['S']
  print(script(p,S,seed))
