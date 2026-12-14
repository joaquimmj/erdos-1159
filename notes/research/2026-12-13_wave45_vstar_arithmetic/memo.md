# Wave 45 — V\*(q) with certificates: V\*(7) = 2 fully LRAT-certified, V\*(8) ∈ [2, 4] certified lower bound; is V\* > 0 arithmetic?

Status: research memo, reviewed (review.md); GO as certified data (V\*(7) = 2 fully certified, V\*(8) ≥ 2 certified, class (0,6,3,0) ↔ (0,0,6,3) open), NO-GO as a route; required edits R1–R7 applied (R4 by weakening the reproducibility claim).

Lens (from W43-pencil-variance-ladder, untried variants): determine V\*(8) exactly with DRAT/LRAT certificates
(U2, the four V = 8/9 UNSATs, then the profiles in [14/9, 4), starting with (1,7,1,0)) by cube-and-conquer; push
q = 11 ((1,10,1,0), the 28 LP-feasible profiles with V ≤ 3) and q = 13; test whether V\*(q) > 0 correlates with
q mod 3, with q prime vs prime power, or with nothing.

Labels: **solid** (proof, or solver verdict with a checked LRAT certificate plus a proved cube cover and proved
symmetry reductions), **data** (solver output without certificate; LP verdicts), **heuristic**, **refuted**.
Novelty: "not found in the repo / literature read" only.

Compute: about 47 CPU-minutes, one core, nice 19. Tools: CaDiCaL 3.1.0 (`--lrat --no-binary`), `lrat-check` from
the drat-trim repository, kissat 4.0.4 (SAT probes only). Proofs were written to a scratch directory outside the
repository and deleted after checking; the `out/*.cnc.jsonl` files keep the sha256 of every cube CNF and every LRAT
proof (largest proof: 335 MB); `out/q7_lp_only_certify.jsonl` and `out/q8_lp_V2_certify.jsonl` keep only summary
lines with the aggregate sha256 (no per-cube hashes). `scripts/run_all.sh BIN WORK` regenerates everything.

## 0. Summary

1. **Lemma P (pairing, solid, elementary).** For a point O, the map S ↦ S ∪ {O} is a bijection between
   (1..4)-sets with O ∉ S whose pencil at O has no load-4 line, and (1..4)-sets with O ∈ S whose pencil at O has no
   load-1 line. It shifts every pencil load by +1 and leaves every other line unchanged, so it preserves V_O.
   Profiles: (σ = 0, (a1,a2,a3,0), s) ↔ (σ = 1, (0,a1,a2,a3), s+1). In particular **U2 ≡ U3 at every q**
   (W38 and W43 treated them as independent instances; W43's review called U2 = W34-c1 B0, which is also
   U3 = W38). This halves every ladder level and turns several LP-only exclusions into window exclusions.
   Elementary, one-line. Not found in the repo / literature read in this form; the same add/remove-a-centre move
   (adding or removing a centre shifts the loads of its pencil by 1) is W42-szonyi-weiner-defect deepen Lemma 3.1, in
   another context (an analogue).
2. **q = 7: V\*(7) = 2 is now fully certified.** The three exclusions that W43 had only from HiGHS
   (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) are LRAT-verified UNSAT (each < 1 s); the LRAT run on the
   Lemma-P partner 0;(6,2,0,0);10 duplicates an existing W43 DRAT. Correct bookkeeping (review R1): W43 holds **21**
   DRAT-verified profiles (the 16 central ones plus 0;(0,1,7,0);23, 1;(0,7,1,0);10, 0;(0,2,6,0);22, 0;(6,2,0,0);10,
   1;(0,0,2,6);23); with the 3 new LRAT exclusions that is **24**, all profiles with V < 2. The Lemma-P window
   argument for the two V = 7/8 edge profiles is a second, redundant proof. V = 2 is attained by the W43 witnesses,
   checked there. **Solid.**
