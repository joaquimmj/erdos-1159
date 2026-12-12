import itertools
B=[(0, 1, 5), (0, 1, 3), (1, 2, 1), (1, 5, 1), (1, 3, 4), (1, 4, 5), (1, 0, 2), (1, 2, 2), (1, 2, 6), (1, 2, 0), (1, 6, 0)]
p=7
def det(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p
col=[t for t in itertools.combinations(range(11),3) if det(*[B[i] for i in t])==0]
# lines
lines=set()
for t in col:
    L=frozenset(i for i in range(11) if det(B[t[0]],B[t[1]],B[i])==0)
    lines.add(L)
print(sorted(len(l) for l in lines), len(col))
for l in lines: print(sorted(l))
