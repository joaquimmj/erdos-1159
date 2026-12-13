"""Independent check of the W34-c3 B0 witness at p = 11, C = 5 (out/cb_runs.txt there): columns x = 0..10 with
the listed 2-point sets, T = slope points on l_inf.  Checks: every line of PG(2,11) has load in [1, 5], every
column (line through R = (0:1:0)) has load 2, R not in S.  Plain integer arithmetic mod 11."""
p = 11
cols = [[0, 1], [0, 3], [7, 10], [3, 4], [2, 7], [0, 7], [6, 7], [1, 3], [5, 6], [2, 5], [1, 3]]
T = [0, 2, 3, 5, 7]
A = {(x, y) for x in range(p) for y in cols[x]}
assert len(A) == 2 * p
loads = []
for m in range(p):
    for b in range(p):
        loads.append(sum((x, (m * x + b) % p) in A for x in range(p)) + (m in T))
loads += [2] * p                       # columns x = c (R not in S)
loads.append(len(T))                   # l_inf (R not in S)
print("lines", len(loads), "min load", min(loads), "max load", max(loads), "|S| =", len(A) + len(T))
assert len(loads) == p * p + p + 1 and 1 <= min(loads) and max(loads) <= 5
print("OK: B0 set at p = 11 with C = 5 (c_B(11) <= 5 confirmed)")
