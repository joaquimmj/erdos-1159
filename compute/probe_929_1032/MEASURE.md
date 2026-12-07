# Cost probe: cases 9-29 and 10-32 with the split of ../c826_all (2026-12-06/07; not evidence, nothing dispatched)

**Why the split carries over.** For P ∈ S: v1 + v2 + v3 + v4 = 14 and v2 + 2v3 + 3v4 = s − 1.
- 9-29 (k = 9): v2 + 2v3 = 1, so P0 has type **(4,1,0,9)**: 9 four-secants, 4 tangents, 1 two-secant. Pencils:
  `pencilreps826.py 7 3 1 0` → `reps929.txt`, 7 lex-min pencils (orbit check: 7 orbits covering all 1,320 pencils).
  7 × 3 × 220 = **4,620 items**.
- 10-32 (k = 10): v2 + 2v3 = 1, so type **(3,1,0,10)**. `pencilreps826.py 8 2 1 0` → `reps1032.txt`, 3 lex-min pencils
  (orbit check: 3 orbits covering all 495). 3 × 3 × 220 = **1,980 items**.
As in ../c826_all §1, the pencil, Lemma R4 (t ∈ {2,3,4}) and Z depend only on the type of P0 and on minimality; the
CNF is `gen826all.py 13 K S --p0type ...` with no t4 constraint. Not reviewed for these two cases.

**Measurements** (this machine, 1 core per item, nice 10, kissat 4.0.4 / cadical, drat-trim):

| case | item | solver | verdict | solve s | drat-trim s | proof |
|---|---|---|---|---|---|---|
| 9-29 | 0 | kissat (-n) | UNSAT | 1,202 | — | — |
| 9-29 | 2417 | kissat (-n) | UNSAT | 1,340 | — | — |
| 9-29 | 0 | kissat | UNSAT | 1,165 | 1,967 (verdict line lost*) | 1,173 MB |
| 9-29 | 4000 | kissat | UNSAT | 825 | 1,417 (verdict line lost*) | 841 MB |
| 9-29 | 2417 | cadical | UNSAT | 2,085 | 3,170 (verdict line lost*) | 1,344 MB |
| 9-29 | 4000 | kissat (`probe.sh`, 2026-12-07) | UNSAT | 805 | 1,516, **`s VERIFIED`** | 841 MB |
| 10-32 | 0, 1500 | kissat (-n) | none in 1,800 s | — | — | — |

\* The first scratch script grepped drat-trim's output without removing the `\r` that drat-trim prints before its
`s VERIFIED` line, so the verdict was not captured (the run ended normally, within its timeout). `probe.sh` strips it
(as ../c826_all/run.sh does); tested on 8-26 item 0: `s VERIFIED`, solve 52 s, check 56 s.
Re-run of 9-29 item 4000 with `probe.sh`: `s UNSATISFIABLE` + `s VERIFIED` (same proof size, 841 MB), so the DRAT
check of this split goes through at 9-29; times as in the first run.

**Projection for 9-29:** ≈ 1,000 s solve + ≈ 1,700 s check per item ≈ 45 core-minutes; 4,620 items ≈ 3,500
core-hours ≈ 900 job-hours (4 items in parallel per job) ≈ 2 days of the Actions queue at 20 concurrent jobs. Runner
disk and memory: 4 proofs of ≈ 1.2 GB and 4 drat-trim processes of ≈ 2 GB each. **Awaits a decision.**
10-32 needs a finer split first.
