# Novelty log

Checks of planned work against the literature, made before the work starts. Each entry names the source, the exact statements checked and what they leave open. Summaries only, no copied text beyond short quotes.

## 2026-12-13 — Asgarli–Ghioca–Yip, arXiv:2510.15332 (v2, 2026-09-30; Des. Codes Cryptogr. 94 (2026), no. 10, Paper 217)

"Blocking sets from a union of plane curves". Read: abstract page and the v2 HTML in full. Already listed in PRIOR_ART.md.

**Statements checked (paraphrased, hypotheses kept):**

- **Thm 1.2.** For odd prime powers q there is an absolute c₀ > 0 such that no blocking set of PG(2,q) is a union of fewer than c₀ log q geometrically irreducible conics (point sets C_i(F_q)).
- **Thm 1.3.** Fix d ≥ 3. Let l(q) be the least number of plane curves of degrees in {2,…,d} whose F_q-points form a blocking set. Then l(q) → ∞ as q → ∞ over prime powers with char p > d. Asymptotic, no explicit constant; the hypothesis p > d gives reflexivity (Remark 3.3: p ∤ d−1 is enough for nonsingular curves).
- **Thm 3.1.** If every geometrically irreducible component of a plane curve C of degree d̃ has degree ≥ 2 and is reflexive, then C(F_q) is not blocking for q large in terms of d̃ (q odd). The proof uses Entin's Chebotarev-type count of lines (Thm 3.2).
- **Also:**
  - Thm 1.4 / Thm 5.1: about c_d log q curves of degree d suffice, with c_d = O(d). The explicit family is y z^{d−1} = x^d − α z^d.
  - Remark 5.3: a matching lower bound when gcd(d, q−1) > 1.
  - Question 5.4: the sharp size of S in Thm 5.1, open; the case gcd(d, q−1) = 1 is open.

**Consequences for our plan:**

1. **Already treated.** Blocking sets that are unions of curves of bounded degree are covered: they need a number of curves that grows with q, and the load on a line is at most 1 + Σ deg C_i by Bezout. Any statement of ours about unions of boundedly many curves of bounded degree is a repeat of AGY Thm 1.3 / Thm 3.1, or a special case of them.
2. **Our target class.** The wave 59 structured-class work (Strategy 1) must therefore cover sets that are **not** unions of boundedly many bounded-degree curves:
   - sets invariant under a subgroup H of the split torus or of a Singer cycle;
   - with |H| **and** index both unbounded as q → ∞;
   - stated **asymptotically** (q large).
   Each write-up must say exactly how its class differs from AGY's, and must check that it is not a union of boundedly many bounded-degree curves.
3. **Bounded index.** A subgroup of bounded index m gives cosets described by m-th power conditions. These are images of bounded-degree covers, not plane curves of bounded degree. This case is outside AGY's statements but close to their methods (Chebotarev/Entin). A result here must be checked against AGY §3 before any novelty wording is used.
4. **Characteristic.** AGY Thm 1.3 needs p > d. Their statements give no information on the char-3 obstruction (c = 4 at q = 3^r), which our NO arguments must still respect: each argument must fail visibly at q = 27.
5. **Torus, Singer, subgroups.** AGY say nothing about torus or Singer subgroups, multiplicative cosets, or degree or index growing with q (checked: no such remark in v2). Novelty wording for such results stays "not found in the repo / literature read".
6. **Citation rule.** Cite AGY (arXiv:2510.15332, DCC 94 (2026) 217) in every write-up of wave 59 and later structured-class work.

## 2026-12-13 — W59-S1-torus (split-torus subgroups of unbounded order and index) against AGY arXiv:2510.15332

Checked before and after the work in `notes/research/2026-12-13_wave59_s1_torus_invariant/memo.md`, against AGY Thms 1.2, 1.3, 3.1 (and 1.4) as summarised above, and against the repo (W25 Theorem K, W28 Theorem K* / Cor. K*e / Lemma 1.2 / Prop. S, W29 Conjecture-J literature check, W15 Lemma P / Theorem T).

- **Bounded index, bounded degree = already treated.** For H = index-e subgroup of H_{s,t} = {diag(a^s, a^t, 1)} with e and t bounded, an H-invariant set lies in a union of at most Ce + 3 bounded-degree reflexive curves (y^s = c x^t, p > t) plus the vertices, so AGY Thm 3.1 / Thm 1.3 apply (ineffective), and W28 Cor. K*e gives the effective form. Not re-proved; used only as a stepping stone.
- **What goes beyond AGY (stated in the memo):** e → ∞ (unboundedly many curves, Ce; AGY Thm 1.4 shows that unboundedly many curves can block, so the bounded-cap hypothesis is used) or t → ∞ (degree growing with p). Theorem B (generic-line factorial moments are Poisson up to order t, error O(t^j e^{j−1} p^{−1/2})), Corollary C (no invariant (1..C)-set for C ≤ 14, t ≥ j0(C), e ≤ p^{1/(2j0−2)−ε}) and Theorem D (cap ≥ min((t−2)/ℯ², c log p / log(te log p), (p−1)/(et))). AGY say nothing on torus subgroups, cosets of multiplicative subgroups or degrees growing with q (rechecked: consistent with item 5 above).
- **Order window.** Lemma P (W15) already forces |H| ≤ C(p−1) for split-torus H, so the range p^{1+ε} ≤ |H| ≤ p^{2−ε} is empty for bounded C; the open window is p^ε ≤ |H| ≤ p^{1−1/(2j0−2)}.
- **Characteristic 3.** The cap-4 sets at q = 3^r are H_{1,3}-invariant with t = 3 = char; the memo shows exactly where its argument fails there (t < j0(4) = 4 and wild monodromy), as item 4 above requires.
- **Novelty wording:** "not found in the repo / literature read". The ingredients (Weil bound, S_t monodromy of trinomials, Bonferroni inequalities, cyclic polytopes) are standard.
