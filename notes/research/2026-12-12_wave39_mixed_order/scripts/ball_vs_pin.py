"""C = 4: compare Ball's t-fold bound on U (and Prop 4.1) with the exact moment pinning
|U| = F + (D - t3)/3, t3 in [0, F], t3 = D mod 3. For each prime p and each window size s report:
gain = Ball > lower end (Ball gives a nontrivial upper bound on t3), kill = no admissible t3 left."""
import math, json, sys
def primes(a, b): return [p for p in range(a, b + 1) if p > 1 and all(p % d for d in range(2, int(p**.5) + 1))]
out = {}
tot_gain = tot_kill = 0; centre_gain = 0
for p in primes(5, 1009):
    N = p * p + p + 1; rows = []
    for s in range(p + 2, 4 * p):
        F = 2 * s * (p + 1) - s * (s - 1) // 2 - 2 * N
        D = s * (s - 1) // 2 - (s * (p + 1) - N)
        if F < 0: continue
        adm = [t3 for t3 in range(0, F + 1) if (D - t3) % 3 == 0 and D - t3 >= 0 and N - F - (D - t3) // 3 >= 0]
        if not adm: continue
        T = s - p - 1; t = math.ceil(T / 3)
        if not (2 <= t < p): continue
        ball = min((t + 0.5) * (p + 1), (t + 1) * p)
        adm_b = [t3 for t3 in adm if F + (D - t3) // 3 >= ball]
        u = s - 2 * p
        gain = len(adm_b) < len(adm); kill = not adm_b
        rows.append((s, u, F, len(adm), len(adm_b)))
        tot_gain += gain; tot_kill += kill
        if gain and (u - 2.5) ** 2 < p - 11 + 6.25: centre_gain += 1
    out[p] = rows
print('sizes where Ball cuts some t3:', tot_gain, ' sizes killed by Ball (before W1-A05 etc):', tot_kill,
      ' gains inside |u-5/2| < sqrt(p-4.75):', centre_gain)
for p in (13, 101, 401, 1009):
    r = out[p]; g = [x for x in r if x[4] < x[3]]
    print(p, 'window s in', r[0][0], '..', r[-1][0], 'Ball cuts at u =', [x[1] for x in g])
json.dump({str(k): v for k, v in out.items()}, open('../data/ball_vs_pin.json', 'w'))
