# Adversarial review of W37-recombine (memo.md, scripts/, data/)

Date: 2026-12-12. Scope: memo.md §0–§7 and the seven scripts and data files. Method: the cited sources were
re-queried and read again (Ball 1996 author preprint from Ball's UPC page; Ball–Gács author preprint, UPC handle
2117/1403; Szőnyi–Weiner arXiv:1901.09649; Bagchi arXiv:1712.07391). Every proof was re-derived by hand. Every
numerical claim that matters was recomputed with independent code, written from scratch for this review and not
stored in the repo. That code has its own PG(2,q) toolkit for prime q and for q = 9, 27, its own coordinate changes,
spectrum solver, I(f) search and codeword weights. TRIED_LOG.md and BARRIERS_INDEX.md were searched for repeats.

Labels: VERIFIED (matches the source or the recomputation), WRONG, UNVERIFIED, PLAUSIBLE.

## 0. Verdict

- The ROUTE TO PROOF: no verdict stands. None of A1–A4 reaches the window centre.
- The four mathematical statements hold: Prop A1, Theorem A2, Prop A4, and the Ball–Gács statements as used.
- One headline number is overstated:
  - The "631 new sizes" of A1 (185 for p ≤ 397) were checked only against W1-A05 **Thm 2** (case A).
  - Against the full W1-A05 result (Thm 1(B), (C) and Thm 2), only **70** sizes are new over 13 ≤ p ≤ 1009, and 19 for
    p ≤ 397. All 70 are in the residue r = 2 with p ≡ 2 (mod 3), which is the W28-p6 "case-B gain".
  - The r = 0 and r = 1 residue claims of §1.1 add nothing at the size level.
- One ingredient is misstated. Lemma Δ(ii) and W17 do **not** exclude s ≤ 2p.
- Required edits are listed in §5.

## 1. Citations (re-queried)

| Claim in memo | Source checked | Status |
|---|---|---|
| Ball 1996 Thm 1.2 = Thm 4.2: t-fold, p > 3 prime; t < p/2 ⇒ \|B\| ≥ (t+½)(p+1); t > p/2 ⇒ \|B\| ≥ (t+1)p | Ball preprint (17 pp.), Thm 1.2 p. 2 and Thm 4.2 p. 8 with proof | VERIFIED. There is no line-free hypothesis in Thm 4.2. The paper's definition of t-fold requires some line with exactly t points; the fold of U may exceed ⌈T/3⌉, but the bound min((t+½)(p+1),(t+1)p) is non-decreasing in t, so the use is valid (add one sentence) |
| Ball 1996 Thm 2.5(1): t-fold set containing a line, (t−1,q) = 1 ⇒ \|B\| ≥ q(t+1) | same, p. 4 | VERIFIED |
| BG definition I(f) = min{i+j : Σ x^j f(x)^i ≠ 0} (p. 1) | BG preprint dated 19 Nov 2007, p. 1 | VERIFIED |
| BG Thm 2.4 (threshold (p−1−2ε)/t + t − 2 + ε; ≤ t−1 or ≥ I(f)+3−t > (p−1)/t+1 points) | p. 6 | VERIFIED |
| BG Conj 2.5, Thm 2.6, Thm 3.1, Thm 3.2 (I(f) ≥ (p+5)/3 ⇒ conic), Cor 3.3; I(f) ≥ M(f)+1 | pp. 2, 7–10 | VERIFIED |
| "Thm 2.4 can hold for some t only if I(f) > 2√(p−1) − 7/4 (abstract)" | abstract and §2 | PLAUSIBLE. In BG this is the standing hypothesis (n > 2√(p−1) − 11/4). The exact minimum of the threshold over t is 2√(p−1) − 2 for odd I(f), so "only if" is off by at most 1/4. The comparisons in §3.2 are unaffected |
| Szőnyi–Weiner Cor 4.10 (p > 17, w ≤ 4p−22 ⇒ ≤ 3 lines or Ex. 4.7) | arXiv:1901.09649, Cor 4.10, Thm 4.8, Cor 4.9, Result 4.5 | VERIFIED |
| Chouinard gap, Bagchi fourth weight 3p−3 | SW Result 4.5(2); Bagchi Thm 1.1 | VERIFIED |
| W1-A05 Thm 2 (case A: D ≥ 3(p+1)/2) | repo, wave-1 memo (reviewed SOLID) | VERIFIED as a repo statement. Its siblings Thm 1(B) and Thm 1(C) were omitted (see §5 E1) |
| "half-window exclusion s ≤ 2p (paper Lemma Δ(ii), W17)" | paper.tex Lemma Δ; TRIED_LOG W17-halfwindow | **WRONG**, see E2 |

