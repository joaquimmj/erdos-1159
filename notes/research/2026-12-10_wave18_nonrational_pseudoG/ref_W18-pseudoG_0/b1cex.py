for p in [5,7,11]:
    e={}
    for m in range(p):
        for c in range(p):
            e[(m,c)] = 0 if m==0 else 1
    ok=all(sum(e[(m,c)]*pow(m,j,p)*pow(c,k,p) for m in range(p) for c in range(p))%p==0
           for j in range(p-1) for k in range(p-1) if j+k<=p-2)
    rows=[sum(e[(m,c)] for c in range(p)) for m in range(p)]
    print(p, "codeword conditions hold:",ok, "row sums:",rows)
