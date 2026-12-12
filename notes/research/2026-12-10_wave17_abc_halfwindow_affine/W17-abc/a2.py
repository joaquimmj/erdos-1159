from a1 import *
def raddeg(f):
    if f.degree()<=0: return 0
    c,fac=f.factor(); return sum(g.degree() for g,e in fac)
def coeffs(f,d): 
    c=[int(x) for x in f.coeffs()]; return c+[0]*(d+1-len(c))
A=allsets()
for p in A:
    P,L=inc(p); rows=Counter()
    for S in A[p]:
        Ss=set(S); ld=loads(p,S)
        for li in [i for i in range(len(L)) if ld[i]==1][:2]:
            d,degM,specs,st,G=Gspecs(p,S,li,P,L,Ss)
            vecs=[coeffs(specs[m],d) for m in range(p)]
            for a,b,c in itertools.combinations(range(p),3):
                Mx=flint.nmod_mat([vecs[a],vecs[b],vecs[c]],p)
                if Mx.rank()==3: continue
                # find relation: kernel of transpose
                K=Mx.transpose().nullspace()[0]
                w=[int(K[i,0]) for i in range(3)]
                terms=[specs[x]*w[i] for i,x in enumerate((a,b,c)) if w[i]]
                if len(terms)<3: rows[('2term',)]+=1; continue
                g=terms[0].gcd(terms[1]).gcd(terms[2])
                t=[x//g for x in terms]
                n=max(x.degree() for x in t)
                rd=raddeg(t[0]*t[1]*t[2])
                defe=sum(2*st[x][0]+st[x][1] for x in (a,b,c))
                rows[(len(S),d,g.degree(),n,rd,'mason_ok' if n<=rd-1 else 'VIOL',defe)]+=1
    print('p',p)
    for k in sorted(rows,key=str): print('  s,d,deg gcd,deg reduced,rad,Mason,sum(2t2+t3)',k,rows[k])