3. **q = 8: V\*(8) ≥ 2, certified (solid).** All 12 window profiles with V < 2 are excluded:
   - V = 0 (U2, U3): W38's DRAT certificate for U3 + Lemma P.
   - V = 8/9 (4 profiles = 2 Lemma-P classes): LRAT, 2 + 2 cubes.
   - V = 14/9 (6 profiles): 2 classes LRAT (2 + 5 cubes); the other 2 profiles have Lemma-P partners outside the
     moment window (s = 26 and s = 11 vs window [12, 25]).
   The reviewer's solver-only "U2 and V = 8/9 UNSAT" of W43 is thereby certified, and the level 14/9 is certified here for the first time in the repo.
4. **q = 8, V = 2 (10 profiles = 5 classes):** (1,7,1,0) ↔ (0,1,7,1) **UNSAT, LRAT, 12 cubes** (the q = 7 break
   profile is impossible at q = 8; W43 had it unknown at 120 s, its reviewer at 5 min). (3,6,0,0) ↔ (0,3,6,0) and
   (6,3,0,0) ↔ (0,6,3,0) **UNSAT, LRAT**. (0,3,6,0) ↔ (0,0,3,6) (s = 24): LP-infeasible (HiGHS, W43), LRAT run
   out of budget. **(0,6,3,0) ↔ (0,0,6,3) (s = 21/22, window centre): OPEN** (both Frobenius cubes unknown at
   170 s; kissat 60 s on the partner: unknown).
   Hence **V\*(8) ∈ {2, 20/9, 26/9, 32/9, 4}, with V\*(8) = 2 iff the class (0,6,3,0) is realisable** (granting the
   HiGHS-only exclusion of the other open V = 2 class (0,3,6,0)). The levels 20/9..32/9 come from 7 **LP-feasible**
   classes; V = 20/9 can only come from (0,5,4,0), which has only HiGHS behind it. Partial V > 2 data: (3,5,1,0) [V = 32/9] 4 of 8 cubes LRAT-UNSAT;
   (2,6,1,0) [V = 26/9] 0 of 5 cubes decided in 120 s.
