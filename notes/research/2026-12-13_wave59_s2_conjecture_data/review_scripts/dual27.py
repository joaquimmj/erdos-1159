from gf import plane
q=27; S=set(map(int,open('../../../../notes/research/2026-12-12_wave31_bbm_arcs/data/cap_q27_C4.txt').read().split()))
p,A,M,pts,lines=plane(q)
pl=[[] for _ in pts]
for j,L in enumerate(lines):
    for i in L: pl[i].append(j)
load=[sum(i in S for i in L) for L in lines]
T=set(j for j in range(len(lines)) if load[j]%3==0)
cnt=[sum(l in T for l in pl[i]) for i in range(len(pts))]  # dual loads
print("|T|",len(T),"pencil counts range",min(cnt),max(cnt))
best=(0,None)
for X in range(len(pts)):
    c=0
    for m in pl[X]:
        if m in T: continue
        vals=[cnt[y] for y in lines[m] if y!=X]
        if all(v%2==0 for v in vals): c+=1
    if c>best[0]: best=(c,X)
print("max (2,0)-pure dual directions (m notin T):",best, "point in S?", best[1] in S)
