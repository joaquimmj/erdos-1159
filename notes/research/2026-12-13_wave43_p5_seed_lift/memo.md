# W43-p5-seed-lift: algebraic description of the q = 5 tangent-free seed and its lifts to primes p = 11..101

Status: research memo, reviewed (review.md); NO-GO as a route, GO for archiving: the definable two-graph lifts die (min cap ≈ p/2), the surviving torus family is the known mixed-torus search of W15 Theorem T / W26 (only the ε = 0 constraint is added), and Ble2 at p = 7 is UNSAT, DRAT-certified in review.

Review corrections applied (review.md E1–E4, N1–N3): the seed's symmetry family M_{β,e} is the mixed-torus spiral-similarity group of W15 Theorem T / W26-alg-mixedtorus (not a new group class; W26 already has small-d cap-6 sets at p = 41, 53); the cap-5/6 data at p = 11, 17, 19 give no new upper bound (c(PG(2,11)) = 4, c(PG(2,17)), c(PG(2,19)) ≤ 5 are known); "no low-degree description" replaced by "deg σ = 4 = q − 1 (generic)"; p = 7 Ble2 UNSAT is DRAT-certified by the reviewer (the lead's own runs remain uncertified).

Summary. No route to a proof. The KILL criterion ("every candidate family
exceeds cap 6 by p = 17") holds for the two-graph character families. It does **not** hold for the symmetry
family that the q = 5 witness actually comes from: that family (the W15/W26 mixed torus with the extra ε = 0
constraint) gives cap-6 exact tangent-free sets at p = 17 and p = 19, weaker than the known c ≤ 5 there. Two side
results: p = 7 Ble2 is UNSAT (two independent computations by the lead, plus a DRAT-certified third one in review),
and at q = 5 the exact (ε = 0) tangent-free sets form a single class.

Lens: wave 34 c1 (`2026-12-12_wave34_c1_tangentfree_shapeB`: memo, review row 10, review row 11). It covers the
reviewer's 12-point B0 set at q = 5 and the certified p = 7 B0 UNSAT boundary.

Labels: **solid** = proved here or exhaustively machine-checked with an independent re-check; **data** = solver or
scan output, not certified; **heuristic** = plausible reading. Novelty means "not found in the repo / literature read".

Compute: 1 core, nice 19, about 50 CPU-min in total. Scripts are in `scripts/` and outputs in `data/`.

## 0. Setting and notation (as in W34-c1)

- R = (0:1:0) ∉ S, and ℓ∞ = {Z = 0}. The lines through R are the q columns x = c and ℓ∞.
- **B0**: every column carries exactly 2 affine points, and I = S ∩ ℓ∞ is free with 1 ≤ |I| ≤ C.
- **Ble2**: every line through R has load ≥ 2, and ε = Σ_{L∋R}(x_L − 2) ≤ 2.
- Every other line has load in [1, C], with C = 4 unless stated otherwise.
- **Exact tangent-free shape**: B0 with k = |I| = 2. Then all q + 1 lines through R have load 2 (ε = 0).
- G = {(x, y) ↦ (a x^φ + c, b y^φ + m x^φ + d)}, with φ a power of Frobenius, is AGL(1,q) × shear (× Frobenius).
  It fixes R and ℓ∞. It has order 2000 at q = 5 and 93312 at q = 9.
- B0 column data: column x = {f(x), g(x)}, with σ = f + g and δ = (f − g)². These are well defined, δ is a nonzero
  square, and G acts by σ ↦ bσ + 2mx + 2d and δ ↦ b²δ.

## 1. Exhaustive enumeration at q = 5 and q = 7 (task: every B0/Ble2 model)

Tool: `scripts/enum.c`, a column-by-column backtracking search.
- Pruning: a line's load never exceeds C. If the empty lines of a slope class outnumber the points still to be
  placed, that slope is forced into I. The search stops if more than C slopes (or 4 − ε_used for Ble2) are forced.
- Symmetry breaking: (0,0), (0,1), (1,0) ∈ S. This is valid for both shapes (W34-c1 §1; the argument needs only
  ≥ 2 points per column).
- Orbits: `scripts/classify.py` generates the full G-orbit of every model.

| q | shape | models after symmetry breaking (A, I) | G-orbits | sizes |
|---|---|---|---|---|
| 5 | B0 | 600 | **10** (G-orbits of flagged pairs (S, ℓ∞)): k = 1 (2 orbits, \|S\| = 11), k = 2 (2, \|S\| = 12), k = 3 (4, \|S\| = 13), k = 4 (2, \|S\| = 14) | stabilisers in G: 1, 2, 4 |
| 5 | Ble2 | 5522 | **50** (G-orbits of flagged pairs (S, ℓ∞)): (12, ε=0) 2; (13, ε=1) 20; (14, ε=2) 28 | stabilisers 1 (34), 2 (12), 4 (4) |
| 7 | B0 | 0 | — (5.3·10⁶ nodes, 1.6 s) | |
| 7 | Ble2 | 0 | — (2.5·10⁸ nodes, 149 s) | |
| 9 | B0 | partial: 124 models in 10 min, all inside the branch column 1 = {0,1} | 7 orbits found (sizes 19–22) | stabilisers 1–12 |

Details:
- Breakdown of the q = 5 Ble2 orbits by (|S|, k, column sizes): (12,2,22222) 2; (13,2,22223) 16; (13,3,22222) 4;
  (14,2,22224) 8; (14,2,22233) 12; (14,3,22223) 6; (14,4,22222) 2.

**Solid (p = 7).**
- B0 at p = 7 is UNSAT. This independently reproduces the W34-c1 LRAT/DRAT certificate.
- **Ble2 at p = 7 is UNSAT.** W34-c1 left this "unknown at 120 s".
  - Method 1: the exhaustive enumerator.
  - Method 2: a fresh CNF encoding (`scripts/xcheck_sat.py`, no shared code), which CaDiCaL 1.5.3 (pysat) solves as
    UNSAT in 59 s. The same encoding gives SAT at q = 5 for both shapes and UNSAT for p = 7 B0 (1.5 s).
  - The lead's two runs are not certified by DRAT. **Review:** DRAT-certified in review (independent
    sequential-counter encoding with |S| ≤ 2q + 4, CaDiCaL 3.1.0, UNSAT in 262 s, drat-trim VERIFIED on the
    274 MB proof; CNF sha256 prefix 4770746efea4daef). The proof is not stored in the repo; it can be regenerated
    in about 10 minutes. So: no (1..4)-set in PG(2,7) has an external point R whose lines all have load ≥ 2 with
    total excess ≤ 2.

