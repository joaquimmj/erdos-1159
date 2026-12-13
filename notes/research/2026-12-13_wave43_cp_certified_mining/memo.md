# Wave 43 — Certified cutting-planes refutations (VeriPB) and mining of the derived cuts; exact CG-rank lower bounds

Status: research memo, reviewed (review.md); GO as solid data/negative memo, NO-GO as a route: VeriPB-certified C = 3 refutations at q = 5..9 are local case analyses that never use the moment rows; Theorem 3 gives P^(K) ≠ ∅, a rank bound only under infeasibility; the C = 4 survivors cover only 36–65% of the second-moment interval.

Review corrections applied (review.md R1–R5): the C = 4 survivors do not contain the second-moment interval (they cover its centre and upper part, 36–65% of its length); Theorem 3 gives CG rank ≥ K+1 only when P has no integer point (C = 3: q ≥ 5; C ≥ 4: conditional on the open infeasibility); the "moment rows never in a core" claim now rests on the direct ancestry check and the reviewer's re-verification with the preamble removed; the q mod 3 comparison is heuristic and confounded; hygiene fixes (3C−3, q ≥ 8, VeriPB warning, div_rhs_before_max, ES03 / Pokutta–Stauffer).

Direction: NO (proof-system shape) plus data. Executes two untried variants of W39-cuttingplanes: "certified refutation at q = 7, 8, C = 3; mine the derived cuts for divisions by 3 or q-dependent periods" and "exact-rational rank-1 separation at q = 5, 7 (C = 3)".

Labels: **solid** (proof, or an exact computation checked by an independent verifier), **numerical** (solver output without a certificate, or a sampled statistic), **heuristic**, **refuted**.

Compute: about 28 CPU-minutes, nice 19, one core. This covers building the proof checker (4 min), all solver and checker runs (about 9 min), proof mining (about 4 min), and a 10-min runaway loop in a first version of `exact_rank.py`, which was killed and fixed.

## 0. Summary

1. **Proof logging works.** The W39 RoundingSat build (commit d4edbf7) needed no code change. Its logger requires the full OPB header `* #variable= N #constraint= M #equal= 0 intsize= 8`, and W39's `mkopb.py` wrote only `#variable= #constraint=`. With `--proof-log` set, RoundingSat then stops with "Invalid opb header." and leaves an empty log. The checker is VeriPB 3.0.2 (Rust; gitlab MIAOresearch/software/VeriPB, commit 618134f), built from source.
2. **Certified refutations (solid).** VeriPB returns `s VERIFIED UNSATISFIABLE` for "no (1..3)-set in PG(2,q)" at q = 5, 7, 8, 9. These rest on symmetry-breaking units justified by Lemma 1 (§1.3). With a fixed frame (4 points) the conflict counts are q = 5: 163, q = 7: 5,366, q = 8: 44,724, q = 9: 447,861. q = 11 is still UNKNOWN after 2.77·10⁶ conflicts (300 s). The x₀ = 1 instance of W39 at q = 7 is also certified (970,144 conflicts, 153 MB proof, checked in 8.3 s).
3. **Mining (solid as counts; interpretation heuristic).**
   - *Divisions by 3 occur*: 2 of 5 effective divisions at q = 5, and 14–20% of the tens of thousands of effective divisions at q = 7, 8, 9. They are not arithmetic of q. They are RoundingSat's generic "divide by the propagating coefficient" steps, applied to local constraints: right-hand side before division at most 55 / 229 / 414 for the sb4 proofs at q = 7, 8, 9 (JSON field `div_rhs_before_max`), and no core constraint involves all N points.
   - *No q-dependent period appears*: divisions by q, by q+1 and by multiples of 3 follow the same smooth decreasing divisor histogram as their neighbours. For the share of divisions by 3 there is no evidence of dependence on q mod 3, but this is heuristic and weak: 3 data points, one proof per residue class, confounded with proof size (review R4).
   - The aggregated moment rows (k ≥ q+1, k ≤ Cq, stars) are offered to the solver but **never occur in any refutation core**: direct ancestry check (`preamble_rows_in_core = []` in `out/mine_*.json`), and the reviewer re-verified the proofs with every preamble row replaced by the trivial `p 1` (still VERIFIED UNSATISFIABLE at q = 5 sb0, 7 sb4, 8 sb4). About half of the sampled core constraints are not implied by the LP relaxation (genuine rounding). Rounding depths are in the hundreds to thousands.
