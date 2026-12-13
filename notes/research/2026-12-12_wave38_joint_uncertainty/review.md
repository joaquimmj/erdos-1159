# Adversarial review: W38-joint-uncertainty

Reviewer: independent reviewer, 2026-12-13. Compute: under 3 CPU-minutes, one core, nice 19. All my code is in a
scratch directory and is not added to the repo. It shares nothing with `scripts/`: it has its own GF(q) tables,
its own PG(2,q), and an exact zero test (all Tr-class counts n_a equal) in place of a float tolerance.

## Per-claim verdicts

| claim | verdict | how checked |
|---|---|---|
| Theorem Z (cone theorem) | **CORRECT, NOT NEW (repeat).** The proof is right. It is literally W35-linearforms Prop 3.3 ("prime-specific, cyclotomic; solid, not new": f̂(uξ_d) = 0 iff L_d is constant; Baer census 72 / 6 of 10), which is in turn W31-bbm-arcs Lemma R / L1. | re-derived; prime witnesses p = 7..31: 0 balanced flags (own code) |
| (Z1) support formula | correct | algebra |
| (Z2) Meshulam reduction b ≤ p(k−1)/(p−1) | correct. Meshulam for Z_p²: k ≤ p ⇒ \|supp F̂\| ≥ p(p+1−k), re-derived. "Vacuous since \|supp F\| ≥ 3(p+1)/2" is imprecise: Blokhuis bounds \|S\|, not \|A\| = \|S\| − \|S_∞\|. Also "integer data built from S" includes small-support functions such as 1_{A∩L}, for which b = 0 is trivial but not vacuous. | re-derived |
| (Z3) Chebotarev minors on unions of radial lines | **WRONG / garbled.** On Z_p² the minors indexed by a union of radial lines are not all nonzero. Example: U = F_p^*·(1,0) and T = {(0,y) : y = 0..p−2}. Then ξ·x = 0 on U×T, so the minor has rank 1. "For complex f it holds for every f" is false as an invertibility statement. | explicit counterexample |
| Corollary U and the margin formula p − m_d − 2 + [mean ≠ mode] | correct (two-line algebra) | re-derived |
| Lemma M | correct, including the r = 1 case U = F_p | re-derived |
| §3: "Tao on M … the bound is at most 1 + C" | **FALSE.** The lines of the class that miss A are the tangents at d ∈ S_∞ (other than ℓ_∞). Their number τ(d) is bounded only by p+1 − (\|S\|−1)/(C−1), not by C. Data: the p = 31 octa witness (C = 5) has a point with 8 tangents, so the bound is up to 9 > 6. The p = 23 witness has 6 tangents. The conclusion (slack) survives with "≤ 1 + τ(d) ≪ p". | own code, tangents per point of S |
| Prop N (N1–N4) | **CORRECT.** π-adic expansion re-derived. v_p(N) = v_π(α) since (p) = (π)^{p−1} with f = 1. Positivity comes from complex-conjugate pairing. | own exact Bareiss determinant on Z[ζ_p]: 1590 random g (p = 5, 7, 11, 13; 891 with j* > 0): N > 0, N ≡ \|A\|^{p−1}, v_p(N) = j* in 1590/1590 |
| Prop R | correct and standard. Own FFT: ε = 10⁻³ supports 19, 186, 588 at p = 101, 10007, 100003, matching the memo. The "Consequence" bullet (every magnitude statement is field-agnostic in strength) is a **heuristic**, not part of a standard proposition. | numeric |
| Prop S | correct. Σ_d Var_d = μ(p−μ) and the Bhatia–Davis sum (including the \|S_∞\|(C−2μ) term) re-derived. min μ + μ/(μ−1) = 4 at μ = 2. It is the known second moment (BARRIERS row 73). Nit: the share bound is k(μ−1)(C−μ)/(μ(p−μ)) = O(kC/p), not just O(kC²/p). So "spread over ≳ p/C directions" and "no set with C = o(p)" are both stronger than stated. | re-derived |
| Theorem G / "Galois reduction" | the three listed pieces are correct (P_k = p·r_k − \|A\|^k re-derived). **"Exactly three parts" / "solid as a statement" in §0 item 8 is a heuristic,** and it contradicts the §8 label table, which is correct. | reading |
| Data, q = 9 | **REPRODUCED EXACTLY**: Baer 78 constant / 52 partial / 312 zeros; Hermitian 28 / 252 / 1512. Random 22-sets: 57–71 partial flags (130–146 zeros), consistent with 50–72 | own exact code |
| Data, q = 27 | **REPRODUCED**: two-graph + 1 ideal point (54 points, loads 1..4) has 0 constant, 0 partial and 0 zeros over all 21 196 flags. Random 80-sets: 1106 / 1037 partial flags (2370 / 2232 zeros), consistent with "about 1000" | own exact code |
| Data, chart artefact (Jensen gap) | **REPRODUCED**: standard chart 1.21 (p = 31), 1.27 (41), 1.29 (59); random charts 0.49–0.59. Wording caveat: at p = 41 one of my random charts gave 1.27. Its line at infinity was the coordinate line y = 0, a side of the invariant triangle. The deviation belongs to the special lines at infinity, not to "the standard chart" only. | own FFT code |
| Novelty claims | over-stated, see edit 1 and edit 7 | repo grep |
| Labels | mostly fine apart from Theorem Z (should be repeat / not new), Theorem G §0 and the Prop R consequence | |