No stored third-party text was found. The BG preprint was read outside the repo, and no wording from it is
reproduced beyond theorem statements in the memo's own words.

## 2. Proofs re-derived

- **Window identity.** 8D = 24p+9−u² follows from Σ(x−1)(4−x)t_x = 2D with Σx_L = s(p+1) and Σx_L² = s(s+p).
  VERIFIED by hand.
- **Prop A1.** The steps check:
  - 3|U| = T(p+1)+p+2t₂+t₃;
  - U is ⌈T/3⌉-fold, through Σ_{L∋Q}(x_L−1) = T or s−1 with each term ≤ 3;
  - Ball's branch t < p/2;
  - t₂ ≤ D.

  The closed form u² ≤ (22−4r)p+3−4r follows. The spectrum form t₄ ≥ B − Q₂ + Q₃ was re-derived from the three
  moment equations. VERIFIED.
- **Residue paragraph of §1.1.** WRONG as a novelty claim:
  - r = 0 (T ≡ 0) is case C of W1-A05. There Thm 1(C) gives D ≥ (4p−4)/3, far above Prop A1's ((p+3)/4).
  - r = 1 with p ≡ 1 is case B. Thm 1(B), D ≥ (N−s)/(p−1) ≈ p, beats (3p+5)/4. Its proof is elementary and holds for
    every s: in case B each off-S point lies on a defect line, and a defect line has ≤ p−1 off-S points.
  - Only r = 2 with p ≡ 2 (D ≥ (5p+7)/4 > p) is new at the size level. This is what W28-p6 §2.2 already says
    ("the only gain is case B with p ≡ 2 (mod 3)").
- **Theorem A2.** Re-derived step by step:
  - integrality of μ;
  - π_j(m) = Σ(n−1)c^j for 1 ≤ j ≤ p−2;
  - isobaric Newton identities, giving deg p_j^Φ ≤ j;
  - the multiset of size h;
  - Newton inversion for h < p;
  - the centre argument (T2);
  - the pair count with p−τ_m ≥ ⌈e/k⌉ and z ≤ h.

  Algebra checked: (e+⌈e/k⌉−h) ≥ (ke−(k−1)d0)/k. VERIFIED.
  - **Remark "spurious roots" is mis-justified.** If Φ(X,m) = E_m·U_m^k, then
    P_j(m) = Σμc^j + (k−1)Σ_{U_m(u)=0} u^j. So the extra roots enter H(X,m) with multiplicity **k−1**, not "μ divisible
    by k". The conclusion (1)–(3) still holds, because extra roots only enlarge the vanishing set of η_Q and h is
    unchanged. Fix the wording.
  - The d0 = 0 case gives (p+e)/k. That is weaker than Cor T* of W32, as stated. VERIFIED.
  - The §2.3 asymptotics at the centre (w = 1: e = p+1; w = 4: e = p−2; both 2p/3 + O(d0)) are VERIFIED. So is the
    C = 5 threshold β < 0.21 for α = 1.5 (10.5β < 2.25).
  - §2.1 identities (v₁(V) formula, Σ_{V∉S}(2v₂+v₃) = 2(p−1)t₂ + (p−2)t₃, D = 3p+1 at s = 2p+2) are VERIFIED.
