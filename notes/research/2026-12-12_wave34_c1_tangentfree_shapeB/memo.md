# W34-c1: the tangent-free branch (shape B) for C = 4: SAT calibration, exact bookkeeping, residue lemmas

Status: research memo, reviewed (review.md); no route to a proof — first certified p = 7 UNSAT for B0 and A, nothing
decided at p ≥ 11; the exact ε = 0 shape is SAT at the prime q = 5 (reviewer witness) as well as at q = 9; the
bookkeeping is the W33-synthesis identity plus standard mod-3 residues; the Rédei form is the W16 barrier. Required
review edits 1–7 applied (marked "corrected after review").

Direction: NO, C = 4. The branch: S is a (1..4)-set in PG(2,q), and some point R ∉ S lies on no tangent.

Contents: §1 the setting and its solid basics. §2 SAT (task a). §3 exact bookkeeping (task b). §4 what a proof
of the exact case would need (task c), and why I did not reach it. §5 corrections to the brief. §6 verdict.
§7 TRIED_LOG draft.

Labels: **solid** means proved here or machine-checked, **heuristic** means a plausible reading, **refuted** means shown false.
Novelty: "not found in the repo / literature read".

## 1. Setting

Coordinates: R = (0:1:0) and ℓ∞ = {z = 0}. The lines through R are the q columns x = c and ℓ∞. Write
A = S \ ℓ∞ for the affine part, I = S ∩ ℓ∞ for the slope points (m), k = |I|, and x_L for the load of a line L.

**Lemma 1 (solid, any q).** If R ∉ S lies on no tangent, then s = |S| ≥ 2q + 2, and
ε := Σ_{L∋R}(x_L − 2) = s − 2q − 2. Proof: the q + 1 lines through R partition S, and each has load ≥ 2. ∎

Consequence: a set of size 2q + 1 never has a tangent-free external point. This covers the char-3 two-graph set
{y = x³} ∪ {y = νx³} ∪ {O} (§5).

Shapes encoded (`scripts/gencnf.py`, C = 4, every other line has load in [1,4]):
- **B0** (exact shape): R ∉ S, every column has exactly 2 affine points, and the slope points are free
  (load of ℓ∞ in [1,4]). B0 therefore contains the exact case ε = 0 (k = 2) and also k ∈ {1,3,4}.
- **Ble2**: R ∉ S, every line through R has load ≥ 2, and ε ≤ 2. This contains ε ∈ {0,1,2} in every distribution
  over the columns and ℓ∞. The cardinality encoding uses a totalizer per line through R.
- **A** (synthesis attack 2): O = (0:1:0) ∈ S, ℓ∞ ∩ S = {O}, and every column has exactly 2 affine points, so
  |S| = 2q + 1.

Symmetry breaking (all three shapes): (0,0), (0,1), (1,0) ∈ S. This is valid because every column carries
≥ 2 affine points. Use y ↦ y + d, then y ↦ by, then the shear y ↦ y + mx, which fixes column 0 pointwise.
Cubes: `--cube v` fixes the second point of column 1 to (1, v).

## 2. SAT (task a): results

Setup: CaDiCaL 3.1.0 (built from source), 1 core, nice 19. Proofs: LRAT checked by lrat-check, and
DRAT re-runs checked by drat-trim. Each SAT witness is re-checked independently (`scripts/checkmodel.py`).
Full table: `out/runs.txt`.

| q | B0 | Ble2 | A |
|---|----|------|---|
| 5 | SAT. The first CaDiCaL model has k = 1 (ℓ∞ a tangent through R); **with k = 2: SAT, ε = 0 tangent-free, \|S\| = 12** (reviewer witness, below) | SAT: \|S\| = 14, loads through R 2,2,2,2,3,3 (ε = 2) | SAT |
| 7 | **UNSAT, LRAT + DRAT verified** (4.4 s) | unknown at 120 s | **UNSAT, LRAT + DRAT verified** (0.2 s) |
| 9 | **SAT**: \|S\| = 20, ε = 0, every line through R has load 2 | SAT: \|S\| = 22, ε = 2 | unknown at 120 s |
| 11 | unknown at 120 s; cubes v = 1, 5 unknown at 150 s each | unknown at 120 s | unknown at 120 s |
| 25 | unknown at 90 s | – | – |
| 27 | unknown at 90 s | – | – |
| 13, 17, 19, 23 | not run | not run | not run |

