"""Certify an instance (full or restricted to a set of group labels) three ways:
  RoundingSat --proof-log  ->  VeriPB  (cutting planes, checked against the OPB of exactly these rows)
  CaDiCaL --lrat           ->  lrat-check
  CaDiCaL (DRAT)           ->  drat-trim
usage: python3 certify.py q shape name [labels.json]
  labels.json: a JSON list of group labels (e.g. a MUS); default: all groups (SB units included).
Proofs stay in $W45_WORK; prints one summary line with sha256 prefixes."""
import sys
import json
import os
from inst import build, to_opb, to_cnf
from tools import tool, run, sha, status, WORK

q, shape, name = int(sys.argv[1]), sys.argv[2], sys.argv[3]
P, G = build(q, shape, sb=True)
if len(sys.argv) > 4:
    labs = set(json.load(open(sys.argv[4])))
    G = [g for g in G if g[0] in labs]
    assert len(G) == len(labs), "unknown label"
b = os.path.join(WORK, name)
to_opb(P.N, G, b + ".opb")
to_cnf(P.N, G, b + ".cnf")
res = {"name": name, "rows": len(G), "opb": sha(b + ".opb"), "cnf": sha(b + ".cnf")}
o, t = run([tool("roundingsat"), f"--proof-log={b}.pbp", b + ".opb"], 600)
res["rs"] = status(o)
res["rs_sec"] = round(t, 2)
res["rs_conflicts"] = next((l.split()[-1] for l in o.splitlines() if l.startswith("c conflicts")), "?")
if res["rs"].startswith("UNSAT"):
    o, t = run([tool("veripb"), b + ".opb", b + ".pbp"], 1200)
    res["veripb"] = "VERIFIED" if "VERIFIED UNSAT" in o else o.strip().splitlines()[-1][:80]
    res["veripb_sec"] = round(t, 2)
    res["pbp"] = sha(b + ".pbp")
    res["pbp_bytes"] = os.path.getsize(b + ".pbp")
o, t = run([tool("cadical"), "-q", "--lrat=true", "--binary=false", b + ".cnf", b + ".lrat"], 600)
res["cadical"] = status(o)
res["cadical_sec"] = round(t, 2)
if "UNSAT" in res["cadical"]:
    o, t = run([tool("lrat-check"), b + ".cnf", b + ".lrat"], 1200)
    res["lrat"] = "VERIFIED" if ("s VERIFIED" in o or "c VERIFIED" in o) else o.strip().splitlines()[-1][:80]
    res["lrat_sha"] = sha(b + ".lrat")
    o, t = run([tool("cadical"), "-q", "--binary=false", b + ".cnf", b + ".drat"], 600)
    o, t = run([tool("drat-trim"), b + ".cnf", b + ".drat"], 1200)
    res["drat"] = "VERIFIED" if "s VERIFIED" in o else o.strip().splitlines()[-1][:80]
    res["drat_sha"] = sha(b + ".drat")
print(json.dumps(res), flush=True)
