# Full pipeline with removal of spurious (degenerate) components via Rabinowitsch witnesses.
import sys,itertools,subprocess,re,json,time
sys.dont_write_bytecode=True
from gensing import gen
def build(n,lines,p,maxtry=60):
    txt,fr,st,npar,lines,_=gen(n,p,maxtry,lines=lines)
    k=max(npar,1)
    # rewrite ring to include v
    txt=txt.replace(',u),dp;',',u,v),dp;',1)
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    nonc=[t for t in itertools.combinations(range(n),3) if t not in coll]
    s=[txt]
    s.append('LIB "primdec.lib";')
    s.append('list NC;')
    # store noncollinear dets lazily: procedure computing det for index
    s.append('intmat T[%d][3];'%len(nonc))
    for i,t in enumerate(nonc):
        s.append('T[%d,1]=%d;T[%d,2]=%d;T[%d,3]=%d;'%(i+1,t[0],i+1,t[1],i+1,t[2]))
    # points accessible by name: build list PL indexed by point+1
    s.append('list PL;')
    for x in range(n): s.append('PL[%d]=P%d;'%(x+1,x))
    s.append('''
poly H=1; int it; int c; int j; int found; ideal GQ; list comps; ideal C; poly d;
for(it=1;it<=6;it++){
  GQ=std(I+(v*H-1));
  if(dim(GQ)<0){break;}
  comps=minAssGTZ(GQ);
  found=0;
  for(c=1;c<=size(comps);c++){
    C=std(comps[c]);
    for(j=1;j<=nrows(T);j++){
      d=dt(PL[T[j,1]+1],PL[T[j,2]+1],PL[T[j,3]+1]);
      if(reduce(d,C)==0){H=H*d; found++; break;}
    }
  }
  print("iter "+string(it)+" comps "+string(size(comps))+" spurious "+string(found));
  if(found<size(comps)){print("GENUINE_CHAR0_COMPONENT"); break;}
}
ideal IF=I; IF[ncols(I)+1]=v*H-1;
print("dimQ"); print(dim(std(IF)));
''')
    V=','.join('t%d'%i for i in range(1,k+1))+',u,v'
    s.append('ring rz=integer,(%s),dp; option(redSB); ideal J=imap(r,IF); ideal G=std(J); print("GZ"); print(G); quit;'%V)
    return '\n'.join(s),npar,fr,st
def run(n,lines,p,label):
    txt,npar,fr,st=build(n,lines,p)
    fn='sat_%s.sing'%label; open(fn,'w').write(txt)
    t0=time.time()
    out=subprocess.run(['timeout','1200','Singular','-q',fn],capture_output=True,text=True)
    return out.stdout,round(time.time()-t0,1),npar
