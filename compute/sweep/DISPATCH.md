# compute/sweep — W4 upper sweep (group-invariant SAT for small-cap blocking sets of PG(2,p), 41 <= p <= 151)

NOT committed / NOT dispatched. Prepared in scratch; for the orchestrator only.

- One prime per chunk: chunk i runs line i of params.txt = `p Klist budget_s` (23 lines, chunks=23, tools=yes).
- sweep.py tries, for each K in Klist (in order), every candidate group (Singer subgroups C_d with/without the
  Frobenius multiplier, Hesse G216 / order-36 subgroup, Klein PSL(2,7), A5, S4, A4 where they exist mod p) with
  ~15..2500 point orbits, 120 s each (phase A), then the timed-out ones with longer limits (phase B, <= 6000 s each).
  Solver: kissat ($TOOLS/kissat), no proofs: UNSAT/TIMEOUT lines are NOT evidence of non-existence.
- Evidence: a `WITNESS p=.. K=..` line (coordinates `x y z;...`) counts only if both following verifier lines print OK:
  `src/verify.py` (repo, line enumeration) and `compute/sweep/verify_pairs.py` (pair counting). Re-verify locally
  from the WITNESS line before recording.
- Expected time: <= 17000 s search + ~5 min tool build + verification, under the 355-min job limit.

Commands (from a dev checkout, after copying this directory to compute/sweep/):
    git add compute/sweep && git commit -m "compute/sweep: W4 upper sweep" && git push origin dev
    gh workflow run compute.yml --ref dev -f name=sweep -f chunks=23 -f only= -f tools=yes
    gh run list --workflow compute.yml --limit 1        # get RUN_ID
    gh run view RUN_ID --log | grep -E "PARAMS|RESULT|FOUND|WITNESS|VERIFY|OK|FAIL|SHA"
To extract a witness: take the WITNESS line, split on ';' into lines `x y z`, run
    python3 src/verify.py FILE p K && python3 compute/sweep/verify_pairs.py FILE p K
