# compute/l2T24: level 2 with TMAX = 4 for the open s = 24 items of q = 13

Items: 6-24 t4 = 36 and 7-24 t4 = 35..40. Each item: `l2bbT.py` (copy of `results/counting/lemmaT/l2bbT.py`: the
level-2 generator of `compute/l2cat` plus the filter "at most TMAX outside points of type (10,1,0,3) on a 2-secant
composition"), without Lemma P/Δ filters, then the exact verifier `verify_l2bbT.py` with the same TMAX.
TMAX = 4 is proved (Lemma T and the DRAT-checked computations T5, T6: `results/counting/lemmaT/`).
Output as in `compute/l2cat` (ITEM, SURV, SURVHASH lines); only IMPOSSIBLE-VERIFIED excludes a t4 value.
Dispatch: compute.yml name = l2T24, chunks = 7 (one item per job), tools = no.
Local: 6-24-36 gives 597 integer level-1 vectors, 591 certified, 6 survivors (SURVHASH 58b0873debd1e20a).
