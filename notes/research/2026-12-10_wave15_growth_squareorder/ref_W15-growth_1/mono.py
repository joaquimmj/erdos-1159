import sys; sys.path.insert(0,'.')
from fm2 import best, isprime
for C in (4,5,6,7):
    ps=[q for q in range(C+1,260) if isprime(q)]
    signs=[(q, best(q,C)[0]>=0) for q in ps]
    ch=[signs[i][0] for i in range(1,len(signs)) if signs[i][1]!=signs[i-1][1]]
    print(C, 'sign changes at', ch, 'first sign', signs[0][1])