4. **Exact Chvátal-closure non-emptiness (solid, any projective plane of order q).** A protection lemma (§4) shows that the uniform point (1/r)·**1** survives K Chvátal–Gomory rounds whenever q+1+K(r−1) ≤ Cr and q+1−K(r−1) ≥ r. This proves P^(K) ≠ ∅; it gives CG rank ≥ K+1 only when P has no integer point (review R2). Consequences:
   - P^(1) ≠ ∅ for every q and every C ≥ 3. For C = 3 the hypothesis P_I = ∅ holds exactly when q ≥ 5, so the CG rank is ≥ 2 for C = 3 at every q ≥ 5 (at q = 4 a (1..3)-set exists). This turns the W39 numerical claim at q = 5, 7 into a theorem.
   - For C = 4 the survivors of the first closure include (1/r)·**1** for every integer r ∈ [q/3, (q+2)/2], i.e. k = N/r from about 2q−2 to about 3q+3. This contains the centre 2q+5/2 and the upper part of the second-moment interval (36–65% of its length for q = 5..1009); its lower end 2q+5/2−√(6q+9/4) < 2q−2 is not covered (review R1).
   - P^(⌊(C−1)/2⌋) ≠ ∅ for all large q; hence rank ≥ ⌈C/2⌉ if P_I = ∅. For C ≥ 4 this is conditional on the open infeasibility and vacuous where (1..C)-sets exist (e.g. C = 4 at q = 9, 11). Larger values at small q (table in §4).

ROUTE TO PROOF: no (see §4).

## 1. Setup

### 1.1 Encoding and certificate format

* Base formula `qQ_C3_sbS.base.opb`: variables x_P, P ∈ PG(2,q). For each line it has the two rows s_L ≥ 1 and −s_L ≥ −C, followed by the symmetry-breaking units x_P ≥ 1 (§1.3). VeriPB checks against this formula.
* Solver formula `.solver.opb`: the same rows, then the aggregated rows k ≥ q+1, −k ≥ −Cq and the stars −q·x_P − k ≥ −C(q+1).
* `wrap_proof.py` replaces RoundingSat's `f M` line by `f M_base` and re-derives the aggregated rows in a preamble, with exactly the IDs RoundingSat expects:
  - k ≥ q+1: the sum of all lower rows, divided by q+1. This gives ⌈N/(q+1)⌉ = q+1.
  - −k ≥ −Cq: the sum of all upper rows, divided by q+1.
  - the stars: sums of the upper rows through P.

  So each certificate depends only on the line axioms and the units.
* Pipeline: `run_one.sh q C sb timelimit workdir roundingsat veripb`.

### 1.2 Tools

* RoundingSat 2, commit d4edbf7 (the W39 build, unchanged), default options.
* VeriPB 3.0.2, commit 618134f. It reads RoundingSat's format 2.0 proofs ("Switched to proof version 2.0").

### 1.3 Symmetry breaking (solid)

**Lemma 1.** Let S be a (1..C)-set in PG(2,q), i.e. S blocks every line and meets each line in at most C ≤ q points.
* (a) S contains three non-collinear points.
* (b) If |S| > 3C − 3, then S contains a frame: 4 points, no 3 collinear.

Since PGL(3,q) is transitive on ordered non-collinear triples and sharply transitive on ordered frames, one may assume x = 1 on any fixed triangle (sb = 3) or on any fixed frame (sb = 4).

