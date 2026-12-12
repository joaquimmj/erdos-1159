# Wave 33 deepening: W33-type1n-primepowers in characteristic 2 (cap 5 against q = 2^r)

Status: research memo, reviewed (review_deepen.md); the char-2 target "no cap-5 blocking set in PG(2,2^r), r ≥ 3" is REFUTED (Theorem A with Q = 4 for every even r ≥ 4, explicit sets at r = 3, 4, 5); only c*(2) ≥ 5 (no cap-4 set at q = 32, 64, ...) stays open; parity adds nothing beyond the moments; no route to proof. Review edits D1–D3 are applied below.

Directory: `notes/research/2026-12-12_wave33_type1n_primepowers/`. New files only:
- `deepen.md` (this file);
- `deepen_scripts/`, own code. `pg2.py` is a GF(2^r) and PG(2,2^r) incidence module that does not import `gf.py` and does not use the wave-25 code.
- `deepen_certs/`: CNF, DRAT and LRAT files;
- `deepen_e3ext_q32.txt`.

`review.md` is unchanged; `memo.md` was later edited to apply R1–R9 directly. Compute: one core at nice 19, about 55 minutes in total. About 25 minutes of that were lost to two runs that produced no verdict (§6).

Notation as in memo.md: c(Π) is the least cap of a blocking set; c*(p) = sup_r c(PG(2,p^r)).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| E0 | Edits R1–R9 of review.md, written out as corrected statements (§1) | bookkeeping |
| R | The target "no cap-5 blocking set in PG(2,2^r), r ≥ 3" is **false** for every even r ≥ 4 by Theorem A with Q = 4. It is also false at r = 3, 4 (cap-4 sets) and at r = 5 (the 61-point set `PG32_c5`). We re-verified `PG16_c4` (39 points), `PG32_c5` (61) and `PG64_c5` (129) with our own field and incidence code. The PG(2,16) Baer subplane is a 21-point cap-5 set | **solid** (refutation) |
| P | Count-level char-2 parity is implied by the moments. For q ≡ 0 (mod 4) and any S, t_odd ≡ s² (mod 4). The Segre-type identity "every point lies on ≡ s (mod 2) odd lines" holds for every point set. So no parity constraint can cut the moment window. The cap-5 windows are s ∈ [21,65], [43,123] and [88,238] at q = 16, 32, 64 | **solid** (short proof, §3) |
| S | Structure of `PG32_c5`. In suitable coordinates, S = {(0:1:0)} ∪ {(x, a_x + ε + δx) : x ∈ X, ε, δ ∈ F_2}, with \|X\| = 15 (three Frobenius orbits). S is a set of **odd type** with loads {1,3,5}. Its stabiliser contains the order-4 elation group {y ↦ y + ε + δx} and Frobenius (x,y) ↦ (x², y²) (in normalised coordinates) | **solid** (computation, §4) |
| S' | The Frobenius-invariant "span(1,x)-fibre" shape: SAT at q = 32 (also an 81-point odd-type cap-5 set), UNSAT at q = 64 (62 s) and at q = 128 (14 s). With the optional fibres at x = 0, 1 and ℓ∞ added, q = 128 gave no verdict in 600 s | **data** (solver verdicts, uncertified) |
| G | No blocking subset of S_B with cap ≤ 5 at q = 16, 32, 64, and none with cap ≤ 4 at q = 16. These are UNSAT with DRAT proofs verified by drat-trim, and LRAT proofs verified by lrat-check at q = 16, 32 | **solid** (certified) |
| b | "DRAT for cap 5 at q = 16 with no shape restriction" does not exist, because that instance is SAT (Baer subplane, `PG16_c4`). The meaningful unconstrained targets are cap 4 at q = 32 and 64. They were not run (budget) | — |
| E3' | f F_2-linear, g arbitrary, at q = 32: the reduction to 231 orbits (200 with all weights ≤ 2) was computed. No SAT verdict was obtained, because the CaDiCaL interrupt was not honoured. q = 128 was not attempted: about 4·10^7 orbit representatives | **no verdict** |

