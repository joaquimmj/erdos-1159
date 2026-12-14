# Adversarial review of deepen.md (W33-type1n-primepowers, char 2 / cap 5)

Reviewer: independent reviewer, 2026-12-12. One core, nice 19, about 20 CPU-min. I wrote my own code in a scratch directory and committed none of it; it is described below so anyone can rerun it. `deepen.md`, `memo.md` and `review.md` were not modified.

## Independent tools

- **Field and load counter (`indep.py`).**
  - GF(p^h) built from base-p digit vectors. The modulus is chosen by the same rule as wave-25 `planes._irreducible` (lexicographically first primitive polynomial), re-implemented, not imported.
  - Multiplication uses log/exp tables.
  - Loads are counted over all q²+q+1 lines: every (m,b) affine line, the verticals, and ℓ∞.
  - It imports nothing from the repo (`gf.py`, `planes.py` and `pg2.py` are not used).
- **SAT.** pysat 1.9 with CaDiCaL 1.5.3.
- **Proof checkers.** drat-trim and lrat-check, compiled from the public source into the scratch directory.

## Checks run

1. **Wave-25 witnesses**, decoded as v = x·q+y with point q²+i = slope i (i = q is the vertical direction). My code picked these moduli independently: x⁵+x³+1 at q = 32 and x⁶+x⁵+1 at q = 64.

   | witness | \|S\| | histogram | cap |
   |---|---|---|---|
   | PG9_c4 | 22 | {1:30, 2:27, 4:34} | 4 |
   | PG27_c4 | 54 | {1:470, 2:27, 3:52, 4:208} | 4 |
   | PG16_c4 | 39 | {1:117, 2:39, 4:117} | 4 |
   | PG25_c5 | 45 | {1:450, 3:120, 4:45, 5:36} | 5 |
   | PG32_c5 | 61 | {1:678, 3:280, 5:99} | 5 |
   | PG64_c5 | 129 | {1:2037, 2:1326, 3:126, 4:42, 5:630} | 5 |
   | PG64_c6 | 191 | {1:2, 2:3025, 3:63, 4:126, 6:945} | 6 |

   All are blocking, and the four char-2 histograms equal deepen §2 exactly.

2. **Theorem A rebuilt from its definition.** ν is the first element that is not a (Q−1)-th power.

   | p | q | Q | \|S_A\| | histogram | cap |
   |---|---|---|---|---|---|
   | 3 | 9 | 3 | 18 | {1:50, 2:9, 3:16, 4:16} | 4 |
   | 3 | 27 | 3 | 54 | {1:470, 2:27, 3:52, 4:208} | 4 |
   | 3 | 81 | 3 | 162 | {1:4322, 2:81, 3:160, 4:2080} | 4 |
   | 3 | 81 | 9 | 162 | — | 10 |
   | 2 | 16 | 4 | 32 | {1:127, 2:91, 3:15, 4:10, 5:30} | 5 |
   | 2 | 64 | 4 | 128 | {1:2039, 2:1387, 3:63, 4:42, 5:630} | 5 |
   | 2 | 256 | 4 | 512 | {1:32727, 2:21931, 3:255, 4:170, 5:10710} | 5 |
   | 2 | 64 | 8 | 128 | — | 9 |

   All sets are blocking. I also re-derived the proof for Q = 4:
   - G is the set of cubes, and 3 | 4^s − 1, so G is a proper subgroup.
   - For m ∈ G, ker(x⁴ − mx) = x₀·F₄. For m ∉ G, it is 0.
   - G ∩ νG = ∅.
   - So the line loads are in {1,2,3,4,5}, and this holds for every s ≥ 2.

3. **Baer subplane PG(2,4) ⊂ PG(2,16)** (coordinates in F₄ = {0, 1, g⁵, g¹⁰}): 21 points, histogram {1:252, 5:21}. It is a cap-5 blocking set.

4. **q = 8, full-plane SAT.** A cap ≤ 4 blocking set exists (23 points, loads {1,2,3,4}). A blocking set with maximum load exactly 5 also exists (19 points). So r = 3 refutes the target under either reading of "cap 5" (≤ 5 or exactly 5).

