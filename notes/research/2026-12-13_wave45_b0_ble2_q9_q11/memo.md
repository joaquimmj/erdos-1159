# W45-b0-ble2-q9-q11: exhaustive B0 at q = 9, char-3 additive classification, Ble2 at q = 9 (partial), B0 at p = 11 (undecided)

Status: research memo, reviewed (review.md); solid q = 9 calibration (B0: 1200 models, 7 G-orbits, each with an order-3 elation fixing R), but "existence fully explained by elations" is FALSE as stated (heuristic reading only; B0 exists at q = 5 with no unipotent symmetry), Ble2 q = 9 not exhaustive, p = 11 undecided; route verdict: no. Required edits 1–7 applied.

Lens: finish the q = 9 B0 enumeration that W43-p5-seed-lift left partial (1 of 8 column-1 branches, unfinished), run
Ble2 at q = 9, and run B0/Ble2 at p = 11 with DRAT certification. Then classify the char-3 additive structure of the
q = 9 models: is σ linear or x³ + linear in every model? Sources read: W43-p5-seed-lift (memo, review, data),
W34-c1-tangentfree-shapeB (memo), BARRIERS_INDEX rows for W34-c1, W43-pencil-variance-ladder and W43-p5-seed-lift,
and the TRIED_LOG entries for B0/Ble2.

Labels: **solid** = proved here, or exhaustively machine-checked with a cross-check; **data** = solver or partial
scan output; **heuristic** = plausible reading. Novelty means "not found in the repo / literature read".

Compute: 1 core, nice 19, about 48 CPU-min in total (about 4 of them building CaDiCaL 3.1.0 and drat-trim from
source in scratch). Scripts are in `scripts/` and outputs in `data/`. No DRAT proof is stored in the repo (see §5).

## 0. Setting (as in W34-c1 / W43)

- R = (0:1:0) ∉ S and ℓ∞ = {Z = 0}. The lines through R are the q columns x = c and ℓ∞. C = 4.
- **B0**: every column holds exactly 2 affine points. I = S ∩ ℓ∞ is free with 1 ≤ k = |I| ≤ C. Every
  non-vertical line has load in [1, C].
- **Ble2**: every line through R has load ≥ 2, and ε = Σ_{L∋R}(x_L − 2) = |S| − 2q − 2 ≤ 2.
- G = {(x, y) ↦ (a x^φ + c, b y^φ + m x^φ + d)}, with φ ∈ ⟨Frobenius⟩. G has order 93312 at q = 9 and fixes R and
  ℓ∞. Orbits are G-orbits of flagged pairs (S, ℓ∞).
- Column data: column x = {f(x), g(x)}, σ = f + g, δ = (f − g)² (a nonzero square). G acts by σ ↦ bσ + 2mx + 2d
  (after reparametrising x) and δ ↦ b²δ.

## 1. A symmetry-breaking lemma that removes 7 of the 8 branches (solid)

**Lemma P.** Let q be odd with q ≥ 5, and let S be a B0 set in PG(2,q).
- (i) Some three columns have the same δ.
- (ii) Up to G, column 0 = column 1 = {0, 1}. Moreover, a third column c with the same δ equals {a, a + 1}, where c
  can be taken from a set of representatives of the S₃-orbits c ↦ 1 − c, 1/c on F_q ∖ {0,1}, and a ~ −a.
- (iii) For Ble2: since ε ≤ 2, at least q − 2 columns have exactly 2 points. Because ⌈2(q − 2)/(q − 1)⌉ = 2, two of
  those columns share δ, and up to G, column 0 = column 1 = {0, 1}.

Proof.
- δ takes values in the (q − 1)/2 nonzero squares, and there are q > 2·(q − 1)/2 columns. So some δ value occurs
  ⌈2q/(q − 1)⌉ = 3 times.
- Order the three columns as (c₀, c₁, c₂). The map x ↦ (x − c₀)/(c₁ − c₀) sends them to (0, 1, c). The six orderings
  realise the S₃-orbit of c.
- y ↦ (y − g₀)/(f₀ − g₀) makes column 0 = {0, 1}. This scales every δ by the same square, so columns 1 and c still
  have difference ±1.
- The shear y ↦ y − ux puts column 1 = {0, ±1}. If the sign is −1, apply y ↦ 1 − y and then y ↦ y − x. Both fix
  column 0 as a set and make column 1 = {0, 1}.
- y ↦ 1 − y fixes both normalised columns and sends {a, a + 1} at column c to {−a, −a + 1}.
- (iii) is the same count over the 2-point columns. ∎