- **Prop A4.** a₁ ≥ n(p+1) − 2·C(n,2) = n(p+2−n), and the minimum over 4 ≤ n ≤ p−2 is 4p−8 > 4p−22. VERIFIED (also
  random tests at p = 7, 11, 13: wt − n(p+2−n) ≥ 2 in 9,000 trials). The scope caveat is in E4.
- **A3 chain.** The logic is correct. Thm 2.4 with t ≤ C adds structure only if I(f) is large. The invariance of
  I(f) under x ↦ ax+b and f ↦ αf + cx + d is VERIFIED (the binomial expansion keeps total degree).

## 3. Independent computations

| Claim | Recomputed | Status |
|---|---|---|
| Ball row margins: q = 9 sets \|U\| = 41 vs 35; q = 27 54-set \|U\| = 287 vs 266; q7: 34 vs 28; Klein 49 vs 42 | own GF(9), GF(27) arithmetic and own loads; sets are (1..4)-sets (min 1, max 4) | VERIFIED |
| 631 sizes (7,702 → 7,071), 185 over 71 primes for p ≤ 397; examples p = 13: 37; p = 23: 58, 60; p = 397: u = 89, 95, 97; p = 1009: u = 137..155; 0 closed-form violations | own spectrum solver (t₃ = Q − 3t₄, t₂ = 3t₄ + c), own case-A cut | VERIFIED **relative to Thm 2 only** |
| same, relative to W1-A05 Thm 1(B) + Thm 2 | — | 189 new (58 for p ≤ 397) |
| same, relative to W1-A05 Thm 1(B), 1(C) + Thm 2 | — | **70 new (19 for p ≤ 397), all r = 2, p ≡ 2 (mod 3)**; e.g. p = 23: s = 58 only; p = 13, 397, 1009: none |
| Ball row on the open q = 17, 19 spectra: removes 9-31/{61}, 10-31/{59,60,61}, 11-36/{81}, 14-45/{141}; no case closed | own parsing and solver | VERIFIED (spectrum-level, so genuinely new for the pipeline) |
| Theorem A2 (1): H(X,m) = ∏(X−c)^{μ_m(c)} for an interpolating Φ | 374 instances (random pairs of directions with equal d_m, Φ linear in Y, total degree checked) on q7, Klein, q13_cap5, PG2_13_cap5_s21_1 (k = 3 and 4) | VERIFIED, 0 failures |
| mean d_m (3.9, 4.1, 9.8, 14.8, 17.3, 4.0, 19.1, 24.2, 21.1) | own code | VERIFIED |
| A2 "ratio ≤ 0.16 at window-centre sizes" | data/a2_defect_interp.txt itself | **WRONG**: q7_cap4 (s = 2p+2, exactly the C = 4 centre) has 0.333. The ≤ 0.16 holds for the cap-5 sets at s ≈ 2.2–2.7p |
| A3 exact max I(f), full V ∈ S scans: q9 set0 = 4, set1 = 4, set2 = 3; q13_cap5: 19 admissible pairs, max 3; Klein: 0 admissible; q27: exactly 2 admissible pairs with I = 6 and 10 | own MITM, cross-checked by brute-force enumeration (q7, q9) | VERIFIED |
| A3 table q7_cap4 max I = 2 | full V ∈ S scan (9 admissible pairs) | max is **3** (< 3.15). The table value is a sample maximum; label it as such or use 3 |
| A3 x³ graph over F₂₇: I = 10 | hand: j+3i ≡ 0 (mod 26), min i+j = 8+2 | VERIFIED |
| A4 weights: p = 7, λ = (0,2,1,0): 45 vs union 57; range over codewords using ≥ 1 line 0.557–1.0·N; q19: 363–381 of 381 | own code | VERIFIED; the summary table's "0.4–1.0·N" is inconsistent with the text and the data |

## 4. Repeats

- TRIED_LOG and BARRIERS_INDEX have no entry for I(f) on transversals, for small-weight line-code words of load
  classes, or for a defect-tolerant Lemma T.