5. **PG32_c5 structure, from the raw witness.**
   - Under x' = 25x, y' = 31y (field x⁵+x³+1), the affine part equals `pg32_normal.json` exactly.
   - The only point at infinity is the vertical direction (0:1:0).
   - Every fibre is a_x + span_F₂(1,x).
   - The set is invariant under (x,y) ↦ (x², y²).
   - X (as log_t) is the union of three Frobenius orbits: {1,2,4,8,16}, {7,14,19,25,28} and {11,13,21,22,26}.
   - Every load is odd.
   - The type-(1,3,5) formula t5 = (s² − (3q+4)s + 3(q²+q+1))/8, t3 = (q²+4q−32)/4 at s = 2q−3 gives 99 and 280, which match.

6. **81-point set (field x⁵+x²+1)** rebuilt from the listed pairs (x, a_x):
   - 81 points, histogram {1:453, 3:400, 5:204};
   - Frobenius-invariant;
   - the formula gives t5 = 204 and t3 = 400, which match.

7. **Shape search, own encoding.**
   - One variable per Frobenius orbit of (x, coset of span(1,x)), at most one coset per x, and one constraint 1 ≤ n(m,b) ≤ 5 per Frobenius orbit of lines.
   - Results:
     - q = 32: SAT in 0.1 s. The model is a 61-point set with the PG32_c5 histogram {1:678, 3:280, 5:99}.
     - q = 128: UNSAT in 2.4 s (1.4M vars, 3.1M clauses).
     - q = 64: UNSAT in 231 s (200k vars, 439k clauses).
   - Not certified, like deepen's own runs.

8. **G certificates.**
   - I rebuilt the three cap-5 CNFs with my own field and incidence, using the same moduli and the same point-index order. My clause sets are **identical** to `deepen_certs/subsetB_r{4,5,6}_C5.cnf` (318, 1274 and 5106 clauses: one positive clause per line, plus one negative 6-clause per load-6 line).
   - drat-trim gives `s VERIFIED` for all four stored DRAT files. lrat-check gives `c VERIFIED` for the three stored LRAT files.
   - The SHA-256 prefixes match §5.
   - For q = 16, C = 4, the stored CNF uses a sequential counter. I therefore produced my own direct encoding (forbidding every 5-subset of a load-6 line) and my own DRAT proof. drat-trim verified it.
   - **Scope check (new).** G holds for the specific triple (1, t, 1+t). Up to scaling, every triple {c1, c2, c1+c2} has c1 = 1. I ran all 7 classes at q = 16 and all 15 at q = 32: every one is UNSAT for cap ≤ 5 (solver verdicts). So "no cap ≤ 5 subset" holds for every S_B at q = 16 and 32, not only for the certified triple.

9. **Proposition P, re-derived.**
   - Pointwise: Σ_{L∋P} x_L = s + q[P ∈ S].
   - x² ≡ [x odd] (mod 4).
   - Σx² = s(s−1) + s(q+1) = s² + sq ≡ s² (mod 4) when 4 | q.
   - Window: the discriminant is 5q²+40q+16, which gives [21,65], [43,123] and [88,238].
   - Extra check: by inclusion–exclusion, the weight of Σ_{P∈S} pencil(P) satisfies, for example, w ≡ s(q+1) − s(s−1) + 4Σ_L C(x_L,3) (mod 8). Every such congruence is an identity in the counts of collinear tuples, so it holds automatically for every set. This supports P's conclusion that count-level parity carries no information.

10. **Literature.**
    - arXiv:2510.15332 (fetched today) states:
      - Boros: k ≤ p+2;
      - Bruen–Fisher: k ≤ 5;
      - ISW: "k ≤ 6 if r even, k ≤ 7 if r odd".
    - These use the "fewer than k" convention, so they are caps p+1, 4, 5 and 6 here, as deepen R8 says.
    - PRIOR_ART records Illés–Pisinger ρ = 4 at q = 8, which agrees with check 4.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| E0 | R1–R9 written out as corrected statements | **CONFIRMED** | They match review.md's required edits. memo.md is unchanged, as deepen says. |