Consequences:
- At q = 9 (δ takes 4 values), every B0 orbit meets the branch "column 1 = {0, 1}" (v = 1). Branch v = −1 (code 2)
  is G-equivalent to v = 1. The other six branches are redundant.
- At p = 11, B0 reduces to 2 × 6 = **12 cubes** (c ∈ {2, 3}: the S₃-orbits on F₁₁ ∖ {0,1} are {2, 6, 10} and
  {3, 4, 5, 7, 8, 9}; a ∈ {0, …, 5}). See `data/p11_B0_cubes.txt`.
- (Review correction: an earlier sentence attributing to W34-c1 the remark that the q = 9 B0 witnesses all lay in
  the v = 1 branch was not supported and is deleted. W43's 124 partial models were all in "column 1 = {0,1}", but that
  was the only cube W43 ran.)

## 2. Exhaustive B0 at q = 9: all 8 branches (solid)

- Tool: `scripts/enum2.c`, column backtracking.
  - Fail-first column order.
  - Pruning: line loads stay ≤ C. A slope-coverage bound forces a slope into I. Forced slopes then get cap C − 1
    on their lines, iterated to a fixpoint.
  - Driver: `scripts/run_enum.py`.
- Calibration against W43's independent enumerator:
  - q = 5: 142 + 158 + 158 + 142 = **600** models over the 4 branches, as in W43, giving 10 G-orbits.
  - q = 7: UNSAT in every branch.
- All 8 branches at q = 9 were run in full, with no use of Lemma P (`data/q9_B0_branches.log`):

| v (column 1 = {0, v}) | 1 | 2 (= −1) | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| affine sets A | 150 | 150 | 126 | 126 | 126 | 126 | 126 | 126 |
| models (A, I) | 168 | 168 | 144 | 144 | 144 | 144 | 144 | 144 |
| nodes (×10⁶) | 116.7 | 116.7 | 117.0 | 117.9 | 116.4 | 117.0 | 116.4 | 117.9 |
| time (s) | 80 | 76 | 83 | 87 | 97 | 118 | 119 | 112 |

**Result (solid): 1200 symmetry-broken models, exactly 7 G-orbits** (`scripts/classify.py`,
`data/q9_B0_orbits.json`). Every orbit occurs in branch v = 1, which confirms Lemma P computationally. W43's
10-minute partial run had in fact already found all 7. This run shows that there are no others (completeness rests on
`enum2.c`). Internal completeness cross-check: the stored members per orbit are 48, 288, 576, 96, 48, 96, 48, and each
times its stabiliser order is 576, as a complete enumeration under the 8-branch normalisation must give. The reviewer
re-verified validity, orbits and stabilisers independently (own F₉ and group code), but did not independently
re-enumerate q = 9 (an independent SAT re-enumeration did not finish in its slot).

In the table below, "transl." means the stabiliser contains the pure translations (x, y) ↦ (x + c, y + d) in the
given chart.

| # | \|S\| | k | \|Stab_G\| | σ type | deg σ | f, g both affine-additive | δ const. on F₃-cosets | transl. in Stab_G |
|---|---|---|---|---|---|---|---|---|
| 4 | 19 | 1 | 12 | L (σ ∈ ⟨1, x⟩) | 0 | yes | direction 1 | (1,0), (2,0) |
| 5 | 20 | 2 | 6 | L | 0 | yes | direction 1 | (1,0), (2,0) |
| 1 | 20 | 2 | 2 | **O** | **8** | no | none | none |
| 2 | 20 | 2 | 1 | **O** | **8** | no | none | none |
| 6 | 21 | 3 | 12 | L | 0 | yes | direction 1 | (1,0), (2,0) |
| 0 | 22 | 4 | 12 | X3 (x³ + linear) | 3 | no | one direction | order-3 translation |
| 3 | 22 | 4 | 6 | X3 | 3 | no | one direction | order-3 translation |

- The σ types L, X3 and O are G-invariant, because x ↦ ax + c maps x³ to a³x³ + c³.
- "deg σ = 0" for type L is after shear normalisation (the linear term can be sheared away); in other charts it is 1
  (W43 lists deg 1 for the same orbit).
- "f, g both affine-additive" means: some F ∈ ⟨1, x, x³⟩ has F(x) ∈ column x for all x.

### 2.1 Answer to the lens question (solid)

**Not every G-model is char-3 additive. Every set is.**
- Orbits 1 and 2 (k = 2) have deg σ = 8 = q − 1, with no additive structure in their own chart.
  - This corrects W43 §2.4 / TRIED_LOG "q = 9 (partial): 7 orbits, char-3 additive (σ ∈ {linear, x³ + linear})".
    W43's own `q9_B0_partial_orbits.txt` lists σ coefficients of degree 8 for two of its 7 orbits.
