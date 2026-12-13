# Adversarial review of W60-torus-narrow `deepen.md`

Date: 13 December 2026. Under 1 CPU-minute in total. The independent scripts are in `review_deepen_scripts/` and share no
code with `deepen_scripts/` or `scripts/`. Run them from that directory.
- `chk1.py`: Lemma Bon (sympy); d_t and κ_t; the root L0 of g for G′; the least-p table for G; the C-table at p = 10^100.
- `field.py`: own GF(9), GF(27) and F_p arithmetic, exact generic-load histograms, and an exact model ν by rational
  convolution, with the per-curve law derived directly from the root product (−1)^{t+1}β/κ.
- `conj.py`: PGL-conjugacy of H_{1,5} and H_{1,3} over F_27, and the minimal hypothesis-satisfying width of H_{1,3}.
- `equiv.py`, `pg27.py`: projective equivalence of the q = 27 point sets {y = ±x^5} and {y = ±x^3}.

I also re-ran the four `deepen_scripts/`. Each output is byte-identical to the stored `deepen_out/` file.

## Verdict

**CONFIRMED, with one data-interpretation correction (q = 27) and minor edits.** Every proof labelled solid was
re-derived and holds:
- Lemma Bon;
- Lemma Z_unif;
- Theorem G with explicit P0;
- Theorem G′ with p ≥ ℯ^{203.3};
- G_rob with tolerance uniform in t;
- edits E1–E6.

All numbers in the P0 table, the L0 value, the p = 10^100 C-table and the §5 small-field table were reproduced with
independent code.

The one substantive finding concerns §5, item 2 and the q = 27 paragraphs. The "unexplained coincidence" is explained,
and the explanation changes how the q = 27 failure should be described:
- The point set {y = ±x^5} ⊂ PG(2,27) is the image of {y = ±x^3} under a coordinate permutation. They are the same
  cap-4 set.
- Its identical histogram is also forced by M_1 once the support is {1,4}.

This leaves no solid theorem affected.

## Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| E1 (char ∤ st(t−s); withdrawals) | **CONFIRMED, wording edit** | See note 1. |
| E2 (q = 27 law → q → ∞ limit) | **CONFIRMED** | (468, 208)/676 and M_1 = 1300/676 = 1.923 recomputed. |
| E3 (bounded e = AGY's class; F stronger only at C = 5..7) | **CONFIRMED** | Windows recomputed: 1/(2J−2) = 1/6, 1/10, 1/10, 1/14 for C = 4, 5, 6, 7. |
| E4 (H_{s,t} ~ H_{t−s,t}) | **CONFIRMED** | Divide by a^t, swap coordinates 2 and 3, set b = a^{−1}. |
| E5 (C′ = C(p−1)/(p−2)) | **CONFIRMED** | A torus point is on p+1 lines, 3 of them through vertices. Then μ = \|S_0\|/(p−1) and M_1 = μ(p−2)/(p−1). |
| E6 (gcd(u′,t) = 1) | **CONFIRMED** | Immediate from u′(t−s) − v′t = 1. |
| Lemma Bon | **CONFIRMED** | Induction checked. sympy check for J ≤ 24 here. C(−1,J) = (−1)^J gives b_J(0) = 1. |
| Theorem G (explicit P0) | **CONFIRMED** | See note 2. |
| P0 table (exact least p) | **CONFIRMED** | Independent bisection reproduces all 35 entries shown in §2.2 to 0.1 in log₁₀. |
| Theorem G′ | **CONFIRMED** | See note 3. |
| p = 10^100 C-table | **CONFIRMED** | 36/20/11/6 (t = 2) and 29/18/10/6 (t = 3) reproduced. |
| Lemma Z_unif | **CONFIRMED** | See note 4. |
| G_rob, η(C) | **CONFIRMED** | See note 5. |
| Merge text §10A | **CONFIRMED, one paragraph to fix** | See note 6. |
| §5 data | **CONFIRMED (exact, independent)** | See note 7. |
| §5 item 2 / "not conjugate (checked)" / "coincidence unexplained" | **CORRECTED** | See note 8. |
| §6 "fails at q = 27: M1/M2" | **INCOMPLETE** | See note 8. |
| AGY comparison / novelty | **CONFIRMED, with a caveat** | See note 9. |
| ROUTE TO PROOF: no | **CONFIRMED** | See note 10. |

### Notes

1. **E1.** For (1,5) in characteristic 3, the inertia orders 2, 4 and 5 are prime to 3. (2,7) also satisfies
   3 ∤ 2·7·5. Brute force in `conj.py`: the representations of H_{1,3} over F_27 (integer pairs (s′,t′) whose
   subgroup is PGL-conjugate to H_{1,3}) with 3 ∤ s′t′(t′−s′) have minimal width t′ = 11, from (4,11). Since
   11 > 26/3, the stated claim holds. The sentence "the failures at q = 27 … are pre-asymptotic, not a failing lemma"
   is true, but see note 8 for what the (1,5) set actually is.
2. **Theorem G.**
   - Side orbits under H^{(e)} have size ((p−1)/e)/gcd(s or t or t−s, (p−1)/e) ≥ (p−1)/(et). Each side is a line, so
     it holds ≤ C points. Hence S meets the sides only in vertices.
   - Generic lines (αβ ≠ 0) avoid all three vertices.
   - S_J(S_0) = 0 by Bon, and S_J(ν) ≥ ν(0) ≥ ℯ^{−κ_tC′}.
   - The B∞ errors sum to the right side of (G).
   - Closed form: (1/e)Σ_{i≤J}(i+4)x^i/i! ≤ J(J+4)x^J/e for x = teC′ ≥ 2. Squaring gives P0. log P0 ≈ 2J log t
     + (2J−2) log e, so the window is p^{1/(2J−2)}. Example check: t = 2, C = 4, e = 1 gives 25·64·16·ℯ^{11.10}·8.008^8,
     i.e. log₁₀ = 16.5 ✓.
3. **Theorem G′.** Each step was re-derived:
   - If A ≤ 1 the hypothesis C < A is impossible, so log(teL) < L/5.
   - J ≤ C+1 < L/5 + 1, so (2J+3)² < p.
   - J log x ≤ (C+1)log(teL) < 2L/5, using 2 ≤ x < teL.
   - κ_tC′ < 1.65·C ≤ 0.33·L/log(2L), using te ≥ 2.
   - Sufficient condition: g(L) > 0. Independent bisection gives L0 = 203.236 (10^{88.26}). The grid minimum of g on
     [L0, L0 + 10⁵] is ≥ 0.
   - Derivative tail: g′ = 0.1 − 0.33(log 2L − 1)/log²(2L) − 1/(L+25) − 1/(L+5). This is > 0 once log 2L > 6.6, which
     holds on the stated range.
   - The case C ≥ (p−1)/(et) is the second term of the min.
4. **Lemma Z_unif.**
   - (a) A derangement forces Y = 0, and σ is independent of r. Markov applies with E[Y|r] = β·E[Fix σ] = β, using
     uniform single coordinates on the hyperplane for t ≥ 2.
   - (c) The concave chord argument is correct.
   - (d) κ(d) is the chord slope of ln on [d,1], which decreases in d.
   - (e) Recomputed: d_2 = 1/2, d_3 = 1/3, d_4 = 3/8, d_5 = 11/30, …; min = 1/3; κ(1/3) = 1.647918.
   - κ_t for t = 2..8 matches the stated values: 1.3863, 1.6479, 1.5693, 1.5842, 1.5817, 1.582, 1.582.
5. **G_rob.**
   - Lemma R gives A with all loads ≤ C, so A ∩ sides ⊂ V and μ_A ≤ C′.
   - With J ≥ C, Bon gives S_J(A) = P_A(0) ≤ 1.01ℯ^{−κC′}/5, against S_J(ν) ≥ ℯ^{−κC′}. The B∞ error is O(p^{−ε})
     under t^Je^{J−1} ≤ p^{1/2−ε}. This condition also implies et ≤ p^{1/2}, hence C < (p−1)/(et).
   - Replacing κ_t by 1.648 only shrinks η. Values: η(4) = ℯ^{−6.598}/100 = 1.36·10⁻⁵, and 3.9·10⁻⁵ at t = 2.
6. **Merge text.** Lemmas N∞, Z, Bon, B∞ and Theorems G, G′, G_rob agree with §§1–3 and with the memo as reviewed.
   - Required change: replace the last paragraph ("Over F_{3^r} the cap-4 sets are H_{1,3}-invariant … Every
     representation of H_{1,3} that satisfies the hypothesis has width > (q−1)/3 … So nothing here passes q = 27") as
     in note 8.
   - Its conclusion (nothing passes q = 27) stays true. The stated reason is incomplete, because the same set has a
     width-5, e = 1 symmetry that satisfies the hypothesis.
7. **§5 data, independent.** Own GF(27) with x³ = x² + 2 and GF(9) with x² = x + 1. Every row I recomputed agrees
   exactly in histogram, P(0), ν(0), S_4/S_4(ν) and S_6/S_6(ν):
   - q = 9: (1,2), (1,3) with {1, g}, (1,3) with ±1;
   - q = 27: (1,2), (1,3) ×2, (1,5);
   - p = 31, 211, 1009: (1,2), (1,3), (1,5);
   - p = 31, 1009: e = 3 with nine aligned conics, B = {0}.

   Example: p = 1009, nine aligned conics have P(0) = 0.0794, ν(0) = 0.0819, S_6 = 0.325 against 0.621.

   The model ν(0) = 0.0819 is (1/3)(5/6)^9 + (2/3)(2/3)^9, which pins down the run as nine curves in one κ-class.
   With spread classes (3 per class) my value is ν(0) = (5/6)³(2/3)⁶ = 0.0508, against a measured 0.0562 at p = 1009.
   This is an additional consistent check.
8. **q = 27: the (1,5) "coincidence" is a projective equivalence (new here).**
   - `conj.py` confirms the group statement: H_{1,5} is not PGL(3,27)-conjugate to H_{1,3}.
   - However, the coordinate permutation (x:y:z) ↦ (z:x:y) maps the point set {y = ±x³} (in torus log coordinates
     (k, 3k + 13o)) onto {y = ±x⁵} exactly (`equiv.py`). `pg27.py` also finds identical full PG(2,27) incidence
     profiles: line loads {1: 468, 2: 3, 3: 78, 4: 208}.
   - Reason: the ±-pair is invariant under the order-52 group {(a,b) : b ≡ ta (mod 13)}. Its Weyl (S_3) class depends
     only on t mod 13 through the anharmonic orbit {m, 1/m, 1−m, 1/(1−m), m/(m−1), (m−1)/m}. For m = 3 this orbit is
     {3, 9, 11, 6, 8, 5} ∋ 5.
   - The same happens for (1,7) ~ (1,2) at q = 27 (orbit {2, 7, 12}): independently, the two have identical
     histograms. At q = 243 (mod 121) 5 is not in the orbit of 3, which is consistent with P(0) = 0.165 there.
   - Separately, the identical histogram (468, 208) is **forced** by the first moment for any 52-point torus set with
     generic loads in {1,4}: n1 + n4 = 676 and n1 + 4n4 = 52·25.
   - Consequences:
     (a) The summary's "the q = 27 (1,5) set is not conjugate to the (1,3) one (checked)" is false at the level of sets.
         It is true only for the groups. No script in `deepen_scripts/` performs that check.
     (b) The cap-4 set of PG(2,27) is invariant under a conjugate of H_{1,5}: width 5, e = 1, with 3 ∤ 1·5·4. For that
         representation, M1/M2/W/N hold and only the quantitative threshold fails (q = 27 ≪ P0; Err_4 = 4.7·10³).
         So "the step that fails at q = 27 is Lemma M1/M2" (§6, E1, merge text) is incomplete. The failure has two
         modes for the **same** set: M1/M2 fail via H_{1,3} (t = 3 = char), and B∞ is vacuous via H_{1,5}. This also
         matches required edit 4 of the W60-monodromy-check review.
     (c) The TRIED_LOG "untried variant: explain the q = 27 coincidence" is resolved. It should be replaced by the
         explanation above.
9. **AGY / novelty.**
   - K ≤ eμ ≤ eC′ is correct: each nonempty B_κ contributes ≥ (p−1)/e points.
   - The bounded-e/t entries are AGY's class, as stated. The "conics plus ≤ 3 vertices" gap is honestly flagged.
   - Caveat: c₀ in AGY Thm 1.2 is not explicit, so no **specific** column of the P0 table can be certified as beyond
     AGY. The "e > log p0" criterion in §2.2 is heuristic, and only the asymptotic regime e/log p → ∞ is certainly
     new.
   - For t = 2 with bounded e, AGY (modulo the vertex gap) would give C ≳ c₀ log p/e. That is stronger than G′'s
     log p/(5 log log p), so G′ is new only as e grows (as §0 says, "new for e → ∞"). For t = 3, G′ supplies a rate
     where AGY Thm 1.3 has none.
   - No earlier uniform-in-t κ bound appears in the repo: grep for "ln 3" / κ_3 finds only unrelated uses (W28 κ_j, W30).
   - The AGY theorem numbering was not re-checked here. The W60-monodromy-check review records a check against the
     arXiv v2 HTML.
10. **Chain.** S1 only. The S2 step is equivalent to NO_C, and the small-|H| range is untouched, as stated. Nothing in
   the file reduces a general (1..C)-set to an invariant one.

## Required edits

1. §5 item 2, §6, E1, the summary and the TRIED_LOG draft:
   - Replace "H_{1,5} is not conjugate to H_{1,3} … coincidence not explained" with: "as point sets,
     {y = ±x⁵} = π{y = ±x³} for the coordinate cycle π at q = 27, because the ±-pair stabiliser {b ≡ ta mod 13} has
     Weyl class depending on t mod 13, and 5 ∈ {3, 9, 11, 6, 8, 5}. The histogram is also forced by M_1 on the support
     {1,4}."
   - Remove "(checked)" for set non-conjugacy.
2. §6 and merge-text §10A, last paragraph: the q = 27 cap-4 set has two failure modes. Via H_{1,3} (t = 3 = char), M1/M2
   fail. Via a conjugate of H_{1,5} (hypothesis holds, e = 1), only the threshold fails (Err_4 ≈ 4.7·10³). The
   conclusion "nothing passes q = 27" is unchanged.
3. §2.2: soften "the e = 100 column for C ≤ 6 … is the part beyond AGY" to "heuristically (c₀ not explicit)".
4. TRIED_LOG "untried variants": drop "explain the q = 27 coincidence" (resolved here).

SURVIVES AS ROUTE TO PROOF: no — G, G′, G_rob and Lemma Z_unif are correct, but they are S1 results for split-torus-invariant (or Hamming-close) sets only. The reduction of a general (1..C)-set to such a set is equivalent to NO_C and is untouched, and the q = 27 cap-4 set (which is the (1,5) set in other coordinates) shows that nothing here reaches small fields.
