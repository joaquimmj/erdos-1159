import sys,json,subprocess,re,itertools,time
sys.dont_write_bytecode=True
from gf_repo import PG
from gensing import gen
from sympy import factorint
D='/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/'
def lines_of(G,idx):
    S=set(idx); pos={x:i for i,x in enumerate(idx)}
    Ls=[]
    for L in G.L:
        m=[pos[x] for x in L if x in S]
        if len(m)>=2: Ls.append(tuple(sorted(m)))
    return Ls
def main():
    q=int(sys.argv[1]); which=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
    G=PG(q); sets=json.load(open(D+'sets_q%d.json'%q))
    for k,idx in enumerate(sets):
        if which and k not in which: continue
        # verify cap/blocking
        S=set(idx); prof={}
        for L in G.L:
            c=sum(1 for x in L if x in S); prof[c]=prof.get(c,0)+1
        lines=lines_of(G,idx); n=len(idx)
        txt,fr,st,npar,lines,_=gen(n,q,60,lines=lines)
        kk=max(npar,1); Vs=','.join('t%d'%i for i in range(1,kk+1))+',u'
        txt+='\nring rz=integer,(%s),dp; option(redSB); ideal J=imap(r,I); ideal G=std(J); print("GZ"); print(G);'%Vs
        txt+='\nsetring r; ideal GQ=std(I); print("dimQ"); print(dim(GQ)); quit;'
        open('tmp_q%d_%d.sing'%(q,k),'w').write(txt)
        t0=time.time()
        out=subprocess.run(['timeout','600','Singular','-q','tmp_q%d_%d.sing'%(q,k)],capture_output=True,text=True).stdout
        print(json.dumps(dict(q=q,k=k,n=n,profile=prof,npar=npar,out=out.strip()[:500],t=round(time.time()-t0,1))),flush=True)
    
if __name__=="__main__": main()