- For k = 2, ℓ∞ is just one of the q + 1 load-2 lines through R. The map τ_c : (X:Y:Z) ↦ (Z:Y:X − cZ) fixes R and
  moves column c to ℓ∞ (`scripts/stabR.py`, `data/q9_B0_stabR.txt`).
  - τ_c maps orbit 5 (type L) onto orbits 1 and 2, and back.
  - So the three k = 2 G-orbits form one Stab(R)-class, as W43 found. That class has an additive chart.
- Classes of sets S with a marked tangent-free point R: **5**.
  - k = 1, 2, 3: one class each, type L. These are two-graph sets {(x, h(x) ± u(x))} with σ linear and f, g in
    ⟨1, x, x³⟩. They are the W34-c1 family {x³, −x³ + dx + e} and its relatives.
  - k = 4: two classes, type X3.
- **A chart-free invariant (solid; `scripts/unipotent.py`, `data/q9_B0_unipotent.txt`).** Each of the 7 orbits
  (hence all 5 classes) is invariant under an elation of order 3 whose axis passes through R (in the additive chart,
  a translation (x, y) ↦ (x + c, y + d)). Orbits 1 and 2 get it after τ₈ and τ₆ respectively.
- At q = 5 the same test finds **no** unipotent symmetry fixing R in any of the 10 B0 orbits. For elations this is
  already implied by Fact E (§2.2; C = 4 < 5); only the regular-unipotent case is additional computational content, and it is
  small. Only one q = 5 orbit has σ of type L (σ ≡ 0, the k = 3 quadratic-character two-graph of W43), and it has no
  translation symmetry.

### 2.2 Why this mechanism is absent at primes (solid, elementary; a restatement of known facts)

**Fact E.** Let p be prime and C < p. No (1..C)-set S in PG(2,p) is invariant under a nontrivial elation.

Proof. A nontrivial elation of PG(2,p) has order p. Its orbits off the axis have size p and lie on lines through the
centre Z: each such line minus Z is a single orbit. So any S-point off the axis puts p > C points of S on a line.
Hence S lies in the axis. That is impossible: a line meets S in at most C points, while a blocking set is not
contained in one line. ∎

This is the folklore unipotent exclusion already in the repo (W9-construct-C1, W14-tangents-A17p (i), W11 L4), and it
is the W33 fact that additive structure forces a line with ≥ p points. The closest repo precedent for "elation-invariant
sets exist at q = 9 but not at primes" is W31-modcount (Lemma 1, "Sylow U fixes nothing"; at q = 9, C = 4 the elation
fixes 7398 sets). Fact E is folklore and not claimed. What was not found in the repo / literature read is the full
q = 9 B0 classification:

**At q = 9, every B0 tangent-free configuration (C = 4) carries an order-3 elation fixing R (solid).** That this
symmetry *explains* existence is a heuristic reading. Fact E excludes only elation-invariant sets at primes, not B0
sets at primes, and q = 5 B0 sets exist with no unipotent symmetry. "No analogue at any prime" holds for the symmetry,
not for existence.

### 2.3 The characteristic-dependent pattern this gives (heuristic)

| q | B0 (C = 4) | mechanism |
|---|---|---|
| 5 | exists, 10 G-orbits | μ₃ ⊂ mixed torus at R (W43); no unipotent symmetry |
| 7 | none (certified: W34-c1, W43 review; re-certified here) | — |
| 9 | exists, exactly 7 G-orbits / 5 classes, all with an order-3 elation | char-3 additive |
| 11 | **undecided** (§4) | — |

- The pattern is not "primes no, prime powers yes": q = 5 is a prime witness, and its mechanism (3 | p + 1, μ₃ torus)
  is a small-prime coincidence.
- A clean statement would need B0 to be empty for all primes p ≥ 7. The next test is p = 11, which is still open.
- Even if B0 were empty for all p ≥ 7, it is a special shape: every line through R has load 2. It says nothing about
  general (1..4)-sets. So it is not a route to a NO proof by itself.

## 3. Ble2 at q = 9 (data, partial)

- Lemma P(iii) justifies column 0 = column 1 = {0, 1}. The enumerator ran for a 6-minute slot and was stopped.
- It found 343 models in 37 G-orbits (`data/q9_Ble2_partial.jsonl`, `data/q9_Ble2_partial_orbits.json`). This is
  **not exhaustive**.

