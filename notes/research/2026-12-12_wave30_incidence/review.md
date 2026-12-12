# Review of W30-incidence (adversarial)

Date: 2026-12-12. Scope: memo.md, scripts/, out/. Budget: 1 core, nice 19, about 2 CPU-minutes of my own
compute. No files other than this one were edited. Nothing was committed.

## What I did independently

* I wrote my own incidence code. It uses a different field representation and different irreducible
  polynomials: GF(9) with x² = x+1, and GF(27) with x³ = x+1. Lines are computed by evaluating a·x+b·y+c·z
  over all points, not through the memo's chart formulas. The script is kept outside the repo.
* I rebuilt the Baer subplane (q = 9) and the two-graph set (q = 27), and checked a random 93-point set
  at p = 31 as a baseline.
* By hand: the two-graph set has loads in {1..4} because x³ ∓ a·x is F₃-linear. If a ≠ 0 is a square,
  x³ − a·x is 3-to-1 and x³ + a·x is bijective, since −1 is a non-square for r odd. The two graphs share
  only (0,0). This confirms s = 2q.
* I re-derived Lemmas 1, 2 and G, Cor. G1 and G2, and Prop. 4 line by line.
* I checked the Stevens–de Zeeuw and Rudnev abstracts on arXiv, and the repo rows BARRIERS_INDEX
  (wave-24 row), TRIED_LOG (W24-lowerbound-judgement) and W30-sumproduct memo §5 (Theorem T and the
  "scale gap" paragraph).

Results:
* Lemmas 1–2 hold exactly at q = 9, 27 and on the random p = 31 set. The identities hold for any point set.
* The two-graph set at q = 27 has t = (27, 52, 208) for loads 2..4. The slope-1 load-4 class has |A| = 8
  and |A+A| = 9. Both match the memo.
* The Baer configuration gives SdZ ratio 1.208, which matches.
* At q = 27 I extended the class test to the true SdZ point range, m ≤ q^{8/5} instead of q^{15/11}, with
  every threshold k ≥ 2. The best ratio I/(mn)^{11/15} in the window m^{7/8} < n < m^{8/7} is 0.62. For
  comparison, a random 3q-point set at p = 31 reaches 0.90. The q = 27 conclusion is unchanged.

## Per-claim verdicts