**Not achieved: exhaustive q = 9.** B0 at q = 9 did not finish within the 10-minute slot; one cube (out of 8 values
of column 1, and that one unfinished) gave 124 models. All q = 9 statements below are therefore about found models
only. Ble2 at q = 9 was not run.

## 2. Algebraic description of the q = 5 seed (solid)

### 2.1 One class under Stab(R)

`scripts/stabR_merge.py` applies (X:Y:Z) ↦ (Z : Y : X − cZ), which fixes R and moves the column x = c to ℓ∞.
- The two k = 2 G-orbits at q = 5 are exchanged by this map. The 6 lines through R split 3 + 3, and the reviewer
  witness lies in orbit 0.
- **So the exact ε = 0 tangent-free (1..4)-sets of PG(2,5) form exactly one orbit under the stabiliser of R in
  PGL(3,5).** (Solid: exhaustive enumeration plus orbit computation.)
- The same merging holds for the q = 9 models found: the 3 k = 2 G-orbits form one Stab(R)-class (partial data).

### 2.2 Structure of the witness

`scripts/witness5.py` uses the reviewer witness: affine (0,0),(0,1),(1,2),(1,4),(2,3),(2,4),(3,3),(3,4),(4,3),(4,4);
slopes (3),(4).
- Line spectrum: load 1: 9, load 2: 9, load 3: 7, load 4: 6.
- R is the **only** tangent-free external point.
- Full stabiliser in PGL(3,5) (= PΓL): **Z₃**, computed through ordered frames. It fixes R and acts on the pencil
  at R as two 3-cycles. It has 4 point orbits of size 3:
  - 2 orbits of type {1:1, 2:1, 3:2, 4:2};
  - 1 orbit of type {1:1, 2:2, 4:3};
  - 1 orbit of type {2:2, 3:3, 4:1}.

