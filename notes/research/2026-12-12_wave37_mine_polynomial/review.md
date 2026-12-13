# Adversarial review of W37-mine-polynomial (memo.md, scripts/, data/)

Date: 2026-12-12. Method:
- Re-queried sources:
  - zbMATH reviews: 1279.51001, 1050.51006, 0535.51009, 0945.51002, 0984.11064, 1142.11081, 0912.51004, 0896.51008,
    0874.51002, 0877.51010, 0897.51004.
  - Herranz/Ball course notes and Ball's Brussels 2012 slides (Ball's UPC page).
  - Ball 1996 preprint.
  - arXiv full texts: 1901.09649, 2610.41357, 1909.02867.
  - arXiv metadata for the other identifiers.
- Proofs re-derived.
- Proposition R and the scalar criterion recomputed with independent code (not stored).

## 0. Verdict

- The catalogue is accurate in substance, and the H1–H4 classification stands.
- Proposition R and both scalar consequences are VERIFIED:
  - the proof was re-derived;
  - an independent recomputation agrees at p = 7, 11, including the damaged copies and the second-direction test;
  - the Ball–Blokhuis integrality step was re-derived;
  - the excluded affine sizes were recomputed for (p,C) = (11,4), (13,4), (11,5), (13,6): exactly
    [(C−1)p+2, Cp].
- Three statements are wrong or outdated; see §3.
- ROUTE TO PROOF: no. This is correct.

## 1. Citations

| Item | Status |
|---|---|
| T1 Rédei (notes Thm 2.1, 2.2) | VERIFIED. Nit: the equality case in the notes is X^p ± 2X^{(p+1)/2} + X or X^p ± X^{(p+1)/2} (up to translation), more specific than the memo's α, β form |
| T2 Blokhuis 1994 (proof shape) | VERIFIED against the notes |
| T3 Lovász–Schrijver | VERIFIED (zbMATH 0535.51009) |
| T4 BBBSS 1999 / Ball 2003 | VERIFIED (zbMATH 0945.51002); the Ball 2003 refinement is UNVERIFIED (not re-queried) |
| T5 Gács 2003 | VERIFIED (zbMATH 1050.51006) |
| T6 Szőnyi | UNVERIFIED (not re-queried) |
| T7 DSW 2021 | arXiv ID and title VERIFIED; statement UNVERIFIED (abstract) |
| T8 Ball–Gács–Sziklai | VERIFIED (zbMATH 1142.11081) |
| T9 Ball 1996 Thm 1 (tq+√(tq)+1, no line), Thm 2(i), (ii) | VERIFIED (preprint Thms 1.1, 1.2) |
| T10 Ball–Blokhuis double | VERIFIED (zbMATH 0896.51008) |
| T11 BSS 1999 | UNVERIFIED |
| T12 Szőnyi 1 mod p | VERIFIED (zbMATH 0912.51004; no p ≥ 5 restriction in the review) |
| T13 BPSz 1997 and follow-up | VERIFIED (r ∈ {p, p+1, p+2}) |
| T14 Szőnyi–Weiner Thm 1.1, 1.2, 3.6, Cor 4.10 | VERIFIED |
| T15 Blokhuis–Markó–Szőnyi arXiv:2610.41357 Thm 5.13, 5.18 | Thm 5.18 VERIFIED. Thm 5.13 is **inaccurately summarised**: the theorem has **five** cases; the memo omits case (5), r = 3 with the red set from the three sides of a triangle (vertices possibly switched) |
| T16 Ball–Blokhuis 2013 (m ≤ (n−d)p − e(p−1); plane form n ≤ (r−1)p+1) | VERIFIED (zbMATH 1279.51001; slides) |
| T19 Biró 2000 | VERIFIED (zbMATH 0984.11064) |
| T17, T18, T20–T22 | UNVERIFIED here (prior waves or abstracts); the even/odd-type voidness argument is re-derived below |

## 2. Proofs re-derived