| (\|S\|, k, column sizes) | orbits | with an order-3 unipotent symmetry fixing R |
|---|---|---|
| (20, 2, 2⁹) | 2 | 2 (these are B0 orbits 1, 2) |
| (21, 2, 2⁸3) | 2 | 2 |
| (22, 2, 2⁸4) | 3 | 3 |
| (22, 2, 2⁷3²) | 23 | **0** |
| (22, 3, 2⁸3) | 6 | **0** |
| (22, 4, 2⁹) | 1 | 1 (B0 orbit 0 or 3) |

- So **Ble2 at q = 9 is not uniformly elation-symmetric**: 29 of the 37 orbits found have no order-3 unipotent
  symmetry fixing R. σ-type additivity was not tested for Ble2 (and "additive in some chart" and "elation-invariant"
  are different properties, §2). These are the ε = 2 sets with two 3-point columns, and the k = 3, ε = 2 sets.
- The additive picture of §2 is special to the exact column shape B0.
- Ble2 at p = 7 is UNSAT (W43, certified), so q = 9 Ble2 existence also separates 7 from 9. But the q = 9
  Ble2 witnesses found are not all elation-symmetric (data, partial run).

## 4. p = 11: B0 and Ble2 (not decided)

- Encoding check: `scripts/gencnf.py` is my own encoding (sequential counters, independent of W34/W43).
  - p = 7 B0 with column 0 = column 1 = {0, 1}: CaDiCaL 3.1.0 gives UNSAT, and drat-trim reports **s VERIFIED**
    (0.5 s; CNF sha256 prefix `309adce95e1afa11`).
  - This re-certifies W34-c1's p = 7 B0 result, under Lemma P.
- p = 11 B0, cube 1 of 12 (columns 0, 1, 2 = {0, 1}; CNF sha256 prefix `5f45064532d696bc`, 4230 variables,
  9047 clauses):
  - The enumerator `enum3.c` had not finished after 150 s.
  - CaDiCaL 3.1.0 had not finished after **8 min**. The partial binary DRAT proof (431 MB) was discarded.
  - The other 11 cubes were not run.
- p = 11 Ble2 was not run. Lemma P(iii) gives only the 2-column normalisation for Ble2 (with 9 two-point columns
  and 5 δ values, no third column is forced), so its cubes are coarser than for B0.
- So **no DRAT certificate at p = 11** in this budget. With about 8+ min per cube still unfinished, B0 at p = 11
  needs at least 12 × (more than 8 min) of solver time, likely with a further split on column 3
  (heuristic extrapolation). Regenerate with `scripts/run_sat.sh CADICAL DRATTRIM WORKDIR 11 4 B0 0:0,1 1:0,1 2:0,1`.
  WORKDIR must be a scratch directory outside the repository.

## 5. Reproducibility

- Enumeration:
  - `python3 scripts/run_enum.py 9 4 B0 v data/q9_B0_v<v>.jsonl` for v = 1..8 (about 80–120 s each).
  - `python3 scripts/classify.py 9 data/q9_B0_v*.jsonl`
  - `python3 scripts/stabR.py 9 data/q9_B0_orbits.json`
  - `python3 scripts/unipotent.py 9 data/q9_B0_orbits.json`
  - The same commands with q = 5 work.
- Set `SCRATCH=<dir>` to place the compiled binaries outside the repository.
- SAT/DRAT: `scripts/gencnf.py` and `scripts/run_sat.sh`. Use CaDiCaL 3.1.0 and drat-trim, built from source.
  Proofs are not stored; only CNF hashes are recorded above.

## 6. Verdict

- **Solid:**
  - Lemma P, which reduces q = 9 B0 to one branch and p = 11 B0 to 12 cubes.
  - q = 9 B0 is complete: 1200 models, 7 G-orbits, 5 Stab(R)-classes, all 8 branches run, consistent with Lemma P.
  - Every q = 9 B0 set has an order-3 elation fixing R. Two of the G-orbits are non-additive in their own chart; this
    corrects W43's partial claim. That the symmetry explains existence is heuristic only.
  - q = 5 B0 has no unipotent symmetry (for elations already implied by Fact E; only the regular-unipotent case is
    checked by computation).
  - Fact E (folklore; W9, W14, W11 L4, W31-modcount).
  - p = 7 B0 re-certified with an independent encoding.
- **Data:** Ble2 at q = 9 (partial, not exhaustive) is not uniformly elation-symmetric (29 of the 37 orbits found have
  no order-3 unipotent symmetry fixing R); σ-type additivity not tested.
