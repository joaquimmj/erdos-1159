"""Verify every witness in ../data/*.jsonl and run the perspectivity detector against the null.

Verification = the check of wave 33's verify_prime_sets.py (gf.summary: min load >= 1, max load
<= C; every affine vertical line has 1 or 2 points), done in-process for every witness.
Null N0: for each witness, NNULL uniformly random two-graph sets with the same column profile
(same columns of size 1 and 2; points at infinity are irrelevant to the detector).
Per-witness z = (score - mean_N0) / sd_N0, with the N0 pool of the whole file.
Group shift z_mean = (mean_witness - mean_N0) / (sd_N0 / sqrt(n)).
Output: table on stdout and ../data/analysis.json.
"""
import glob, json, os, sys
import numpy as np
from gf import summary
from detect import field, columns, scores, random_profile

NNULL = int(sys.argv[1]) if len(sys.argv) > 1 else 20
here = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(here, "..", "data")
KEYS = ["T", "E", "H0", "H", "P", "Hm1", "Hn", "Pn"]


def verify(w, F):
    q = F.q
    S = w["S"]
    aff = [(i // q, i % q) for i in S if i < q * q]
    inf = [i - q * q for i in S if q * q <= i < q * q + q]
    vert = (q * q + q) in S
    s = summary(F, aff, inf, vert)
    vc = [sum(1 for (x, y) in aff if x == c) for c in range(q)]
    return s["min"] >= 1 and s["max"] <= w["C"] and min(vc) >= 1 and max(vc) <= 2, s


def main():
    rng = np.random.default_rng(12345)
    out = {}
    files = sorted(glob.glob(os.path.join(D, "*.jsonl")))
    print("file | n ok | size range | mean P/q | max P/q | null mean P/q | null sd P | mean z(P) | frac z(P)>2 | z_mean(P) | mean z H,E,T | mean z Pn, frac z(Pn)>2, max Pn/q | mean z Hm1")
    for fn in files:
        W = [json.loads(l) for l in open(fn) if l.strip()]
        if not W:
            continue
        p, r = W[0]["p"], W[0]["r"]
        F = field(p, r)
        q = F.q
        ok, sizes, sc, null = 0, [], [], []
        for w in W:
            good, s = verify(w, F)
            if not good:
                print("  VERIFY FAIL", os.path.basename(fn), w["seed"], s)
                continue
            ok += 1
            sizes.append(s["size"])
            cols = columns(w["S"], q)
            sc.append(scores(cols, F))
            for _ in range(NNULL):
                null.append(scores(random_profile(cols, q, rng), F))
        res = dict(n=ok, q=q, C=W[0]["C"], sizes=[min(sizes), max(sizes)])
        for k in KEYS:
            a = np.array([d[k] for d in sc], float)
            b = np.array([d[k] for d in null], float)
            mu, sd = b.mean(), b.std() if b.std() > 0 else 1.0
            z = (a - mu) / sd
            res[k] = dict(mean=a.mean() / q, max=a.max() / q, null_mean=mu / q, null_sd=sd,
                          null_max=b.max() / q, mean_z=z.mean(), frac_z2=float((z > 2).mean()),
                          z_mean=(a.mean() - mu) / (sd / np.sqrt(len(a))),
                          hist={int(v): int((a == v).sum()) for v in np.unique(a)},
                          null_hist={int(v): int((b == v).sum()) for v in np.unique(b)})
        out[os.path.basename(fn)] = res
        P = res["P"]
        print("%s | %d | %s | %.3f | %.3f | %.3f | %.2f | %.2f | %.2f | %.2f | %.2f,%.2f,%.2f | %.2f, %.2f, %.3f | %.2f" % (
            os.path.basename(fn), ok, res["sizes"], P["mean"], P["max"], P["null_mean"], P["null_sd"],
            P["mean_z"], P["frac_z2"], P["z_mean"], res["H"]["mean_z"], res["E"]["mean_z"], res["T"]["mean_z"],
            res["Pn"]["mean_z"], res["Pn"]["frac_z2"], res["Pn"]["max"], res["Hm1"]["mean_z"]))
    json.dump(out, open(os.path.join(D, "analysis.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