## Repeat check

- **Theorem Z** is W35-linearforms Prop 3.3, word for word in content.
- **The route verdict** ("primality enters only via cyclotomic non-vanishing, which is wrong-sided") is the TRIED_LOG
  W35-linearforms "Why it stopped" sentence (Barrier LF).
- **Corollary U** sharpens W30-lit-typeset item (5) ("Lemma U true but non-discriminating") into an exact formula.
  That sharpening is new, but only as a closed form.
- **What is genuinely new to the repo:**
  - Prop N (the v_p(N_d) = j* reading);
  - Prop S as an explicit identity with the energy-share bound;
  - the q = 27 zero-free observation;
  - the chart-artefact correction for the constructed witnesses.
- **Literature (one arXiv search):** arXiv:1808.07424 ("Uncertainty in finite planes") treats exactly F_p² uncertainty
  (|supp f|·|supp f̂| ≥ 3p(p−2) outside classified line-type exceptions). It is not cited. It concerns complex f, so it
  does not change the verdict, but the novelty sentence must mention it. Also relevant: Tao math/0308286 and
  Bonami–Ghobber 1003.5060 (Z_p × Z_p equality cases).

## REQUIRED edits

1. **Novelty and labels for Theorem Z (§0.1, §2, §8, TRIED_LOG draft).** State that Theorem Z is W35-linearforms Prop 3.3
   (= W31 Lemma R / L1), and label it "solid, repeat". Say that the ROUTE verdict refines W35-linearforms Barrier LF
   and W30-lit-typeset Lemma U. Do not present it as an independent finding.
2. **(Z3):** delete or rewrite it. Chebotarev minors on Z_p² indexed by unions of radial lines can be singular
   (U = F_p^*(1,0), T on the line x = 0). The correct statement is only that, for integer F, the support of F̂ is
   fixed by (Z1).
3. **§3, "the bound is at most 1 + C":** replace with "at most 1 + τ(d), where τ(d) is the number of tangents at d,
   with τ(d) ≤ p+1 − (|S|−1)/(C−1)". Add the data: τ = 8 at p = 31 with C = 5, τ = 6 at p = 23.
4. **§0 item 8:** change "solid as a statement … consists of exactly three parts" to "the three listed pieces are solid;
   that they exhaust the prime-specific content is heuristic". This matches §8 and the lead summary.
5. **§5, Prop R "Consequence" bullet:** label it heuristic. The standard part is only the Gaussian computation.
6. **Hygiene, out/flagzeros.txt:** the two "extra controls (seed 5)" lines cannot be reproduced from
   scripts/flagzeros.py, which has no seed-5 path. Do one of the following, and state the range 985–1110 accordingly:
   - add the code path; or
   - mark the lines as produced by a manual call and give the exact command.
7. **Novelty paragraph (§8):** add arXiv:1808.07424 (and Bonami–Ghobber 1003.5060) as F_p² uncertainty literature,
   and limit the claim to "the exact Lemma U collapse formula, the Galois-norm / j* reading, and the q = 27 zero-free
   observation are not in the repo; the literature check was one search".
8. **(Z2):** apply Blokhuis to S, not A (|A| ≥ 3(p+1)/2 − C). Restrict "vacuous" to integer F with |supp F| ≥ p, since
   small-support derived functions (for example 1_{A∩L}) give b = 0 trivially.

## Nits (optional)

- Prop S: O(kC²/p) → O(kC/p); "≳ p/C²" → "≳ p/C"; "C = o(√p)" → "C = o(p)".
- §5 and §0.7 chart wording: "charts whose line at infinity is a side of the invariant coordinate triangle" instead of
  "the standard chart".
- (N4) proof: replace "(p−1)j*/(p−1)" with "v_p(N) = v_π(α) because p is totally ramified".
- §3: G(t) carries a spurious factor p.

## GO / NO-GO

**GO** as a NO-direction barrier and consolidation memo, after required edits 1–8. All its mathematics is correct
except (Z3) and the "1 + C" sentence, and neither affects the verdict. The headline data reproduce exactly with
independent exact code at q = 9 and q = 27, and at primes up to 31. File the TRIED_LOG entry as a refinement of
W35-linearforms / W30-lit-typeset, not as a new barrier.

SURVIVES AS ROUTE TO PROOF: no — at prime order the joint uncertainty lens acts only through cyclotomic non-vanishing (Theorem Z, a repeat of W35-linearforms Prop 3.3), which is empty for window-centre (1..C)-sets; its quantitative residues are slack norm integrality, the existing mod-p moment lens, and Parseval (C ≥ 4), and the missing inverse step "bounded loads ⇒ cancellation or structure" is untouched.