**q = 5, exact ε = 0 case (corrected after review).** The review's independent B0 encoding with exactly 2 slope
points finds a tangent-free (1..4)-set at the prime q = 5: affine points (0,0), (0,1), (1,2), (1,4), (2,3), (2,4),
(3,3), (3,4), (4,3), (4,4) and slope points (3), (4); |S| = 12 = 2q + 2. Re-checked with `scripts/plane.py`: loads
in [1,4], all 6 lines through R of load 2, D(m) = 1, 1, 2, 4, 2 (Σ = 10 = 2q). So the exact branch is SAT at the
smallest prime, and q = 5 is a verified prime ε = 0 calibration. The KILL criterion (a prime ≥ 11) is unaffected.

CNF sha256 prefixes of the certified instances: p = 7 B0 `e5b8dfa8e5cafd4e`, p = 7 A `a82a7eeb3a2f6e5e`
(regenerate with `scripts/gencnf.py 7 B0|A`, then check with `scripts/run_sat.sh`).

**Solid facts** (first *certified* p = 7 B0 UNSAT; corrected after review).
- At p = 7, no (1..4)-set has the exact shape B0 (all columns through R of load 2, any I). This is certified.
  W33-synthesis already ran p = 7 instances of its own "shape B", but that is a different shape (|S| = 2q, O ∈ S);
  the B0 certificate is the first for this shape.
- At p = 7, shape A does not exist either (certified). This confirms the earlier uncertified W33 run.
- At q = 9, exact shape-B sets with ε = 0 exist. There is also an explicit algebraic family
  (`scripts/char3_family.py`, `scripts/verify_q9_family.py`):
  A = {(x, x³)} ∪ {(x, −x³ + dx + e)} plus two slope points. 24 triples (c, d, e) work, all with c = −1.
  Re-checked instance: (d, e) = (1, 3), I = {(2), (3)}, |S| = 20, all 10 lines through R of load 2.
  At q = 27 the same family {x³, c x³ + d x + e} gives **0** sets. (Note −1 is a square in F_9 and a
  non-square in F_27. This is heuristic only.)

**Not achieved: the decision at p = 11, 17, 19, 23.**
- The brief asks for 1-hour cubes. The standing limit is ≤ 45 min of compute in total, so the two conflict.
- At p = 11 the whole B0 instance and two single cubes each exceeded 120–150 s. That suggests (heuristic
  extrapolation from two 150 s cubes, not a measurement) that the 10-cube split (fixing v) needs hours per cube. Splitting further on the pair in column 2 gives
  550 cubes.
- p = 7 Ble2 was already undecided at 120 s. The totalizer-based ε ≤ 2 encoding is much harder than B0.
- KILL criterion (a SAT witness at a prime ≥ 11): **not triggered, and not excluded either.**
- SUCCESS criterion (certified UNSAT at 11..23): **not reached.**

## 3. Exact bookkeeping (task b)

Shape B0: every column has exactly 2 affine points and I is arbitrary. For a slope m, put i_m = [(m) ∈ I].
Put F_m(b) = #{(x,y) ∈ A : y − mx = b}, so the load of the line y = mx + b is F_m(b) + i_m. Let P_m be the
number of ordered pairs of distinct points of A on a common line of slope m. Let n_j(m) be the number of lines
of slope m with load j, and D(m) = n_2(m) + n_3(m).

