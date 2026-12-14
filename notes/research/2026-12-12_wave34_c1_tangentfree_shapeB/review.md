# Adversarial review: W34-c1 tangent-free branch (shape B), C = 4

Reviewer scope: memo.md, every script in scripts/, out/runs.txt, the three witness files, TRIED_LOG.md, and
BARRIERS_INDEX.md. The W33-synthesis memo was grep-checked. Independent code (scratch, not committed):
- my own GF(p^k) tables, built from polynomial tuples;
- my own B0 encoding: naive subset clauses, no totalizers, with optional symmetry breaking, solved with pysat Cadical153;
- my own char-3 family recount.
About 6 CPU-min, 1 core, nice 19.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Lemma 1: tangent-free R ∉ S ⇒ s ≥ 2q+2, ε = s−2q−2 | **CONFIRMED** (trivial) | The q+1 lines through R partition S. |
| 2 | Lemma 2: Σ_b(4−x)(x−1) = 4q−P_m, independent of i_m; Σ_m P_m = 4q(q−1); hence Σ = 4q, exactly 2q defect lines, D(m) = 2q−P_m/2 | **CONFIRMED** (re-derived by hand). **PARTIAL REPEAT** | This is the W33-synthesis per-direction identity D(m) = 2p − R(m)/2 (memo §5 attack 2), there for shape A. Here the slope set I is arbitrary, and the only new point is that the i_m terms cancel. The memo does not cite W33-synthesis. It also holds on the q = 5 and q = 9 witnesses (Σ = 20 and 36). |
| 3 | Whole-plane sum 4q + 2q + (4−k)(k−1) | CONFIRMED | Each column has load 2 and contributes 2; ℓ∞ contributes (4−k)(k−1). |
| 4 | "C3 Bhatia–Davis equality refuted" (mean 4/q, not 0) | CONFIRMED as arithmetic | The C3 memo itself does not mention Bhatia–Davis (grep). The claim being refuted is only in the brief/critic text, so the memo should quote it exactly. |
| 5 | Lemma 3(i): n₂+2n₃+3n₄ = q(1+i_m); 3 ∤ q ⇒ D(m) ≥ 1 | **CONFIRMED** | It holds for every k, not only k = 2. Novelty is modest: it is the standard mod-3 type-(1,4) argument (W14-tangents-M3, W6-arith-B point-profile mod 3). |
| 6 | Lemma 3(ii): w_Q ≡ 2q+k−2 (mod 3); with k = 2 and 3 ∤ q every affine point is on a defect line; w_Q ≥ 2 if q ≡ 1 (mod 3) | CONFIRMED | The column through Q has load 2 (R ∉ S) and contributes 1. |
| 7 | "No obstruction" from the profile D ≡ 2 with (n₂,n₃) = (0,2)/(2,0) | CONFIRMED as stated, but **scope overstated** | Checked: the residues hold, Σ D = 2q, and the summed point inequality 4Σ_{i=0}n₃ + 3Σ_{i=1}n₃ ≥ Σ_{i=1}D is right. It only shows that the *aggregated* necessary conditions are consistent; per-point and higher-moment constraints were not tested. Say "no obstruction at the level of per-direction residues + second moments + summed point residues". |
| 8 | "The q = 9 witness has exactly this profile shape … (1,1)" / TRIED_LOG: "the q = 9 profile D ≡ 2 is compatible with primes" | **WRONG AS WORDED** | dprofile on t_9_B0: every slope has (n₂,n₃) = (1,1), so n₂+2n₃ = 3 ≡ 0. That violates Lemma 3(i) whenever 3 ∤ q. Only "D ≡ 2" carries over to primes; the q = 9 split does not. The right prime calibration is the q = 5 witness (row 10). |
| 9 | Type-(1,4) set of size 2q+2 impossible for every q | CONFIRMED | Internal points give 2q+1 ≡ 0, external points give q+1 ≡ 0 (mod 3). This is also Tallini Scafati (n−m ∣ q), so the "char 3 included" remark is fine. The "≈ 3q defects" figure follows from Lemma 2, not from this. |
| 10 | Table row q = 5, B0: "SAT, but k = 1: ℓ∞ is a tangent through R" (lead summary also implies no ε = 0 set at q = 5) | **MISLEADING — REFUTED in spirit** | My independent B0 encoding with exactly 2 slope points finds an **ε = 0 tangent-free (1..4)-set at the prime q = 5** in 0.0 s. Witness: affine (0,0),(0,1),(1,2),(1,4),(2,3),(2,4),(3,3),(3,4),(4,3),(4,4); slopes (3),(4); \|S\| = 12 = 2q+2. Re-checked with the memo's own plane.py: loads in [1,4], all 6 lines through R have load 2. D(m) = 1, 1, 2, 4, 2, so Σ = 10 = 2q and Lemma 3 holds. This is only CaDiCaL's first witness, and it happened to have k = 1. The exact branch is SAT at the smallest prime, so q = 9 is not the only ε = 0 calibration. Kill criterion (prime ≥ 11) unaffected. |
| 11 | p = 7 B0 UNSAT (LRAT + DRAT) | **CONFIRMED independently** | Naive-subset encoding, pysat Cadical153, with the (0,0),(0,1),(1,0) symmetry breaking: UNSAT in 2.3 s. Symmetry breaking re-derived as valid: (x,y) ↦ (ax+c, by+mx+d) fixes R and ℓ∞ and permutes columns; column 0 has ≥ 2 points, column c ≠ 0 → 1 by x-scaling, then a shear. I stopped the no-symmetry-breaking run after about 4 min with no verdict; the symmetry argument is a proof, not data. **Not novel as a verdict:** W33-synthesis already ran p = 7 shape-B-type instances. The W33 "shape B" is a different shape (\|S\| = 2q, O ∈ S), so the B0 certificate itself is new. The novelty sentence should say "first certified", not "new fact". |
| 12 | p = 7 shape A UNSAT certified, confirming W33 | CONFIRMED (log + CNF hash recorded); the encoding of A was read and matches W33 shape A. | — |
| 13 | q = 9 explicit family: 24 triples, all c = −1; q = 27: 0 | **CONFIRMED independently** | Different code and representation: 24 triples, all with c = −1, at q = 9; 0 at q = 27 (k = 2 required). The memo's "0 sets" at q = 27 is for k ∈ [1,4] in its script; I checked k = 2 only. The "−1 square in F₉, non-square in F₂₇" remark is correctly labelled heuristic. |
| 14 | Encoding correctness (gencnf.py) | CONFIRMED with one note | P.lines holds only the non-vertical lines. Columns and ℓ∞ are constrained separately for each shape, and that is correct. In the Ble2 totalizer, rhs[2] and rhs[3] are the one-directional "≥3" and "≥4" outputs, which is sound for an upper bound on ε. The cube on v is a correct partition only for B0 and A (exactly 2 per column), as the header says. |
| 15 | Lemma 4 Rédei factorisation, Σ deg E ≤ 4q | CONFIRMED | For i_m = 1 there is no (T^q−T) factor; the memo states this correctly. It reduces to the W16 near-cube setting (BARRIERS rows 8, 10), as claimed, so it is not a new route. |
| 16 | Transversal heuristics (Rédei / Lovász–Schrijver (p+3)/2, Gács ⌊2(p−1)/3⌋+1) | CONFIRMED as citations; correctly labelled heuristic | n₄ ≈ q/3 for i_m = 0 with D = O(1) is right. |
| 17 | "q = 27 must be SAT is unsupported" | CONFIRMED | By Lemma 1, the two-graph set has 2q+1 points and is never tangent-free. |
| 18 | "Hours per cube at p = 11" | **HEURISTIC, stated as fact in the lead summary** | The evidence is two cubes unknown at 150 s. Label it as an extrapolation. |
| 19 | ROUTE TO PROOF: no | **AGREE** | No certified UNSAT at any p ≥ 11, and the theory side reduces to W16. The q = 5 SAT witness weakens any hope that "exact shape B" is excluded by primality alone. Unless certified UNSAT at p = 11..23 appears, it can only be a small-prime/large-prime effect. |

