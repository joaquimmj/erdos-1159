"""Recompute D_sep, D_hom (file frame and random frames), V2, V3 for the cross-check sets."""
import json, sys, time, random
from cc import *
from load import load

SETS = {
    "PG9_c4": ("notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG9_c4.txt", 3, 2, "index", 4),
    "w39_q9_C4_seed1": ("notes/research/2026-12-12_wave39_mixed_order/data/ls/q9_C4_seed1.txt", 3, 2, "proj", 4),
    "w39_q9_C4_seed0": ("notes/research/2026-12-12_wave39_mixed_order/data/ls/q9_C4_seed0.txt", 3, 2, "proj", 4),
    "PG27_c4": ("notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG27_c4.txt", 3, 3, "index", 4),
    "q11_cap4": ("results/q11_cap4.txt", 11, 1, "proj", 4),
    "hesse_p13_C5": ("notes/research/2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_p13_C5.txt", 13, 1, "proj", 5),
    "PG2_23_cap5_56pts": ("drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt", 23, 1, "proj", 5),
    "p41_K5": ("notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt", 41, 1, "proj", 5),
}


def analyse(name, family, F, S, nframes, rng, extra=True):
    t = time.time()
    c = capof(F, S)
    L, _ = loads(F, S)
    n = len(S[0]) + len(S[1])
    ds = dmin_sep(F, S)
    dh = dmin_hom(F, S, start=ds)
    rec = dict(name=name, family=family, q=F.q, C=c[1], size=n, D_sep=ds, D_hom=dh,
               loads=sorted(set(L.tolist())), all_1_mod_p=all(v % F.p == 1 for v in L.tolist()))
    fr = []
    for _ in range(nframes):
        S2 = transform(F, S, random_frame(F, rng))
        s2 = dmin_sep(F, S2)
        fr.append((s2, dmin_hom(F, S2, start=s2)))
    rec["frames_sep_hom"] = fr
    if extra:
        rec["V2_D_hom"] = dmin_hom(F, S, small_only=True)
        if F.r > 1:
            rec["V3_D_hom_Fp"] = dmin_hom(F, S, base_only=True)
    rec["sec"] = round(time.time() - t, 1)
    return rec


if __name__ == "__main__":
    which = sys.argv[1:]
    rng = random.Random(1159)
    out = open("out_cc.jsonl", "a")
    for name in which:
        if name.startswith("rand"):
            _, p, r, seed = name.split("_")
            p, r = int(p), int(r)
            mod = next(irreducible_moduli(p, r)) if r > 1 else None
            F = Fq(p, r, mod)
            S = random_minimal_blocking(F, random.Random(int(seed)))
            rec = analyse(name, "control-random", F, S, 1, rng, extra=(F.q <= 13))
        elif name.startswith("line"):
            p, r = map(int, name.split("_")[1:])
            F = Fq(p, r, next(irreducible_moduli(p, r)) if r > 1 else None)
            S = (sorted((t, t) for t in range(F.q)), [1])
            rec = analyse(name, "control-line", F, S, 0, rng, extra=False)
        else:
            path, p, r, kind, cap = SETS[name]
            (mod, F, S, c), = load(path, p, r, kind, cap)
            big = F.q >= 23
            rec = analyse(name, "char3" if p == 3 else "prime", F, S, 1 if big else 2, rng, extra=not (F.q >= 41))
            rec["modulus"] = mod
        print(json.dumps(rec), flush=True)
        out.write(json.dumps(rec) + "\n")
        out.flush()
