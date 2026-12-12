from t1help import *
def deriv(comps,f,p):
    A,B,C=comps
    return sp.Poly(A*sp.diff(f,u)+B*sp.diff(f,v)+C*sp.diff(f,w),u,v,w,modulus=p)
for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
    S=[norm(s,p) for s in read(fn)]
    comps,om,d=theta_of(S,p)
    A,B,C=comps
    th=[A,B,C]
    th2=[deriv(comps,A,p).as_expr(),deriv(comps,B,p).as_expr(),deriv(comps,C,p).as_expr()]
    M=sp.Matrix([[u,v,w],th,th2])
    E1=sp.Poly(M.det(),u,v,w,modulus=p)
    F=sp.Poly(1,u,v,w,modulus=p)
    for s in S: F=F*sp.Poly(s[0]*u+s[1]*v+s[2]*w,u,v,w,modulus=p)
    print(fn.split('/')[-1],'deg E1',E1.total_degree(), 'iszero',E1.is_zero)
    q,r=sp.div(E1,F)
    print(' remainder zero',r.is_zero,'deg K',q.total_degree())
    K=q

    L=loads(S,p)
    cnt=collections.Counter()
    for z in pts(p):
        val=K.eval({u:z[0],v:z[1],w:z[2]})%p
        cnt[(L[z],val==0)]+=1
    print(' K vanishing by load',sorted(cnt.items()))
