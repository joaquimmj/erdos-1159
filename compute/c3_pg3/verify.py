"""Independent checks. (1) witness files: every line load in 1..C. (2) PG(3,3), C = 3: exhaustive DFS in a
different point order (reverse), written separately from cap.c. Usage: python3 -I verify.py"""
import sys
def read(f):
    L = open(f).read().split('\n'); n, m = map(int, L[0].split())
    return n, [list(map(int, l.split())) for l in L[1:1+m]]
for inc, wf, C in [("pg3_2.txt","w32_c3.txt",3),("pg3_3.txt","w33_c4.txt",4),("pg3_5.txt","w35_c4.txt",4),("pg3_7.txt","w37_c6s.txt",6)]:
    n, lines = read(inc); S = set(map(int, open(wf).read().split(':')[1].split()))
    loads = [len(S & set(l)) for l in lines]
    print(inc, "C =", C, "|S| =", len(S), "loads", min(loads), max(loads), "OK" if 1 <= min(loads) and max(loads) <= C else "FAIL")
if len(sys.argv) < 2: sys.exit(0)
sys.setrecursionlimit(10000)
n, lines = read("pg3_3.txt"); C = 3
order = list(range(n))[::-1]
on = [[] for _ in range(n)]
for j, l in enumerate(lines):
    for v in l: on[v].append(j)
cnt = [0]*len(lines); rem = [len(l) for l in lines]; nodes = 0
def dfs(k):
    global nodes; nodes += 1
    if k == n: return True
    i = order[k]
    for v in (0, 1):
        ok = True
        for j in on[i]:
            rem[j] -= 1; cnt[j] += v
            if cnt[j] > C or cnt[j] + rem[j] < 1: ok = False
        if ok and dfs(k+1): return True
        for j in on[i]:
            rem[j] += 1; cnt[j] -= v
    return False
print("PG(3,3) C=3:", "SAT" if dfs(0) else "UNSAT", "nodes", nodes)
