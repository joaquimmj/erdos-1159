# l2box2526: open s = 25, 26 items with the Lemma T filter and root bound (B5)/(B6) -- local runs 2026-12-05/06

Code and proofs of the bounds: `compute/l2box2526/README.md`. Runs: this machine, one core, nice 10, scratch venv
(Python 3.13.18, numpy 2.5.5, scipy 1.18.1), lemma-free (no Lemma P / Δ filters), T4BOX=1. Certificates are kept
outside the repository (scratch directory of the session; 0.07-65 MB each); `cert` = sha256 prefix of the JSON file.

**All s = 25, 26 numbers here with TMAX = 3 or 4 are CONDITIONAL on that TMAX** (at most TMAX cube directions on a
3-secant at s = 25 / on a 4-secant at s = 26). In the repository only the hand bound TMAX = 6 is stated for s = 25, 26
(not yet reviewed by hand); the T5/T4 transfers are scratch computations, not reviewed.

Files: `level1.txt` (level-1 sizes, `measure.py`, 240 s cap), `level2_T3.txt` (ITEM and SURVHASH lines of `item.py`,
TMAX = 3), `regression_s24.txt` (s = 24 byte-identity check).

| item | t | root bound T3 / T4 | level-1 x, TMAX = 3 | level-1 x, TMAX = 4 | level 2 + verifier (TMAX = 3) |
|---|---|---|---|---|---|
| 6-25-35 | (114,6,28,35) | 84 / 112 | 743 | 743 | 395 certified, **348 survivors**, VERIFIER-OK, cert d9d6f220630f4b92 |
| 6-25-36 | (113,9,25,36) | 75 / 100 | 2,835 | 2,835 | 835 certified, **2,000 survivors**, VERIFIER-OK, cert ed31beeae8ba37bb |
| 6-25-37 | (112,12,22,37) | 66 / 88 | 2,675 | 2,675 | 287 certified, **2,388 survivors**, VERIFIER-OK, cert 057fb5ce4bc69604 |
| 7-25-35 | (114,6,28,35) | 84 / 112 | 7,050 | 7,050 | 4,356 certified, **2,694 survivors**, VERIFIER-OK, cert 7c40b62206986ea6 |
| 7-25-36 | (113,9,25,36) | 75 / 100 | TIMEOUT (≥ 16,608 at 240 s) | ≥ T3 (not run) | not run |
| 7-25-37 | (112,12,22,37) | 66 / 88 | TIMEOUT (≥ 19,546) | not run | not run |
| 7-25-38 | (111,15,19,38) | 57 / 76 | TIMEOUT (≥ 20,693) | not run | not run |
| 7-25-39 | (110,18,16,39) | 48 / 64 | TIMEOUT (≥ 19,421) | not run | not run |
| 7-25-40 | (109,21,13,40) | 39 / 52 | TIMEOUT (≥ 28,505) | not run | not run |
| 7-25-41 | (108,24,10,41) | 30 / 40 | TIMEOUT (≥ 27,016) | not run | not run |
| 7-25-42 | (107,27,7,42) | 21 / 28 | TIMEOUT (≥ 26,798) | not run | not run |
| 7-25-43 | (106,30,4,43) | 12 / 16 | 3,980 | 7,653 | 3,059 certified, **921 survivors**, VERIFIER-OK, cert 35dfae9f7202a4f8 |
| 7-26-36 | (110,1,36,36) | 27 / 36 | 39 | 39 | 38 certified, **1 survivor**, VERIFIER-OK, cert d6922cf726583bb3 |
| 7-26-37 | (109,4,33,37) | 27 / 37 | 561 | 561 | 195 certified, **366 survivors**, VERIFIER-OK, cert ae523ee107477e11 |
| 7-26-38 | (108,7,30,38) | 28 / 38 | 31,901 | 31,901 | not run (≥ 20,000) |
| 7-26-39 .. 45 | | 29..33 / 39..45 | TIMEOUT (≥ 9,079 .. 20,503) | not run | not run |
| 8-26-39 .. 46 | | 29..34 / 39..46 | TIMEOUT (≥ 4,851 .. 26,200) | not run | not run |
| 8-26-47 | (99,34,3,47) | 35 / 47 | 17,892 | 17,892 | 6,575 certified, **11,317 survivors** (catalogue without filter: 11,320), VERIFIER-OK, cert df125b11bf1b8f98 |
| 8-26-48 | (98,37,0,48) | 36 / 48 | 57 | 57 | 33 certified, **24 survivors**, VERIFIER-OK, cert 4f803f4891351600 |

(Per-item TIMEOUT lower bounds: `level1.txt`.) **No item is excluded**, even conditionally on TMAX = 3.
TMAX = 4 level 2 was not run: its level-1 list contains the TMAX = 3 list and every composition admissible with
TMAX = 3 is admissible with TMAX = 4, so every TMAX = 3 survivor is also a TMAX = 4 survivor.

Observations. Among the completed level-1 runs the root bound changes the count only at 7-25-43 (t3 = 4: 3,980 vectors
with TMAX = 3 vs 7,653 with TMAX = 4; its survivors have x_(10,0,1,3) in 8..12); at the other completed items the
TMAX = 3 and TMAX = 4 counts are equal, and equal the lemma-free catalogue counts where those exist (7-26-37: 561,
8-26-47: 17,892), i.e. the bound is not active there. (B6) is weak
(the bound is ⌊3 t4 / 4⌋ ≥ 27, while the survivors have x_(10,0,0,4) ≤ 26). 7-25-43: 155 of the 921 survivors have an
S-point with v1 ≤ 1 < 2 = 2q + 1 − s, so they violate the Blokhuis–Brouwer bound (BB86); 766 do not. No survivor of the
other s = 25 items violates BB86 (at s = 26 BB86 only says v1 ≥ 1). The survivor counts of 7-26-37 (366) and 6-25-35
(348) equal those of the scratch `survT.py` re-runs of the catalogue survivors with TMAX = 3 (6-25-35 there with
Lemma P/Δ, here lemma-free).

s = 24 regression: `regression_s24.txt` (four pairs byte-identical, see compute/l2box2526/README.md).