### 2.3 The μ₃ non-split torus at R

3 ∤ (5 − 1) and 3 | (5 + 1). So a Z₃ that fixes R and has no fixed line through R acts on the pencil P¹(F₅) as
μ₃ inside the non-split torus F₂₅*/F₅*.

Concretely, identify (X, Z) with ξ = X + Z·t ∈ F_{p²} = F_p[t]/(t² − ν). Define
M_{β,e} : (ξ, Y) ↦ (βξ, eY), with β = γ^{(p+1)/r} for a generator γ of F_{p²}*, and e ∈ F_p*.
- Conjugating by translations (x, y) ↦ (x, y + ux + w) removes any extra shear/translation part, because e is never an
  eigenvalue of the irreducible β. So these maps cover all elements of Stab(R) with this pencil action.
- `scripts/torus.py` encodes "S is ⟨M⟩-invariant, every line through R has load 2, every other line has load in
  [1, C]" over orbit variables.
- At p = 5, r = 3 it is SAT only for e = 2 (12 points, `data/torus_p5_r3_C4_e2.txt`). By the uniqueness in §2.1,
  this is the witness class.

**Description (solid).** The unique ε = 0 tangent-free (1..4)-set of PG(2,5) is a union of 4 orbits of the order-3
group generated by M = (ξ, Y) ↦ (βξ, eY), with β ∈ F₂₅* of order 3 in F₂₅*/F₅* and e = 2. This e is the unique e
with e³ = β³ ∈ F₅*, i.e. ⟨M⟩ has order exactly 3 in PGL(3,5).

### 2.4 (σ, δ) data

Since δ is a nonzero square, at q = 5 we have δ ∈ {1, 4}. So every B0 column is h(x) + {±1} or h(x) + {±2}, i.e.
h(x) + (squares) or h(x) + (non-squares).
- The best G-representatives at q = 5 have deg σ = 4 = q − 1 (generic; minimised over the whole orbit) for both
  k = 2 orbits. At q = 5 every function F₅ → F₅ has degree ≤ 4, so this carries little information; the only
  structure found is the μ₃ torus symmetry of §2.3 (review E3).
- One k = 3 orbit has σ ≡ 0 and δ = 1 on {0} ∪ squares, 4 on non-squares. That is
  A = {(x, ±u(x))} with u = 2^{(1−χ(x))/2}: a quadratic-character two-graph (cap 4, |S| = 13).
- q = 9 orbits found: σ is linear or σ = x³ + (linear), and δ is constant on additive F₃-cosets. This is the
  char-3 additive structure of the W34-c1 family {x³, −x³ + dx + e} and of W33. By W33 it is invisible at primes.

## 3. Candidate families instantiated at p = 11..101 (exact load checks)

### 3.1 Two-graph character families (`scripts/famscan.c`, driver `scripts/famdrive.py`)

The families:
- A = {h, h + u} (mode 0, "g = f + u") or A = {h − u, h + u} (mode 1).
- u(x) = a + b·w(x) for x ≠ 0, and u(0) = c₀. Here w is one of: const (u ≡ a), χ (quadratic character), or
  ω_r = x^{(p−1)/r} for r ∈ {3, 4, 6} with r | p − 1.
- h ranges over x², x³, x⁴, x⁵, x⁶, the Dickson classes D₅ = x⁵ − 5t x³ (t ∈ {1, ν}; D₃ ≡ x³ modulo shear),
  x^{−1}, x^{(p+1)/2}, x^{(p+3)/2}, x^{(p−1)/2+3}, plus 3 random functions as controls.
- Cap is exact for each A: I is the forced slope set (plus one slope if none is forced). This is the minimum B0
  cap with that A.
