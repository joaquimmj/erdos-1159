from bethe_ind import mx
for C,lo,hi in [(6,178,186),(7,330,341),(8,590,607)]:
    vals=[(q,round(mx(q,C)[0],2)) for q in range(lo,hi)]
    first=next(q for q,v in vals if v<0)
    print(C,'first neg in scan',first, vals[:3], flush=True)