*Proof.*
* (a) Suppose S ⊆ L for a line L. S ≠ L because |S ∩ L| ≤ C < q+1. Take R ∈ L∖S. Each of the q other lines through R meets L only in R, so it misses S. This contradicts blocking.
* (b) Let A, B, C' ∈ S be non-collinear, by (a). If S ⊆ AB ∪ BC' ∪ C'A, then |S| ≤ 3C − 3, because each side carries at most C points of S and the 3 vertices are each counted twice. Otherwise some D ∈ S lies on none of the sides, and A, B, C', D is a frame. ∎

For C = 3 we have 3C − 3 = 6. A blocking set containing no line has at least q+2 points (an easy, classical fact; Bruen gives q+√q+1). So |S| ≥ 7 > 6 for q ≥ 5, and the frame units are valid at q = 5, 7, 8, 9. For C = 4 and q ≥ 8 the bound q+2 > 9 = 3C−3 also holds.

So "VeriPB verifies base formula with frame units UNSAT" plus Lemma 1 gives "c(PG(2,q)) > 3". That is the logical status of every certificate below. The x₀ = 1 instance (sb = 1) needs only point-transitivity.

## 2. Certified refutations (solid: VeriPB `s VERIFIED UNSATISFIABLE`)

| q | N | sb | RoundingSat result | conflicts | RS CPU s | proof size | VeriPB wall s |
|---|---|---|---|---|---|---|---|
| 5 | 31 | 0 (none) | UNSAT | 25,062 | 0.71 | 2.1 MB | 0.10 |
| 5 | 31 | 1 (x₀) | UNSAT | 7,391 | 0.18 | 0.67 MB | 0.04 |
| 5 | 31 | 3 (triangle) | UNSAT | 549 | 0.01 | 62 kB | 0.01 |
| 5 | 31 | 4 (frame) | UNSAT | 163 | 0.004 | 27 kB | 0.008 |
| 7 | 57 | 1 (x₀) | UNSAT | 970,144 | 94.8 | 153 MB | 8.3 |
| 7 | 57 | 3 | UNSAT | 29,284 | 1.01 | 4.9 MB | 0.20 |
| 7 | 57 | 4 | UNSAT | 5,366 | 0.18 | 0.98 MB | 0.05 |
| 8 | 73 | 3 | UNSAT | 318,951 | 19.3 | 63 MB | 2.4 |
| 8 | 73 | 4 | UNSAT | 44,724 | 1.9 | 9.5 MB | 0.32 |
| 9 | 91 | 4 | UNSAT | 447,861 | 29.3 | 107 MB | 4.1 |
| 11 | 133 | 4 | UNKNOWN (300 s) | > 2,766,430 | 289 | — | — |

VeriPB prints an "unchecked deletion" warning at q = 9; this is harmless for an UNSAT conclusion (review R5). The sb = 0 certificate at q = 5 is fully unconditional: it uses no symmetry argument. The q = 5 frame certificate is stored in `out/cert_q5/` (formula and proof). Larger proofs are regenerated by `run_one.sh`, about 1 minute each except q = 9 and q = 7 sb = 1. SHA-256 hashes of all verified proofs are in `out/proof_sha256.txt`, and solver summaries are in `out/rs_logs/`.

Observations:
* **Numerical:** a fixed frame cuts the search by a factor of about 150–180 at q = 7 relative to x₀ = 1. Conflicts still grow by a factor of 8–33 per step in q: 163 → 5,366 → 44,724 → 447,861 → (> 2.8·10⁶).
* C = 3 has a two-line moment refutation. It is not available to CP as a single linear step, because it is quadratic. So CP search is still the bottleneck, and C = 4 at q = 13 (or 17) is out of reach for this pipeline. The heuristic extrapolation from the q = 11 failure agrees with W39.

## 3. Mining the certified proofs

`mine.py` does the following for each proof:
* rebuilds the dependency DAG (pol references and rup hints) and extracts the *core*, i.e. the ancestors of the final contradiction;
* re-evaluates every core constraint exactly in VeriPB normal form, as an independent recomputation; the final constraint is checked to be contradictory;
* logs every division (divisor, and the constraint before it), every saturation that changes something, and a *rounding depth*. Rounding depth = max over inputs, +1 for each effective division or saturation; for rup steps it is the max over hints, +1 unless the step is a nonnegative sum of unit hints.

