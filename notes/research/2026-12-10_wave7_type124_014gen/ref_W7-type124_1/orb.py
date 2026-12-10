import itertools
q=13
seen=set();reps=0
G=[(a,b) for a in range(1,q) for b in range(q)]
for B in range(q):
  rest=[m for m in range(q) if m!=B]
  for T in itertools.combinations(rest,3):
    key=(B,frozenset(T))
    if key in seen: continue
    reps+=1
    for a,b in G:
        seen.add(((a*B+b)%q,frozenset((a*t+b)%q for t in T)))
print(reps)
# anharmonic orbits
inv=lambda x:pow(x,q-2,q)
orbs=set()
for t in range(2,q):
    o=frozenset({t,(1-t)%q,inv(t),inv((1-t)%q),t*inv((t-1)%q)%q,(t-1)*inv(t)%q})
    orbs.add(o)
print([sorted(o) for o in orbs])