**Lemma 2 (solid, any q; `scripts/dprofile.py` confirms it on the q = 5, 9 witnesses). Partial repeat (corrected
after review):** this is the W33-synthesis per-direction identity D(m) = 2p − R(m)/2 (W33-synthesis §5, attack 2,
there for shape A; its untried variant (2) is what this section executes), extended to an arbitrary slope set I.
The only new point is that the i_m terms cancel.
- For each slope m: Σ_b (4 − x)(x − 1) = 4q − P_m, independently of i_m.
- Σ_m P_m = 4q(q − 1).
- Hence Σ over all q² non-vertical lines of (4 − x_L)(x_L − 1) = **4q exactly, independent of I.**
- Each term is 0 (load 1 or 4) or 2 (load 2 or 3). So **exactly 2q non-vertical lines have load 2 or 3**, and
  D(m) = 2q − P_m/2, with Σ_m D(m) = 2q.
- Over the whole plane: Σ_L (4 − x_L)(x_L − 1) = 4q + 2q + (4 − k)(k − 1).

Proof.
- Load sums: Σ_b x = 2q + q·i_m, and Σ_b x² = Σ_b F² + 2i_m·2q + q·i_m = 2q + P_m + 5q·i_m.
- Then −Σx² + 5Σx − 4q = 4q − P_m; the i_m terms cancel.
- Σ_m P_m counts the ordered pairs of A that do not share a column: 2q(2q − 1) − 2q = 4q(q − 1). ∎

**Bhatia–Davis claim of the C3 proposal: refuted.** The claim refuted is the one stated in the task brief: "the C3
proposal claimed Bhatia–Davis equality; that claim is false by a 4/p term". It does not appear in the C3 memo itself
(review). The mean of (4 − x)(x − 1) over non-vertical lines is 4q/q² = 4/q, not 0. Equality fails by exactly 4/q.

**Lemma 3 (residue, solid; uses only 3 ∤ q).** Standard mod-3 argument for type-(1,4) profiles, as in
W14-tangents-M3 and W6-arith-B (point profile mod 3); not claimed as new. Part (i) holds for every k, not only k = 2.
- (i) For every slope m: n_2(m) + 2n_3(m) + 3n_4(m) = q(1 + i_m). Hence if 3 ∤ q, **D(m) ≥ 1 for every
  slope m.**
- (ii) For Q ∈ A, let w_Q = #(load-2 non-vertical lines through Q) + 2·#(load-3 ones). Then
  w_Q ≡ 2q + k − 2 (mod 3). In the exact case (k = 2) with 3 ∤ q, **every point of A lies on a non-vertical
  line of load 2 or 3**, and w_Q ≥ 2 when q ≡ 1 (mod 3).

Proof.
- (i) Σ_b (x_b − 1) = 2q + q·i_m − q.
- (ii) The lines through Q partition S \ {Q}. The column through Q contributes 1, so Σ over the non-vertical
  lines through Q of (x_L − 1) = s − 2 = 2q + k − 2. ∎

**Obstruction check (solid, negative; scope corrected after review).** The aggregated constraints of Lemmas 2–3
(per-direction residues, second moments, and the *summed* point residues) are jointly satisfiable by load profiles.
Per-point and higher-moment constraints were not tested.
- Take D(m) = 2 for every m, with (n_2, n_3) = (0, 2) or (2, 0) for i_m = 0 or 1 when q ≡ 1 (mod 3), and the
  mirror choice when q ≡ 2.
- The point condition Σ_Q w_Q ≥ 2·2q then reduces to 4Σ_{i=0} n_3 + 3Σ_{i=1} n_3 ≥ Σ_{i=1} D, which is easy.
- The q = 9 witness has D(m) = 2 for all m, but with (n_2, n_3) = (1, 1). Then n_2 + 2n_3 = 3 ≡ 0, which violates
  Lemma 3(i) whenever 3 ∤ q. So only "D ≡ 2" carries over to primes, not the q = 9 split (corrected after review).
- The prime example is the q = 5 witness of §2: D(m) = 1, 1, 2, 4, 2, consistent with Lemmas 2–3.

So **no obstruction appears at the level of per-direction residues + second moments + summed point residues**. The only
prime input is 3 ∤ p, which forces D(m) ≥ 1. That costs nothing, because the average of D is already 2.
Third moments bring in the number of collinear triples of A, which is a free parameter.