**ROUTE TO PROOF: no.** In characteristic 2, cap 5 forbids nothing: cap-5 sets exist for every even r (proof) and at r = 3, 5 (witnesses). The proposed theorem shape "cap C forbids a characteristic" therefore cannot hold with C = 5, p = 2. The only char-2 statement left in that shape is about cap 4 (c ≥ 5 for large r). Count-level parity (P) is provably useless for it.

## 1. Edits R1–R9 (memo.md as corrected; these edits have since also been applied to memo.md)

- **R1.** Theorem B gives a written proof and witnesses for c(PG(2,2^r)) ≤ 6, which ISW reported without proof in the repo. W1-B02's "14" was the PBD cap bound 2·c(Π) + 2 with c = 6 taken from ISW. It was never a bound c ≤ 14, so B does not "replace a bound 14". It makes that input to W1-B02 proved within the repo.
- **R2.** For p = 3 the two-additive-graph mechanism was already in W25-nondesarguesian §3, with witnesses `PG27_c4` and `PG243_c4`. Bruen–Fisher is listed in PRIOR_ART as read. Theorem A's prior-status claim is restricted to p ≥ 5 and Q = 4. The q = 81 case (Q = 3, ν a non-square) also explains why W25's ±ℓ ansatz failed at r = 4: −1 is a square in F_81.
- **R3.** "All examples sit at |S| = 2q" is false: S_B has 3q − 1 points. For p = 3, C = 4, the size 2q is the centre of the cap-4 window, so "lower edge" applies only for large C.
- **R4.** Prop. D. Linear blocking sets have a load ≥ p + 1. For additive two-graph sets, the memo's proof gives only a load ≥ p. The step to p + 1:
  - take m ∈ D_f and b ≠ 0 in Im(f − m);
  - if g − m is bijective, the line contains p^k points of graph(f) plus one distinct point of graph(g);
  - if m ∈ D_g as well, then (1:m:0) ∈ S by E1;
  - either way the load is ≥ p^k + 1 ≥ p + 1.
- **R5.** E3 is exhaustive (review): over all 2^25 F_2-linear maps at q = 32, the minimum of |D_f| with weights ≤ 2 is 19 (2,152,640 maps). |D_f| = 17 occurs only with maximum weight 3 (615,040 maps) or 4 (30,752). Consequence, labelled **solid (exhaustive computation)**: no additive two-graph set at q = 32 has cap 5. Scope: f, g F_2-linear, graphs meeting only at the origin, the rest of S on ℓ∞. The reviewer's code is not in `scripts/`. q = 128 stays untried.
- **R6.** In E2, k = k' = 1 for m ∈ D_f ∩ D_g uses Im(f−m) ∩ Im(g−m) ≠ {0}. This holds since the codimension is ≤ 4 < r once r ≥ 5.
- **R7.** p = 3: the cap-4 sets "necessarily use some load in {2,3}".
- **R8.** AGY arXiv:2510.15332 states Boros k ≤ p+2, Bruen–Fisher k ≤ 5 and ISW k ≤ 6 (r even) / 7 (r odd) in the convention "every line meets B in fewer than k points". These are caps p+1, 4, 5 and 6 here; the two conventions differ by one. Nothing is claimed as new.
- **R9.**
  - The crossover and "PG(2,p²) looks like PG(2,p)" are heuristic.
  - c(PG(2,13)) = 5 comes from the Q13 pipeline, whose human-review audit items are pending.
  - G: q = 8 exhaustive (review); q = 16, 32, 64 now certified (§5).

## 2. The target is refuted (solid)

The brief asked for "no cap-5 blocking set in PG(2,2^r), r ≥ 3". It also named its own falsifier: any cap-5 set at q ≥ 32.

