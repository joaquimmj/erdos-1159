import random, math, sys
for p in [101, 211]:
  for k in [2,3]:
    random.seed(p*10+k)
    pts=set()
    while True:
        sig=[list(range(p)) for _ in range(k)]
        for s in sig: random.shuffle(s)
        P={(x,s[x]) for s in sig for x in range(p)}
        if len(P)==k*p: break
    hist={}
    for m in range(1,p):
        cnt=[0]*p
        for (x,y) in P: cnt[(y-m*x)%p]+=1
        for c in cnt: hist[c]=hist.get(c,0)+1
    tot=p*(p-1)
    print(p,k,"empirical:",[round(hist.get(j,0)/tot,3) for j in range(8)],"Poisson:",[round(math.exp(-k)*k**j/math.factorial(j),3) for j in range(8)])
