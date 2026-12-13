"""Point sets used in the test. Paths are relative to the repository root."""
import json, glob, random, os
import numpy as np
from ff import GF
from geom import from_proj, from_index, cap

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
NR = os.path.join(R, "notes", "research")


def read_proj(path):
    return [tuple(map(int, l.split()[:3])) for l in open(path) if l.strip() and not l.lstrip().startswith("#")]


def read_index(path):
    return [int(t) for l in open(path) if not l.startswith("#") for t in l.split()]


def proj_points(F):
    q = F.q
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, m, 0) for m in range(q)] + [(0, 1, 0)]
    return pts


def baer(F):
    sub = [a for a in range(F.q) if F.pw(a, F.q and int(round(F.q ** 0.5))) == a]
    r = int(round(F.q ** 0.5))
    sub = [a for a in range(F.q) if F.pw(a, r) == a]
    pts = [(x, y, 1) for x in sub for y in sub] + [(1, m, 0) for m in sub] + [(0, 1, 0)]
    return from_proj(F, pts)


def unital(F):
    r = int(round(F.q ** 0.5))
    pts = []
    for (x, y, z) in proj_points(F):
        s = F.add[F.add[F.pw(x, r + 1), F.pw(y, r + 1)], F.pw(z, r + 1)]
        if s == 0:
            pts.append((x, y, z))
    return from_proj(F, pts)


def a_line(F):
    q = F.q  # the affine line y = x together with its ideal point (1:1:0)
    return sorted((t, t) for t in range(q)), [1]


def twograph_sets(F, maxn=6, seed=1):
    """S = graph(l) u graph(-l) u {ideal point through which all missed lines pass}, l additive (F_3-linear)."""
    q, h = F.q, F.h
    xs = np.arange(q)
    frob = [np.array([F.pw(x, 3 ** i) for x in range(q)]) for i in range(h)]
    out, seen = [], set()
    rng = random.Random(seed)
    cand = [(a0, a1, a2) for a0 in range(q) for a1 in range(q) for a2 in range(q)] if h == 3 else None
    rng.shuffle(cand)
    for a in cand:
        if not any(a):
            continue
        l = np.zeros(q, dtype=np.int64)
        for i in range(h):
            if a[i]:
                l = F.add[l, F.mul[a[i], frob[i]]]
        ys = np.concatenate([l, F.neg[l]])
        xx = np.concatenate([xs, xs])
        Lz = []
        for m in range(q):
            b = F.add[ys, F.neg[F.mul[m, xx]]]
            cnt = np.bincount(b, minlength=q)
            if cnt.max() > 4:
                break
            Lz.append(np.nonzero(cnt == 0)[0])
        else:
            dirs = [m for m in range(q) if len(Lz[m])]
            affS = sorted(set(zip(xx.tolist(), ys.tolist())))
            if len(dirs) > 1:
                continue
            S = None
            for d in (dirs if dirs else range(q + 1)):
                if cap(F, (affS, [d])) == (1, 4):
                    S = (affS, [d])
                    break
            if S is not None:
                key = tuple(sorted(S[0])) + tuple(S[1])
                if key not in seen:
                    seen.add(key)
                    out.append((a, S))
                    if len(out) >= maxn:
                        break
    return out