`lpcheck.py` tests 400 random core constraints per proof for implication by the LP relaxation of the base formula (scipy/HiGHS, floating point).

| proof | core size | effective divisions | share ÷2 | share ÷3 | share ÷(3m) | ÷q / ÷(q+1) | max divisor | effective saturations | max depth | max support / N | max rhs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| q5 sb4 | 449 | 5 | 0.60 | 0.40 | 0.40 | 0 / 0 | 3 | 323 | 81 | 13/31 | 18 |
| q5 sb3 | 895 | 59 | 0.75 | 0.22 | 0.22 | 1 / 0 | 7 | 1,231 | 131 | 17/31 | — |
| q7 sb4 | 10,321 | 1,053 | 0.58 | 0.20 | 0.24 | 12 / 12 | 48 | 8,297 | 499 | 38/57 | 204 |
| q7 sb3 | 36,050 | 4,988 | 0.58 | 0.18 | 0.22 | 81 / 98 | 65 | 39,946 | 1,058 | 39/57 | — |
| q7 sb1 | 740,207 | 214,454 | 0.67 | 0.14 | 0.18 | 3,060 / 2,484 | 229 | 1,150,726 | 4,603 | 42/57 | 730 |
| q8 sb4 | 60,359 | 6,334 | 0.52 | 0.19 | 0.25 | 102 / 64 | 188 | 43,944 | 657 | 50/73 | 764 |
| q8 sb3 | 294,694 | 51,849 | 0.60 | 0.155 | 0.20 | 732 / 490 | 364 | 299,896 | 2,241 | 52/73 | — |
| q9 sb4 | 430,447 | 49,736 | 0.54 | 0.17 | 0.235 | 649 / 490 | 282 | 342,955 | 2,297 | 63/91 | 3,422 |

LP check (400 sampled core constraints each; numerical): the number not implied by the LP relaxation is 193 (q = 5), 197 (q = 7), 167 (q = 8) and 159 (q = 9). Every sampled constraint of depth 0 is LP-implied, and most constraints of depth ≥ 2 are not (e.g. q = 9: 132 of 154 sampled constraints of depth ≥ 2 are not implied). The largest LP gap is 6–10.

Findings:
1. **Divisions by 3 appear, but carry no arithmetic of q** (solid as counts; interpretation heuristic). Divisions by 3 occur in every proof. They are part of a smooth divisor distribution (÷2 > ÷3 > ÷4 > …), and every inspected one has the shape "local constraint with rhs 1–9, divided by the coefficient of the propagating literal" (examples in `out/mine_*.json`, key `div_examples`).
   - The share of divisions by 3 goes 0.20 → 0.19 → 0.17 for q = 7, 8, 9 (q ≡ 1, 2, 0 mod 3). It is monotone in proof size. There is no evidence of dependence on q mod 3, but with one proof per residue class the comparison is confounded with proof size (heuristic, weak; review R4).
   - Divisions by q and by q+1 are not over-represented. For example, at q = 8 sb4 the counts for divisors 7, 8, 9 are 138, 102, 64.
2. **No global constraint is used.** Direct ancestry check: the DAG ancestors of the final contradiction contain no preamble ID (`preamble_rows_in_core = []` in `out/mine_*.json`), so the aggregated rows k ≥ q+1, k ≤ Cq and the stars are never in a core. (The earlier argument "no core constraint contains all N points, therefore …" was a non sequitur, since cancellations can shrink support; review R3.) The reviewer independently confirmed this: with every preamble row replaced by the trivial `p 1`, VeriPB still returns VERIFIED UNSATISFIABLE at q = 5 sb0, q = 7 sb4 and q = 8 sb4. In every certified proof the solver refutes the instance without the moment rows that W39 offered it. Separate observation: the maximal support of core constraints is 13/31, 38/57, 50/73 and 63/91. Constraints with equal coefficients and support ≥ 6 are almost all clauses (rhs 1), e.g. 4,415 of the 10,321 core constraints at q = 7 sb4.
3. **Depth.** The rounding depth of the proofs (81 to 4,603) is a by-product of CDCL learning order. Even under the rup convention it is useless as an upper bound on the CG rank. The conditional ≥ 2 (≥ ⌈C/2⌉ under P_I = ∅) lower bounds of §4 remain the only rank information.