- The best example of every run is re-checked by direct projective incidence.
- Scope:
  - For p ≤ 31, all (a, b, c₀) were scanned.
  - For p > 31, monomials are exact through the normalisation x ↦ λx, y ↦ λ^d y (a over 0 and the coset
    representatives of the d-th powers).
  - For p > 31, D₅ and the random controls use a ∈ {0..5} only (flagged in `data/fam_all.json`).

Minimum cap over all families (`data/fam_summary.txt`):

| p | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 53 | 61 | 73 | 83 | 97 | 101 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| min cap (families) | 5 | 5 | **8** | 7 | 13 | 16 | 16 | 20 | 22 | 28 | 32 | 38 | 43 | 50 | 52 |
| random-h control | 6 | 7 | 11 | 12 | 18 | 24 | 27 | 33 | 38 | 51 | 60 | 72 | 82 | 96 | 100 |

- From p ≈ 23 the minimum is about p/2, reached by x^{(p+1)/2} = x·χ(x). The binding line is ℓ∞: about half of the
  slope classes contain an empty line and force their slope point. Both the random-h control (≈ p) and this ≈ p/2
  growth are driven by the ℓ∞ (forced-slope) constraint of B0 (review N1).
- Data points:
  - p = 13, cap 5 (= c(PG(2,13))), |S| = 27: {x⁴, x⁴ + a + bω₃} and {x^{(p+3)/2}, … + ω₃}. Here h = ω₃, so A lies
    on 6 horizontal lines plus column 0: a degenerate "few horizontal lines" configuration (review N3).
  - p = 11, cap 5: D₅ families.
- **KILL for this class: triggered.** Every two-graph character family has cap ≥ 8 > 6 at p = 17. W34-c4 (fixed f
  with a free absorber) already killed a superset at the same size class, so this is a refinement.
- Dedupe: θ-powers and √p-degree monomial curves (W30-yes-recursive) are not in this class, which uses bounded-degree
  h with a character twist in the gap.
- Expected anyway: these are definable families, so AGY applies.

### 3.2 The witness's own symmetry: μ_r in the non-split torus at R (`scripts/torus.py`)

This is the lift that the q = 5 seed actually suggests (§2.3). **Dedupe (review E1):** taking R as origin and Y = 0
as the line at infinity, M_{β,e} acts in the chart Y = 1 as ξ ↦ (β/e)ξ on F_{p²} ≅ AG(2,p), i.e. it is the mixed /
non-split torus F_{p²}^* acting by spiral similarities, already studied in W15-sq-lemmaP-thmT (Theorem T: an invariant
subgroup H ≤ F_{p²}^* of a cap-C set has |H| ≤ C²) and W26-alg-mixedtorus (μ_d-invariant sets, small groups: cap 6
at p = 41 (124 points) and p = 53 (151 points)); W28-p5-torusK also applies. What is added here is only the extra
constraint that every line through the centre has load exactly 2 (the ε = 0 tangent-free shape). The family is: ⟨M_{β,e}⟩-invariant exact ε = 0 sets, for
r | p + 1 and r ≥ 3, over all e ∈ F_p*. Solver verdicts (CaDiCaL, uncertified); SAT sets are re-checked by
`scripts/verify_torus.py`.

| p | r | C = 4 | C = 5 | C = 6 |
|---|---|---|---|---|
| 5 | 3 | SAT (the witness) | | |
| 11 | 3 | UNSAT | **SAT**, \|S\| = 24 | SAT |
| 11 | 4, 6, 12 | | | UNSAT |
| 13 | 7, 14 | | UNSAT (r = 7) | UNSAT |
| 17 | 3 | | timeout 90 s | **SAT, \|S\| = 36** |
| 17 | 6, 9, 18 | | | UNSAT |
| 19 | 5 | | timeout 90 s | **SAT, \|S\| = 40** |
| 19 | 4, 10, 20 | | | UNSAT |
| 23 | 3 | | | timeout 150 s |
| 23 | 4, 6, 8, 12, 24 | | | UNSAT |
| 29 | 3, 5 | | | timeout 120 s |

