# independent GF(p^r) via polynomial-int encoding + log tables
import itertools, sys
def make_field(p,r):
    q=p**r
    def mulx(v,C):
        d=[(v//p**i)%p for i in range(r)]
        lead=d[-1]; nd=[0]+d[:-1]
        c=[(C//p**i)%p for i in range(r)]
        nd=[(nd[i]-lead*c[i])%p for i in range(r)]
        return sum(nd[i]*p**i for i in range(r))
    for C in range(1,q):
        if r==1:
            # primitive root g
            for g in range(2,p) if p>2 else [1]:
                seen=set(); x=1; ok=True
                for e in range(p-1):
                    if x in seen: ok=False;break
                    seen.add(x); x=x*g%p
                if ok and len(seen)==p-1: break
            exp=[pow(g,e,p) for e in range(p-1)]
            break
        exp=[];x=1;seen=set();ok=True
        for e in range(q-1):
            if x in seen or x==0: ok=False;break
            seen.add(x);exp.append(x);x=mulx(x,C)
        if ok and x==1: break
    log={v:i for i,v in enumerate(exp)}
    def add(a,b):
        return sum((((a//p**i)+(b//p**i))%p)*p**i for i in range(r))
    def neg(a): return sum(((-(a//p**i))%p)*p**i for i in range(r))
    def mul(a,b):
        if a==0 or b==0: return 0
        return exp[(log[a]+log[b])%(q-1)]
    def pw(a,k):
        if a==0: return 0
        return exp[(log[a]*k)%(q-1)]
    return dict(q=q,exp=exp,log=log,add=add,neg=neg,mul=mul,pw=pw,p=p,r=r)
def egcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=egcd(b,a%b); return (g,y,x-(a//b)*y)
def params(s,t):
    # v,u with s v - t u = 1 ; u',v' with u'(t-s) - v' t = 1
    g,x,y=egcd(s,t)   # s x + t y =1 -> v=x, u=-y
    v,u=x,-y
    g,x,y=egcd(t-s,t) # (t-s)x + t y = 1 -> u'=x, v'=-y
    up,vp=x,-y
    assert s*v-t*u==1 and up*(t-s)-vp*t==1
    return u,v,up,vp
