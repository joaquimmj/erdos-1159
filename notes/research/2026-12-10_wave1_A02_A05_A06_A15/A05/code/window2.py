import math
from window import f, table
for q in [5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,199,401,1009,10007]:
    if q%3==0: continue
    res=[]
    for prime,sw in [(False,False),(True,False),(True,True)]:
        lo,hi,out=table(q,prime,sw)
        ok=[s for s,F,c,n,b in out if b]
        allv=[s for s,F,c,n,b in out]
        res.append((len(allv),len(ok),min(ok),max(ok)))
    boros_lo=((4*q+5)-math.sqrt(24*q+9))/2
    print(q, 'Boros int sizes',res[0][0],' anyplane:',res[0][1:],' PG(2,p):',res[1][1:],' +SW:',res[2][1:], ' (min-2q)/sqrt q: Boros %.3f new %.3f'%((math.ceil(boros_lo)-2*q)/math.sqrt(q),(res[0][2]-2*q)/math.sqrt(q)))
