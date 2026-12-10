import sys
# type (1,2,4) sets: standard equations feasibility + point-profile ranges
for q in [4,7,13,16,19,25,31,37,43]:
    N=q*q+q+1; out=[]
    for s in range(1,N):
        A=s*(s-1)//2; B=s*(q+1)-N
        if (A-B)%3: continue
        t4=(A-B)//3; t2=B-3*t4; t1=N-t2-t4
        if min(t1,t2,t4)<0: continue
        # in-S a4 range: a2=s-1-3a4>=0, a1=q+2-s+2a4>=0 ; off b4: b2=s-q-1-3b4>=0, b1=2q+2-s+2b4>=0
        ain=[a for a in range(q+2) if s-1-3*a>=0 and q+2-s+2*a>=0 and a<=q+1]
        boff=[b for b in range(q+2) if s-q-1-3*b>=0 and 2*q+2-s+2*b>=0]
        if not ain or (not boff and s<N): continue
        out.append((s,t1,t2,t4))
    print(q,out)
