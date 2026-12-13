# Adversarial review of W51-gap-audit (memo.md, scripts/, out/)

Reviewer: independent adversarial pass, 2026-12-13. Compute: 1 core, nice 19, about 20 CPU-minutes.
Own code (not the memo's `plane.py`): GF(q) and PG(2,q) built from scratch for q = 7, 9, 11, 13, 23, 27, 29;
HiGHS (scipy.milp) and CP-SAT (1 worker). Scratch scripts (not repo files): `pg.py`, `sa.py`, `tri.py`, `tri_h.py`,
`sa27.py`, `tri_null.py` in the reviewer's session scratchpad. No repo file other than this review was edited.
Nothing was committed.

## Verdict in one paragraph

The negative conclusion (ROUTE TO PROOF: no) **survives and is reinforced**. The one positive claim, that BR-1 (Ball
t-fold completion slack) is a "characteristic detector" / "the first non-local, Tarski-evading inequality violated by
a char-3 YES set", is **refuted**. The defect set D(S_A(q)) for q = 9 and 27 is, exactly, a triangle of three
full pencils with two side lines removed: the three vertices carry 9, 9, 8 (q = 9) and 27, 27, 26 (q = 27) of the
D-lines, and those lines account for every line of D (25 and 79 lines). A near-triangle of pencils gives the same σ_t
values in any plane. In particular the bare triangle of pencils in PG(2,9) already completes to a 4-fold dual
blocking set of 27 + 16 = 43 lines. It is field-agnostic as a configuration, and the construction size is
3q + 2(q − 1) = 5q − 2, which beats (t+½)(q+1) at t = 4 only for q < 13. So the "violation" is a property of
PG(2,9) and of near-triangles, not of characteristic 3 acting through S. The S_A(27) "3.5× below random" signal is
reproduced exactly (σ₂ = 11, σ₃ = 10) by D's own triangle core with nothing else. The memo's other new
claims are mostly correct (Prop AP, Prop N, the Prop Z identity), but they need wording fixes. One literature
statement is wrong (Olson constant). E2/BR-2 is not an empty cell: the q = 25 Frobenius run repeats W30-sumproduct
deepen.

## Per-claim verdicts

| # | Claim (memo §) | Verdict | Evidence |
|---|---|---|---|
| 1 | Map counts: 20/32 families use a prime property; 12 have a prime step at the centre (§0, §2.2) | CONFIRMED with an inconsistency | Recounted from the P and Z columns: 20 and 12 (M2, M7, M8, M9, M10, M11, M12, M13, M17, M18, M19, M28). But the grid §2.3 places M22 in the Pg×M cell while the table codes M22 as Z = G. Also M7 (F/Pz, M) is missing from the Pz×M cell, and M2 (E/M) is missing from the Pd×M cell. |
| 2 | "No centre attempt used a non-local functional" (§2.3, §6.1) | PLAUSIBLE, overstated | Q13/certificate-type work (M28) and the W28/W34 padded t-fold sets are optimisation-valued. The claim should be narrowed to "no centre attempt measured a completion optimum of a load-defined derived set of an actual witness". |
| 3 | Prop B: σ_t(W) ≥ 0 for every W in PG(2,p), 2 ≤ t < p/2 (§4 BR-1) | CONFIRMED (mod Ball, as W37 Result A) | Restating Result A is correct. Sanity: the triangle-of-pencils completion at p = 7, t = 3 gives exactly 28 = 3.5·8 (HiGHS, optimal), so Ball is tight there. At p = 11, t = 4 the triangle needs ≥ 53 (dual bound) and 55 was found, so it is consistent with ≥ 54. Cite Ball's published Thm 1.2 (the 4.2 numbering is the preprint's, per W37). |
| 4 | σ₄(D(S_A(9))) = σ₄(U) = σ₄(U₃) = −2, exact (BR-1 table) | CONFIRMED (data, two codes) | Own GF(9)/PG(2,9) code, HiGHS: τ₂, τ₃, τ₄ on D = 2, 11, 18; U = 0, 0, 2; U₃ = 2, 4, 11. All three match. Note: the memo's CP-SAT "independent check" certifies **D only**: its own U run returned FEASIBLE 49, not optimal (`out/check_q9_43.txt`), and U₃ was not run. §0 and §8 imply that all three were certified, so they must be corrected. |
| 5 | "43 = tq + √(tq) + 1, a subfield-type size"; "small multiple blocking set of the kind that only exists in non-prime planes" (§0, §4 readings, §5.2, §8) | REFUTED (numerology / unsupported) | The 43-set is a triangle of full pencils (27 lines) plus 16 lines, and the bare triangle already completes to 43 (CP-SAT OPTIMAL, own code). Generically this gives 3q + 2(q − 1) = 5q − 2, which equals 43 at q = 9 by coincidence with 4q + √(4q) + 1. The Blokhuis–Storme–Szőnyi tq + √(tq) + 1 bound applies only for t < q^{1/4}/2, which does not hold at (t, q) = (4, 9). Nothing Baer- or subfield-like is involved. Whether a triangle + 2(q−1) structure exists depends on an exact 2-fold "transversal" of the torus (F_q^*)² (at p = 7, t = 3 the 1-fold version fails, as Hall–Paige predicts for cyclic groups of even order). That is a property of F_q^* and of small q, not of characteristic 3. |
| 6 | D(S_A(27)): σ₂, σ₃ = 11, 10 vs random-W 37–39, 36–38, "char-3 strong effect", "characteristic detector" (§0.4, §4, §6.2, §8) | REFUTED as a characteristic effect | D(S_A(27)) = all lines through three points except two sides (D-degrees 27, 27, 26; these lines exhaust all 79). Replacing D by just this core, with zero random lines, reproduces σ₂ = 11 and σ₃ = 10 exactly. A near-triangle in PG(2,9) gives σ₂, σ₃ = 2, 1, identical to D(S_A(9)), against random 6, 2. At the primes 23 and 29 a near-triangle gives σ₂ = 9 and 12 against random 29–30 and 41–43, the same ≈ 3.5× gap (table below). So the separation is "triangle of pencils vs random line set", and the pencil structure of S_A (two graphs plus the vertical direction point; monomial graphs through the origin) is not char-3-specific. The memo's own random-*point-set* null (`out/tfold_ptnull.txt`) is the wrong control for this question too. |
| 7 | BR-1 kill: prime witnesses at or above random on D; U₃ mild; σ/(p+1) grows (§4) | CONFIRMED (data as reported, not rerun at C = 5) | Consistent with outputs. Note that at primes σ ≥ 0 is guaranteed by Ball for every W, so "witness σ ≥ 0" carries no information; only the trend in p does. The memo says this implicitly; it should say it explicitly. |
| 8 | BR-2 cell E2 "nearly empty; pure Frobenius invariance untried; no strategic reading" (§3, §4) | REFUTED (repeat) | W30-sumproduct deepen.md (lines 234–241) ran cap-4 CP-SAT at q = 25 under the class "baer: coordinate Frobenius" (UNKNOWN, 150 s), plus frob·torus/frob·singer classes and 54 classes over q = 25, 49, 121. Its TRIED_LOG entry states explicitly that "char > C" vs "q prime" is undecided. That is the same strategic question and the same order-2 Frobenius model. W46-yes-outside-char3 also addresses q = 25, 49. BR-2's q = 25 run (UNKNOWN, 150 s) is a repeat with an identical outcome. |
| 9 | BR-2 controls SAT (q = 9, \|S\| = 23; p = 11, \|S\| = 21 Klein profile) | CONFIRMED as reported (not rerun) | Plausible; consistent with known spectra (q = 9 spectrum contains 23). |
| 10 | Prop Z identity N_k = (Σ_d Z_k(d) − C(s′,k))/p (§4 BR-3) | CONFIRMED (re-derived) | Orthogonality; u = 0 term C(s′,k), and the p − 1 nonzero multiples on each direction contribute pZ_k(d) − C(s′,k). Exact checks in `out/zerosum.txt` agree. |
| 11 | "Z_k(d) depends only on the multiset of affine loads of class d" (BR-3) | REFUTED (wording) | It depends on the **labelled** load function c ↦ n_c, not the multiset. Counterexample p = 5, k = 2: n = (2,1,0,0,0) gives Z₂ = 1, while n = (1,2,0,0,0) (same multiset) gives Z₂ = 0. The conclusion "single-pencil data" survives. |
| 12 | "For sets the Olson-type constants are O(√p)" (BR-3, inverse theorems) | REFUTED (literature) | The Olson constant of C_p ⊕ C_p is p − 1 + Ol(C_p) ≈ p + √(2p) (Gao–Ruzsa–Schmid, large p; zero-sum-free sets of size ≈ p exist, e.g. built on a coset structure). O(√p) is Ol(C_p), the cyclic case. The conclusion (zero-sums exist trivially at \|S′\| ≈ 2p) still holds because 2p > p + √(2p). |
| 13 | BR-3 char-3 control "all zero-sum triples are line-local" | CONFIRMED but tautological | In characteristic 3, a + b + c = 0 with distinct a, b, c holds iff {a, b, c} is an affine F₃-line, which always lies in an F_q-line. This holds for **every** set, so the control carries no information about S_A. Say so. |
| 14 | Prop AP (BR-4) | CONFIRMED (re-derived) | The diagonal gives kV. For the cross terms, (c, λ) ↦ (c+iλ, c+jλ) is a bijection onto x ≠ y when j − i is invertible (k ≤ p), and Σ_{x≠y} h(x)h(y) = −pV, giving −k(k−1)V/(p−1). Correct. |
| 15 | BR-5 quadratic codewords not in C_r (q = 5, 7, 9, 11, 27) | CONFIRMED (sanity) | The ranks printed (16, 29, 67 for primes, matching (q²+q+2)/2; 37 = 6²+1 and 217 = 6³+1 at q = 9, 27, matching the Hamada p-rank formula) show that the code is built correctly. 𝟙 ∈ C_r because q + 1 ≡ 1 (mod r). Not rerun. |
| 16 | Prop N: κ ≤ 3 for every q at C = 4; general-C bound (BR-6) | CONFIRMED (re-derived) | Σy² = qΣm² + σ₁², and the maximum of −σ₁² + (4q+5)σ₁ − 4(q²+q+1) is 6q + 9/4, so κ ≤ 3. For general C the maximum is q²C(C−4)/4 + qC(C−1)/2 + (C−1)²/4, as stated. "Restates W13 Lemma 1" is correctly attributed. |
| 17 | §5.2 lemma D3: "fewer than (p+1)/2 + (3p+1−\|D\|) + 1 extra lines" ⇒ contradiction | CONFIRMED, off by one | What is needed is τ₃ < 3.5(p+1) − \|D\| = (p+1)/2 + (3p+1−\|D\|) + 2. The memo's +1 is a sufficient (stronger) condition, not an "equivalent" one. |
| 18 | §5.1 (A2*/AL), §5.3 (C3/H_χ) | CONFIRMED as summaries | Faithful to W40, W43-SA and W47 Prop 3.1 as cited. No new mathematics. |
| 19 | BR-6, BR-7 briefs | ACCEPTABLE as briefs | Labelled expected-VAC/EQ, not run. Fine. |
| 20 | ROUTE TO PROOF: no | CONFIRMED, strengthened | After claims 5 and 6, BR-1 has no characteristic signal at all, on either side. |