| R | The target "no cap-5 set in PG(2,2^r), r ≥ 3" is false: every even r ≥ 4 by Theorem A (Q = 4), and r = 3, 4, 5 by explicit sets | **CONFIRMED** | Proof re-derived. S_A rebuilt at q = 16, 64, 256. Witnesses re-verified. Baer set checked. Minor point: the r = 3 case is stated only via a cap-4 set, i.e. the "cap ≤ 5" reading. I added an exact-cap-5 set at q = 8 (19 points), so the refutation holds under both readings. The brief's falsifier (a cap-5 set at q ≥ 32) fires through PG32_c5 and PG64_c5 / S_A. |
| §2.3 | c(PG(2,32)) and c(PG(2,64)) are in {4,5}; "c ≥ 5 for large r" is open | **CONFIRMED** | The lower bound is the moment bound c ≥ 4. The upper bound comes from the witnesses. |
| P | t_odd ≡ s² (mod 4) for 4 \| q; the pointwise rule holds for every set; the windows are nonempty; the (1,3,5) counts are feasible at s = 2q−3 for every q ≥ 8 | **CONFIRMED** | Every line re-derived. The statement is correct but close to a tautology: it shows that count-level parity is automatic, not that "parity" is useless. Higher-order inclusion–exclusion congruences are also automatic (check 9). The label "solid" is fine. |
| S | PG32_c5 equals {O} ∪ {(x, a_x + span(1,x)) : x ∈ X} in normalised coordinates; X is three Frobenius orbits; odd type {1,3,5}; the stabiliser contains E and Frobenius | **CONFIRMED** | Coordinate change, fibres, Frobenius invariance and orbits checked from the raw witness. E-invariance follows from the shape. I did not re-check the exact stabiliser order 20 (only containment). The §0 wording "order-5 Frobenius twist" should simply say Frobenius: plain (x,y) ↦ (x²,y²) is a symmetry in normalised coordinates. |
| Lemma §4 | Loads in this shape reduce to n(m,b) = #{x ∈ X : a_x + mx + b ∈ span(1,x)} | **CONFIRMED** | Elementary. It implicitly needs 0 ∉ X for the 1/x rewriting, which holds because X ⊆ F_q \ F₂. |
| S' | Frobenius-invariant shape: SAT at q = 32 (with an 81-point set), UNSAT at q = 64 and 128; the q = 128 run with extras gave no verdict | **REPRODUCED (q = 32 SAT; q = 64, 128 UNSAT)**, uncertified | The 81-point set is verified. The label "data" is correct. |
| G | No cap ≤ 5 subset of S_B at q = 16, 32, 64; no cap ≤ 4 at q = 16; certified | **CONFIRMED (certified)** | CNFs identical to my independent rebuild. All DRAT and LRAT proofs re-verified, plus my own C = 4 proof. Extended to every c-triple at q = 16 and 32 (solver verdicts). |
| b | No unconstrained cap-5 certificate can exist at q = 16 | **CONFIRMED** | The instance is satisfiable (Baer, PG16_c4, S_A). |
| E3' | q = 32 extension: 231 / 200 orbits, no verdict | **ACCEPTED as no verdict** | Nothing is claimed. The orbit counts were not re-derived; the summary does not rely on them. |
| §7 | "Cap C forbids a characteristic" fails for (5,2) and (4,3); what remains is the single-prime question c*(2) ≥ 5; the tools are F_p-subspace structure | **CONFIRMED** | c*(3) = 4 is consistent with check 2 (cap-4 sets at q = 9, 27, 81). The assessment is logically sound. |
| Novelty | E-invariant normal form of PG32_c5, the 81-point set, Prop. P, the certificates | **acceptable** | These are modest, labelled facts. None advances the main problem. |

## Required edits (minor)

- **D1.** In §0, row S: replace "order-5 Frobenius twist" with "Frobenius (x,y) ↦ (x², y²) (in normalised coordinates)". Alternatively, state the twist explicitly.
- **D2.** In §2.1: add that r = 3 also has a blocking set with maximum load exactly 5 (19 points, reviewer SAT). Then the refutation does not depend on reading "cap 5" as "cap ≤ 5".
- **D3.** In §5: add that the scope extends to every triple {c1, c2, c1+c2} at q = 16 and 32. This is a reviewer solver verdict, not certified.

## Hygiene

- deepen.md touched only new files.
- Certificates, scripts and outputs are present.
- Timeouts and no-verdict runs are reported honestly.
- There is no git action.

## GO / NO-GO

**GO.** Every solid claim survived independent recomputation and proof re-derivation, and the certificates re-verify. The negative conclusion is correct.

SURVIVES AS ROUTE TO PROOF: no — cap 5 (and even cap 4) occurs in characteristic 2 for all even r (Theorem A, Q = 4, re-proved) and at r = 3, 4, 5 (independently re-verified sets), so "cap C forbids a characteristic" fails at (5,2); count-level parity is automatic; the remaining question c*(2) ≥ 5 is about one prime and does not scale with C, and every tool used is F_p-subspace structure that is invisible once p > C.