1. **Every even r ≥ 4 (proof).** Theorem A with Q = 4 (e = 2, e | r, e < r) gives S_A of size 2q with loads {1,2,3,4,5}. This holds for every q = 4^s, s ≥ 2, so the statement fails for infinitely many r. The proof is memo.md §1, confirmed in review.md.
2. **Witnesses, re-verified independently** (`deepen_scripts/verify_witnesses.py`):
   - the files of `../2026-12-12_wave25_nondesarguesian/witnesses/` are decoded with that directory's field modulus (x^5+x^3+1 at q = 32);
   - every load is recomputed with our own `pg2.py` (projective dot products).

   | witness | q | \|S\| | load histogram | cap |
   |---|---|---|---|---|
   | PG16_c4 | 16 | 39 | {1:117, 2:39, 4:117} | 4 |
   | PG32_c5 | 32 | 61 | {1:678, 3:280, 5:99} | 5 |
   | PG64_c5 | 64 | 129 | {1:2037, 2:1326, 3:126, 4:42, 5:630} | 5 |
   | PG64_c6 | 64 | 191 | {1:2, 2:3025, 3:63, 4:126, 6:945} (= S_B) | 6 |

   In addition, the Baer subplane PG(2,4) ⊂ PG(2,16) is blocking with loads {1,5}, so it is a 21-point cap-5 set.

   At r = 3 there is also a blocking set with maximum load exactly 5 (19 points, found by the reviewer with SAT;
   review_deepen.md), so the refutation does not depend on reading "cap 5" as "cap ≤ 5".
3. **Reading of task (a).** "c(PG(2,2^r)) ≥ 5" means "no cap-4 set", which is a different statement from "no cap-5 set". Cap-4 sets exist at r = 3, 4 (c(PG(2,8)) = c(PG(2,16)) = 4). c(PG(2,32)) and c(PG(2,64)) lie in {4,5}. So "c ≥ 5 for all large r" is open and consistent with the data. Nothing here proves it.

## 3. Proposition P: char-2 parity adds nothing at the count level (solid)

**Setting.** S ⊆ PG(2,q), q = 2^r, s = |S|, x_L = |S ∩ L|, t_i = #{L : x_L = i}, t_odd = Σ_{i odd} t_i.

**(i) Pointwise identity.** For each point P, Σ_{L ∋ P} x_L = s + q·[P ∈ S] ≡ s (mod 2). Hence every point lies on ≡ s (mod 2) lines of odd load. Equivalently, the odd-line vector Σ_{P ∈ S} (pencil of P) lies in the binary code of the dual plane, which has dimension 3^r + 1. This holds for **every** point set, blocking or not, with any cap.

**(ii) Count level.** For integers x, x² ≡ [x odd] (mod 4). The two moment identities Σ x_L = s(q+1) and Σ x_L(x_L − 1) = s(s−1) give

  t_odd ≡ Σ x_L² = s(s−1) + s(q+1) = s² + sq ≡ s² (mod 4), for 4 | q.

So t_odd mod 4 is already determined by s. Any count-level parity condition derived from (i) (the weight of the odd-line vector, its parity, its residue mod 4) is a consequence of the moment equations. The moment solution space for caps 1..C is s plus the kernel of the 3 × C Vandermonde-type system. Its kernel vectors (third differences) change t_odd by multiples of 4, which is consistent.

**(iii) The windows are nonempty.** Σ(x−1)(x−5) ≤ 0 gives s² − (5q+6)s + 5(q²+q+1) ≤ 0, i.e. s ∈ [(5q+6 ∓ √(5q²+40q+16))/2]:
- q = 16: [21, 65];
- q = 32: [43, 123];
- q = 64: [88, 238].

Witnesses lie inside: 21 (Baer) and 39 at q = 16, 61 at q = 32, 129 at q = 64. For type (1,3,5) the t-vector is unique given s: t5 = (s² − (3q+4)s + 3(q²+q+1))/8, and t3 ≥ 0 gives the same window. At s = 2q − 3 this yields t5 = (q² − 8q + 24)/8 and t3 = (q² + 4q − 32)/4, which are integral and nonnegative for every q = 2^r ≥ 8. So the odd-type count of `PG32_c5` is feasible in every characteristic-2 plane.