## Prime near-triangle control (reviewer run)

W = triangle of full pencils minus two side lines (|W| = 3q − 2, the exact shape of D(S_A(q))), σ_t exact (HiGHS),
two random-W draws of the same size:

| q | char | \|W\| | σ₂ (near-triangle) | σ₂ random-W | σ₃ (near-triangle) | σ₃ random-W |
|---|---|---|---|---|---|---|
| 9 | 3 | 25 | 2 | 6, 6 | 1 | 2, 2 |
| 23 | prime | 67 | 9 | 29, 30 | 8 | 27, 27 |
| 27 | 3 | 79 | 11 | 38, 38 | 10 | 35, 37 |
| 29 | prime | 85 | 12 | 41, 43 | (time limit) | – |

At q = 9 and q = 27 these equal the memo's D(S_A(q)) values exactly (2/1 and 11/10). At the primes 23 and 29 the
near-triangle sits about 3.3–3.5× below random, which is the same ratio the memo reports for S_A(27). The same
equality holds at q = 27 for D's own core: the 79 lines through the three top-degree points are D itself.

Reading: σ_t of a near-triangle is essentially the same function of q whatever the characteristic. The "char-3 detector"
signal is a pencil-concentration signal.

## REQUIRED edits

1. **Retract "characteristic detector" everywhere** (§0 item 4, BR-1 readings and verdict, §6 item 2, §8 outcome and
   "Why it stopped"). Replace with: "D(S_A(q)) is a triangle of full pencils minus two sides (q = 9, 27). Its σ_t
   values are those of the bare near-triangle in any plane (reviewer control). The q = 9 value σ₄ = −2 comes from the
   triangle + 2(q−1) 4-fold sets of size 5q − 2, which beat (t+½)(q+1) only for q < 13. BR-1 shows no
   characteristic effect on either side. KILL entirely (not KEEP)."