5. **q = 11: nothing decided.** (1,10,1,0) is unknown at 120 s as one cube with the new encoding. By Lemma P the
   28 LP-feasible profiles with V ≤ 3 form 14 classes (out/pairing_q11.txt); none was run in budget. The
   bounded-degree pair family S = {y = f(x)} ∪ {y = g(x)} ∪ I (f ∈ {0, x², x³}, deg g ≤ 3, all I) has **no** U2
   set at q = 5, 7, 8, 11, 16 and 24 at q = 9 (= W34-c1's char-3 family). It also misses the known q = 5 U2 sets
   (U2 is SAT at q = 5), so the family is narrow and its silence at q = 11 is weak data.
6. **q = 13: vacuous.** c(PG(2,13)) = 5 (paper/pg13) means no (1..4)-set exists, so every profile is UNSAT and
   V\*(13) = +∞ (the empty-minimum convention); there is nothing to cube.
7. **Arithmetic of V\* > 0 (heuristic, small data):** V\*(3) = V\*(4) = V\*(5) = 0, V\*(7) = 2, V\*(8) ≥ 2,
   V\*(9) = 0, V\*(11) unknown, V\*(13) = ∞. q mod 3: residue 1 gives {0, 2, ∞} (q = 4, 7, 13), residue 2 gives
   {0, ≥ 2} (q = 5, 8). Prime vs prime power: 5 → 0, 7 → 2; 4, 9 → 0, 8 → ≥ 2. The data refute only the
   equivalences "V\* > 0 ⇔ q ≢ 0 (mod 3)" and "V\* > 0 ⇔ q prime"; otherwise **no correlation is visible in 7 data
   points (heuristic)**. The one-way statement "characteristic 3 ⇒ V\* = 0" stays **open**: both residue-0 points
   (3, 9) are 0 (q = 3 trivially), and q = 27 is undecided (W34-c1 only found that one *family* fails there, not a
   SAT verdict). Nothing here uses primality.

ROUTE TO PROOF: no.

## 1. Lemma P (solid)

Let O be a point and S a (1..4)-set.
- If O ∉ S and no line through O has load 4, then S' = S ∪ {O} is a (1..4)-set: lines through O get load +1 ∈ [2, 4],
  other lines are unchanged. Its profile at O is (0, a1, a2, a3), σ = 1, |S'| = s + 1.
- If O ∈ S and no line through O has load 1, then S \ {O} is a (1..4)-set with profile (a2, a3, a4, 0), σ = 0.
These maps are mutually inverse. V_O = Σ_{L∋O}(n_L − μ)² is invariant because n_L and μ = (s + qσ)/(q+1) both
increase by 1. Consequences used below:
- U2 (σ = 0, all pencil loads 2, s = 2q+2) ⇔ U3 (σ = 1, all loads 3, s = 2q+3). Consistent with all earlier data
  (both UNSAT at q = 7, 8; both SAT at q = 4, 5, 9).
- Analogue: W42-szonyi-weiner-defect deepen Lemma 3.1 uses the same add/remove-a-centre move in another context.
- If the partner of a profile lies outside the moment window [(4q+5 − √(24q+9))/2, (4q+5 + √(24q+9))/2]
  (an exact inequality, W43 §1), the profile is impossible. This removes 2 profiles at q = 7, 4 at q = 8 with
  V ≤ 4, 2 at q = 11 with V ≤ 3 (`out/pairing_q*.txt`).

## 2. Encoding, cubes and symmetry (solid)

`scripts/enc2.py` is a second, direct encoding (independent of W43's unary counters): for every line the clause
"some point in S" and all C(q+1, 5) clauses "not these 5 points"; for each pencil line one-hot indicators e_{L,k}
with e_{L,k} ⇒ load = k (all (k+1)-subsets forbidden, all (q+2−k)-subsets hit) and a totalizer "exactly a_k
pencil lines carry e_{·,k}".

Symmetry breaking (W43 §2, reviewed there): the three largest loads go on x = 0, x = 1, l_∞;
(0,0), (0,1) ∈ S if k0 − σ ≥ 2; (1,0) ∈ S if k1 − σ ≥ 1.

**Cubes** (exhaustive by construction): every placement of the remaining load multiset on the q − 2 lines x = c
(c ≠ 0, 1); optionally (`x0`) every choice of the remaining affine points of S on x = 0.

**Lemma F (Frobenius, solid).** For q = p^r, φ(x:y:z) = (x^p : y^p : z^p) is a collineation fixing O = (0:1:0),
the lines x = 0, x = 1, l_∞ and the points (0,0), (0,1), (1,0); it maps x = c to x = c^p. So φ maps a solution
satisfying a cube to a solution with the same profile satisfying the image cube, and all symmetry units are
preserved. One cube per ⟨φ⟩-orbit suffices (`frob_reduce`; checked that y ↦ y² is an automorphism of the GF(8)
tables used and that the orbits on F₈ \ {0,1} are {2,4,6}, {3,5,7}). At q = 8 this divides cube counts by up to 3
(fixed subsets reduce the gain: (3,6,0,0) goes 20 → 8).

The run for (0,8,1,0) was started without `frob`; it was stopped after cubes y = 2 and y = 3, which are
representatives of the two orbits, so it is the same cover as the `frob` run (recorded in the jsonl).

SAT models (q = 3, 4, 5, 9 U2 controls) are re-checked by `check.py` (independent load count).

## 3. Results

### 3.1 q = 7 (window [10, 23])

| profile (σ; a; s) | V | source | status |
|---|---|---|---|
| 0;(6,2,0,0);10 ↔ 1;(0,6,2,0);11 | 3/2 | this memo, LRAT, 1 cube each | UNSAT, solid |
| 0;(5,3,0,0);11 ↔ 1;(0,5,3,0);12 | 15/8 | this memo, LRAT | UNSAT, solid |
| 0;(0,1,7,0);23, 1;(0,7,1,0);10 | 7/8 | Lemma P: partners s = 24, 9 outside window | impossible, solid |
| other profiles with V < 2 | | W43 DRAT | UNSAT, solid |

Bookkeeping (review R1): W43 DRAT covers 21 profiles (16 central + 0;(0,1,7,0);23, 1;(0,7,1,0);10, 0;(0,2,6,0);22,
0;(6,2,0,0);10, 1;(0,0,2,6);23); the 3 new LRAT exclusions 1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12 complete
the 24. The window rows above are a redundant second proof; the LRAT on 0;(6,2,0,0);10 duplicates a W43 DRAT. V = 2 is
attained by the W43 witnesses (checked there).

**V\*(7) = 2, certified.**

### 3.2 q = 8 (window [12, 25])

| class (σ = 0 representative ↔ σ = 1 partner) | V | cubes (after Frobenius) | verdict |
|---|---|---|---|
| (0,9,0,0) ↔ U3 | 0 | — | UNSAT (W38 DRAT + Lemma P) |
| (0,8,1,0) ↔ (0,0,8,1), s = 19 | 8/9 | 2 (x0) | UNSAT, LRAT, ~45 s/cube |
| (1,8,0,0) ↔ (0,1,8,0), s = 17 | 8/9 | 2 | UNSAT, LRAT |
| (0,7,2,0) ↔ (0,0,7,2), s = 20 | 14/9 | 2 (x0) | UNSAT, LRAT, ~150 s/cube |
| (2,7,0,0) ↔ (0,2,7,0), s = 16 | 14/9 | 5 | UNSAT, LRAT |
| (0,2,7,0) s = 25; σ=1 (0,7,2,0) s = 12 | 14/9 | — | impossible (partner outside window) |
| (1,7,1,0) ↔ (0,1,7,1), s = 18 | 2 | 12 (x0) | **UNSAT, LRAT**, ~17 s/cube |
| (3,6,0,0) ↔ (0,3,6,0), s = 15 | 2 | 8 | UNSAT, LRAT |
| (6,3,0,0) ↔ (0,6,3,0), s = 12 | 2 | 1 | UNSAT, LRAT |
| (0,3,6,0) ↔ (0,0,3,6), s = 24 | 2 | 8 | LP-infeasible (HiGHS, W43); LRAT budget-out (data) |
| **(0,6,3,0) ↔ (0,0,6,3), s = 21** | 2 | 2 (x0) | **OPEN** (170 s/cube; kissat 60 s) |
| (3,5,1,0) ↔ (0,3,5,1), s = 16 | 32/9 | 8 | 4/8 cubes LRAT-UNSAT, rest not run |
| (2,6,1,0) ↔ (0,2,6,1), s = 17 | 26/9 | 5 | 0/5 decided (60 s/cube) |

Not run: (0,5,4,0) [20/9], (1,6,2,0) [26/9], (1,5,3,0), (0,8,0,1), σ=1 (1,0,8,0) [32/9]; the V = 4 witness
(2,5,2,0) of W43 is SAT. The 7 LP-feasible classes at levels 20/9..32/9 are (0,5,4,0); (1,6,2,0); (2,6,1,0);
(0,8,0,1); (1,5,3,0); (3,5,1,0); σ=1 (1,0,8,0); the other profiles at those levels are LP-infeasible (W43 agg_q8).
V = 20/9 can only come from (0,5,4,0), which has only HiGHS behind it.

So **V\*(8) ≥ 2 (solid)**, V\*(8) ≤ 4 (W43 witness), and V\*(8) = 2 iff the class (0,6,3,0)/(0,0,6,3) is SAT
(granting the HiGHS exclusion of (0,3,6,0)). Hardness is concentrated at the window centre (s = 19..22): the edge
classes close in seconds, the centre classes take 45–170 s per Frobenius cube or more.

Comparison with q = 7: there the ladder breaks at V = 2 by the profiles (1,6,1,0) and (0,1,6,1) ("U2 with one 2
split into 1 + 3"). The same perturbation at q = 8, (1,7,1,0), is impossible. If (0,6,3,0) is also UNSAT, V\*(8) > 2
and q = 8 is strictly "more rigid" than q = 7.

### 3.3 q = 11 and q = 13

- q = 11: (1,10,1,0) unknown at 120 s (whole instance, new encoding). 14 Lemma-P classes among the 28 LP-feasible
  profiles with V ≤ 3; none decided. Rough cost: the q = 8 centre classes needed 300+ s per class with Frobenius
  (factor 3) and x0 cubes; at q = 11 there is no Frobenius and C(12,5)-sized clause sets; W38's U3 at q = 11 is
  unknown at 300 s. Deciding q = 11 needs hours per class (heuristic extrapolation).
- U2 polynomial family (`u2_poly.py`, f ∈ {0, x², x³} after the normalisation (x,y) ↦ (x+b, cy+dx+e), deg g ≤ 3,
  all pairs I of directions): 0 sets at q = 5, 7, 8, 11, 16; 24 at q = 9. So at q = 11 the natural algebraic
  witnesses for V = 0 do not exist (data, degree ≤ 3 only). The family finds 0 sets at q = 5 too, where U2 is SAT,
  so it is narrow and this is weak data.
- q = 13: no (1..4)-set at all (c(PG(2,13)) = 5), so V\*(13) = +∞ (empty-minimum convention); cube-and-conquer has
  nothing to decide.

### 3.4 Controls

U2 is SAT at q = 3, 4, 5, 9 (|S| = 8, 10, 12, 20; models re-checked), so V\*(q) = 0 there (q = 3 is a trivial case
since C = 4 ≥ q + 1).

## 4. Does V\* > 0 correlate with arithmetic? (heuristic)

| q | 3 | 4 | 5 | 7 | 8 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|---|
| q mod 3 | 0 | 1 | 2 | 1 | 2 | 0 | 2 | 1 |
| prime? | p | pp | p | p | pp | pp | p | p |
| V\*(q) | 0 | 0 | 0 | 2 | ≥ 2 (≤ 4) | 0 | ? (≤ 57/4) | ∞ |

- q mod 3: both residues 1 and 2 contain a zero and a positive value. The only residue-0 data (3, 9) are 0, but q = 3
  is trivial, and the q = 9 witness comes from x ↦ x³ being additive in characteristic 3; W34-c1 found that family
  gives nothing at q = 27 (one family only, not a SAT verdict), and the counting models of W43/W45-f3 do not see
  q mod 3. The data refute "V\* > 0 ⇔ q ≢ 0 (mod 3)" (q = 4, 5 give 0) but **not** the one-way "q ≡ 0 (mod 3) ⇒
  V\* = 0", which stays open. **No correlation visible in 7 data points (heuristic).**
- Prime vs prime power: 5 (0) vs 7 (2); 4, 9 (0) vs 8 (≥ 2); 3 composite against 3 primes. The data refute only
  "V\* > 0 ⇔ q prime". **No correlation visible (heuristic).**
- What the data fit: "V\* = 0 for q ≤ 5 (small planes, the window is wide relative to q) and for q = 9 (an explicit
  char-3 construction); V\* > 0 for q = 7, 8; V\* = ∞ at q = 13". That is a size effect plus one structured
  exception, i.e. the same "small q are special, primes look random" picture as W30–W43.
- Nothing in the q = 8 certificates uses that q is a power of 2 beyond the Frobenius cube reduction (a pure
  speed-up).

## 5. Interpretation for Erdős #1159

- The ladder data are now certified at q = 7 and up to V < 2 (plus most of V = 2) at q = 8. They confirm W43's
  conclusion: a statement "some point has pencil variance ≤ v" is false for v = 2 at q = 7 and for v = 4 at q = 8,
  and true-but-vacuous at q = 13; it cannot reach general (1..4)-sets (witness minima 39/8, 4, 57/4 at q = 7, 8, 11).
- Lemma P shows that the ladder at a point has only about half the apparent degrees of freedom; it does not create
  any obstruction.
- V\* shows no visible dependence on q mod 3 or on primality in 7 data points (heuristic); "char 3 ⇒ V\* = 0" is
  open. A NO proof must act at the window centre (where all hard
  instances live: s ≈ 2q+2..2q+6 at q = 8), but nothing here produces an intermediate-scale lemma.

ROUTE TO PROOF: no — the certified thresholds (V\*(7) = 2, V\*(8) ≥ 2) are finite-q facts about a restricted
shape, the profile ladder is already broken at bounded V for q = 7, 8, and V\* > 0 does not track any arithmetic
property of q.

## 6. Labels

- **Solid:** Lemma P; Lemma F; V\*(7) = 2 (all 24 exclusions certified: 21 DRAT (W43) + 3 new LRAT (here); the
  window argument via Lemma P is a redundant second proof for two of them); V\*(8) ≥ 2 (W38 DRAT + 15 LRAT cubes + Lemma P/window); q = 8
  (1,7,1,0), (3,6,0,0), (6,3,0,0) classes UNSAT (LRAT); U2 SAT at q = 3, 4, 5, 9.
- **Data:** (0,3,6,0) at q = 8 excluded only by HiGHS; the open (0,6,3,0) class; partial V > 2 runs; q = 11 probe;
  polynomial-family counts.
- **Heuristic:** the arithmetic discussion (§4); cost extrapolation to q = 11.
- **Refuted (at this data size):** only the equivalences V\* > 0 ⇔ q ≢ 0 (mod 3) and V\* > 0 ⇔ q prime. Otherwise:
  no correlation visible in 7 data points (heuristic).
- **Open:** (0,6,3,0) at q = 8 (decides V\*(8) = 2 vs > 2; review probe UNKNOWN at 240 s / 200 s); all q = 11
  levels; U3 at q = 16, 17; "characteristic 3 ⇒ V\* = 0" (q = 27 undecided).

## 7. Files

- `scripts/enc2.py` (direct-subset encoding, cubes, `frob_reduce`), `scripts/cnc.py` (cube-and-conquer, LRAT
  checking, sha256 bookkeeping), `scripts/solve_one.py` (W43 encoding + LRAT/kissat, used for the kissat probe),
  `scripts/pairing.py` (Lemma P table), `scripts/u2_poly.py` (polynomial U2 family), `scripts/run_all.sh`
  (regeneration). Copied from W43: `plane.py`, `profiles.py`, `ladder_cnf.py`, `check.py`.
- `out/*.cnc.jsonl`: per-cube CNF sha256, solve/check time, LRAT proof sha256 and size, aggregate sha256 per class.
  `out/q8_lp_V2_certify.jsonl` and `out/q7_lp_only_certify.jsonl` keep only summary lines. `out/pairing_q{7,8,11}.txt`,
  `out/u2_small_q.txt`, `out/u2_poly.txt`, `out/q8_s1_a0-0-6-3.kissat.txt`.
- Proof bytes are not reproduced in the repository; CaDiCaL is deterministic for a fixed binary and CNF. Re-tested by
  the reviewer on (3,6,0,0) cubes 0–1 and (6,3,0,0): CNF, proof and aggregate hashes reproduce bit-for-bit.
- Reproducibility caveat (review R4): the recorded (0,8,1,0) run had no `frob` (x0 cubes 0 and 1, one per Frobenius
  orbit); `run_all.sh` uses `x0 frob`, which emits the same cubes with sorted literals, so its cube-CNF hashes are
  01558562… and 777a4edf… instead of the recorded ebd190d7… and 44432371… (noted in `run_all.sh`). The q = 7 and
  q = 8 LP-only certification files keep only summary lines (aggregate sha256), not per-cube hashes.

## TRIED_LOG entry draft

### W45-vstar-arithmetic — Certified V\*(q) (LRAT cube-and-conquer) at q = 7, 8; q = 11 probe; does V\* > 0 track q mod 3 / primality?
- **Wave / dir:** wave 45, `2026-12-13_wave45_vstar_arithmetic/`
- **Direction:** NO (lower bound), restricted shape; sequel to W43-pencil-variance-ladder (executes its untried
  "fix V\*(8) with certificates; q = 11, 13").
- **Method & exact parameters:**
  - Lemma P: S ↦ S ∪ {O} pairs (σ = 0, (a1,a2,a3,0)) with (σ = 1, (0,a1,a2,a3)), V preserved; so U2 ≡ U3, and
    partners outside the moment window exclude profiles.
  - Second, direct-subset CNF (5-subset clauses, one-hot pencil loads, totalizers), W43 symmetry breaking, cubes =
    load placements on x = c (c ≠ 0,1) × optional points of S on x = 0, Frobenius orbit reduction (Lemma F).
  - CaDiCaL 3.1 `--lrat`, lrat-check per cube; proofs (up to 335 MB) kept outside the repo, sha256 recorded.
  - About 47 CPU-min, one core, nice 19.
- **Outcome:** reviewed (review.md): GO as certified data, NO-GO as a route; R1–R7 applied.
  - q = 7: V\*(7) = 2 fully certified: 21 W43 DRAT profiles + the three HiGHS-only exclusions of W43 now LRAT-UNSAT
    = 24.
  - q = 8: V\*(8) ≥ 2 certified (U2 via W38 U3 + Lemma P; both V = 8/9 and both V = 14/9 classes LRAT; two 14/9
    profiles by window). V = 2: (1,7,1,0) (the q = 7 break profile), (3,6,0,0), (6,3,0,0) classes LRAT-UNSAT;
    (0,3,6,0) HiGHS-only; (0,6,3,0) ↔ (0,0,6,3) (s = 21/22) OPEN at 2 × 170 s (review: UNKNOWN at 240 s). So
    V\*(8) ∈ {2, 20/9, 26/9, 32/9, 4}, = 2 iff (0,6,3,0) is realisable (granting HiGHS for (0,3,6,0)).
  - q = 11: (1,10,1,0) unknown at 120 s; 14 Lemma-P classes undecided. Polynomial pair family (deg ≤ 3) gives no U2
    at q = 5, 7, 8, 11, 16 (24 at q = 9); it misses the known q = 5 sets, so it is narrow. q = 13: vacuous (c = 5;
    V\* = ∞ by convention).
  - V\*: q = 3, 4, 5 → 0; 7 → 2; 8 → ≥ 2; 9 → 0; 13 → ∞. No correlation visible with q mod 3 or prime vs prime power
    in 7 data points (heuristic); only the equivalences are refuted; "char 3 ⇒ V\* = 0" open. Nothing uses primality.
    ROUTE TO PROOF: no.
- **Why it stopped:** the threshold is a finite-q property of a restricted shape already broken at bounded V;
  centre-of-window classes at q = 8 cost minutes per cube and q = 11 is out of budget; no arithmetic signal.
- **Untried variants:**
  - Decide (0,6,3,0)/(0,0,6,3) at q = 8 (x0 + x1 cubes, ~30 Frobenius cubes) → V\*(8) exactly; LRAT for (0,3,6,0).
  - Finish q = 8 levels 20/9..32/9 (7 LP-feasible classes: (0,5,4,0), (1,6,2,0), (2,6,1,0), (0,8,0,1), (1,5,3,0),
    (3,5,1,0), σ=1 (1,0,8,0)) to get the full q = 8 ladder.
  - Test "characteristic 3 ⇒ V\* = 0" at q = 27.
  - q = 11 U2 ≡ U3 by cube-and-conquer on x0/x1 points (hours per class).
  - Lemma P applied to W38/W34-c1 shape tables (dedupe their instance lists).
  - q = 16 (Frobenius of order 4 reduces cubes by ~4) as a second char-2 data point; q = 25, 27 as char-5/3 checks.
