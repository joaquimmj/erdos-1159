import itertools
def sols(q,s,C=4):
    N=q*q+q+1; out=[]
    # t1..t4 integer >=0 ; 3 equations -> 1 free param
    for t4 in range(0,N+1):
        # t1+t2+t3 = N-t4 ; t1+2t2+3t3 = s(q+1)-4t4 ; 2t2+6t3 = s(s-1)-12t4
        A=N-t4; B=s*(q+1)-4*t4; Cc=s*(s-1)-12*t4
        for t3 in range(0,A+1):
            r=Cc-6*t3
            if r<0 or r%2: continue
            t2=r//2; t1=A-t2-t3
            if t1<0: continue
            if t1+2*t2+3*t3==B: out.append((t1,t2,t3,t4))
    return out
for q,s in [(7,23),(29,48)]:
    S=sols(q,s); print(q,s,len(S), S[:10] if len(S)<12 else (S[:3],'...',S[-3:]))