| claim | verdict |
|---|---|
| Lemma 1 (pencil identity) | **CONFIRMED** (re-derived; exact in independent code). Standard. |
| Lemma 2 (line-sum identity) | **CONFIRMED** (re-derived: Σ_{M≠L}[x_M=j] + (q+1)[x_L=j]; exact in independent code). Standard. |
| Prop. 4 (Vinh = expander mixing, any plane) | **CONFIRMED.** AAᵀ = qI+J, (q+1)² = q+N, second singular value √q. Standard, already in BARRIERS ("spectral adds nothing") and W30-sumproduct §5. |
| Cauchy–Schwarz I ≤ m√n + n | **CONFIRMED.** |
| Lemma G | **CONFIRMED.** Re-derived: √n ≤ 2m/k, k^{7/15} ≥ 2^{−8/15}K·m^{1/5}. The "automatic" clause needs only n > (K/2)^{15/4}m^{11/4} > m^{8/7}. Elementary. The 1358-configuration test adds nothing to a proof but is harmless. Note that Lemma G does not use SdZ: it is a statement about which configurations *would* contradict SdZ. |
| Cor. G1 | **CONFIRMED, with a nit.** The hypothesis K ≥ C is only sufficient. For any fixed K > 0 the conclusion n ≥ (K/C)^{15/4}m^{11/4} leaves the range once m ≥ (C/K)^{O(1)}. Since the SdZ constant is unknown, state the corollary asymptotically. The claim that it extends the BARRIERS rich-line row from S to all subsets of S is correct. That row is labelled heuristic, so this is a genuine upgrade to a proved statement, but an easy one. |
| Sub-samples at random level (δ^k p² vs m^k p^{2−k}) | **CONFIRMED** as an expectation computation. Label "solid" is fine. |
| Cor. G2 | **CONFIRMED with a correction.** The centre Q of a pencil (and each of the ≤ C′ centres) lies on *all* lines of Y, so "every point of X lies on ≤ C′ lines" fails at the centres. The bound becomes I ≤ C′m + C′n (or exclude the centres). The conclusion survives asymptotically. |
| Regime trichotomy ("every configuration is S-anchored, dense ≍ p², or sparse ≤ p^{15/11}") | **OVERSTATED.** (a) The SdZ range in characteristic p is m^{−2}n^{13} ≪ p^{15} (abstract checked), not m ≤ p^{15/11}. That bound is the balanced case only; with n ≈ m^{7/8} the range reaches m ≈ p^{8/5}. (b) Unanchored configurations of size between the SdZ range and ≍ p² are not covered by any listed case. There, Vinh is nontrivial only when mn > q³, and no prime-field bound is cited. The regime is dead for lack of a tool, which is a different reason from "Vinh is field-agnostic". |
| §4.2 grids / Cauchy–Davenport doubling 0.6 at q = 9, 27 | **CONFIRMED** (|A| = 8, |A+A| = 9 reproduced). Wording: the char-3 sets do not "violate" Cauchy–Davenport, which is a theorem about F_p. Say "would violate the F_p bound" or "show the F_q analogue fails". Correctly attributed to the additive/Rédei lens. |
| H1, H2 | **Heuristic: label correct.** H2's claim that Lemma 2 is the complete list of linear line identities is unproved and should say "the only ones found". |
| Prop. 5 | **DOWNGRADE to data + heuristic inference.** Four reasons follow the table. |
| Remark on BKT in F_{3^r} | **Heuristic: label correct.** Wording "an incidence argument would be refuted": an argument is not refuted. Say "any argument whose only prime-sensitive input is such a bound would also prove c(PG(2,3^r)) > 4, which is false". |
| §6 data at primes | **CONFIRMED as data** (summaries in out/ match the tables). The Prop. 5 caveat below must be carried into §6. |
| (MI) "the lens closes if and only if" | **WRONG AS STATED.** (i) Not sufficient: with |X| ≤ p^{15/11−δ} and |Y| up to |X|^{8/7}, m^{−2}n^{13} can reach m^{90/7}, so SdZ's characteristic condition fails for m > p^{7/6}. (ii) Not necessary: it excludes the valid unbalanced range up to m ≈ p^{8/5}. (iii) "Iff" also ignores other prime-field tools (Rudnev point–plane on 3-D configurations, BKT-type bounds) that the memo itself lists as untried. |
| ROUTE TO PROOF: no | **AGREE.** |
| Novelty statement | **NEEDS QUALIFICATION.** The architecture of §0 and §4 is the incidence copy of W30-sumproduct §5: Theorem T says the structure step must fail in char 3, and the scale-gap paragraph says canonical objects are bounded or dense, intermediate scales need sub-samples or level sets, and the upper bound alone is satisfied by random sets. The memo cites W30-sumproduct only for the char-3 obstruction. The genuinely new point is that SdZ, unlike sum-product (Tao 2009), has no known char-3 version, so the transfer is not automatic and Prop. 5 supplies data instead. This should be said explicitly. |
| Hygiene | **CLEAN.** No absolute paths and no tooling mentions in memo, scripts or out/. Scripts default to repo-relative paths. |

### Prop. 5: why it is data, not solid

1. **Φ_C is a constant-free finite statement, so its truth at small q is formal.**
   * Its threshold "n_rich > m^{7/8} with k₀ = ⌈m^{3/7}⌉" is a normalised *necessary* condition from Lemma G
     with K = 1. The constant 2^{−8/7} is dropped, and the threshold that is actually needed varies
     between m^{1/2} (at n = m^{7/8}) and m^{3/7} (at n = m^{8/7}).
   * A random set reaches SdZ ratio ≈ 0.9 at these sizes. "False at q = 27" therefore says nothing about
     an asymptotic structure step, and the one growth point (q = 27 → 243: 0.066 → 0.009) is weak trend
     evidence.
2. **The memo's own data show Φ_C holding formally at prime witnesses.** In out/classes_all.txt,
   n_rich/m^{7/8} exceeds 1 at p = 29, 37, 41, 43, 53, 101 and 139 (up to 1.755, SdZ ratio up to 1.16).
   The memo explains these as small orbit configurations (m ≤ 65, k₀ ≤ C), and that explanation is
   plausible. But Prop. 5 as stated presents "false at 27, 243" as decisive, while the same statistic
   separates the tested prime witnesses from char 3 in the *opposite* direction from vacuity. This must
   be stated next to Prop. 5.