- **Not achieved:** p = 11 B0 (cube 1 open after 8 min); p = 11 Ble2 (not run); exhaustive Ble2 at q = 9.

**ROUTE TO PROOF: no.** Every q = 9 B0 set carries an order-3 elation fixing R (solid); that this symmetry explains
existence is a heuristic reading. Fact E (folklore) excludes only elation-invariant sets at primes, not B0 sets at
primes, and B0 already exists at the prime 5 with no unipotent symmetry. p = 11 is undecided, Ble2 at q = 9 (partial)
is not uniformly elation-symmetric, and B0 is a special shape (all lines through R of load 2). Nothing here
acts at the centre of the size window for general (1..4)-sets.

## 7. TRIED_LOG entry draft

### W45-b0-ble2-q9-q11 — Exhaustive B0 at q = 9, char-3 additive classification, Ble2 q = 9 partial, B0 p = 11 attempt
- **Wave / dir:** wave 45, 2026-12-13_wave45_b0_ble2_q9_q11
- **Direction:** NO-branch calibration (tangent-free shapes of W34-c1). Sequel to W43-p5-seed-lift.
- **Method & exact parameters:**
  - Lemma P (pigeonhole on δ = (f − g)² over the (q − 1)/2 nonzero squares): up to G, columns 0, 1 = {0, 1}, plus a
    third equal-δ column for B0.
  - Fail-first column enumerator with slope-coverage and forced-slope cap propagation (`enum2.c` / `enum3.c`).
    All 8 column-1 branches at q = 9 (C = 4).
  - G-orbit classification (|G| = 93312) with σ-type (L / X3 / O), additive pairs and δ-coset tests; Stab(R)
    merging by τ_c; search for unipotent symmetries fixing R over all charts.
  - Ble2 at q = 9: 6-minute partial run.
  - p = 11 B0: 12 cubes; cube 1 by enumerator (150 s) and CaDiCaL 3.1.0 with binary DRAT (8 min).
  - p = 7 B0 re-certified (drat-trim VERIFIED, CNF sha256 prefix 309adce95e1afa11).
  - About 48 CPU-min.
- **Outcome:** reviewed (review.md): GO as a solid calibration result after edits 1–7; NO-GO as a route.
  - SOLID: q = 9 B0 complete (completeness rests on enum2.c; orbit–stabiliser check 576 for every orbit). 1200 symmetry-broken models, exactly 7 G-orbits (k = 1: 1, k = 2: 3, k = 3: 1,
    k = 4: 2; |S| = 19..22; stabilisers 12, 6, 2, 1, 12, 12, 6) and 5 Stab(R)-classes. W43's partial 7 orbits were
    already all of them.
  - SOLID: not every G-orbit is char-3 additive (two k = 2 orbits have deg σ = 8). This corrects W43's
    "σ ∈ {linear, x³ + linear}" for G-orbits. Every class has an additive chart (σ linear for k = 1, 2, 3;
    x³ + linear for k = 4) and an order-3 elation fixing R.
  - CORRECTED: "the q = 9 existence of B0 is fully explained by elations" is a heuristic reading only. Fact E excludes
    only elation-invariant sets at primes, not B0 sets at primes; q = 5 B0 sets exist with no unipotent symmetry.
  - SOLID: q = 5 B0 (10 orbits) has no unipotent symmetry (elation part implied by Fact E).
  - Fact E (folklore; W9, W14, W31-modcount): no elation-invariant (1..C)-set at primes p > C. So the q = 9 symmetry
    is invisible at primes.
  - DATA: q = 9 Ble2 (partial, not exhaustive, 343 models, 37 orbits): 29 orbits with no order-3 unipotent symmetry,
    so Ble2 is not uniformly elation-symmetric; σ-type additivity not tested.
  - NOT DECIDED: p = 11 B0 (cube 1 of 12 open after 8 min of CaDiCaL; partial 431 MB proof discarded);
    p = 11 Ble2 not run.
- **Why it stopped:** the q = 9 classification closes the elation-symmetry question for B0, but the decisive prime test
  (p = 11) exceeds the budget. q = 5 already shows a non-additive prime B0 set, and B0 is a special shape. No step
  acts at the centre of the size window.
- **Untried variants:**
  - p = 11 B0, 12 cubes × ≥ 1 h with a further split on column 3 and DRAT per cube.
  - p = 11 Ble2 with the 2-column normalisation and cubes on the excess columns.
  - Exhaustive q = 9 Ble2 (hours), with a σ-type additivity test in every chart (not only elation symmetry), and a
    test of whether its non-elation-symmetric orbits have the μ₃/torus symmetry of the q = 5 seed.