## REQUIRED edits

1. **q = 5 row** (§2 table, runs.txt, lead summary, TRIED_LOG draft): add "B0 with k = 2: SAT, ε = 0 tangent-free, \|S\| = 12". Give the witness above. Drop the implication that no ε = 0 set exists at q = 5. "q = 9 is the only verified char-3 SAT calibration" may stay, but add "q = 5 is a verified prime ε = 0 calibration".
2. **§3 and TRIED_LOG draft:** replace "the q = 9 witness has exactly this profile shape" and "the q = 9 profile D ≡ 2 is compatible with primes". The q = 9 split (1,1) violates the 3 ∤ q residue; only D ≡ 2 transfers. Use the q = 5 profile (D = 1,1,2,4,2) as the prime example.
3. **Cite W33-synthesis** (§5 attack 2: D(m) = 2p − R(m)/2, and untried variant (2), which this memo executes) at Lemma 2. Relabel Lemma 2 as "W33 identity, extended to arbitrary I (i_m cancels)". Cite W14-tangents-M3 / W6-arith-B for the mod-3 style of Lemma 3. Also add the W33 review's note on W33-type1n Prop F (the looser Boros shape) to the repeat line.
4. Scope the "no obstruction" sentence to the aggregated constraints actually tested (row 7).
5. Mark "hours per cube" as a heuristic extrapolation from two 150 s cubes (lead summary and §6).
6. Quote the exact C3/critic Bhatia–Davis sentence being refuted. It does not appear in the C3 memo.
7. In "Solid new facts", say "first *certified* p = 7 B0 UNSAT". Clarify that W33's "shape B" (\|S\| = 2q, O ∈ S) is a different shape from B0, to prevent label collision in TRIED_LOG.

## GO / NO-GO

- GO for filing as a data + bookkeeping memo once edits 1–7 are made.
- NO-GO as a proof route. The certified p = 7 results and the identities are correct, but they are partly repeats (W33). The tangent-free exact case exists at the prime 5 as well as at q = 9. The Rédei form is the W16 barrier. Nothing at p ≥ 11 is decided.

SURVIVES AS ROUTE TO PROOF: no — no certified UNSAT at any p ≥ 11. The exact bookkeeping is a W33 identity plus standard mod-3 residues and has no obstruction. The ε = 0 tangent-free shape is SAT at the prime q = 5 (new reviewer witness) as well as at q = 9. The algebraic reformulation is the W16 near-cube barrier.
