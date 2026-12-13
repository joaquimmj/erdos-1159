# lsinv run 49002426202

An invariant-set search with `compute/lsinv` over 40 primes, p = 199..997. Each job had a budget of 18000 s on 4 CPUs.
- At every prime it searched for cap-7 sets.
- It searched for cap-8 sets at the 23 primes (373..997) where wave 23 had found no cap-8 set.

All 40 jobs finished. Every log has a `DONE` line and a final `VERDICT` line.

## Result

The run found one witness: a **cap-8 set in PG(2,571)** (`p571_K8_singer_721_0.txt`).
- It has |S| = 2163 points and is the union of 3 orbits of `singer:721:0`. That group is the subgroup of order 721 of a Singer cycle, without the Frobenius.
- The orbit representatives are (0,46,1), (0,223,1) and (0,376,1).
- Its sha256 is `35ea722d…4121`, which matches the CI log.

| p | verified best cap from this run | group | \|S\| | line-load histogram (load: number of lines) |
|---|---|---|---|---|
| 571 | 8 | singer:721:0 (3 orbits) | 2163 | 1:45423 2:49749 3:67053 4:45423 5:47586 6:36771 7:25956 8:8652 |
| 199..997, other 39 primes | none (cap 7: NOT_FOUND everywhere; cap 8: NOT_FOUND at the other 22 primes it was run at) | - | - | - |

A NOT_FOUND only means the search failed. It is not evidence that no such set exists.
- Many groups timed out: at cap 8, 100–300 per prime for p ≥ 439, and at cap 7, 95–229 per prime for p ≥ 853.
- Some large groups were skipped (see the `p<p>.txt` files).
- Per-group counts of exhausted and timed-out groups are in `summary.tsv`.

## Verification of the p = 571 witness

These checks were run:
- **Independent line checker.** It was written separately from the repo code. It builds all 326613 lines of PG(2,571) and counts how many points of S each line contains.
  - Every line meets S in 1 to 8 points.
  - The histogram is the one above.
  - The total number of incidences is 1237236 = |S|·(p+1).
  - The points are distinct and normalised.
- **`compute/lsinv/verify_lines.py`.** It prints OK with the same histogram.
- **`src/verify.py`.** It was run offline after the run, because CI skips it for p > 500. It printed OK (min 1, max 8).
- **Group invariance.** This was checked independently. Let M be a Singer companion matrix of order p²+p+1 in PGL(3,571). Then G = M^453 has order 721, and S is mapped to itself by v ↦ Gv. The three representatives are in S.

## Comparison with earlier records

- **Before this run, the best cap at p = 571 was 10.** That set was two orbits of singer:453:1, from the wave-25b census of one- and two-orbit Singer sets (`notes/research/2026-12-12_wave25b_singer_oneorbit/table.txt`).
  - The best one-orbit set at p = 571 had cap 11.
  - The μ4 recipe has no cap-9 set at 571.
  - The new set has three orbits, so it lies outside that census. This explains why the census did not find it.
- **Before this run, the largest prime with a verified cap-8 set was p = 461.** That set was one orbit of singer:571:1 (wave 25).
  - Cap-8 sets were known at 27 of 33 primes in 199..397 (wave 23), and at 461.
  - Cap-9 sets were known at some primes up to 1229.
  - p = 571 is now the largest prime with a verified cap-8 set. The record at p = 571 improves from 10 to 8.
- **Cap 7.** The repo still has cap-7 sets only for p ≤ 197. This run found no cap-7 set at any p from 199 to 997.

## Wave-22 prediction

Wave 22 predicted that few-orbit invariant cap-7 sets run out around p ~ 300–500. **This run does not contradict that prediction.**
- No cap-7 set was found from 199 to 997.
- That absence is weak evidence for the prediction, because many searches timed out.

The p = 571 set has cap 8, not cap 7, so it does not test the cap-7 statement directly. It does answer part of wave 22's follow-up question, "do cap-7 (or cap-8) sets keep existing at p ≈ 300–1000?": a few-orbit cap-8 set exists beyond 500. That is a small data point on the "levelling off" side, not a trend.
- At the other 22 primes where cap 8 was run, no cap-8 set was found.
- Cap-8 sets above 461 remain sporadic in the data so far.

## Files

- `p<p>.txt`: per-prime parse of the CI log. It contains the parameters, the skipped groups, the exhausted and timed-out groups per cap, and the `DONE` line. `p571.txt` also has the verifier lines, the SHA and the orbit data.
- `p571_K8_singer_721_0.txt`: the witness, one point `x y z` per line.
- `summary.tsv`: one row per (p, cap).
