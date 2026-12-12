# independent check: for each prime q< B, Groebner basis of the realisation ideal over F_q (Singular, char q);
# realisable over Fbar_q iff std != 1. Uses a DIFFERENT frame (2nd best) to test robustness.
import sys,glob,re,subprocess,itertools,json
sys.dont_write_bytecode=True
from geom import *; from param import *; import gensing
from sympy import primerange
def gen_with_frame_index(S,p,fi):
    S=[norm(v,p) for v in S]; n=len(S); lines=mlines(S,p)
    from construct import frames
    cands=[]
    for i,f in enumerate(frames(n,lines)):
        if i>=80: break
        st,npar,depth=plan(n,lines,f); cands.append(((npar,max(depth.values())),f,st))
    cands.sort(key=lambda c:c[0])
    return n,lines,cands[min(fi,len(cands)-1)]
def script(n,lines,fr,st,npar,charq):
    k=max(npar,1)
    o=['ring r=%d,(%s,u),dp;'%(charq,','.join('t%d'%i for i in range(1,k+1)))]
    o.append('proc cr(vector a, vector b){vector c=[a[2]*b[3]-a[3]*b[2], a[3]*b[1]-a[1]*b[3], a[1]*b[2]-a[2]*b[1]]; return(c);}')
    o.append('proc dt(vector a, vector b, vector c){return(a[1]*(b[2]*c[3]-b[3]*c[2])-a[2]*(b[1]*c[3]-b[3]*c[1])+a[3]*(b[1]*c[2]-b[2]*c[1]));}')
    FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    for x,v in zip(fr,FR): o.append('vector P%d=[%d,%d,%d];'%(x,*v))
    pi=0
    for s in st:
        if s[0]=='C': _,x,(a,b),(c,d)=s; o.append('vector P%d=cr(cr(P%d,P%d),cr(P%d,P%d));'%(x,a,b,c,d))
        else: _,x,a,b=s; pi+=1; o.append('vector P%d=P%d+t%d*P%d;'%(x,a,pi,b))
    o.append('ideal I; int nI; poly ff;')
    for L in lines:
        for t in itertools.combinations(L,3): o.append('ff=dt(P%d,P%d,P%d); if(ff!=0){nI++; I[nI]=ff;}'%t)
    # nondegeneracy: u * prod t * prod of (one coordinate-free) : require all constructed vectors nonzero -> use t's only
    o.append('nI++; I[nI]=u*%s-1;'%('*'.join('t%d'%i for i in range(1,k+1)) if npar else '1'))
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    nonc=[t for t in itertools.combinations(range(n),3) if t not in coll]
    o.append('LIB "primdec.lib"; list PL;')
    for x in range(n): o.append('PL[%d]=P%d;'%(x+1,x))
    o.append('intmat T[%d][3];'%len(nonc))
    for i,t in enumerate(nonc): o.append('T[%d,1]=%d;T[%d,2]=%d;T[%d,3]=%d;'%(i+1,t[0],i+1,t[1],i+1,t[2]))
    o.append('''ideal G=std(I); if(G[1]==1){print("UNIT"); quit;}
list comps=minAssGTZ(I); int c; int j; int ngood=0; ideal C; poly d;
for(c=1;c<=size(comps);c++){ C=std(comps[c]); int sp=0;
  for(j=1;j<=nrows(T);j++){ d=dt(PL[T[j,1]+1],PL[T[j,2]+1],PL[T[j,3]+1]); if(reduce(d,C)==0){sp=1; break;} }
  if(sp==0){ngood++;} kill sp; }
if(ngood>0){print("GENUINEFOUND"); print(ngood);} else {print("ALLSPURIOUS");} quit;''')
    return '\n'.join(o)
if __name__=='__main__':
    p=int(sys.argv[1]); f=sys.argv[2]; B=int(sys.argv[3]); fi=int(sys.argv[4])
    n,lines,((npar,dep),fr,st)=gen_with_frame_index(load_coords(f),p,fi)
    nonunit=[]
    for q in primerange(2,B):
        if npar==0 and q>B: break
        open('mc.sing','w').write(script(n,lines,fr,st,npar,q))
        out=subprocess.run(['timeout','120','Singular','-q','mc.sing'],capture_output=True,text=True).stdout
        if 'GENUINEFOUND' in out.split(): nonunit.append(q)
        if '?' in out: print('SINGULAR ERROR',q,out[:300])
    print(f.split('/')[-1],'p',p,'frame',fr,'npar',npar,'primes<%d with a genuine realisation over Fbar_q:'%B,nonunit,flush=True)
