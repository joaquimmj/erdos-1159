"""Numerical checks of the pencil lemmas (L1 partition, L2 group law / collinear-sum rule,
L3 coset-load rule, L4 fibre statistics of a line) on Hesse pencils (char != 3) and on random
pencils (char 3: q = 9, 27).  Usage: python3 test_lemmas.py q [q ...]"""
import sys
import random
import collections
from pencil import Field, Plane, Pencil, Group, hesse_pair, random_cubic


def make_pencil(q, seed=1):
    F = Field(q)
    pl = Plane(F)
    rng = random.Random(seed)
    if F.p != 3:
        Fc, Gc = hesse_pair(F)
        kind = "hesse"
    else:
        while True:
            Fc, Gc = random_cubic(F, rng), random_cubic(F, rng)
            pen = Pencil(pl, Fc, Gc)
            nsm = sum(pen.smooth.values())
            if nsm >= q - 3:
                return F, pl, pen, "random"
    return F, pl, Pencil(pl, Fc, Gc), kind


def check(q):
    F, pl, pen, kind = make_pencil(q)
    rng = random.Random(7)
    out = collections.OrderedDict()
    out["q"] = q
    out["pencil"] = kind
    out["base_points"] = len(pen.base)
    # L1: each non-base point lies on exactly one member
    bad = 0
    for i in range(pl.n):
        v = pl.pts[i]
        on = [tt for tt in range(q + 1) if pen.member_cubic(tt)(v) == 0]
        if pen.t[i] == -1:
            bad += len(on) != q + 1
        else:
            bad += on != [int(pen.t[i])]
    out["L1_violations"] = bad
    sm = [tt for tt in range(q + 1) if pen.smooth[tt]]
    out["smooth_members"] = len(sm)
    out["singular_members"] = q + 1 - len(sm)
    # L2 / L3 on a sample of smooth members
    l2bad = l3bad = 0
    l2checked = l3checked = 0
    fib = collections.Counter()
    hasse_bad = 0
    for tt in rng.sample(sm, min(6, len(sm))):
        C = pen.member_cubic(tt)
        pts = list(pen.members[tt]) + list(pen.base)
        G = Group(pl, C, pts)
        N = len(pts)
        if abs(q + 1 - N) > 2 * q ** 0.5:
            hasse_bad += 1
        for _ in range(60):
            a, b, c = rng.choice(pts), rng.choice(pts), rng.choice(pts)
            l2checked += 1
            if G.add(G.add(a, b), c) != G.add(a, G.add(b, c)):
                l2bad += 1
        # collinear-sum constant
        ptset = set(pts)
        K = None
        for L in rng.sample(range(pl.n), min(400, pl.n)):
            on = [i for i in pl.line_pts[L] if i in ptset]
            if len(on) == 3:
                s = G.add(G.add(on[0], on[1]), on[2])
                if K is None:
                    K = s
                l2checked += 1
                l2bad += s != K
        # coset rule with a cyclic subgroup of order <= 7
        d, h = G.cyclic_subgroup(7, rng)
        cos = G.cosets(h)
        cid = {}
        for k, cc in enumerate(cos):
            for x in cc:
                cid[x] = k
        assert all(len(cc) == d for cc in cos)
        H = set(G.orbit(h))
        for L in range(pl.n):
            on = [i for i in pl.line_pts[L] if i in ptset]
            if len(on) != 3:
                continue
            cnt = collections.Counter(cid[i] for i in on)
            for k, m in cnt.items():
                a = cos[k][0]
                three_a = G.add(G.add(a, a), a)
                # K - 3a in H  <=>  K in 3a + H
                crit = any(G.add(three_a, x) == K for x in H)
                l3checked += 1
                if m == 3 and not crit:
                    l3bad += 1
                if m == 2 and crit:
                    l3bad += 1
        # L4: fibre type distribution over all lines (rational points on the fibre)
        for L in range(pl.n):
            fib[sum(1 for i in pl.line_pts[L] if i in ptset)] += 1
    out["hasse_violations"] = hasse_bad
    out["L2_checks"] = l2checked
    out["L2_violations"] = l2bad
    out["L3_checks"] = l3checked
    out["L3_violations"] = l3bad
    tot = sum(fib.values())
    out["L4_fibre_fraction"] = {k: round(v / tot, 3) for k, v in sorted(fib.items())}
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(dict(check(int(a))), flush=True)