**Consequence.** A char-2 obstruction to small caps must use the structure of the odd-line codeword (which pencil sums occur), not its counts. Parity is "maximally satisfied" by the r = 5 data: `PG32_c5` and KNUTH32_c5 (W25) are both of odd type, with loads {1,3,5}.

## 4. Structure of PG32_c5 and a structured search (solid structure; search results are data)

**Structure** (`analyse32.py`, `analyse32b.py`, `stab32.py`, `normal32.py`; normalised data in `deepen_scripts/pg32_normal.json`).
- Field F_32 = F_2[t]/(t^5+t^3+1).
- One point O ∈ S lies on 15 lines of load 5 and 18 of load 1. It is O = (0:1:0) in the wave-25 coordinates, and S ∩ ℓ∞ = {O}.
- The 60 affine points lie on 15 vertical lines x ∈ X, 4 per line. Each fibre is a 2-dimensional F_2-affine subspace.
- Inside the family (x,y) ↦ (a x^{2^i}, b y^{2^i} + c x^{2^i} + d), the stabiliser has order 20. The normalising map x' = 25x, y' = 31y makes it contain:
  - E = {(x,y) ↦ (x, y + ε + δx) : ε, δ ∈ F_2}, order 4. These are elations with centre O;
  - Frobenius (x,y) ↦ (x², y²).
- Hence in normalised coordinates every fibre is a_x + span_{F_2}(1, x):

  S = {(0:1:0)} ∪ {(x, a_x + ε + δx) : x ∈ X, ε, δ ∈ F_2}, X = Frobenius orbits of t, t^7, t^11 (as log_t).

- Equivalently, the affine part is {(x,y) : x ∈ X, (y²+y)² + (x²+x)(y²+y) = h(x)}, with h(x) = 1 on the orbit of t, h = 0 on the orbit of t^7, and h irregular on the orbit of t^11.
- No monomial or trace description of X or of h was found.

**Lemma (solid, elementary).** For S of this shape, the vertical lines have load 1 or 5 and ℓ∞ has load 1. The line y = mx + b has load n(m,b) = #{x ∈ X : a_x + mx + b ∈ {0, 1, x, x+1}}. For fixed b, this is the multiplicity of m in the multiset ⋃_{x∈X} ((a_x+b)/x + span(1, 1/x)). So the whole cap-5 problem reduces to a covering problem by 4-sets that depend on x.

**Search** (`shape_search.py r C frob [extra]`, CaDiCaL 1.5.3 via pysat, field modulus x^r + ... from `pg2.PRIM`):

| q | Frobenius-invariant shape | result |
|---|---|---|
| 32 | yes | SAT in 0.1 s: \|X\| = 20, \|S\| = 81, hist {1:453, 3:400, 5:204}, again odd type. A = [(2,0),(3,4),(4,0),(5,16),(6,2),(8,2),(10,4),(12,27),(13,0),(14,16),(16,0),(17,13),(19,27),(20,4),(22,13),(25,27),(26,2),(27,0),(29,16),(30,13)] (pairs (x, a_x), modulus x^5+x^2+1), re-checked by `pg2` |
| 64 | yes | UNSAT, 62 s (r even: cap 5 is anyway covered by Theorem A) |
| 128 | yes | UNSAT, 14 s |
| 128 | yes, plus optional E-orbits {(0,0),(0,1)}, {(1,0),(1,1)}, {(1:0:0),(1:1:0)} | no verdict (600 s timeout) |

These are solver verdicts without certificates. The structured lift of the q = 32 example to q = 128 fails in its most symmetric form. So whether c(PG(2,128)) ≤ 5 remains open; ISW's reported odd-r bound is 6.

## 5. Certificates for G (solid)

`deepen_scripts/subsetB_drat.py r C prefix` uses our own encoding: one variable per point of S_B (c = 1, t, 1+t), and for every line of PG(2,q) "≥ 1 chosen point and ≤ C" (sequential counter). Proofs come from CaDiCaL (pysat `with_proof`). drat-trim and lrat-check were compiled from the public drat-trim sources and are not stored in the repo.

