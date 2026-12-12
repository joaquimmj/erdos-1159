import sys,re,subprocess,json,itertools,os,glob,time
from geom import *; from param import *; from gensing import gen
from sympy import factorint, primerange
FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
def eval_mod(fr,st,tv,q,n):
    V={}
    for x,v in zip(fr,FR): V[x]=v
    pi=0
    for s in st:
        if s[0]=='C':
            _,x,(a,b),(c,d)=s
            L1=tuple(u%q for u in cross(V[a],V[b])); L2=tuple(u%q for u in cross(V[c],V[d]))
            if not any(L1) or not any(L2): return None
            P=tuple(u%q for u in cross(L1,L2))
            if not any(P): return None
            V[x]=P
        else:
            _,x,a,b=s; t=tv[pi]; pi+=1
            V[x]=tuple((V[a][i]+t*V[b][i])%q for i in range(3))
            if not any(V[x]): return None
    return V
def is_real(n,coll,V,q):
    for t in itertools.combinations(range(n),3):
        d=det3(V[t[0]],V[t[1]],V[t[2]])%q
        if (t in coll)!=(d==0): return False
    return True
def fq_realisations(fr,st,npar,n,coll,q):
    sols=[]
    for tv in itertools.product(range(q),repeat=npar):
        V=eval_mod(fr,st,tv,q,n)
        if V is not None and is_real(n,coll,V,q): sols.append(tv)
    return sols
def run(S,p,label,maxtry=60,scanB=60):
    S=[norm(v,p) for v in S]; n=len(S)
    txt,fr,st,npar,lines,S=gen(S,p,maxtry)
    k=max(npar,1); Vs=','.join('t%d'%i for i in range(1,k+1))+',u'
    txt+='\nprint("npar"); print(%d); print("npolys"); print(size(I)); int md; for(ii=1;ii<=size(I);ii++){if(deg(I[ii])>md){md=deg(I[ii]);}} print("maxdeg"); print(md);'%npar
    txt+='\nring rz=integer,(%s),dp; option(redSB); ideal J=imap(r,I); ideal G=std(J); print("GZ"); print(G);'%Vs
    txt+='\nsetring r; ideal GQ=std(I); print("dimQ"); print(dim(GQ)); print("GQ"); print(GQ); quit;'
    fn='tmp_%s.sing'%label; open(fn,'w').write(txt)
    t0=time.time()
    out=subprocess.run(['timeout','900','Singular','-q',fn],capture_output=True,text=True).stdout
    tsing=time.time()-t0
    tok=out.split('\n')
    def after(key):
        i=tok.index(key); return tok[i+1]
    res=dict(label=label,p=p,n=n,npar=npar)
    t={}
    for L in lines: t[len(L)]=t.get(len(L),0)+1
    res['t']=t
    try:
        res['maxdeg']=int(after('maxdeg')); res['dimQ']=int(after('dimQ'))
        gz=out.split('GZ\n')[1].split('dimQ')[0].strip()
        gq=out.split('GQ\n')[1].strip()
    except Exception as e:
        res['err']='parse '+out[-500:]; return res
    res['GZ']=gz[:400]; res['GQ']=gq[:300]
    consts=[int(x.strip().rstrip(',')) for x in gz.split('\n') if re.fullmatch(r'-?\d+,?',x.strip())]
    N=consts[0] if consts else 0
    res['N']=N; res['N_fact']={str(a):b for a,b in factorint(N).items()} if N else 'N=0 (I cap Z = 0)'
    coll=set()
    for L in lines:
        for tt in itertools.combinations(L,3): coll.add(tt)
    # verify candidate primes: realisation over F_q (q | N)
    cand=[int(a) for a in res['N_fact']] if N else []
    ver={}
    for q in cand:
        if q*q+q+1<n: ver[q]='excluded: PG(2,%d) too small (prime-field realisation forced only if GZ mod q linear) - see GZ'%q; 
        if q<=200 and npar<=2 and q**npar<=40000:
            ver[q]=len(fq_realisations(fr,st,npar,n,coll,q))
    res['Fq_realisations_for_primes_dividing_N']=ver
    # independent scan of small primes (rational-point realisations only)
    scan=[]
    for q in primerange(2,scanB):
        if q**npar>20000: break
        if q*q+q+1<n: continue
        if fq_realisations(fr,st,npar,n,coll,q): scan.append(q)
    res['scan_Fq_rational_realisable_primes_<%d'%scanB]=scan
    res['t_sing']=round(tsing,2)
    return res
if __name__=='__main__':
    sel=sys.argv[1]; R='/home/user/erdos-1159/'
    W=R+'notes/research/2026-12-10_wave20_bmy_gadgets/W20-gadgets/'
    C=R+'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
    files=[]
    if sel=='base':
        files=[(11,R+'results/q11_cap4.txt'),(5,R+'drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt'),(7,R+'results/q7_cap4.txt')]
        files+=[(7,f) for f in sorted(glob.glob(R+'results/test_sets/q7_cap4_*.txt'))]
        files+=[(int(re.search(r'_p(\d+)',f).group(1)),f) for f in sorted(glob.glob(W+'nc4_p*.txt'))+sorted(glob.glob(W+'rnd_p*.txt'))]
    elif sel=='cap5':
        seen=set()
        for f in sorted(glob.glob(C+'*.txt')):
            m=re.search(r'PG2_(\d+)_cap5_s(\d+)_(\d+)',f); p,s,kk=map(int,m.groups())
            if (p,s) in seen: continue
            seen.add((p,s)); files.append((p,f))
    out=open('drv_%s.jsonl'%sel,'w')
    for p,f in files:
        lab=os.path.basename(f).replace('.txt','')
        try: r=run(load_coords(f),p,lab)
        except Exception as e: r=dict(label=lab,err=repr(e))
        print(json.dumps(r),flush=True); out.write(json.dumps(r)+'\n'); out.flush()