Verdict on the lens question: **no division by 3 with arithmetic meaning and no q-dependent period appears** in the certified refutations at q = 5, 7, 8, 9. The refutations are local case analyses (clauses plus small PB constraints), stitched together by thousands of generic roundings. This is the "search-dominated" behaviour that W39 saw, now on certified proofs. Caveat: these are C = 3 instances, which the moments already refute. Prop. D′ (W39) needs mod-3 arithmetic only for C = 4, where no proof was obtained.

## 4. Exact CG-rank lower bounds (solid as P^(K) ≠ ∅; a rank bound only when P_I = ∅)

P = P(q,C) = {x ∈ [0,1]^N : 1 ≤ s_L ≤ C for every line L}, in any projective plane of order q. P^(j) is the j-th Chvátal closure. We use the standard criterion: for a rational polytope Q, y ∈ Q^(1) iff c·y ≤ ⌊max_Q c·x⌋ for every c ∈ Z^N. Equivalently, for every integral c there is x ∈ Q with c·x ≥ ⌈c·y⌉.

**Definitions.** Fix an integer r ≥ 2. A point is of *type (a,b)* if x_j = 1 on a set A, x_j = 0 on a set T, and x_j = 1/r elsewhere, where A ∩ T = ∅, |A| ≤ a and |T| ≤ b(r−1). Let S_k be the set of points of type (a,b) with a + b ≤ k.

**Lemma 2 (protection step).** If Q is convex and S_{k+1} ⊆ Q, then S_k ⊆ Q^(1).

*Proof.* Let x⁰ ∈ S_k be of type (a,b) with a + b ≤ k, and let c ∈ Z^N. Since x⁰ ∈ (1/r)Z^N, θ := ⌈c·x⁰⌉ − c·x⁰ ∈ {0, 1/r, …, (r−1)/r}. If θ = 0, take x = x⁰ ∈ S_{k+1}. Otherwise:
* (i) Some j ∉ A has c_j > 0. Set x_j := 1. The gain is c_j(1 − x⁰_j) ≥ (r−1)/r ≥ θ, and the new point has type (a+1, b).
* (ii) Otherwise, some j ∈ A has c_j < 0. Set x_j := 1/r. The gain is |c_j|(r−1)/r ≥ θ, and the type is (a−1, b).
* (iii) Otherwise c ≥ 0 on A and c ≤ 0 off A. Let R be the set of coordinates equal to 1/r, and s = Σ_R |c_j|. Then c·x⁰ ∈ Z − s/r, so rθ = s mod r ≤ min(s, r−1). Choose T′ ⊆ R ∩ supp(c) with |T′| ≤ r−1 and |c|(T′) ≥ min(s, r−1), and set x := 0 on T′. The gain is |c|(T′)/r ≥ θ, and the type is (a, b+1).

In all cases x ∈ S_{k+1} ⊆ Q and c·x ≥ ⌈c·x⁰⌉. ∎

**Theorem 3.** Suppose an integer r ≥ 2 and K ≥ 0 satisfy

  (I_K) q + 1 + K(r−1) ≤ C·r   and   (II_K) q + 1 − K(r−1) ≥ r.

Then (1/r)·**1** ∈ P^(K). So if P has no integer point, its CG rank is ≥ K+1. This holds in every projective plane of order q: only the line size q+1 is used.

