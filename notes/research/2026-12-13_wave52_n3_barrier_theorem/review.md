# Adversarial review: W52-N3-barrier-theorem

Reviewer: independent adversarial review, 2026-12-13. Budget used: about 25 CPU-min, 1 core, nice 19. The reviewer's code is kept outside the repo, in the session scratchpad (`rev/ident.py`, `drank.py`, `compl.py`, `prop6.py`). None of it is imported from `scripts/`. No repo file other than this review was touched, and nothing was committed.

## Verdict summary

| Claim | Memo label | Verdict |
|---|---|---|
| Lemma 1 (Fourier and 8-tuple forms of T) | SOLID | **CONFIRMED** |
| Lemma 2 (a)–(c) configuration | SOLID | **CONFIRMED**; standard linear algebra |
| Lemma 2(d) completion uniqueness | SOLID | **CONFIRMED**; hypothesis needs restating (R4) |
| Theorem 1 (N3 = 3Φ_E + Φ_H − Ω + R_gen) with its bounds | SOLID | **CONFIRMED** (exact, independent code); novelty overstated (R2) |
| Lemma 3 (Schwartz–Zippel bound; d ≥ 2 on the loci) | SOLID | **CONFIRMED**; extending from affine X to (P¹)⁸ needs one line (R5) |
| #{X : d = 2} = O(p⁵) | numerical | **CONFIRMED numerically** (p = 5 exact, p = 11 sampled); still unproved |
| Theorem 4 (reduction) | SOLID modulo the count | **ARITHMETIC CORRECT, but a REFORMULATION**, not a reduction to an independent problem (R1) |
| "Conjecture B3" | OPEN | Renames "ρ₃ → 0"; must not be filed as a new conjecture (R1) |
| Prop 6 (global quadratic phases) | SOLID | **STATEMENT TRUE; PROOF INCOMPLETE** for rank-1 (ridge) Q (R3) |
| Baer / unital explanation via "completion closure" | HEURISTIC | Superseded by W44's exact periodicity explanation (R6) |
| Numerics §6 | DATA | Spot-checked and consistent; hygiene items below (R7, R8) |

## 1. Independent re-derivations and computations

### Theorem 1 and Lemma 1

`ident.py` computes T directly from the definition, with no FFT:

T = Σ_{h1,h2} (Σ_x f(x)f(x+h1)f(x+h2)f(x+h1+h2))².

It also does the following:
- enumerates all of K×K (p⁸ points), with K spanned by the Walsh vectors χ12, χ13, χ23, χ123;
- classifies each w by the four loci;
- sums Π f̂ over the complement directly, which gives R_gen without using the identity;
- computes Φ_E, Φ_H and N2 by direct convolution, and Q8 by FFT.

Results:

| p | \|S\| | N3 (direct) | K×K form | R_gen from identity | R_gen direct |
|---|---|---|---|---|---|
| 5 | 6 (conic graph) | 2.5 | 2.5 | −0.2625 | −0.2625 |
| 5 | 5 | 2.861606462 | same | −0.047629934461 | −0.047629934461 |
| 5 | 6 | 2.5675 | same | 0.00375 | 0.00375 |
| 7 | 8 (conic graph) | 2.657407407407 | same | −0.224867724868 | −0.224867724868 |
| 7 | 12 | 2.855889579122 | same | −0.02690030871 | −0.02690030871 |

- Each locus has exactly p⁶ points.
- The three face-locus sums each equal Φ_E, and the antipodal sum equals Φ_H, to 10 or more digits.

The bounds were re-derived by hand and all hold:
- 1 ≤ Φ_E ≤ N2 and 0 ≤ Φ_H ≤ N2 (Parseval, using |B̂| = |Â| = |f̂|²);
- v = μ − Σn_X²/p² and v ≥ μ(1 − C/p);
- N2 ≤ C²s'/(pv²);
- R_gen ≥ −4N2 − |Ω|.

The summary's "Ω = O_C(p⁻²)" is also correct: Q8 ≤ max|f̂|⁴·Σ|f̂|⁴/(p¹⁴v⁴) = O(C⁷p⁻⁴). However, Theorem 1 itself never states this bound (R7).

### Lemma 3 strata (`drank.py`, vectorised mod-p rank)

At p = 5 the exhaustive counts are identical to `out/xstrata_p5.txt`:

| d | 0 | 1 | 2 (face) | 2 (other) | 3 | 4 |
|---|---|---|---|---|---|---|
| count | 298500 | 86000 | 1800 | 4160 | 160 | 5 |

