# Adversarial review: W38-chebotarev-closure (memo.md, scripts/, out/)

Reviewer: independent re-derivation, literature check and recomputation. Compute was about 8 CPU-minutes on 1 core at
nice 19. I wrote my own scripts, outside the repo, in the session scratchpad (`rv/conic_check.py`, `conic_err2.py`,
`conic_err3.py`, `fq.py`). No other file was edited and nothing was committed.

Sources re-read from arXiv TeX: Entin 1805.05454 (Thm 1.1 `thmdec`, Thm 1.2 `thm1`, Prop 2.1, Thm 4.1 `thmcheb`,
Prop 5.1, Thm 5.2), AGY 2510.15332 §1–3, and AGY23 2208.13299 §1, §2.5 and §3. I also checked TRIED_LOG and
BARRIERS_INDEX.

## Verdict summary

The mathematics of Theorems A, B and C is sound as stated. I found no counterexample, and the constants are
reproducible. Four claims are wrong or overstated and must be fixed:

- (1) "At primes nothing of degree < p escapes" is false as a uniform statement. It contradicts AGY23 and the memo's
  own §6(iii).
- (2) Proposition D, and with it everything in the memo for k = 1, adds nothing beyond Blokhuis' size bound.
- (3) "Conic-union error is O(p), b₃ = 0" is refuted for symmetric (concentric or pencil) conic unions. Those show a
  genuine p^{3/2} term.
- (4) "Exact / two-way escape criterion" holds only for transversal lines.

The novelty wording also overclaims the ceiling map, which is AGY23's own introduction.

