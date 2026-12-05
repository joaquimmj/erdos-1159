# compute/l2T24: level 2 with TMAX = 3 (default since 2026-12-05; first run 47465196321 used TMAX = 4) for the open s = 24 items of q = 13

Items: 6-24 t4 = 36 and 7-24 t4 = 35..40. Each item: `l2bbT.py` (copy of `results/counting/lemmaT/l2bbT.py`: the
level-2 generator of `compute/l2cat` plus the filter "at most TMAX outside points of type (10,1,0,3) on a 2-secant
composition"), without Lemma P/Δ filters, then the exact verifier `verify_l2bbT.py` with the same TMAX.
TMAX = 4 is proved (Lemma T and the DRAT-checked computations T5, T6: `results/counting/lemmaT/`).
Output as in `compute/l2cat` (ITEM, SURV, SURVHASH lines); only IMPOSSIBLE-VERIFIED excludes a t4 value.
Dispatch: compute.yml name = l2T24, chunks = 7 (one item per job), tools = no.
Local: 6-24-36 gives 597 integer level-1 vectors, 591 certified, 6 survivors (SURVHASH 58b0873debd1e20a).

## 2026-12-05: TMAX = 3
TMAX = 3 is proved (T4, `results/counting/lemmaT/README.md`); item.py now defaults to it (env TMAX overrides).
Run 47465196321 (TMAX = 4): survivors for 6-24-36 (6), 7-24-35 (3,021), 7-24-39 (5,360), 7-24-40 (18).
6-24 is closed, so dispatch only=1,2,3,4,5,6 (chunks = 7) for 7-24 t4 = 35..40.