2. **Delete the numerology** "43 = tq + √(tq) + 1 (subfield-type size)" and "the kind that only exists in non-prime
   planes" / "prime obstruction made visible" (§0, §4, §5.2, §8). Replace with 43 = 3q + 2(q−1).
3. **CP-SAT certification scope:** say that CP-SAT confirms D only. U returned FEASIBLE 49 in 60 s, and U₃ was not run.
   The U and U₃ values rest on HiGHS (reproduced by the reviewer with independent code).
4. **E2/BR-2 is a repeat:** cite W30-sumproduct deepen.md (q = 25 "baer" = coordinate Frobenius class, UNKNOWN
   150 s; 54 classes at q = 25, 49, 121) and W46-yes-outside-char3. Remove "pure Frobenius invariance untried; no
   strategic reading". Re-label BR-2 as "re-run of W30 deepen 'baer' class, same outcome". The q = 23 homology run and
   the controls are the only new items.
5. **Prop Z wording:** "depends only on the multiset of affine loads" → "depends only on the pencil load function
   c ↦ n_c (labelled by the F_p coordinate)", and for k < p "only on the excess function c ↦ n_c − 1".
6. **Olson constant:** replace "Olson-type constants are O(√p)" by "Ol(C_p ⊕ C_p) = p − 1 + Ol(C_p) ≈ p + √(2p)
   (large p), so zero-sum subsets exist trivially at |S′| ≈ 2p".