**GO, with the required edits below.** ROUTE TO PROOF: no. I agree with the memo on this.

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Remark 2.1 (thinning irrelevant) | CONFIRMED (trivial) | |
| Remark 2.2 (M ≤ (p+1)/2 for conics) | CONFIRMED | This is the standard interior/exterior point count. |
| Entin input (§1, item 2) | CONFIRMED | `thm1`: Mon = S_{d₁}×…×S_{d_m} for reflexive C, with no constants. `thmcheb` is O_{comp(φ)}, and Entin says outright that the complexity bound is ineffective ("will not pursue"). The AGY Thm 3.2 quote matches. |
| Lemma A.1 | CONFIRMED, with a nit | Irreducibility of W_j follows: S_{d_i} is transitive on injective j_i-tuples, the cover is étale over smooth Sec′, and restricting to Entin's Sec(C) does not change the monodromy. The Bézout degree bound holds. **Nit:** the bad-line count Σd_i²(p+1) omits the (p+1) lines through each rational singular point. It still holds by Plücker (the class drops by ≥ 2 per node and ≥ 3 per cusp), but the proof should say so. |
| Theorem A, Cor A.2, p₁ table | CONFIRMED | Cafure–Matera Thm 7.1 is as quoted. I re-derived the elementary terms for \|j\| ≤ 2. Re-running `consts.py` reproduces the table: 62; 3.7e11; 7.8e10; 4.6e20; 1.2e50; 5.3e15. I also checked the 1-cubic value by hand (dominant 5δ^{13/3}p/6 with δ = 216 gives p ≈ 7e10). **But see (2): the k = 1 column is dominated.** |
| Theorem B, θ_k | CONFIRMED | Bonferroni at odd J₀ is valid. The bound β ≥ σ − k^{J₀+1}/(J₀+1)! holds. I recomputed J₀ = 3, 7, 11, 13, 17, 21. k = 4 is a near-tie: 4¹⁴/14! = 0.003079 ≤ 1/324 = 0.003086. θ_k = 3/(13J₀) and the admissible D at 10¹⁰⁰ (1.5·10⁷, 749, 50) are correct. The Bad_j terms are absorbed by the slack from 5 to 6 in the Δ^{13/3} condition, but the proof does not say so. "1/k intrinsic to any Bonferroni/Lang–Weil route" is a heuristic, not solid. |
| Lemma 4.1 | CONFIRMED | Independent point-by-point check: 0 mismatches over 80 random conics at p = 7, 11, 13, 29. |
| Theorem C | CONFIRMED | Re-derived: the leading coefficient Σ_t C(k,t)(2t−1)/2^k equals k−1+2^{−k}; bad x₀ ≤ 2t². Checked against 180 unions per (p, k) (random, concentric, pencil) at p = 67, 101, 131: the minimum skew count is always ≥ LB. The certified \|E\| table reproduces. |
| "k ≲ 0.43 log₂ p" (Thm C threshold) | WRONG CONSTANT | 0.43 is a finite-range fit. From 2^{−k}√p ≈ k the asymptotic is (½ − o(1)) log₂ p, the same as Theorem PS and Lemma W. |
| Prop D | TRUE but EMPTY | Every set it covers has \|S\| < 3(p+1)/2, so Blokhuis alone kills it, whatever curve it lies on. It adds no non-blocking set to the kill class. It is AGY23's remark after Thm 3.5 verbatim, plus E. See required edit 2. |
| k = 1 content of Theorems A and B | DOMINATED | For k = 1 and \|E\| < σp/2 ≤ p/4, \|S\| ≤ p+1+(D−1)(D−2)√p+p/4 < 3(p+1)/2 throughout Theorem B's range (D ≤ p^{0.077}), and for Theorem A already from p ≈ 40 for cubics. So Blokhuis kills all of it. At prime powers, AGY23 Thm 1.1 (in the memo's own inputs) is explicit for one irreducible curve (E = ∅): q ≥ (d−1)²(d−2)⁴, i.e. θ = 1/6, and q ≥ 5 for cubics. That beats θ₁ = 0.077 and "p₁ = 7.8·10¹⁰ for one cubic", and the memo makes no comparison. |
| §6(iii) ceilings | CONFIRMED as cited | AGY23 Thm 1.4: infinitely many p with geometrically irreducible nontrivially blocking curves of every degree ≥ 4p^{3/4}+1. AGY Thm 1.4 holds for every prime power q, so primes are covered. |
| θ ≈ 1/2 heuristic ceiling | HEURISTIC, NOT NEW | The same dimension-count argument appears in AGY23's introduction (paragraph after Thm 1.4), as does the bracket C₀p^{1/4} ≤ d_min ≤ C₁p^{3/4}. |
| §6(iv) bridge (every (1..C)-set lies on a curve of degree ≈ √(2Cp)) | CONFIRMED (elementary) | |
| Prop E, formula and (a) | CONFIRMED mod Entin `thmcheb` | The density of each class in the Frobenius coset is ν\|𝒞\|/\|G\| = \|𝒞\|/\|G⁰\|. The setting must say that each Γ_i is defined over F_q; otherwise G sits in a wreath product (Entin Thm 5.2). |
| Prop E as "exact / ⇔" | OVERSTATED | Escape ⇒ jointly intersective is solid. The converse gives only "every *transversal* line meets Γ(F_q)". The non-transversal lines number ≍ q (rational points of the dual curve plus pencils through singular points). If they are skew, blocking them needs ≳ q/deg(Γ*) extra points, not o(q). So "escapes exactly when …" is not proved. §7(b) words this correctly; §0 item 8, §9 and the lead summary do not. |
| Consequences 1, 2 | CONFIRMED | Full product contains (cycles); Jordan. |
| Mechanism I (char-2 parabolas, c₁+c₂+c₃ = 0) | CONFIRMED | Trace argument. My code at q = 8, 16 (20 triples each) found 0 skew lines with a ≠ 0. |
| Mechanism II, q = 9, 27 data | CONFIRMED exactly | My F₉/F₂₇ code finds 0 skew non-vertical lines and max load 4 for every non-square ratio. For square ratios c′ ≠ 1 it finds 16 (q = 9) and 156 (q = 27). The (a ≠ 0) patterns are (0,1), (1,0), (1,3), (3,1) with frequencies 1/3, 1/3, 1/6, 1/6. This is the known Boros / Bruen–Fisher mechanism, as the memo says. |
| **Consequence 5(a): "at primes nothing of degree < p escapes"** | **FALSE as stated** | AGY23 Thm 1.4 gives geometrically irreducible blocking curves over F_p of degree ≈ 4p^{3/4} < p. Since deg < p, they are reflexive (Hefez), and they are blocking, so they escape. AGY23 also gives degree (p−1)/r+1 for p > r⁴. This contradicts the memo's own §6(iii). What is true: for every *fixed* D, no family of degree ≤ D escapes once p ≫_D 1, and explicitly so only for D ≤ p^{θ_k}. "Empty below degree p, everything at degree 2p" must go. |
| 5(b), 5(c) | CONFIRMED (trivial) | h_T has degree 2(p−1) and its zero set is exactly T. |
| §8.1 "conic errors O(p), no p^{3/2} term" and Heuristic A.3 | **REFUTED beyond random conics** | My data at p = 101..3001, k = 3, 4, 6, 20 trials per cell (via Lemma 4.1, which I verified independently). Random conics: err/p ≈ 0.4–1.4, flat, as the memo found. Concentric conics x²+y² = c_i z² and pencil conics yz = x²+a_i z²: err/p^{1.5} ≈ 0.15–0.40, stable; err/p grows to 9.1 (p = 503, k = 4) and 12.2 (p = 2003, k = 4). The rms of err/p^{1.5} is 0.11 at both 2003 and 3001. These symmetric families are the Abbott–Liu / Szőnyi blocking constructions, so "b₁ = b₃ = 0 for these double planes" and the untried variant "2-D Deligne ⇒ O(k²p), k ≈ log₂ p" are false in general. The likely cause is torus symmetry: a torus of order p ± 1 acts on the lines, so a one-variable p^{1/2} sum is repeated about p times. |
| §8.1 cubic "≈ 1.8k σp^{3/2}" ⇒ "polynomial threshold" | HEURISTIC | Max over 5 random seeds; the table does not fit 1.8k well (2.75, 4.22, 5.78 at k = 2, 3, 5). Keep it labelled heuristic. Worst-case (maximal-trace, symmetric) curves were not sampled, and (3) shows structured families can be worse. |
| §8.2, §8.3 data | Plausible, not recomputed | Random curves only. The ≈ p−1 external-line blocking claim is "cited from memory" and needs a reference (Aguglia–Korchmáros) or deletion. |
| Repeat check | Not a repeat | This carries out the W33-synthesis untried variants (3) and (5). It overlaps in substance with W13 Lemma W / W30 Theorem PS (conics) and W25-Kr-theoremK (intersective monodromy), and the memo cites both. |
| Hygiene | OK | Not a git repo; nothing was added; scripts and outputs are present; `consts.py` re-runs and reproduces `out/consts.txt`. |