- Every SAT case has a single valid e: the unique e with e^r = β^r. So ⟨M⟩ has order exactly r in PGL(3,p), and
  r is odd. This is explained by Theorem T (|H| ≤ C²) together with the homology argument: a homology with centre R
  of order > 2 cannot preserve load-2 lines through R (review E1).
- Re-checked sets (`data/torus_p*.txt`; independent incidence check):
  - p = 17: loads {1:132, 2:87, 3:43, 4:24, 5:9, 6:12}.
  - p = 19: loads {1:165, 2:110, 3:55, 4:20, 5:16, 6:15}.
  - Both have all p + 1 lines through R of load 2, and R is the unique tangent-free external point.
- **KILL for this family: not triggered.** The exact ε = 0 tangent-free shape with the seed's μ₃ symmetry (μ₅ at
  p = 19) reaches cap 6 at p = 17 and 19, and cap 5 at p = 11. This concerns the family's survival only and gives
  no new upper bound: c(PG(2,11)) = 4 and c(PG(2,17)), c(PG(2,19)) ≤ 5 are already known (README) (review E2).
- The large-r (few-orbit) members die at once. Only the small-r members survive, and those have about 2p²/r free
  orbit variables. **Heuristic reading:** this is a small-group invariant search, not an algebraic family: it is
  the W15 Theorem T / W26-alg-mixedtorus small-d mixed-torus search with the extra ε = 0 constraint, so it is not a
  new YES mechanism.
- Facts about this shape (data):
  - It is UNSAT at cap 4 for p = 7 (all of B0).
  - In the μ₃ class it is UNSAT at cap 4 for p = 11.
  - It reaches cap 5 at p = 11 and cap 6 at p = 17, 19.
  - It is undecided at p ≥ 23 within the budget.

## 4. What this says about the NO side (heuristic)

- The p = 7 boundary now covers B0 and Ble2. Both are tangent-free shapes at C = 4, and they hold where c = 4 anyway
  (c(PG(2,7)) = 4 is realised without such a point).
- Neither boundary is prime-specific. The q = 5 class exists, q = 9 has many classes, and the exact shape persists at
  C = 5, 6 for p = 11..19.
- The tangent-free branch therefore does not separate primes. It only shows that at C = 4 the branch closes at
  p = 7 (solid) and probably later (W34-c1: p = 11 undecided).
- deg σ = 4 = q − 1 (generic) in every AGL(1,5) × shear representative; the only structure found is the μ₃ torus
  symmetry, a group of order 3, which is a small-prime coincidence (3 | p + 1). Lifting that symmetry gives invariant-search data, not a mechanism acting
  at the centre of the size window.
- The surviving sets have |S| = 2p + 2, the lower edge of the window. Nothing here uses primality.

## 5. Verdict

- Solid:
  - (i) The q = 5 ε = 0 tangent-free sets form one Stab(R)-class, with full stabiliser Z₃ = μ₃ of the non-split
    torus at R and a unique tangent-free point.
  - (ii) Exhaustive q = 5 lists: B0 has 10 G-orbits and Ble2 has 50.
  - (iii) p = 7 Ble2 is UNSAT: DRAT-certified in review (independent sequential-counter encoding with
    |S| ≤ 2q + 4, CaDiCaL 3.1.0, drat-trim VERIFIED; CNF sha256 prefix 4770746efea4daef; proof not stored). The
    lead's own two runs (enumeration, CaDiCaL 1.5.3) remain uncertified. The p = 7 B0 UNSAT certificate is
    reproduced.
- Data:
  - Character two-graph families exceed cap 6 at p = 17 (min 8) and grow like p/2.
  - The μ_r torus lift (= W15 Theorem T / W26 mixed torus plus the ε = 0 constraint) gives exact tangent-free
    cap-6 sets at p = 17, 19 and cap 5 at p = 11, weaker than the known c ≤ 5 at p = 17, 19 and c(PG(2,11)) = 4.
- Not achieved: exhaustive q = 9 (10-minute partial only); Ble2 at q = 9; torus decisions at p ≥ 23.