**Structural reading (solid).**
- S is a "near (1,4)-set": all but 3q + O(1) lines (the q columns, the 2q defect lines, and ℓ∞) meet S in
  1 or 4 points.
- A genuine (1,4)-set of size 2q + 2 does not exist for any q. Internal points force s − 1 ≡ 0 (mod 3) and
  external points force s − q − 1 ≡ 0 (mod 3), which give q ≡ 1 and q ≡ 2 (mod 3) at once.
- So the ≈ 3q defects are forced for every q, char 3 included. Primality has no lever here.

## 4. Toward the exact case (task c): what is in hand and what is missing

The task made (c) conditional on (a) returning certified UNSAT at every prime from 11 to 23. That did not
happen, so (c) was not attempted as a full proof. What I can state:

**Lemma 4 (solid, Rédei factorisation).** Let R_A(T, M) = Π_{(x,y)∈A}(T − y + Mx).
- If i_m = 0: R_A(T, m) = (T^q − T)·H_m(T)³·E_m(T), with H_m = Π_{F=4}(T − b) and
  E_m = Π_{F=2}(T − b)·Π_{F=3}(T − b)², so deg E_m = n_2 + 2n_3.
- If i_m = 1: R_A(T, m) = H_m³·E_m, with H_m = Π_{F=3}(T − b) and E_m = Π_{F=1}(T − b)·Π_{F=2}(T − b)².
- Σ_m deg E_m ≤ 2Σ_m D(m) = 4q.

So every direction, not just most, is near-cube with total defect degree ≤ 4q. This is exactly the W16 near-cube
Rédei setting. Following the critic, I did not pursue the T*/centre count. Making Lemma 4 bite needs a
statement of the form "R_A(T, M) is near-cube for all M ⇒ low M-degree structure", uniformly in M. That is the
W16 2/3 barrier.

**Transversals (heuristic).**
- Each transversal h ∈ {f, g}^{F_p} has ≤ 4 points on every line, so it is not linear. By
  Rédei / Lovász–Schrijver it determines ≥ (p + 3)/2 directions, and by Gács' gap ≥ ⌊2(p − 1)/3⌋ + 1 unless it
  determines exactly (p + 3)/2.
- In a direction with D(m) = O(1), about p/3 lines carry 4 points of A in 4 distinct columns. A random
  transversal avoids determining m with probability exponentially small in p.
- So the direction bounds hold with room for typical h. A contradiction needs a *specific* h that determines few
  directions, and I found no mechanism that produces one.

## 5. Corrections to the brief

- **"q = 27 must be SAT" is unsupported.**
  - The known char-3 two-graph set has |S| = 2q + 1 < 2q + 2, so by Lemma 1 every external point lies on a
    tangent.
  - The natural char-3 family gives B0 sets at q = 9 but none at q = 27 (§2).
  - The q = 27 tangent-free branch is open: 90 s, unknown. q = 25 is likewise open.
  - So q = 9 is the only verified char-3 SAT calibration; q = 5 is a verified prime ε = 0 calibration (§2).
- "p = 13 must be UNSAT": this follows from c(13) = 5, but the instance was not run.
- **Exact shape B, as the brief defines it, contains k ∈ {1,3,4}.** With k = 1, ℓ∞ is a tangent through R, so
  only k = 2 is the ε = 0 tangent-free case. B0 is a superset of it, so B0 UNSAT is the stronger statement.

## 6. Verdict

- (a) is partial: certified UNSAT at p = 7 for B0 and A; SAT at q = 5 (including the exact ε = 0, k = 2 case,
  reviewer witness) and q = 9 (including an explicit algebraic ε = 0 family); undecided at p ≥ 11 within the compute
  limit.
- (b) is complete: the exact identity Σ = 4q, and the residue lemmas with D(m) ≥ 1. No obstruction.
- (c) is not reached.

**ROUTE TO PROOF: no.**
- The exact bookkeeping is satisfiable in principle; its only prime input (3 ∤ p) forces D(m) ≥ 1, which costs
  nothing.