## REQUIRED edits

1. **§7 Consequence 5(a), §0 item 8, §9, the TRIED_LOG draft and the lead summary.** Replace "at primes nothing of
   degree < p escapes / escape set empty below degree p" with: "for each fixed D, no union of degree ≤ D escapes at
   p ≫_D 1 (explicitly for D ≤ p^{θ_k}, Thm B). For D growing with p, escape does occur below degree p: AGY23
   Thm 1.4 gives reflexive irreducible blocking curves of every degree ≥ 4p^{3/4}+1 at infinitely many primes, and
   AGY23 also gives degree (p−1)/r+1." Delete "and is everything at degree 2p" as a contrast, or keep it only as the
   trivial 5(c) remark.
2. **Prop D and the k = 1 rows.** State that Prop D, the k = 1 column of Theorem A and Theorem B at k = 1 contribute
   **no** new non-blocking sets, because every set they cover has |S| < 3(p+1)/2 and Blokhuis kills it. Remove
   "{one curve of degree ≤ p^{1/4}/√2}" from the stated kill class in §9 and the summary. Add the comparison with
   AGY23 Thm 1.1 (q ≥ (d−1)²(d−2)⁴, θ = 1/6, any q) and Thm 1.2 (cubics, q ≥ 5).
3. **§8.1 readings, Heuristic A.3, §4 closing paragraph and untried variant 1.** Restrict "conic errors O(p)" to
   *random* conics. Add that concentric and pencil conic unions show err ≈ 0.1–0.4·p^{3/2} (reviewer data,
   p ≤ 3001). Mark "b₃ = 0 ⇒ k ≈ log₂ p − O(log log p)" REFUTED for symmetric families, and drop or restrict that
   untried variant.
4. **Prop E wording.** Call it "necessary condition for escape, exact for transversal lines" instead of "exact
   escape criterion" or "⇔". State that the converse needs the ≍ q non-transversal lines to be blocked, which in
   general costs ≳ q/deg(Γ*) points. Add the hypothesis that each Γ_i is defined over F_q.
5. **Theorem C threshold.** Replace "k ≲ 0.43 log₂ p" with "(½ − o(1)) log₂ p asymptotically (0.34–0.36 observed
   for p ≤ 10⁵)".
6. **Novelty paragraph (§10) and lead summary.** The ceiling map is AGY23's introduction (p^{1/4} from
   Blokhuis + HW, p^{3/4} from Thm 1.4, and the ½ dimension-count heuristic) plus AGY Thm 1.4. Claim at most "assembled
   for the load-blind closure question". For the explicit-constant claim, note that AGY §2 already runs Cafure–Matera
   explicitly (through Slavov's lemma) for conic unions. What is new is only the extension to degree ≥ 3 via Entin's
   monodromy on the tuple surfaces W_j. "Prop E as a two-way criterion" must be reworded as in edit 4.
7. **Labels (§10).** Remark (i) of §6 ("1/k intrinsic") becomes heuristic. Lemma A.1 needs the singular-point lines
   in Bad_j (Plücker justification). The §8.3 "≈ p−1 known result" needs a reference or removal.

## Nits (optional)

- Cor C.1 and Cor A.2: "k(C+1)" and "k(C+D²)" use k for the number of conics/curves, but the number of line
  components is a separate count. Introduce a separate symbol.
- §0 item 9: "error relative to the main term ≈ 1.8k/√p" overstates the fit. Say "grows roughly linearly in k on
  k ≤ 7".

## GO / NO-GO

**GO** as a NO-direction quantitative memo, after required edits 1–7. Its solid core:
- explicit p₁ for k ≥ 2 bounded-degree reflexive unions;
- Theorem B θ_k = 3/(13J₀);
- Theorem C with explicit constants;
- the transversal-line form of Prop E;
- the char-2 and Q-twist mechanisms verified at q = 8, 16, 9, 27.

None of it touches non-algebraic (1..C)-sets, and the load-blind ceilings (AGY23 Thm 1.4, AGY Thm 1.4) cap the
approach.

SURVIVES AS ROUTE TO PROOF: no — closure is load-blind and capped by AGY's blocking-curve constructions (degree ≈ p^{3/4} at k = 1, ≈ log p cubics), its k = 1 part is subsumed by Blokhuis, and the missing step "bounded loads ⇒ S ⊆ Γ ∪ E in the kill region" (S*) is untouched.
