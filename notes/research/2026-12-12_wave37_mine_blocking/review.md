# Adversarial review of W37-mine-blocking (memo.md, scripts/, data/)

Date: 2026-12-12. Method:
- Re-queried and read again: Ball 1996 (author preprint, Ball's UPC page), Ball–Gács (UPC handle 2117/1403),
  Szőnyi–Weiner arXiv:1901.09649, Blázsik–Héger–Szőnyi arXiv:1909.02867, Csajbók–Héger arXiv:1805.01267, Bagchi
  arXiv:1712.07391, arXiv:2601.19879, and zbMATH reviews for B5 and B13–B16.
- Proofs re-derived by hand.
- Numbers recomputed with independent code (own toolkit and spectrum solver, not stored).

## 0. Verdict

- **Result A (Claim A1) is VERIFIED.** Ball's Thm 4.2 has no line-free hypothesis. The paper defines only 1-fold
  blocking sets as line-free. In the proof, the m = 0 subcase is exactly the "p+t−1 points on a line" case. The memo's
  reading is correct.
- **Claim A2, the count, is reproduced but overstated as new.**
  - 185 sizes over 71 primes 13 ≤ p ≤ 397: VERIFIED against cut1 (W1-A05 Thm 2).
  - The memo correctly warned that the sizes were not cross-checked against the rest of W1-A05. This review did the
    cross-check: W1-A05 Thm 1(B) and Thm 1(C) already exclude 166 of the 185.
  - Only 19 are new, all with T ≡ 1 (mod 3) and p ≡ 2 (mod 3). This is the W28-p6 case-B gain, now valid on the upper
    half too. With Thm 1(B) alone (elementary), 58 are new.
- **Lemma W and its consequence via BHSz Thm 2.9 are VERIFIED.** BHSz gives T > 3p/8 + 1, i.e. s > 11p/8 + 2.
- ROUTE TO PROOF: no. This is correct.

## 1. Citations

| Item | Status |
|---|---|
| B1 Ball 1996 Thm 1.2 = 4.2 | VERIFIED (preprint pp. 2 and 8). Nit: the preprint has 17 pages, not 13, and Thm 4.2 is on p. 8, not p. 9 |
| B2 Ball Thm 3.1; "q prime, m > 1 ⇒ m ≥ (q+1)/2" | VERIFIED |
| B3 Blokhuis affine (t+1)q−1 (Ball Thm 2.4); Ball Thm 2.5(1) | VERIFIED |
| B4 m_n(2,p) ≤ (n−1)p+1, equality at n = (p+1)/2, (p+3)/2 | VERIFIED (Thm 4.2(2) via complements; Ball's Intro item 3) |
| B5 Ball–Blokhuis double: q < 9; q = 11..19: (5q+7)/2; 19 < q = p^{2d+1}; square | VERIFIED as restated in Ball 1996 Thm 1.3. zbMATH 0896.51008 gives "square > 16" and "3 < q = p^{2d+1}" for the original theorem, a harmless range difference |
| B6 Ball triple (7q+9)/2 for q = 11, 13, 17 | VERIFIED (Ball 1996 Thm 1.4) |
| B7 Csajbók–Héger: sizes, Hill's theorem q ≢ 2 (mod 3), Thm 1.1, Conj 1.3, BKW p = 13 example | VERIFIED |
| B8 BHSz Thm 1.9 and Thm 2.9 | VERIFIED. Nit: "weights < p" is not a hypothesis of Thm 2.9 as stated in the source; it is harmless, since W satisfies it |
| B9 FSSW 2012; B10 BLSS | UNVERIFIED (not re-queried) |
| B11 SW Thm 1.1 (δ < (√q/2)(q+1)); Thm 1.2 needs h > 1 | VERIFIED. Thm 1.2's failure at h = 1 is attributed in SW to the De Boeck–Vandendriessche examples (SW Ex. 4.6, 4.7, "weight 3p"); the memo's "weight 3p−3" matches Bagchi's DBV reference. PLAUSIBLE |
| B12 SW Thm 4.8, Cor 4.9, Cor 4.10, Result 4.5 (Chouinard, FFSVW); Bagchi 3p−3 | VERIFIED. Nit: Cor 4.9 has a range condition on k that the memo omits |
| B13 Gács–Sziklai–Szőnyi; B14 Blokhuis–Pellikaan–Szőnyi (3(3p−5)/20) and follow-up | Titles and sources VERIFIED (zbMATH 0874.51002, 0877.51010, 0897.51004). r ∈ {p, p+1, p+2} VERIFIED. The 3(3p−5)/20 statement is UNVERIFIED (the zbMATH text is garbled) |
| B15 Szőnyi 1999 | UNVERIFIED here (VERIFIED in the polynomial memo's T6 source chain) |
| B16 Gács 2003 | VERIFIED (zbMATH 1050.51006) |
| B17 Ball survey ch. 5 | UNVERIFIED (not re-queried) |
| B18 Ball–Gács Thms 2.4, 2.6, Conj 2.5, I(f) ≥ M(f)+1 | VERIFIED |
| B22 arXiv:2601.19879 Thm 1.13 | VERIFIED |
| B24, B25 arXiv IDs | titles VERIFIED; content UNVERIFIED |
| B19–B21, B23 | UNVERIFIED (abstract level) |

## 2. Proofs re-derived

- **Claim A1.**
  - Second argument: take a line L ⊂ B as ℓ∞. Then B∖L is affine (t−1)-fold, and B3 gives (tp−1)+(p+1) = (t+1)p.
  - First argument (m = 0 ⇒ (s−a)^p | f, giving p+t−1 affine points on y = −a): matches Ball's text.
  - VERIFIED.
- **Claim A2.** VERIFIED as a lower bound on 2t₂+t₃ for every s:
  - U is ⌈T/3⌉-fold;
  - 3|U| identity;
  - the Ball bound is monotone in the fold (needed because Ball's t-fold requires some exactly-t line).
- **Lemma W.** For Q ∉ S the weight is Σ(x_L−1) = s−(p+1) = T; for Q ∈ S it is s+p−(p+1) = T+p. |W| = s(p+1)−N =
  T(p+1)+p. VERIFIED. The BHSz consequence is VERIFIED: if T ≤ 3p/8+1, the size condition holds and the conclusion
  |W| = T(p+1) contradicts it.
- **Consequence 2 (projective triangle).** Not re-derived. HEURISTIC as phrased.

## 3. Independent computations

- prop3_fullwindow (185 sizes, 71 primes; examples p = 13: 37; p = 23: 58, 60; p = 397: 841, 844, 845; nothing new at
  p = 5, 7, 11):
  - VERIFIED against case A.
  - Against W1-A05 Thm 1(B), 1(C) and Thm 2: 19 new for p ≤ 397. For example p = 23: s = 58 only; p = 13 and
    p = 397: none.
- tfold_with_line (CP-SAT): not re-run. The p = 5 optima 15, 20, 25 = (t+1)p are consistent with Ball Thm 2.5(1).
- wdual_check: not re-run. The identity is exact (above).

## 4. Required edits

- §0 (A) and §2 Claim A2 / computation, and §7 drafts:
  - Add "of these, 166 are already excluded by W1-A05 Thm 1(B)/(C); 19 are new (T ≡ 1, p ≡ 2 mod 3)".
  - Replace the warning "not yet cross-checked" with this result.
- §5: correct the page numbers (17-page preprint; Thm 4.2 on p. 8).
- B8: drop "weights < p", or mark it as an extra condition.
- §4: the "untried and cheap" I(f) measurement was done in W37-recombine A3. Max I(f) is ≤ 4 at primes, against the
  threshold ≈ 2√p.

## 5. Repeats and hygiene

- Result A extends W28-p6 (TRIED_LOG line "only s ≤ 2p+1"). The extension is genuinely new.
- Lemma W closes a W28-p6 untried variant. No repeat found.
- No absolute paths and no tooling mentions (the only such string is an HTTP User-Agent header).
  The placeholder contact address is generic.
- The data JSON holds metadata only (identifiers, titles, authors, DOIs, MSC, open-access URLs). No abstracts or review
  texts are stored.

SURVIVES AS ROUTE TO PROOF: no — the mined tools act only with small fold and small excess, small defect, or existing
graph/direction structure; the one bridge (Ball on U) is a size bound that, after cross-checking with W1-A05, adds 19
top-of-window sizes for p ≤ 397 and nothing at the centre.
