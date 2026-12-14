"""Re-run the W28-p6 cap-4 moment-window cut with Ball's t-fold prime bound applied to
U = {lines of load >= 2} for EVERY s in the window (not only s <= 2p+1).

Justification (memo section 2.1): Ball, J. London Math. Soc. (2) 54 (1996), Thm 4.2 (= Thm 1.2) has no
"contains no line" hypothesis for t >= 2 (the m = 0 case of the proof would put p+t-1 > p points of
the affine part on one line); independently, a t-fold set containing a line has >= (t+1)p points for
(t-1, p) = 1 (Ball 1996 Thm 2.5(1), from Blokhuis's affine t-fold bound), which is >= (t+1/2)(p+1)
for t <= (p-1)/2.  So for S a (1..4)-set (minimal or not), U is a t-fold dual blocking set with
t = ceil((s-p-1)/3) and |U| >= min((t+1/2)(p+1), (t+1)p) whenever 2 <= t <= p.

Usage: python3 prop3_fullwindow.py [pmax]   (prints per prime: window, survivors old cut, new cut)
"""
import sys
from sympy import isprime


def types(p, s):
    N = p * p + p + 1
    two_f = 6 * p - 4 + 5 * (s - 2 * p) - (s - 2 * p) ** 2
    if two_f < 0 or two_f % 2:
        return []
    f = two_f // 2
    out = []
    for t3 in range(f + 1):
        t2 = f - t3
        num = s * (s - 1) - 2 * t2 - 6 * t3
        if num < 0 or num % 12:
            continue
        t4 = num // 12
        t1 = N - t2 - t3 - t4
        if t1 < 0 or t1 + 2 * t2 + 3 * t3 + 4 * t4 != s * (p + 1):
            continue
        out.append((t1, t2, t3, t4))
    return out


def ball(t, p):
    return min((2 * t + 1) * (p + 1) / 2, (t + 1) * p)


def run(p):
    rows = []
    for s in range(p, 3 * p + 5):
        ts = types(p, s)
        if not ts:
            continue
        f = ts[0][1] + ts[0][2]
        caseA = (s % 3) == ((1 - p) % 3)
        cut1 = caseA and 2 * f < 3 * (p + 1)          # W1-A05 Thm 2 (Blokhuis on D), known
        t = -(-(s - p - 1) // 3)
        old = [x for x in ts if not (s <= 2 * p + 1 and 0 < t < p / 2 and x[1] + x[2] + x[3] < (t + 0.5) * (p + 1))]
        new = [x for x in ts if not ((t == 1 and s <= 2 * p + 1 or 2 <= t <= p) and x[1] + x[2] + x[3] < ball(t, p))]
        rows.append((s, cut1, len(ts), len(old), len(new), t))
    return rows


if __name__ == "__main__":
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for p in range(5, pmax + 1):
        if not isprime(p):
            continue
        rows = run(p)
        W = [r[0] for r in rows]
        alive_old = [r[0] for r in rows if not r[1] and r[3] > 0]
        alive_new = [r[0] for r in rows if not r[1] and r[4] > 0]
        extra = sorted(set(alive_old) - set(alive_new))
        above = [s for s in extra if s >= 2 * p + 2]
        print(p, "window", (W[0], W[-1]), "alive_old", len(alive_old), "alive_new", len(alive_new),
              "newly_killed", extra, "of_which_s>=2p+2", above)