def random_minimal_blocking(F, rng):
    q = F.q
    allp = proj_points(F)
    order = list(range(len(allp)))
    rng.shuffle(order)
    # add random points until blocking, then delete in random order while blocking
    chosen = []
    for k in range(0, len(order), max(1, q // 2)):
        chosen = order[:k + q]
        S = from_proj(F, [allp[i] for i in chosen])
        if cap(F, S)[0] >= 1:
            break
    rng.shuffle(chosen)
    cur = list(chosen)
    for i in list(chosen):
        trial = [j for j in cur if j != i]
        if cap(F, from_proj(F, [allp[j] for j in trial]))[0] >= 1:
            cur = trial
    return from_proj(F, [allp[j] for j in cur])


def collect(which):
    """yields (q, family, name, S)."""
    if which in ("char3", "all"):
        F9 = GF(3, 2)
        yield F9, "char3", "PG9_c4", from_index(F9, read_index(os.path.join(NR, "2026-12-12_wave25_nondesarguesian/witnesses/PG9_c4.txt")))
        F9b = GF(3, 2, modulus=[2, 2, 1])  # encoding used by the wave-39 files
        for f in sorted(glob.glob(os.path.join(NR, "2026-12-12_wave39_mixed_order/data/ls/q9_C4_seed*.txt")))[:3]:
            yield F9b, "char3", "w39_" + os.path.basename(f)[:-4], from_proj(F9b, read_proj(f))
        seenk = set()
        for l in open(os.path.join(NR, "2026-12-13_wave48_char3_q27/out/additive_q9_pts.jsonl")):
            d = json.loads(l)
            if d["k"] not in seenk:
                seenk.add(d["k"])
                yield F9, "char3", "w48add_k%d" % d["k"], from_index(F9, d["pts"])
        yield F9, "char3-struct", "baer9", baer(F9)
        yield F9, "char3-struct", "unital9", unital(F9)
        F27 = GF(3, 3)
        yield F27, "char3", "PG27_c4", from_index(F27, read_index(os.path.join(NR, "2026-12-12_wave25_nondesarguesian/witnesses/PG27_c4.txt")))
        for a, S in twograph_sets(F27, maxn=4):
            yield F27, "char3", "twograph27_l%s" % ("_".join(map(str, a))), S
    if which in ("primes", "all"):
        files = [(11, os.path.join(R, "results/q11_cap4.txt")),
                 (13, os.path.join(NR, "2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_p13_C5.txt")),
                 (13, os.path.join(R, "results/q13_cap5_illes_pisinger24.txt")),
                 (17, os.path.join(NR, "2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/p17_C5_s33.txt")),
                 (19, os.path.join(NR, "2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_sub_p19_C5.txt")),
                 (23, os.path.join(R, "drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt")),
                 (29, os.path.join(R, "drafts/barriers_note/witnesses/PG2_29_cap5_78pts.txt")),
                 (31, os.path.join(NR, "2026-12-10_wave15_growth_squareorder/W15-growth/wit/p31_K5_singer_3_1.txt")),
                 (37, os.path.join(NR, "2026-12-10_wave9_construct_triangle/W9-construct/wit/p37_K5_w2.txt")),
                 (41, os.path.join(NR, "2026-12-11_sweep_p41_151/witnesses/p41_K5.txt"))]
        w16 = os.path.join(NR, "2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit")
        for p in (11, 13, 17, 19, 23, 31, 37):
            fs = sorted(glob.glob(os.path.join(w16, "PG2_%d_cap5_*.txt" % p)))
            # several per p: spread over sizes
            pick = fs if len(fs) <= 3 else [fs[0], fs[len(fs) // 2], fs[-1]]
            files += [(p, f) for f in pick]
        for p, f in files:
            F = GF(p)
            yield F, "prime", os.path.basename(f)[:-4], from_proj(F, read_proj(f))
    if which in ("sq", "all"):
        F25 = GF(5, 2)
        yield F25, "q25", "PG25_c5", from_index(F25, read_index(os.path.join(NR, "2026-12-12_wave25_nondesarguesian/witnesses/PG25_c5.txt")))
        yield F25, "q25-struct", "baer25", baer(F25)
    if which in ("controls", "all"):
        rng = random.Random(53)
        for (p, h) in ((3, 2), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1), (3, 3), (29, 1), (31, 1)):
            F = GF(p, h)
            yield F, "control-line", "line", a_line(F)
            for t in range(2):
                yield F, "control-random", "randmin_%d" % t, random_minimal_blocking(F, rng)