| q | C | vars / clauses | verdict | DRAT (drat-trim) | LRAT (lrat-check) |
|---|---|---|---|---|---|
| 16 | 5 | 47 / 318 | UNSAT | s VERIFIED | c VERIFIED |
| 16 | 4 | 407 / 903 | UNSAT | s VERIFIED | c VERIFIED |
| 32 | 5 | 95 / 1274 | UNSAT | s VERIFIED | c VERIFIED |
| 64 | 5 | 191 / 5106 | UNSAT | s VERIFIED | — |

The files are in `deepen_certs/` (`subsetB_r{4,5,6}_C*.cnf/.drat/.lrat`). SHA-256 of the CNF files:
- r4_C5: d31991319a2f28ff…;
- r4_C4: 11161a5feb786016…;
- r5_C5: e9972beeb3638fa9…;
- r6_C5: 7b83412acef05efd….

So "S_B contains no blocking subset of cap ≤ 5" is now certified for q = 8 (exhaustive, review), 16, 32 and 64.
The reviewer extended the scope to every triple {c1, c2, c1+c2} at q = 16 and 32 (solver verdicts, not certified). Meaning: Theorem B's 6 cannot be lowered by deleting points. It says nothing about c, since other cap-5 sets exist (§2).

## 6. E3 extension (no verdict)

`deepen_scripts/e3_ext.py`, q = 32.
- **Reduction.** A shear removes the x-term, so f = Σ_{i=1}^{4} a_i x^{2^i}. The orbits under x ↦ ax, y ↦ dy and Frobenius number 231 nonzero orbits (f = 0 gives a full line, load 33). Of these, **200** have all weights ≤ 2; the others put ≥ 8 graph points on a line.
- **What was run.** One SAT instance per orbit, asking for an arbitrary g (one-hot 32 × 32) and I ⊆ ℓ∞ with cap 5.
- **Result: no verdict.** The interrupt-based per-instance timeout is not honoured by CaDiCaL in pysat (memo.md §6 noted the same), so the first instance ran until the outer timeout. Two runs (about 25 min) produced only the orbit counts (`deepen_e3ext_q32.txt`).
- **Fix for a rerun.** Write each CNF to disk and run the solver under an outer `timeout`.
- **q = 128.** Not attempted. After the shear, f has 6 coefficients, so 2^42 maps. The scaling and Frobenius group has order 127²·7, which leaves about 4·10^7 orbits: too many for this budget.

## 7. Assessment

1. **The brief's falsifier fires.** Cap 5 occurs in characteristic 2 for all even r (theorem) and at r = 3, 4, 5 (witnesses). "Cap C forbids a characteristic" is false for (C, p) = (5, 2), and also for (4, 3) since c*(3) = 4. The best one could hope for in characteristic 2 is "cap 4 is impossible for large r", i.e. c*(2) ≥ 5. Even that would not be of the needed form: it would be a statement about one characteristic, with C = c*(p) − 1.
2. **The NO-direction shape needs the growth of c with the characteristic**, i.e. cap C ⇒ p ≤ F(C). The char-2 case cannot be its "smallest instance". In characteristic 2 the true value c*(2) ∈ {4,5,6} is a fixed number. Any proof there is a classification-type statement about one prime and does not scale with C.
3. **What is new here (not found in the repo or in the literature read):**
   - `PG32_c5` is, up to coordinates, an E-invariant (order-4 elation group), Frobenius-invariant odd-type set with span(1,x) fibres;
   - a second set of this kind (81 points) exists at q = 32;
   - the shape dies at q = 64 and 128 under full Frobenius invariance (uncertified);
   - Proposition P: parity is moment-implied;
   - the certificates for G.
4. **Window position.**
   - The odd-type sets sit at s = 2q − 3 and s = 2.5q, inside the cap-5 window [1.38q, 3.62q] and near its lower-middle.
   - S_A sits at 2q.
   - Nothing here touches primes. Every mechanism used (F_2-subspace fibres, elations, Frobenius) is characteristic-p structure that does not exist at p > C.