*Proof.* (I_K) bounds the largest line sum of a point of S_K: K points of A on one line give (q+1)/r + K(r−1)/r ≤ C. (II_K) bounds the smallest: K(r−1) points of T on one line give (q+1−K(r−1))/r ≥ 1. Hence S_K ⊆ P = P^(0). Applying Lemma 2 K times gives S_0 = {(1/r)·**1**} ⊆ P^(K). ∎

**Corollaries.**
* (a) K = 1: the two conditions read q/(C−1) ≤ r ≤ (q+2)/2. For every C ≥ 3 and every q ≥ 2, r = max(2, ⌈q/(C−1)⌉) works. Hence **P^(1) ≠ ∅**, and since P_I = ∅ for C = 3 exactly when q ≥ 5 (second moment: discriminant −3q²+12q+4 < 0 iff q ≥ 5), **the CG rank is ≥ 2 for C = 3 at q = 5 (r = 3, k = 31/3) and q = 7 (r = 4, k = 57/4)**, and at every q ≥ 5. For C ≥ 4 the rank statement is conditional on P_I = ∅. This replaces the W39 floating-point MIP evidence (midpoints 21/62 and 29/114) by an exact proof. Those two specific points remain numerical; the theorem uses different uniform points.
* (b) C = 4, K = 1: every integer r ∈ [q/3, (q+2)/2] works, so (1/r)·**1** ∈ P^(1) for k = N/r ranging from about 2q to about 3q+3:

  | q | 13 | 27 | 101 |
  |---|---|---|---|
  | k range | [26.1, 36.6] | [54.1, 84.1] | [202.0, 303.0] |

  Review correction (R1): this does **not** contain the second-moment interval 2q + 5/2 ± √(6q + 9/4). The survivors are k ∈ [N/⌊(q+2)/2⌋, N/⌈q/3⌉] ≈ [2q−2+6/(q+2), 3q+3]. They contain the centre 2q+5/2 and the upper part of the interval (36–65% of its length for q = 5..1009); the lower end 2q+5/2−√(6q+9/4) < 2q−2 is not covered by Theorem 3 (e.g. q = 13: [26.1, 36.6] against [19.5, 37.5]; q = 101: [202.0, 303.0] against [179.8, 229.2]). Together with Lemma U (W39, convexity plus invariance), rank-1 cuts therefore remove nothing at the uniform points of the window centre. Only rank ≥ 2 reasoning can act there.
* (c) For large q the best K is ⌊(C−1)/2⌋. (I) and (II) give q/(C−K) ≲ r ≲ q/(K+1), which needs C − K ≥ K+1. So **P^(⌊(C−1)/2⌋) ≠ ∅ for large q; hence rank ≥ ⌈C/2⌉ if P_I = ∅**. Exact table of the best K (`out/exact_rank.txt`; P^(K) ≠ ∅, so rank ≥ K+1 only when P has no integer point; for C ≥ 4 this is conditional on the open infeasibility, and vacuous where (1..C)-sets exist, e.g. C = 4 at q = 9, 11):

  | C \ q | 5 | 7 | 8 | 9 | 11 | 13 | 17 | 27 | 49 | 101 | 307 | 1009 | 10007 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | 3 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
  | 4 | 2 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
  | 5 | 4 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
  | 6 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
  | 7 | 4 | 6 | 5 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
  | 8 | 4 | 6 | 7 | 6 | 4 | 5 | 4 | 4 | 3 | 3 | 3 | 3 | 3 |

* (d) Exact sanity tests in rational arithmetic (`exact_rank.py`) on the real planes PG(2,q), q = 5, 7, 9, 13, 27, and on (q,C,K) = (7,5,2), (9,5,2): S_K ⊆ P was checked on worst cases and random points. The one-step construction of Lemma 2 was run on 30–200 random (point, objective) pairs per case, covering all four branches, with 0 failures. These tests check the code paths; the proofs above do not depend on them.