At p = 11, sampling 2·10⁶ X gives:
- #{d = 2, other} ≈ 1.22p⁵ (the memo has 1.33p⁵ at p = 5 and 1.29p⁵ at p = 7);
- #{d = 1} ≈ 1.03p⁷.

The constant drifts slowly downward and there is no sign of a p⁶ component. So the O(p⁵) count is credible, but it remains unproved.

### Lemma 2(d) (`compl.py`, p = 11, own row convention)

For each 7-tuple whose system has rank 7, I enumerated all 132 candidate eighth points and counted those that give d = 1, a full-support α, and consistency.
- **Quadratic-map configurations:** 25 of 25 have exactly one completion. 5 further draws had rank < 7.
- **Random 7-tuples:** 16 of 30 have exactly one completion and 14 have none.

So it is never more than 1, as claimed. Two consequences:
- Comp(S) ≤ s'⁷ holds as stated.
- For a random S the expected count is Comp ≈ s'⁷·(s'/p²) ≈ N1tot/p. This is the random rate, matching the data.

### Prop 6 (`prop6.py`)

Over 30 random sets at p = 13 and 10 at p = 31, each tested against 40 random Q of degree ≤ 2 (a quarter of them ridges), the largest value of |Σ f e(Q)|/p² divided by the memo's bound was 0.19 (p = 13) and 0.14 (p = 31). The stated bound held throughout.

**Proof gap.** For a rank-1 Q = g(L(z)), the global term p⁻¹|Σ_G e(Q/p)| is √p per point, not ≤ 1. Bounded naively, this gives 2s'√p + Cp, which exceeds the stated (s'(√p + 1) + 2Cp).

The claim survives for the following reason. Every line P* that is not parallel to ker L carries the same sum Γ = Σ_u e(g(u)/p), and p⁻¹Σ_G e(Q/p) = Γ as well. So these terms cancel exactly, and only the single column parallel to ker L remains, contributing ≤ Cp. This case needs to be written out (R3).

## 2. Substantive objections

### (A) Theorem 4 is a reformulation, not a reduction

Unwind the definition. For the load h, Σ_{cubes} Π_ε h(x + ε·h) counts pairs (cube of lines, 8 incident points). By Lemma 2 this equals

