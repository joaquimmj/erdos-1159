from bethe_ind import mx
for C,guess in [(3,22),(4,48),(5,97),(6,185),(7,340),(8,606)]:
    r=[(q,round(mx(q,C)[0],2)) for q in (guess-1,guess)]
    print(C,r,flush=True)