Status and novelty:
* Lemma 2 is the standard "protection" technique for lower bounds on Chvátal rank, in the spirit of Chvátal–Cook–Hartmann (1989), refined by Eisenbrand–Schulz (2003) and Pokutta–Stauffer (optimization-online 2010/09/2748; "Lower bounds for Chvátal-Gomory style operators", 2011/09/3151). This application to the (1..C)-set polytope was not found in the repo or the literature read.
* The bound is weak in an informative way. It is linear in C and independent of q, and the integer hull is empty for C = 3 at every q ≥ 5. So Theorem 3 does not separate the infeasible from the feasible cases. Like every symmetric/LP-type argument (W19, W35, W39), it sees only line sizes.

## 5. Assessment

* **Solid:**
  - The W39 logging failure is diagnosed (OPB header) and fixed.
  - VeriPB-certified CP refutations of C = 3 at q = 5 (also unconditional), 7, 8, 9, conditional only on Lemma 1, which is proved.
  - Exact re-evaluation of every core constraint.
  - Lemma 2 and Theorem 3 as P^(K) ≠ ∅ statements: CG rank ≥ 2 for C = 3 at every q ≥ 5 (where P_I = ∅); for C ≥ 4, rank ≥ ⌈C/2⌉ for large q only if P_I = ∅ (open); the uniform points of the C = 4 window centre and upper part (36–65% of the second-moment interval) survive the first closure.
* **Numerical / heuristic:**
  - Divisor statistics (generic, no period).
  - LP-implication shares (sampled, floating point).
  - Conflict growth (single runs).
  - Extrapolation that C = 4 at q = 13/17 is out of reach.
* **Refuted (by the review):** "the C = 4 survivors contain the second-moment interval" (they cover 36–65% of it). The W39 claim "CG rank ≥ 2 at q = 5, 7 (numerical)" is upgraded to solid.
* **Not obtained:**
  - Any C = 4 certificate.
  - An upper bound on the CG rank better than the generic one: the integer hull is empty, so the rank is ≤ N (Bockmayr–Eisenbrand–Hartmann–Schulz).
  - The exact rank at q = 5, C = 3, which lies in [2, 31].

ROUTE TO PROOF: no — the certified CP refutations are local case analyses whose divisions (including about 15–20% by 3) are generic coefficient normalisations, with no q-dependent period and no use of global counting rows. The exact rank theory gives only P^(K) ≠ ∅ (K up to ⌊(C−1)/2⌋) independently of q, which is a rank bound only under the open infeasibility hypothesis and does not cover the whole C = 4 moment interval, so cutting planes as measured here neither find nor point to the mod-3 arithmetic that Prop. D′ requires at C = 4.

## 6. Files

* `scripts/plane.py`: PG(2,q) builder, copied from W39.
* `scripts/mkinst.py`: base and solver OPB with the correct header; sb = 0/1/3/4.
* `scripts/wrap_proof.py`: re-derives the aggregated rows; turns the RoundingSat log into a VeriPB proof for the base formula.
* `scripts/run_one.sh`: generate, solve, wrap and verify.
* `scripts/mine.py`: core extraction, exact re-evaluation, division/saturation/depth statistics, sample dump.
* `scripts/lpcheck.py`: LP-implication test.
* `scripts/exact_rank.py`: Theorem 3 table and exact random tests.
* `out/mine_*.json`, `out/mine_*_sample.json`, `out/exact_rank.txt`, `out/rs_logs/`, `out/proof_sha256.txt`, `out/cert_q5/`: outputs.

Reproduce:
1. Build RoundingSat d4edbf7 (cmake, no SoPlex) and VeriPB (`cargo build --release`).
2. Run `scripts/run_one.sh 8 3 4 600 <workdir> <roundingsat> <veripb>`.
3. Run `python3 scripts/mine.py <workdir>/q8_C3_sb4.base.opb <workdir>/q8_C3_sb4.pbp 8 3 out.json`.

## TRIED_LOG entry draft