## 8. TRIED_LOG entry draft

### W33-type1n-primepowers-deepen — Characteristic 2, cap 5: refutation of "no cap-5 for r ≥ 3", parity lemma, PG32_c5 structure, certified S_B subsets
- **Wave / dir:** wave 33 (deepening), 2026-12-12_wave33_type1n_primepowers (`deepen.md`, `deepen_scripts/`, `deepen_certs/`)
- **Direction:** NO-lens (inverse step "cap C ⇒ char ≤ F(C)", smallest case p = 2) / YES-structure in characteristic 2
- **Method & exact parameters:**
  - R1–R9 of review.md applied as written corrections: the W1-B02 "14" was the PBD bound 2·6+2 from ISW, not c ≤ 14; W25 §3 already had the p = 3 two-graph mechanism.
  - Independent re-check of the W25 witnesses PG16_c4, PG32_c5, PG64_c5 and PG64_c6 with our own GF(2^r) incidence code.
  - Parity lemma for q ≡ 0 (mod 4).
  - Structure analysis of PG32_c5: stabiliser search over semilinear maps fixing the vertical direction, and normalisation.
  - CaDiCaL search of the Frobenius-invariant span(1,x)-fibre shape at q = 32, 64, 128.
  - DRAT/LRAT certificates (drat-trim, lrat-check) for "no cap ≤ 5 subset of S_B" at q = 16, 32, 64 and "no cap ≤ 4" at q = 16.
  - E3 extension at q = 32 (f additive, g arbitrary): reduced to 200 orbits, no SAT verdict.
- **Outcome:**
  - SOLID: "no cap-5 blocking set in PG(2,2^r), r ≥ 3" is false for every even r ≥ 4 (Theorem A, Q = 4) and at r = 3, 4, 5 (witnesses). The Baer subplane is a 21-point cap-5 set at q = 16.
  - SOLID: char-2 parity identities are consequences of the moments (t_odd ≡ s² mod 4), so they cannot cut the cap-C windows: [21,65], [43,123] and [88,238] at q = 16, 32, 64.
  - SOLID (computation): PG32_c5 = {(0:1:0)} ∪ {(x, a_x + ε + δx) : x ∈ X} in normalised coordinates, of odd type with loads {1,3,5}. Its stabiliser contains the elations y ↦ y + ε + δx and Frobenius.
  - DATA: the Frobenius-invariant shape is SAT at q = 32 (also 81 points), UNSAT at 64 (62 s) and at 128 (14 s), with no certificate. The variant with extras at q = 128 timed out after 600 s.
  - SOLID: no blocking subset of S_B with cap ≤ 5 at q = 16, 32, 64, and none with cap ≤ 4 at 16. All DRAT-verified; LRAT-verified at 16 and 32.
- **Why it stopped:**
  - In characteristic 2, cap 5 forbids nothing, so the "first theorem of the form cap C forbids a characteristic" cannot be (C, p) = (5, 2).
  - The only remaining char-2 question (c*(2) ≥ 5, i.e. no cap 4 for large r) is a single-prime statement. Count-level parity cannot touch it (Prop. P).
  - Everything used is F_p-subspace structure, which is invisible at p > C (W12-otherfamily, AGY arXiv:2510.15332 on definable sets).
- **Prior art cited:**
  - W1-B02 (PBD bound 14 = 2·6+2);
  - W25-nondesarguesian §3 and its witnesses;
  - Illés–Szőnyi–Wettl 1991 (reported caps 5 for r even and 6 for r odd; not read);
  - AGY arXiv:2510.15332 (classical bounds in the "fewer than k" convention).
- **Untried variants:**
  - cap 4 at q = 32 and q = 64 with no shape restriction (cube-and-conquer with DRAT);
  - cap 5 at q = 128 by orbit local search with the order-4 elation group E only (no Frobenius);
  - E3 extension rerun with an outer per-instance timeout;
  - a classification of odd-type (1,3,5) sets of size 2q−3 in PG(2,2^r);
  - reading ISW 1991 for their odd-r construction.
