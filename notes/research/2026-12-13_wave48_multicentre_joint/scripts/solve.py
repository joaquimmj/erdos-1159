"""Solve one relaxation instance with RoundingSat; re-check SAT models independently (mc.check)."""
import os
import json
from mc import build, check
from tools import tool, run, sha, WORK


def solve(q, centres, prof="U2", d=1, other_prof=None, units_in=(), units_out=(), timeout=120, name=None,
          proof=False, P=None, unary=False):
    M, P, X, exact, far = build(q, centres, prof, d, other_prof, units_in, units_out, P=P, unary=unary)
    name = name or f"q{q}_d{d}_k{len(centres)}_{abs(hash((tuple(centres), str(prof), str(other_prof), tuple(units_in)))) % 10**8}"
    fn = os.path.join(WORK, name + ".opb")
    M.write_opb(fn)
    cmd = [tool("roundingsat"), "--print-sol=1", fn]
    if proof:
        cmd.insert(1, f"--proof-log={os.path.join(WORK, name)}.pbp")
    out, t = run(cmd, timeout)
    res = {"q": q, "centres": list(centres), "d": d, "k": len(centres), "exact_lines": len(exact),
           "far_lines": len(far), "vars": M.nv, "rows": len(M.rows), "opb": sha(fn), "sec": round(t, 2)}
    st = "TIMEOUT" if t >= timeout - 1 else "ERROR"
    for line in out.splitlines():
        if line.startswith("s "):
            st = line[2:].strip()
    res["status"] = st
    if st.startswith("SAT"):
        vals = {}
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    neg = tok.startswith("-")
                    v = int(tok.lstrip("-x"))
                    vals[v] = 0 if neg else 1
        x = [vals.get(X[i], 0) for i in range(P.N)]
        ok, info = check(P, x, centres, prof, d, exact, far, other_prof, units_in, units_out)
        res["model_ok"] = ok
        res["info"] = info
        res["S"] = [i for i in range(P.N) if x[i]]
    if proof and st.startswith("UNSAT"):
        pf = os.path.join(WORK, name) + ".pbp"
        o, t2 = run([tool("veripb"), fn, pf], 1800)
        res["veripb"] = "VERIFIED" if "VERIFIED UNSAT" in o else (o.strip().splitlines() or ["?"])[-1][:80]
        res["veripb_sec"] = round(t2, 2)
        res["pbp"] = sha(pf)
        res["pbp_MB"] = round(os.path.getsize(pf) / 1e6, 1)
        os.remove(pf)
    return res
