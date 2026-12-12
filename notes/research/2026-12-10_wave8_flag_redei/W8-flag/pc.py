def pairs_check(F, sol):
    """Q1 and Q2 exactly."""
    X={a:sol.get(('x',a),0) for a in F.Pin}; Z={b:sol.get(('z',b),0) for b in F.Pout}
    bad=0
    for a in F.Pin:
        for a2 in F.Pin:
            lhs=sum(v*M.count(a)*(M.count(a2)-(a==a2)) for (kk,i,*rest),v in [] ) if False else 0
            lhs=0
            for key,v in sol.items():
                if key[0]=='w' and key[1]>=2:
                    M=key[2]; lhs+=v*M.count(a)*(M.count(a2)-(1 if a==a2 else 0))
            if lhs!=X[a]*X[a2]-(X[a] if a==a2 else 0): bad+=1
    for b in F.Pout:
        for a in F.Pin:
            lhs=sum(v*key[2].count(a) for key,v in sol.items() if key[0]=='u' and key[3]==b)
            if lhs!=Z[b]*X[a]: bad+=1
    return bad