**ROUTE TO PROOF: no.** The seed's algebraic content is a small torus symmetry (a μ_r subgroup of the mixed torus,
W15 Theorem T / W26) that lifts only as a known small-group invariant search (still SAT at cap 6 for p = 17, 19,
weaker than the known c ≤ 5). The definable two-graph lifts die exactly as AGY predicts.
Nothing acts at the centre of the window or uses primality.

## 6. TRIED_LOG entry draft

### W43-p5-seed-lift — Algebraic description of the q = 5 tangent-free B0 seed; lifts to p = 11..101
- **Wave / dir:** wave 43, 2026-12-13_wave43_p5_seed_lift
- **Direction:** NO-branch calibration (tangent-free shape, W34-c1) and YES-side lifts.
- **Method & exact parameters:**
  - Exhaustive column backtracking (`enum.c`) for B0/Ble2 at q = 5, 7 (C = 4). q = 9 B0 is partial (10-minute cap).
  - G-orbit classification (AGL(1,q) × shear × Frobenius); merging under Stab(R) for k = 2; Stab_PGL of the
    witness via frames; (σ, δ) column invariants.
  - Character two-graph families {h, h+u} and {h±u} with u = a + b·w (w ∈ {1, χ, ω₃, ω₄, ω₆}) and h monomial,
    Dickson D₅, x^{(p±1)/2 + j} or random. Exact minimal B0 cap at all primes 11..101 (exhaustive in (a, b, c₀) for
    p ≤ 31).
  - μ_r non-split-torus-at-R invariant SAT, r | p + 1, p = 11..29, C = 4..6.
  - About 50 CPU-min.
- **Outcome:**
  - SOLID: the q = 5 ε = 0 tangent-free (1..4)-sets form one Stab(R)-class (two G-orbits). Stabiliser Z₃ = μ₃ of
    the non-split torus at R; unique tangent-free point; deg σ = 4 = q − 1 (generic) in every G-representative;
    the only structure found is the μ₃ torus symmetry.
  - SOLID: q = 5 has B0 10 G-orbits and Ble2 50.
  - SOLID: p = 7 Ble2 UNSAT (exhaustive enumeration plus a fresh CaDiCaL encoding, 59 s, both uncertified;
    DRAT-certified in review: independent encoding, CaDiCaL 3.1.0, drat-trim VERIFIED, CNF sha256 prefix
    4770746efea4daef, proof not stored). This closes the W34-c1 "unknown"; p = 7 B0 UNSAT reproduced.
  - DATA: character two-graph families have min cap 5, 5, 8, 7, 13, … ≈ p/2 at p = 11, 13, 17, 19, 23, …, 101
    (random-h control ≈ p); KILL triggered for this class. Cap 5 at p = 13 by {x⁴, x⁴ + a + bω₃} (|S| = 27).
  - DATA: the μ_r torus lift is SAT for the exact ε = 0 shape at (p, r, C) = (11, 3, 5), (17, 3, 6), (19, 5, 6),
    with the unique e giving order r; UNSAT at (11, 3, 4) and for every large r; timeouts at p = 23, 29.
    KILL not triggered for this family. Repeat: this is the mixed torus of W15 Theorem T / W26-alg-mixedtorus
    (W26 has small-d cap-6 sets at p = 41, 53); only the ε = 0 constraint is new; no new upper bound
    (c(PG(2,11)) = 4, c ≤ 5 at p = 17, 19 known).
  - q = 9 (partial): 7 orbits, char-3 additive (σ ∈ {linear, x³ + linear}).
- **Why it stopped:** the seed's only structure is a small torus symmetry. Lifting it gives a small-group invariant
  search (about 2p²/r orbit variables), not an algebraic family. Definable lifts die (AGY). Sizes sit at
  |S| = 2p + 2 (lower window edge), and no step uses primality.
- **Untried variants:**
  - μ₃-torus SAT at p = 23, 29, 41 with long cubes, and at C = 5 for p = 17.
  - Exhaustive q = 9 B0 split over the 8 column-1 cubes (hours) and Ble2 at q = 9.
  - Torus groups combined with the split torus at R (r | p − 1).
  - The exact shape at C = 5 for p = 13 (c = 5) without symmetry.