3. **The q = 27, 243 classes are few.** There are 16 classes, and the two-graph set is highly symmetric.
   The tested range was m ≤ q^{15/11}. I extended q = 27 to m ≤ q^{8/5} with all k ≥ 2 and found no
   change (max ratio 0.62). q = 243 was not re-run in the extended range.
4. **The conclusion "incidence theory adds nothing / would carry the whole problem" does not follow.**
   What follows is only that the structure step must itself be prime- or characteristic-sensitive. A
   prime-sensitive structure step combined with SdZ is not excluded. Compare Theorem T, which says
   exactly this and no more.

The Baer case is also mislabelled. Its configuration (13 Baer points, 13 Baer lines, 4 per line) is
**S-anchored**: the rich points of the line class x_L = 4 are the points of S. Cor. G1 applies with
K = 1.21 < C = 4. It is not an instance of the "sparse unanchored" regime and not a "subplane-type rich
configuration" in the sense the lens needs.

## REQUIRED edits (before commit)

1. **§2, §0 regime 3, §7 (MI), TRIED_LOG draft.** Replace the size cap "|X| ≤ p^{15/11}" with the true SdZ
   condition m^{−2}n^{13} ≪ p^{15} (m^{7/8} < n < m^{8/7}). Say that p^{15/11} is the balanced case.
   Restate (MI) with that condition and drop "if and only if". Say instead "necessary (Lemma G) for any
   argument whose prime-sensitive input is SdZ; sufficient when also m^{−2}n^{13} ≤ p^{15−δ}".
2. **§0 and the ROUTE line.** Add the intermediate regime, unanchored configurations with sizes between
   the SdZ range and ≍ p². Say that no prime-field incidence bound is known there, so it is closed for
   lack of a tool, not by Vinh. Correspondingly, soften "Every derived configuration either has a
   C-bounded side … or is dense".
3. **Prop. 5.**
   * Relabel as **data** (finite, constant-free falsification for the coarse and fine profile and the line
     classes), with the inference to "the structure step must be prime-sensitive" labelled heuristic.
   * State that Φ_C as written holds formally at the prime witnesses p = 29..139 via small orbit
     configurations (max 1.755). Say why these do not count.
   * Note that the q = 243 test used m ≤ q^{15/11}; q = 27 was re-checked to m ≤ q^{8/5} by review
     (max SdZ ratio 0.62).
4. **Replace "incidence theory adds nothing" and "would carry the whole problem"** (§0, §5, §7, ROUTE line,
   TRIED_LOG draft) with "the structure step must itself be prime- or characteristic-sensitive; incidence
   theory cannot be the only place primality enters". Cite W30-sumproduct Theorem T as the
   sum-product analogue.
5. **Baer at q = 9.** Say that its configuration is S-anchored and covered by Cor. G1 (K = 1.21 < 4), so it
   is a constant-level object. Remove "the one place where a derived configuration is subplane-like" as
   evidence for the sparse regime.
6. **Novelty paragraph (§8 and TRIED_LOG).** Say that the regime split repeats W30-sumproduct §5 (Theorem T
   and the scale gap) for incidences. The new content is Lemma G with Cor. G1/G2, which upgrades the
   BARRIERS rich-line row from heuristic to proved for all subsets of S, and the data substitute
   (Prop. 5) for the missing char-3 SdZ transfer. Lemma G is elementary, and "not found in the
   literature read" should stay that weak.
7. **Cor. G2.** Treat the pencil centres: either exclude them, or use I ≤ C′(m + n).
8. **Wording.** "violate Cauchy–Davenport" → "fail the F_p Cauchy–Davenport bound". "BKT … would be
   refuted" → the transfer phrasing above. H2's "complete list" → "the only identities found".

Optional: state Cor. G1 asymptotically (any fixed K, m large) rather than requiring K ≥ C. Re-run classes.py
at q = 243 with the extended range.

## Verdict

GO for commit **after** required edits 1–8. All of them are wording or labelling. No proved statement is
false. The one false statement is the "iff/sufficient" formulation of (MI) and the p^{15/11} range, which
is fixable by restating the range. The barrier conclusion stands.

SURVIVES AS ROUTE TO PROOF: no — S-anchored and bounded-dual configurations are provably harmless (Lemma G), dense or intermediate ones have only field-agnostic or no tools, and no identity forces the sparse load-level concentration the lens needs; the char-3 test is constant-level data that only shows any structure step must itself be prime-sensitive.