### W43-cp-certified-mining — Certified CP refutations (RoundingSat + VeriPB), mining of derived cuts, exact CG-rank lower bounds
- **Wave / dir:** wave 43, `2026-12-13_wave43_cp_certified_mining/` (memo.md; scripts/plane.py, mkinst.py, wrap_proof.py, run_one.sh, mine.py, lpcheck.py, exact_rank.py; out/)
- **Direction:** NO (proof-system shape) plus data. Executes the W39-cuttingplanes untried variants "certified refutation + mining" and "exact rank-1 separation".
- **Method & exact parameters:**
  - RoundingSat 2 (d4edbf7, unchanged). The empty W39 proof logs came from the OPB header: the logger needs `#equal= intsize=`.
  - VeriPB 3.0.2 (618134f) built from source.
  - Base formula = line rows plus symmetry-breaking units (none / x₀ / triangle / frame; Lemma 1: a (1..C)-set contains a triangle, and a frame if |S| > 3C−3). The aggregated moment rows are re-derived inside the proof (sums, one division by q+1).
  - C = 3 at q = 5, 7, 8, 9 (q = 11 timed out at 300 s).
  - Core extraction and exact re-evaluation; divisor/saturation/depth statistics; LP-implication on 400 sampled core constraints per proof.
  - Protection lemma for Chvátal closures, with exact-rational checks on PG(2,q), q = 5, 7, 9, 13, 27.
- **Outcome:**
  - SOLID: VERIFIED UNSATISFIABLE for (1..3)-sets at q = 5 (unconditional sb = 0, and with frame: 163 conflicts), q = 7 (frame 5,366; x₀ 970,144), q = 8 (frame 44,724), q = 9 (frame 447,861; 107 MB, checked in 4 s). q = 11 UNKNOWN after > 2.77·10⁶ conflicts.
  - SOLID (counts) / HEURISTIC (interpretation): divisions by 3 are present (14–20% of effective divisions; 2 of 5 at q = 5 frame) but generic. Divisors follow a smooth histogram up to 364. Divisions by q, q+1 and multiples of 3 are not over-represented; no evidence that the ÷3 share depends on q mod 3 (3 data points, confounded with proof size: heuristic, weak). Core constraints are local (max support 13/31, 38/57, 50/73, 63/91). The moment rows k ≥ q+1, k ≤ Cq and the stars never occur in a core (direct ancestry check; reviewer re-verified with all preamble rows replaced by `p 1`). About 40–50% of sampled core constraints are not LP-implied. Rounding depths are 81–4,603, so no useful rank upper bound.
  - SOLID: Theorem 3: (1/r)·1 ∈ P^(K) whenever q+1+K(r−1) ≤ Cr and q+1−K(r−1) ≥ r, in every plane of order q. This is a rank bound (rank ≥ K+1) only when P_I = ∅: CG rank ≥ 2 for C = 3 at every q ≥ 5 (upgrades W39's numerical q = 5, 7 claim); for C ≥ 4, rank ≥ ⌈C/2⌉ for large q only if P_I = ∅ (open; vacuous at C = 4, q = 9, 11). For C = 4 the points with k = N/r, r ∈ [q/3, (q+2)/2] (k ≈ 2q−2..3q+3) survive the first closure; they cover the centre and upper part of the second-moment interval, only 36–65% of its length (review R1: not the whole interval).
  - Novelty: protection technique standard (Chvátal–Cook–Hartmann 1989, Eisenbrand–Schulz 2003, Pokutta–Stauffer); the application and the certified data were not found in the repo or the literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the certified refutations are search artefacts (local case analysis plus generic roundings), with no q-arithmetic to mine. The C = 3 family is already moment-refuted, C = 4 at q ≥ 13 is out of reach (q = 11, C = 3 already times out), and the exact closure bounds are independent of q and give a rank bound only under the open infeasibility hypothesis.
- **Untried variants:**
  - VeriPB-certified C = 4 at q = 13 with frame units, using a stronger solver or a cube-and-conquer split over a classification of the frame-line loads.
  - Exact CG rank at q = 5, C = 3: is (1/3)·1 ∈ P^(2)? This needs an exact rank-2 separation or a sharper protection lemma.
  - Mining proofs on the k-type extended formulation (W39 variant), where a global row is available to the solver from the start.
