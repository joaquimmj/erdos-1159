from fractions import Fraction as F
def allowed(q):
    N=q*q+q+1; out=[]
    for s in range(1,N+1):
        # t1+t2+t4=N, t1+2t2+4t4=s(q+1), t2+6t4=s(s-1)/2
        A=s*(q+1)-N  # t2+3t4
        B=s*(s-1)//2 # t2+6t4
        if (B-A)%3: continue
        t4=(B-A)//3; t2=A-3*t4; t1=N-t2-t4
        if min(t1,t2,t4)<0: continue
        out.append((s,t1,t2,t4))
    return out
for q in [4,7,13,19]:
    print(q,[a[0] for a in allowed(q)])
    print([a for a in allowed(q) if a[0]==2*q+3])
