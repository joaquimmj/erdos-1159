from maxent import L
import sys
q=int(sys.argv[1])
for C in range(4,12):
    best=max((L(q,C,s)[0],s) for s in range(q,C*q+1) if L(q,C,s)[1]<50)
    print(q,C,round(best[0],1),best[1],flush=True)
    if best[0]>0: break
