import sympy as sp
r=sp.symbols('r')
for fam in ['b']:
    q=3*r+2; s=2*q-1; N=q*q+q+1
    t3=3*q-5; t4=(q-2)*(q-4)/3; t1=N-t3-t4
    t={1:t1,2:0,3:t3,4:t4}
    S=[((r+1,0,4,2*r-2),5*r+6),((r,0,7,2*r-4),r-3)]
    Z=[((2*r+3-m,0,3*m,r-2*m),c) for m,c in [(0,(3*r**2+5*r+14)/2),(1,6*(r**2+2*r-1)),(2,(r-3)*(3*r-2)/2)]]
    res=[]
    res.append(sum(c for _,c in S)-s)
    res.append(sum(c for _,c in S)+sum(c for _,c in Z)-N)
    for v,c in S:
        res.append(sum(v)-(q+1)); res.append(sum((i)*v[i-1] for i in range(1,5))-(s-1+q+1))
    for v,c in Z:
        res.append(sum(v)-(q+1)); res.append(sum(i*v[i-1] for i in range(1,5))-s)
    P=S+Z
    for i in range(1,5):
        res.append(sum(c*v[i-1] for v,c in P)-(q+1)*t[i])
        res.append(sum(c*v[i-1] for v,c in S)-i*t[i])
        for j in range(i,5):
            if i==j: res.append(sum(c*v[i-1]*(v[i-1]-1) for v,c in P)-t[i]*(t[i]-1))
            else: res.append(sum(c*v[i-1]*v[j-1] for v,c in P)-t[i]*t[j])
    # line compositions
    L={'CCC':(3,(11*r+23)/2,{'C':3}),'CEE':(3,7*(r-3)/2,{'C':1,'E':2}),'CCCC':(4,(3*r**2+2*r+9)/2,{'C':4}),'CCCE':(4,(r+7)*(r-3),{'C':3,'E':1}),'CCEE':(4,(r-3)*(r-11)/2,{'C':2,'E':2})}
    res.append(sum(c for i,c,_ in L.values() if i==3)-t3); res.append(sum(c for i,c,_ in L.values() if i==4)-t4)
    cnt={'C':5*r+6,'E':r-3}; prof={'C':S[0][0],'E':S[1][0]}
    for a in 'CE':
      for i in (3,4):
        # flags: sum over S points of type a of v_i = sum lines m(a)
        res.append(cnt[a]*prof[a][i-1]-sum(c*m.get(a,0) for ii,c,m in L.values() if ii==i))
      for b in 'CE':
        d=1 if a==b else 0
        res.append(cnt[a]*(cnt[b]-d)-sum(c*m.get(a,0)*(m.get(b,0)-d) for _,c,m in L.values()))
    print([sp.simplify(x) for x in res if sp.simplify(x)!=0])
    print('t',[sp.factor(t[i]) for i in t])