Σ_{P∈S'^8} p^{d(X_P)}·[consistent].

Lemma 1 is the mean-subtracted version of the same identity.

So "Comp(S)" is simply the d = 1 main term of the U³ count of the dual load. It is not an independent combinatorial quantity, and nothing has been removed from the problem. "d = 3 T1 ⇔ Comp ≥ δp⁷" therefore says that the U³ count is large if and only if its main term is large, with the lower strata bounded via Lemma 3.

What the memo genuinely adds is the following, which is useful bookkeeping:
- the geometric description of the configurations (vertex images of a determinantal quadratic map, equivalently two cubes of lines);
- uniqueness of completion;
- the bound on the lower strata.

"Conjecture B3: Comp(S) = o(p⁷)" is exactly "ρ₃(S) → 0 for (1..C)-sets". That statement is already the open status of W44 and W46 (and Barrier F-energy / LF), so it must not be filed as a new conjecture or a new barrier.

### (B) Novelty of Theorem 1

Splitting a U³ Fourier sum over the kernel into trivial (diagonal or degenerate) loci plus a generic part, with inclusion–exclusion, is standard bookkeeping for Gowers sums. W44 heuristic H had already identified these exact families: faces give τ⁴, centres give c⁴.

The new content is:
- the exact form, with the explicit overlap term Ω;
- the bounds;
- the identification Φ_E/Φ_H ↔ elations/homologies, which comes from W44 Prop 1.

Wording should be: "repo-new exact form of W44 heuristic H; standard technique". Literature check: a web/arXiv search for Gowers U³ combined with projective-plane incidences or a dual load found nothing specific.

### (C) Char-3 explanation

W44 §4 already explains the Baer value exactly. The Baer set is periodic under the 9 F₃-shears, so N3 = 9·N3(G/F₃²) = 9·5.77 = 51.9.

Splitting that into Φ_E = 9.02 and R_gen = 22.8 is bookkeeping. "Completion closure gives R_gen = 22.8" is a heuristic reading, not an explanation, and W44 must be credited. Separately, the unital's R_gen = 5.25 being "the Hermitian F₃-structure" is unsupported.

### (D) Repeat check

- The lens is W49-prime-T1-normalised's listed untried variant (TRIED_LOG line ~3599), so it is not a repeat.
- The stop reason ("bounded loads ⇒ intermediate-scale structure"; the T2 gap) is a repeat of Barrier F-energy / LF and of W44 item 6. The TRIED_LOG draft should name those barriers explicitly.
- The +1 for even h and the baseline 3 repeat W44 and W49. The memo does credit them.

### (E) Theorem 4 "iff"

Both equivalences are asymptotic statements about families (p → ∞ with C fixed), and the error terms depend on C⁸. As written, "for S … iff" reads as if it were a statement about a single set, which is meaningless here. Rephrase it as a statement about families.

## 3. REQUIRED edits

- **R1.** Relabel Theorem 4 as "Proposition 4 (reformulation)". State explicitly that Comp(S) is the d = 1 main term of the U³ count itself, via Σ_cubes Πh = Σ_P p^{d}[cons]. Drop "Conjecture B3" as a new named conjecture: say that it is equivalent to the already-open "ρ₃ → 0 for (1..C)-sets" (W44/W46; Barrier F-energy / LF). Remove the wording "the barrier can be filed as a reduction" from §7 and the TRIED_LOG draft, or qualify it as "a geometric reformulation".
- **R2.** Novelty paragraph: say "the exact four-locus form of W44 heuristic H (standard inclusion–exclusion over trivial kernel loci)", not a new decomposition. Credit W44 heuristic H and W44 Prop 1 inside Theorem 1.
- **R3.** Prop 6 proof: add the rank-1 (ridge) case. When Q = g(L), the line sums off the ker-L column equal Γ = p⁻¹Σ_G e(Q/p) and cancel exactly. When Q = L² + l with l not ∝ L, the global sum is 0. Also note that isotropic directions give ≤ 1 point each, not C.
- **R4.** Lemma 2(d): replace "seven points in general position" with "a 7-point system of rank 7". State the conclusion as "at most one P₈ with d = 1, full support and consistency". Add that random 7-tuples complete about half the time (reviewer: 16/30 at p = 11).
- **R5.** Lemma 3: add the one-line extension from affine X to X ∈ (P¹)⁸. The rank is GL₂-invariant because (gξ)⊗(1,ε) = (g⊗I)(ξ⊗(1,ε)), so the counts are unchanged up to a factor (p+1)/p.
- **R6.** §5 and §6.3: replace "completion closure explains the Baer value" with W44's exact periodicity explanation (N3 = 9·N3(G/F₃²)). Label "Hermitian F₃-structure" for the unital as a guess.
- **R7.** Hygiene:
  - (a) `out/config_check.txt` prints "270 / 300", while the memo says 270/270. The other 30 draws were skipped because A vanished at a vertex. Say so in the memo, or fix the printed denominator in a rerun.
  - (b) The comment in `engine.py` cites "memo Lemma 3" for the overlap term; it should be Theorem 1.
  - (c) Witness R_gen values are computed from the identity, not summed directly. State this, citing the direct checks at p = 5 and 7.
  - (d) Add the Ω = O(C⁷p⁻⁴ + N2²p⁻²) bound to the statement of Theorem 1.
- **R8.** Rephrase Theorem 4(b)/(c) as statements about families, p → ∞ with C fixed (constants C⁸-dependent).
- **R9.** TRIED_LOG draft:
  - Outcome: change "SOLID … Theorem 4" to "reformulation (conditional on the d = 2 count)".
  - "Why it stopped": cite Barrier F-energy / LF by name.
  - Add "reviewed (review.md)" once the edits are applied.
  - Keep "ROUTE TO PROOF: no".

## 4. GO / NO-GO

**GO** to file as a NO-route memo after R1–R9. The solid core survives adversarial recomputation:
- the exact identity (Theorem 1, confirmed with independent direct code at p = 5 and 7);
- the configuration and completion lemma;
- the Schwartz–Zippel bound and the stratum counts;
- Prop 6, once its proof is fixed.

**NO-GO** for filing anything as a "barrier theorem", and for filing Theorem 4 or Conjecture B3 as a reduction to a new problem. The "reduction" is a geometric restatement of the U³ count, and the open part is exactly the previously open ρ₃ → 0.

SURVIVES AS ROUTE TO PROOF: no — the lens only restates "N3 = O_C(1)" / "d = 3 T1 fails" as the main term Comp(S) of the same U³ count, which is not bounded beyond trivial; even a proof would only close a route, not bound c(PG(2,p)).