- **Proposition R.** Every class x ∉ ⟨x₀⟩ is fully met ⟺ (T^p−1) | f(T,x) ⟺ Φ_r(x) = Σ_k(−1)^k E_{r+kp}(x) = 0 for
  all r. Here p odd gives (−1)^{r+kp} = (−1)^r(−1)^k. Fourier inversion then says Φ̂_r depends only on x₀·y, i.e. it
  is constant on the lines through d0. VERIFIED. The phrase about Galois invariance is not needed.
- **Lower-load scalar.** p | Φ_r(0) = Σ_k(−1)^k C(n, r+kp). Lucas gives ≡ C(n₀,r)·Σ_k(−1)^k C(n₁,k) = 0 for n₁ ≥ 1.
  VERIFIED.
- **Upper-load scalar.** Write g_x = (T^p−1)^C / f(T,x), a polynomial of degree Cp−n for x ≠ 0. Then
  Σ_x [T^m](T^p−1)^C / f(T,x) = p²·(integer), since the power series of 1/f(T,x) has coefficients that are integer
  combinations of η^{−x·Σ}. For m > Cp−n only x = 0 contributes. VERIFIED.
- **T9 consequence.** s ≤ (C−1)p+1. The complement is (p+1−max x_L)-fold, and a line achieving the max has exactly
  that many points, as Ball's definition requires. VERIFIED.
- **§2.6.** Even/odd-type voidness for odd q. VERIFIED. So is the variance identity Σ(x−x̄)² = sp(1−s/N), and the
  "−O(1)" in it is unnecessary.

## 3. Errors and required edits

- **E1 (WRONG, important for the repo).** §1, "the repo's Lemma Δ(ii) and W17 remove s ≤ 2p".
  - Lemma Δ(ii) is the squarefreeness of G. W17 Thm 1(a) says s ≤ 2p ⇒ G squarefree. Neither excludes sizes.
  - Counterexamples: the Klein set (p = 11, s = 21 < 2p) and the BBW 12-set at p = 7. The open sizes 24–26 (p = 13),
    30–34 (p = 17) and 34–38 (p = 19) in results/counting are also below 2p.
  - The lower end of the window is 3(p+1)/2 (T2), trimmed only by W1-A05 and W28-p6.
  - The same false statement appears in W37-recombine §1.1 and in W32-polychromatic. Those are outside this review's
    scope but should be corrected too. BARRIERS_INDEX row "Half window s < 2p" should be reworded.
- **E2 (WRONG / outdated).** §2.4 T9, "The derived dual set U of W28-p6 is t-fold only for s ≤ 2p+1".
  - U is ⌈T/3⌉-fold for every s. Only its line-freeness (for minimal S) needs s ≤ 2p+1.
  - The sibling memo W37-mine-blocking (Result A, VERIFIED) shows line-freeness is not needed for t ≥ 2.
  - The same correction applies to the BARRIERS_INDEX draft (§8), which is otherwise correct.
- **E3.** T15: add case (5) of Thm 5.13.
- **E4.** §5, "Not read, worth a library copy: Ball 1996 (full text)" is outdated. The author preprint is on Ball's UPC
  page (path simeon.michael.ball/blocking.pdf), and it was read in W37-mine-blocking and in this review.
- **E5 (hygiene, minor).** §2.7 reproduces two short verbatim phrases from Ball's slides in quotation marks.
  Paraphrase them to comply with "no third-party text stored".

## 4. Repeats and hygiene

- The memo cites the relevant BARRIERS_INDEX rows. Proposition R is not in TRIED_LOG, and the root-of-unity Rédei
  polynomial was not computed before. No repeat.
- No absolute paths and no tooling mentions (only an HTTP User-Agent string). The contact address is a generic
  placeholder.
- The data JSON holds metadata only. zbmath_reviews.py writes review texts to a scratch directory given as an argument,
  outside the repo.

SURVIVES AS ROUTE TO PROOF: no — every prime-only polynomial tool found needs H1–H4 (small size, an exact pencil cover,
small defect, or s ≈ (C−1)p), and Proposition R is an exact reformulation whose scalar content is automatic (blocking)
or top-of-window (cap: exactly n > (C−1)p+1, recomputed).