7. **BR-3 char-3 control:** state that line-locality of zero-sum triples in characteristic 3 holds for every set
   (tautological), so it is not a control on S_A.
8. **E1 novelty / "no centre attempt used a non-local functional"** (§2.3, §3 E1, §6.1): narrow it to "no attempt
   measured the t-fold completion number of load-defined derived sets of actual witnesses"; W28/W34 padding and the
   Q13 certificates are optimisation-valued.
9. **Grid consistency (§2.3):** M22 is coded Z = G in the table but placed in the centre column. Add M7 to Pz×M and
   M2 to Pd×M (or fix the codes).
10. **§5.2 D3:** replace "+1" with "+2", or change "Equivalently" to "sufficient".
11. **Hygiene:** compute is "about 45" in the header and "about 40" in §7; reconcile. Cite Ball's published theorem
    number (Thm 1.2) next to the preprint's 4.2. "Pre-registered criterion" in BR-1 was registered in the same memo
    that reports the result; drop "pre-registered".
12. **TRIED_LOG draft (§8):** apply edits 1–4 and 6; add "Reviewed (adversarial): BR-1 detector claim refuted
    (near-triangle control); BR-2 q = 25 repeats W30 deepen".

## GO / NO-GO

- **NO-GO** as a route to proof (confirmed).
- **GO** for filing as an audit memo after the REQUIRED edits. The map, the identities (Props Z, AP, N) and the
  closure of E3–E5 are useful negative bookkeeping.
- BR-1 should be filed as KILLED, not KEEP. BR-2 should be filed as a duplicate of W30 deepen's untried variant
  ("longer runs on q = 25 baer").

SURVIVES AS ROUTE TO PROOF: no — the audit's only positive signal (BR-1 "char-3 detector") is an artefact of D(S_A) being a near-triangle of full pencils, reproduced exactly by the bare triangle in any plane, and no empty cell gives a prime-side signal at the centre.
