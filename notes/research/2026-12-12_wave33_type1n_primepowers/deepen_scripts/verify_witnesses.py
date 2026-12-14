"""Independent check of the wave-25 Desarguesian witnesses PG16_c4, PG32_c5, PG64_c5.

The witness files index affine points as v = x*q + y (x, y field elements in the polynomial-basis
encoding of wave-25 planes.py, whose modulus we read from that file's field object) and points at
infinity as q^2 + i for spread component i.  We only use planes.py for the modulus and for the list
of spread components (the slope of each component), then rebuild the incidence with our own pg2.py.
"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
W25 = os.path.join(here, "..", "..", "2026-12-12_wave25_nondesarguesian")
sys.path.insert(0, W25)
import planes  # noqa
from pg2 import GF2r, Plane


def load(name):
    txt = open(os.path.join(W25, "witnesses", name + ".txt")).read().split("\n")
    C = int(txt[0].split()[2])
    return C, [int(t) for l in txt[1:] if not l.startswith("#") for t in l.split()]


def component_slope(F, comp, Q):
    # comp: set of vectors x*Q+y forming a 1-dim GF(Q)-subspace; return ('m', m) for y = m x or ('v',)
    for v in comp:
        x, y = divmod(v, Q)
        if x:
            return ("m", F.mul(y, F.inv[x]))
    return ("v",)


def convert(wname):
    name = wname.split("_")[0]
    Fw, comps = planes.spread_of(name)
    Q = Fw.q
    r = Q.bit_length() - 1
    mod = planes._irreducible(2, r)
    modint = sum(c << k for k, c in enumerate(mod))
    F = GF2r(r, modint)
    # sanity: same multiplication as the wave-25 field
    for a in range(Q):
        for b in range(Q):
            assert F.mul(a, b) == int(Fw.mul[a, b])
    P = Plane(F)
    # reconstruct the order of points at infinity exactly as plane_from_spread does: one per component,
    # numbered in component order after the Q^2 affine points
    C, pts = load(wname)
    S = []
    for v in pts:
        if v < Q * Q:
            x, y = divmod(v, Q)
            S.append(P.aff(x, y))
        else:
            s = component_slope(F, comps[v - Q * Q], Q)
            S.append(P.norm(1, s[1], 0) if s[0] == "m" else P.norm(0, 1, 0))
    return F, P, C, S


if __name__ == "__main__":
    for name in sys.argv[1:] or ["PG16_c4", "PG32_c5", "PG64_c5"]:
        F, P, C, S = convert(name)
        h = P.hist(S)
        print(name, "q=%d |S|=%d hist=%s min=%d max=%d" % (F.q, len(set(S)), h, min(h), max(h)),
              "OK" if min(h) >= 1 and max(h) <= C else "FAIL")