- A2 answers the untried "Padé (signed-weight) version of L2" (W31-bbm-arcs) and "T* for near-cube directions" (W32).
- A1 is an extension of W28-p6 together with W37-mine-blocking Result A. It is a repeat in substance for r = 0, 1, see
  E1.
- A3 carries out the untried item of W37-mine-blocking §4. No repeat.

## 5. Required edits

- **E1 (important).** §0 row A1, §1.1 "Residues", §1.2 first bullet, §7 outcome, and the BARRIERS_INDEX amendment
  draft all need correcting.
  - Replace "631 new sizes (185 for p ≤ 397)" with "70 new sizes over 13 ≤ p ≤ 1009 (19 for p ≤ 397), all with r = 2
    and p ≡ 2 (mod 3)". The other 561 are already excluded by W1-A05 Thm 1(B) or 1(C).
  - If Thm 1(C) is not to be relied on, use 189 (58), counted against Thm 1(B) + Thm 2.
  - Delete the r = 0 and r = 1 items of the residue list, and keep only the 23.6% band.
  - The six q = 17, 19 spectrum removals stand.
  - Also correct the sentence "185 ... identical to the count in W37-mine-blocking", which inherited the same omission.
- **E2 (important, factual).** Delete "the half-window exclusion s ≤ 2p (paper Lemma Δ(ii), W17)" from §1.1 and from
  the a1_ballU_core.py docstring.
  - Lemma Δ(ii) is the squarefreeness of G, and W17 Thm 1(a) says s ≤ 2p ⇒ G squarefree. Neither excludes sizes.
  - Counterexamples in the repo: the Klein set (p = 11, s = 21 < 2p); the BBW 12-set at p = 7; the open sizes 24–26 at
    p = 13, 30–34 at p = 17 and 34–38 at p = 19 in results/counting.
  - The counts do not change, since Core(p) was restricted to s ≥ 2p+1 by choice.
- **E3.** §2.2 "spurious roots" remark: the extra roots have multiplicity k−1 in H. The conclusion is unchanged.
- **E4.** §0 row A4 and §5: write "0.55–1.0·N", not "0.4–1.0·N".
  - "The weight-gap theorems never apply" should read: "Prop A4 excludes 4 ≤ n ≤ p−2. The relevant load-class codewords
    use n ≥ p−1 lines, where small weight would mean a clean majority, which the moments do not force (W32 LP)."
  - The body text already says this; the summary overstates it.
- **E5.** §2.3 data paragraph and §7: replace "ratio ≤ 0.16 at centre sizes" with "≤ 0.16 for the cap-5 witnesses at
  s ≈ 2.2–2.7p; 0.33 on q7_cap4 at the C = 4 centre, where the bound exceeds p+1".
- **E6.** §3.2 table: q7_cap4 max I(f) is 3 over V ∈ S (full scan), not 2.
- Nits:
  - "On the lower side (u < 0, s ≤ 2p+1)": u < 0 ⟺ s ≤ 2p+2.
  - Add the monotonicity remark for the exact fold of U.
  - web.mat.upc.edu resolves now; Ball's 1996 preprint is at simeon.michael.ball/blocking.pdf there.

## 6. Hygiene

- Memo, scripts and data contain no absolute paths and no tooling mentions.
- The data files hold numbers only; no third-party text is stored.
- Scripts use paths relative to their own location.

SURVIVES AS ROUTE TO PROOF: no — the four chains are correct as conditional or negative statements, and none reaches
the window centre: A1 is a top-of-window size bound (after correction only 70 new sizes, r = 2, p ≡ 2 mod 3) that
the q = 9, 27 sets satisfy; Theorem A2 needs > ≈ 2p/3 algebraically aligned defect directions on one line, which is
neither forced nor observed (≤ 9); A3 needs I(f) ≳ 2√p, observed ≤ 4 at primes; A4 needs a clean majority.
