# random item of case (k,s) at prime p, in the allt4q/xcc item format, CNF via the repo's dcnf.build (read-only import)
import sys,random
sys.path.insert(0,'/home/user/erdos-1159/compute/xcc')
import dcnf
def types(p,k,s):
    out=[]
    for v3 in range(p+2):
        for v2 in range(p+2):
            v1=p+1-k-v2-v3
            if v2+2*v3==s-1-3*k and v1>=1: out.append((v1,v2,v3))
    return out
def treps(p):
    seen=set();r=[]
    for t in range(2,p):
        if t in seen: continue
        inv=lambda x:pow(x,-1,p)
        seen|={t,inv(t),(1-t)%p,inv((1-t)%p),t*inv((t-1)%p)%p,(t-1)*inv(t)%p}; r.append(t)
    return r
def rand_item(p,k,s,rng,ty=None):
    T=types(p,k,s); v1,v2,v3=ty or rng.choice(T)
    sl=list(range(2,p)); rng.shuffle(sl)
    M=sorted(sl[:k-2]); Tn=sorted(sl[k-2:k-2+v1-1]); B2=sorted(sl[k-2+v1-1:k-2+v1-1+v2]); B3=sorted(sl[k-2+v1-1+v2:])
    f=lambda L:','.join(map(str,L)) or '-'
    t=rng.choice(treps(p)); Z=sorted(rng.sample(range(1,p),3))
    return [f'{v1},{v2},{v3}',f(M),f(Tn),f(B2),f(B3),str(t),f(Z)]
if __name__=='__main__':
    p,k,s,seed=map(int,sys.argv[1:5]); rng=random.Random(seed)
    row=rand_item(p,k,s,rng)
    sys.stderr.write('ROW '+' '.join(row)+'\n')
    sys.stdout.write(dcnf.build(p,k,s,*row))
