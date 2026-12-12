import itertools,sys,re,glob
def field(q):
    for p in [2,3,5,7,11,13,17,19,23,29,31]:
        e=0;n=q
        while n%p==0: n//=p;e+=1
        if n==1 and e>0: break
    if e==1:
        return [[(a+b)%p for b in range(q)] for a in range(q)],[[(a*b)%p for b in range(q)] for a in range(q)]
    # brute-force irreducible test: no roots / no factor -> check by trying all monic polys of degree<=e/2
    def polymulmod(u,v,c):
        r=[0]*(2*e-1)
        for i in range(e):
            for j in range(e): r[i+j]=(r[i+j]+u[i]*v[j])%p
        for k in range(2*e-2,e-1,-1):
            t=r[k]; r[k]=0
            for i in range(1,e+1): r[k-i]=(r[k-i]-t*c[i])%p
        return r[:e]
    for coeffs in itertools.product(range(p),repeat=e):
        c=[1]+list(coeffs)  # X^e + c1 X^{e-1}+...+ce  (descending)
        # irreducible iff resulting ring is a field: check every nonzero has inverse
        vecs=list(itertools.product(range(p),repeat=e))
        ok=True
        mul={}
        for u in vecs:
            if not any(u): continue
            if not any(polymulmod(list(u),list(v),c)==[1]+[0]*(e-1) for v in vecs): ok=False;break
        if ok: break
    tov=lambda a:[(a//p**i)%p for i in range(e)]
    toi=lambda v:sum(v[i]*p**i for i in range(e))
    add=[[toi([(x+y)%p for x,y in zip(tov(a),tov(b))]) for b in range(q)] for a in range(q)]
    mul=[[toi(polymulmod(tov(a),tov(b),c)) for b in range(q)] for a in range(q)]
    return add,mul
def lines(q):
    add,mul=field(q)
    # verify field axioms partially: distributivity & inverses
    for a in range(1,q): assert sum(mul[a][b]==1 for b in range(q))==1
    L=[]
    for m in range(q):
        for t in range(q): L.append({x*q+add[mul[m][x]][t] for x in range(q)})
    for c in range(q): L.append({c*q+y for y in range(q)})
    # affine plane check
    cnt={}
    for l in L:
        assert len(l)==q
        for a,b in itertools.combinations(sorted(l),2): cnt[(a,b)]=cnt.get((a,b),0)+1
    assert len(cnt)==q*q*(q*q-1)//2 and set(cnt.values())=={1}
    return L
def check(q,S):
    S=set(S); assert all(0<=s<q*q for s in S) and len(S)==len(set(S))
    L=lines(q); ld=[len(S&l) for l in L]
    from collections import Counter
    return len(S),min(ld),max(ld),dict(sorted(Counter(ld).items()))
if __name__=='__main__':
    q=int(sys.argv[1]); S=list(map(int,sys.argv[2:]))
    print(q,check(q,S))