- The Rédei form of the branch is the W16 near-cube setting.
- The SAT decision at p ≥ 11 needs far more than the 45-minute limit: plausibly hours per cube on this encoding
  (heuristic extrapolation from two 150 s cubes).

What would change this: a certified B0 UNSAT at p = 11 and 13 together with a q = 27 B0 SAT would isolate a
primality effect. A B0 SAT at p = 11 would kill the branch.

Scripts: `scripts/gf.py`, `scripts/plane.py`, `scripts/gencnf.py`, `scripts/run_sat.sh`, `scripts/checkmodel.py`,
`scripts/dprofile.py`, `scripts/char3_family.py`, `scripts/verify_q9_family.py`. Outputs: `out/runs.txt`,
`out/*.model`.

## 7. TRIED_LOG entry draft

### W34-c1_tangentfree_shapeB — Tangent-free branch (shape B) and shape A for C = 4: SAT, exact bookkeeping, residues
- **Wave / dir:** wave 34, `notes/research/2026-12-12_wave34_c1_tangentfree_shapeB`
- **Direction:** NO
- **Method & exact parameters:**
  - CNF shapes B0 (R ∉ S, all columns load 2, I free), Ble2 (all lines through R of load ≥ 2, ε ≤ 2) and
    A (O ∈ S, ℓ∞ ∩ S = {O}, columns load 3 with O).
  - Symmetry breaking (0,0), (0,1), (1,0) ∈ S; cube on the second point of column 1.
  - CaDiCaL 3.1.0 with LRAT (lrat-check) and DRAT (drat-trim); 120–150 s caps (compute limit 45 min).
  - Exact identities for B0; explicit char-3 family {x³} ∪ {c x³ + d x + e}.
- **Outcome:**
  - p = 7: B0 and A UNSAT, certified.
  - q = 5: Ble2 SAT (ε = 2); B0 with k = 2 SAT, ε = 0 tangent-free, |S| = 12 (reviewer witness).
  - q = 9: B0 SAT with ε = 0; explicit family c = −1 (24 triples).
  - q = 27: the family is empty; the two-graph set (|S| = 2q + 1) is never tangent-free (Lemma 1).
  - p = 11 (all shapes), q = 25, q = 27: undecided at 90–150 s.
  - Solid (W33-synthesis identity extended to arbitrary I): Σ over non-vertical lines of (4 − x)(x − 1) = 4q
    exactly, independent of I, so exactly 2q defect lines and the C3 Bhatia–Davis claim fails by 4/q.
  - Solid (standard mod-3, cf. W14-tangents-M3, W6-arith-B): D(m) ≥ 1 for every slope and every affine point on a
    defect line, when 3 ∤ q (k = 2).
  - No obstruction at the level of per-direction residues + second moments + summed point residues. Only D ≡ 2
    transfers from q = 9; its (1,1) split violates the 3 ∤ q residue. Prime example: q = 5, D = 1, 1, 2, 4, 2.
  - Partial repeat of W33-synthesis (attack 2, identity D(m) = 2p − R(m)/2) and of W33-type1n Prop F (the looser
    Boros shape is SAT at (7,4)). The W33 "shape B" (|S| = 2q, O ∈ S) is not B0.
- **Why it stopped:** the exact bookkeeping is obstruction-free; the Rédei form is the W16 near-cube barrier; the
  p ≥ 11 SAT decision plausibly needs hours per cube (heuristic extrapolation from two 150 s cubes).
- **Untried variants:**
  - Long (≥ 1 h per cube) cube-and-conquer for B0 at p = 11, 13 with a pair-based encoding (one variable per
    column pair) and per-direction "D(m) ≥ 1" redundant clauses.
  - Ble2 at p = 7 with a non-totalizer excess encoding.
  - B0 at q = 27 seeded by the q = 9 family lifted to other linearised pairs (x^{3^i}, −x^{3^j} + L(x)).
  - A stability theorem for "near (1,4)-sets" with ≈ 3q defect lines, which must fail at q = 9.
