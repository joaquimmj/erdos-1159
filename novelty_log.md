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

## 2026-12-13 — Re-check of AGY for the Singer track (wave 59, S1b)

Source: arXiv:2510.15332, abstract page (versions v1, v2 listed) and v2 HTML, downloaded again on 2026-12-13.

**Statements re-read.** The statements match the entry above:
- Thm 1.2: conics, q odd, c₀ log q.
- Thm 1.3: ℓ(q) → ∞ for degrees in {2..d}, char p > d. Bruen–Fisher and Boros are quoted as showing that p > d is sharp.
- Thm 3.1: total degree d̃, reflexive components of degree ≥ 2, q large in terms of d̃.

**Text search.** A text search of the v2 HTML finds no occurrence of "Singer", "torus", "cyclic" or "subgroup".

**How the Singer class differs.** Checked in `notes/research/2026-12-13_wave59_s1_singer_invariant/memo.md` §3, Theorem B.
- An orbit of a Singer subgroup of order d lies on no plane curve of degree < √(d/3). Numerically the least degree is
  ≈ √(4d/3).
- So a Singer-invariant set with d → ∞ is not contained in any union of boundedly many bounded-degree curves, and
  AGY's statements never apply to it.
- This is unlike the split-torus family K_r, whose orbits are the curves y = c x^r. With r bounded, that class is
  AGY's class.
- Theorem B: not found in the repo / literature read. The closest statement is the line version, W1-A16 (B).

**What is not beyond AGY in substance.** Theorem A of the same memo (C → ∞ when d/q → ∞) is the incidence size bound.
It is new only in its explicit constants; cite it as known in substance (W1-A16 (C), W56 Cor 2a).

**Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## 2026-12-13 — W59-S1-robust (almost-invariant sets, stability form) against AGY arXiv:2510.15332

Checked before and after the work in `notes/research/2026-12-13_wave59_s1_almost_invariant/memo.md`. Source: the v2
text (arXiv:2510.15332v2, 30 Sep 2026; abstract page lists v1, v2), re-read for Thms 1.2, 1.3, 1.4, 3.1, the proof of
Thm 3.1 with eq. (3.2), and Remark 3.3.

**Statements re-verified (consistent with the first entry above):**
- Thm 1.2: q odd; no blocking set is a union of fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: ℓ(q) → ∞ over q with char p > d, for unions of curves of degrees in {2..d}; p > d is sharp
  (Bruen–Fisher, Boros, as quoted by AGY).
- Thm 3.1: components geometrically irreducible of degree ≥ 2 and reflexive ⇒ C(F_q) not blocking for q large in
  terms of the total degree.
- **Point relevant to stability.** The proof of Thm 3.1 (Entin's Chebotarev theorem, eq. (3.2)) gives a **positive
  fraction** of skew lines. That fraction is a product over the components. Remark 3.3: p ∤ d − 1 suffices for
  nonsingular curves.

**Consequences for W59-S1-robust:**
- **One-sided stability for bounded e and t is already treated.** "S within o(q) points of a bounded union of
  bounded-degree reflexive curves ⇒ S not blocking" follows from AGY's positive fraction plus counting (each point is
  on ≤ q + 1 lines). Not re-proved; the memo says so (§1, §3 Remark 2).
- **What goes beyond AGY.**
  - The memo's Theorem S1 gives a skew-line fraction Z_r(K) that depends only on |S''|/(p−1). It is uniform in the
    number of curves (Ke → ∞) and in the degree t (up to p^{1/(2r)}). AGY's product fraction tends to 0 when the
    number of components grows, and AGY Thm 1.4 shows that unboundedly many curves can block.
  - Theorem S2 (two-sided Hamming stability for (1..C)-sets) and R3 (correlation barrier) have no counterpart in AGY.
  - Text search of the v2 text: no "torus", "Singer", "subgroup", "almost invariant", "stability" or "symmetric
    difference" statement.
- **Characteristic 3.** AGY's p > d hypothesis corresponds to the tameness p > t in the input moment theorem. The memo
  shows the q = 3^r cap-4 sets are exactly H_{1,3}-invariant (t = 3 = char, d_1 = 0 at q = 27, 243). The q = 27 sets
  invariant under H_{1,5}, H_{1,8} do not persist to q = 243.
- **Novelty wording:** "not found in the repo / literature read" for S1, S2, R3. L1 and L2 are standard (projection
  onto invariant functions; Kneser). AGY is cited in the memo.

## 2026-12-13 — W59-S2-conjecture (Strategy 2: structure conjecture and chain) against AGY arXiv:2510.15332

Source: arXiv:2510.15332, abstract page (v1, v2 listed) and v2 HTML, fetched again on 2026-12-13, plus the PDF text. Checked before the work in `notes/research/2026-12-13_wave59_s2_conjecture_chain/memo.md` and again after it.

**Statements re-read** (they agree with the first entry above):
- Thm 1.2: no blocking set from fewer than c₀ log q irreducible conics (q odd).
- Thm 1.3: ℓ(q) → ∞ for degrees in {2..d}, char p > d.
- Thm 3.1: reflexive components of degree ≥ 2 and bounded total degree d̃ give a set that is not blocking for q large.
  Its proof (Entin, eq. (3.1)) gives at least q²/Π d_i·(1 + o(1)) skew lines, a positive proportion.
- Text search of the v2 HTML: "Singer", "torus", "cyclic", "subgroup", "invariant", "almost", "increment" do not occur.

**Consequence: already treated.** A set within o(q) points of a union of boundedly many bounded-degree reflexive curves is not blocking, because o(q)·(q+1) lines are too few. So near-invariance under H_{s,t}^{(e)} with t and e both bounded is AGY's class (via the proof of Thm 3.1), and the memo does not claim it.

**What the memo claims beyond AGY:**
- The chain Theorem CH: conjecture S2-AI ⇒ c(PG(2,p)) → ∞. Its class is o(1)-almost invariance under split-torus subgroups of width t ≤ C and index e unbounded (e ≤ p^γ). There the rounded set lies on up to Ce → ∞ curves, and AGY Thm 1.4 shows that unboundedly many curves can block.
- Lemma R (rounding) and Lemma R2 (robust Cor. C).
- Lemma Z / Cor. Z1, Z2 (wide widths t > C).
- Prop U, the union identity, and the triage of increment, energy and almost-invariance conjectures.

AGY contain no Strategy-2-type statement. Novelty wording: "not found in the repo / literature read". Prop U is a repeat in substance of W49 Thm 1.

**Characteristic.** AGY Thm 1.3 needs p > d. Its sharpness example, Bruen–Fisher with cubics in char 3, is the q = 3^r obstruction. The memo locates that failure in the conjecture: in char 3 the width-4 torus groups are wild, and only the wild H_{1,3} carries invariant (1..4)-sets at q = 81, 243, 729 (computed).

**Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## 2026-12-13 — W59-S2-bridge (Strategy 2, the increment bridge) against AGY arXiv:2510.15332

Checked before and after the work in `notes/research/2026-12-13_wave59_s2_increment_bridge/memo.md`. Source:
abstract page (versions v1, v2 listed, no v3) and the v2 HTML, downloaded again on 2026-12-13.

**Statements re-read (consistent with the entries above):**
- Thm 1.2: q odd; no blocking set is a union of fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: ℓ(q) → ∞ for unions of curves of degrees in {2..d}, over q with char p > d (Entin's Chebotarev theorem).
- Thm 3.1: every geometrically irreducible component of degree ≥ 2 and reflexive ⇒ C(F_q) not blocking for q large
  in terms of the total degree. Remark 3.3: p ∤ d − 1 suffices for nonsingular curves. Thm 1.4: about c_d log q
  curves of degree d block (randomised proof via Stein's covering lemma, c_d = 4 − o(1)).

**Text search of the v2 HTML:** no occurrence of "Singer", "torus", "cyclic", "subgroup", "invariant", "Jacobi",
"Fourier" or "incidence"; "orbit" occurs only for Frobenius orbits on L ∩ C in the proof of Thm 3.1.

**Consequences for W59-S2-bridge:**
- **Nothing of AGY is re-proved.** The memo works on the bridge "bounded loads ⇒ structure", which AGY do not address:
  they start from a set that is a union of curves. AGY enter only as one input of Strategy 1 for bounded width
  (t < r(K)), with their hypothesis p > d.
- **What goes beyond AGY (stated in the memo):**
  - Theorem A: random (1..⌈12 ln q⌉)-sets far (≥ (3/4 − o(1)) q ln q) from every set invariant under a nontrivial
    subgroup of PGL(3,q). Its existence part is Erdős–Silverman–Stein; the symmetry part is not in AGY.
  - Corollary B: Hamming closeness to H-invariant sets ⟺ 99%-invariance of the load colouring.
  - Proposition P: log-rate NO ⇒ positive skew fraction (from W2-amplif).
  - Proposition R: the robust bridge RB(C) ⟺ X_C, linked to W59-S1-robust Theorem S1.
  - These concern arbitrary sets with bounded loads, or the class K (torus / Singer subgroups of unbounded order and
    index), never unions of boundedly many bounded-degree curves.
- **Characteristic 3.** At q = 27 the chain fails in Strategy 1: the YES set is H_{1,3}-invariant, its orbits
  y = cx³ are non-reflexive (t = 3 = p, so AGY's p > d fails). The bridge itself is consistent with q = 27.
- **Novelty wording:** "not found in the repo / literature read" for Theorem A, Corollary B, the log-rate form of
  Proposition P and Proposition R; the harmonic identities (Singer flat multiplier, Jacobi multipliers) are standard.
- **Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## 2026-12-13 — Review check of W59-S1-torus against AGY arXiv:2510.15332 (reviewer)

Source: v2 HTML downloaded again on 2026-12-13; Thm 1.2, 1.3, 1.4, 3.1 and Remark 3.3 extracted verbatim. Details are in `notes/research/2026-12-13_wave59_s1_torus_invariant/review.md`.

- **Statements agree with the entries above.**
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: degrees in {2..d}, char p > d.
  - Thm 3.1: reflexive components of degree ≥ 2, bounded *total* degree.
  - Thm 1.4: ~c_d log q curves of degree d block.
  - Correction to the first entry: the v2 statement of Thm 3.1 has no "q odd" hypothesis.
  - Text search of v2: no "torus", "Singer", "subgroup", "invariant", "cyclic" or "moment".
- **Already treated, confirmed.** H_{s,t}^{(e)}-invariance with e and t bounded is inside AGY Thm 3.1, since the set lies on ≤ Ce + 3 curves of total degree ≤ Cet. The memo does not re-prove it.
- **Beyond AGY, confirmed.** Thm B, Cor. C and Thm D concern e → ∞ (unboundedly many curves; AGY Thm 1.4 shows this can block) or t → ∞ (unbounded degree). These are asymptotic statements for primes p → ∞.
- **Attribution.** The moment-LP + Bonferroni scheme is W28 §4 Prop. S. The new input is Thm B, an unconditional split-torus analogue of W28 Conjecture J_j.
- **Char 3 / q = 27 check.**
  - Two-graph sets (H_{1,3}, t = 3 = p) reproduced: generic law {1: 468, 4: 208} at q = 27, {1: 39204, 4: 19360} at q = 243.
  - New observation: at q = 27, {y = ±c x⁵} ∪ V (H_{1,5}, tame in char 3) and {y² = ±c x⁵} ∪ V (H_{2,5}) are also (1..4)-sets with the same generic law.
  - They are **not** blocking at q = 243 (9680 empty generic lines each), so they are a q = 27 coincidence (Frobenius-twisted exponent classes at n = 26), not a char-3 family.
  - The memo must record them (REQUIRED edit in review.md).
- **Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217). Any write-up of this lead must keep the citation.

## 2026-12-13 — Review check of W59-S1-singer against AGY arXiv:2510.15332 (reviewer)

Source: the v2 HTML, downloaded again on 2026-12-13. Thm 1.2, 1.3 and 3.1 were extracted verbatim. Details are in `notes/research/2026-12-13_wave59_s1_singer_invariant/review.md`.

- **Statements agree with the entries above.**
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: degrees in {2..d}, char p > d.
  - Thm 3.1: reflexive components of degree ≥ 2, bounded total degree.
  - Text search of v2: 0 hits each for "Singer", "torus", "cyclic", "subgroup", "invariant".
- **Not re-proving AGY: confirmed.** The memo's results concern Singer subgroups of unbounded order d and index m, and asymptotic statements as q → ∞.
- **Theorem B separates the class from AGY.** The reviewer sharpened it: an orbit of a Singer subgroup of order d lies on no curve of degree < √d, not just √(d/3).
  - Reason: in Lemma E, |a|, |b|, |a−b| ≤ e, so a² − ab + b² ≤ e².
  - With A16(B) this pins √d ≤ e_min ≲ √(4d/3).
  - Hence a Singer-invariant set is contained in no union of ℓ curves of degree ≤ δ unless ℓδ ≥ √d. That excludes AGY's bounded classes as soon as d → ∞, and their O(log q)-curve families of Thm 1.4 once d ≥ (log q)^{2+ε}.
- **Novelty wording.** "Not found in the repo / literature read" is kept for Theorem B. Theorem A is the size bound (A16(C), W56) and is not new.
- **Char 3 / q = 27.**
  - N = 757 is prime, so the class is empty. Theorem A is vacuous there and Theorem B is trivially true.
  - No NO statement is claimed in the window, so nothing wrongly passes q = 27.
- **Citation.** Any write-up must cite AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## 2026-12-13 — Review check of W59-S1-robust against AGY arXiv:2510.15332 (reviewer)

Source: the v2 HTML, downloaded again on 2026-12-13. Thm 1.2, Thm 1.3, §3 (Thm 3.1, Entin Thm 3.2, eqs. (3.1)–(3.2)) and Remark 3.3 were read verbatim. Details are in `notes/research/2026-12-13_wave59_s1_almost_invariant/review.md`.

- **Statements agree with the entries above.**
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: degrees in {2..d}, char p > d; Bruen–Fisher and Boros show this is sharp.
  - Thm 3.1: reflexive geometrically irreducible components of degree ≥ 2, q large in terms of the total degree d̃.
  - Text search of v2: 0 hits each for "torus", "Singer", "subgroup", "cyclic", "stabil", "invariant", "almost".
- **Correction to the S1-torus review nit.** The *statement* of Thm 3.1 has no parity hypothesis, but §3 opens with "Throughout the section, we assume that q is odd". So "Thm 3.1 (q odd)" is accurate in context.
- **Positive fraction, confirmed.** (3.1) is Entin's count Π(1/d_i)·q²(1 + O(q^{−1/2})) for full-cycle Frobenius classes. (3.2) is the final bound ≥ q²/d̃^m − (q+1)d̃²/4. Both are products over components, so they tend to 0 as the number of components grows.
- **Already treated, confirmed.** One-sided stability for bounded e and t: an H-invariant S'' of ≤ K(p−1) torus points lies on ≤ Ke curves y^s = c x^t; lines skew to the full union are skew to S''. The memo does not re-prove it.
- **Beyond AGY, confirmed.** S1 and S2 are uniform in e → ∞ and t up to p^{1/(2r)} or p^{1/(4j0)}, for primes p → ∞, asymptotically. Both are conditional on S1-torus Theorem B.
- **Repo-level novelty, corrected.**
  - S2 is a repeat in substance of W59-S2-conjecture Lemma R + Lemma R2, which hold in the wider range t ≥ j0. S2 is a direct proof with an explicit constant.
  - R3 is a repeat in substance of the union barrier (BARRIERS row 130 / W46, W49 Thm 1, W59-S2-conjecture Prop U).
  - S1 keeps "not found in the repo / literature read" as a statement, with the scheme attributed to W28 Prop. S / S1-torus Thm D.
- **Char 3 / q = 27.**
  - Two-graph H_{1,3} sets were reproduced at q = 27 (loads {1: 470, 2: 27, 3: 52, 4: 208}) and at q = 9.
  - At q = 27 the H_{1,5} and H_{1,8} cap-4 sets {y = ±c x^t} exist already with two vertices (54 points).
  - The memo's arguments fail there only through Theorem B (not a prime field, t = 3 = char, t^j/√q ≫ 1), as required.
- **Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217). Any write-up must keep it.

## 2026-12-13 — Review check of W59-S2-conjecture against AGY arXiv:2510.15332 (reviewer)

Source: the v2 HTML (arxiv.org/html/2510.15332v2), downloaded again on 2026-12-13. Thm 1.2, 1.3, 1.4 and 3.1 were read verbatim. Details are in `notes/research/2026-12-13_wave59_s2_conjecture_chain/review.md`.

- **Statements agree with the entries above.**
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: degrees in {2..d}, char p > d.
  - Thm 3.1: reflexive geometrically irreducible components of degree ≥ 2, q large in terms of d̃.
  - Thm 1.4: about c_d log q curves of degree d do block.
- **Text search of v2.**
  - 0 hits each: "Singer", "torus", "cyclic", "subgroup", "invariant", "almost", "increment", "stabil".
  - "orbit" (4 hits) means Frobenius orbits of L ∩ C only. "multiplicative" (1 hit) is "constant multiplicative factor".
- **Already treated, confirmed.** The case where t and e are both bounded (near-invariance included) is AGY's class. Lemma R(d) puts S within o(p) points of ≤ Ce curves y^s = c x^t. These are geometrically irreducible, of degree t ≥ 2, and reflexive for p > t. The proof of Thm 3.1 gives a positive proportion of skew lines.
- **Beyond AGY, confirmed.** Only the case where the index e is unbounded (Ce → ∞ curves; AGY Thm 1.4 shows that such unions can block). The degree t ≤ C is bounded in S2-AI. The statements are asymptotic over primes p → ∞.
- **Repo-level novelty, corrected.**
  - Theorem CH is the rigorous completion of the W59-S1-torus §8 robustness sketch (δp-closeness ⇒ chain). It is not independent.
  - Majority rounding is folklore. The exact-cap and missed-line bounds of Lemma R are "not found in the repo / literature read".
  - Prop U is a repeat in substance of W49 Thm 1.
- **Correction.** The chain also works with a constant tolerance η*(C) = ξ(C)/(2C(C+1)). That version is not union-reachable, so "fixed tolerance is as hard as NO" holds only for tolerances independent of C.
- **Char 3 / q = 27.**
  - The conjecture is the failing step. At q = 27 its class is already empty quantitatively (4⁴ > √27).
  - For q = 3^r it is empty only under the tame / char > t reading (the width-4 representations are wild). Under the unrestricted reading, falsity is not established.
  - Independent CP-SAT runs (uncertified):
    - q = 27: width-4 H_{1,4} and H_{3,4} at e = 1, 2 carry no invariant (1..4)-set. The tame H_{1,5} (54 points) and H_{2,5}, H_{1,8} (55 points) do carry one.
    - q = 9: width-4 groups carry 28-point sets.
- **Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217). Any write-up must keep it.

## 2026-12-13 — W59-S2-data (empirical test of S2 conjecture shapes) against AGY arXiv:2510.15332

Source: arXiv:2510.15332, abstract page (v1, v2 listed) and v2 HTML, fetched again on 2026-12-13. Checked before and after the work in `notes/research/2026-12-13_wave59_s2_conjecture_data/memo.md`.

**Statements re-read** (they agree with the first entry above):
- Thm 1.2: q odd; no blocking set from fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: ℓ(q) → ∞ for unions of curves of degrees in {2..d}, over q with char p > d.
- Thm 3.1: components geometrically irreducible, of degree ≥ 2 and reflexive, total degree d̃ ⇒ C(F_q) not blocking for q large in terms of d̃.
- Remark 3.3: p ∤ d − 1 suffices for nonsingular curves.
- Text search of the v2 text: "Singer", "torus", "cyclic", "subgroup", "invariant" do not occur. "orbit" occurs only for Frobenius orbits of L ∩ C (proof of Thm 3.1); "multiplicative" only in "constant multiplicative factor".

**Already treated by AGY, not claimed.** Witnesses invariant under K_r = H_{1,r} with r and e bounded are unions of boundedly many bounded-degree reflexive curves (p > r). In the repo these are the 18 kr_3 files and the H_{1,7}·μ₄ set at p = 461. AGY Thm 3.1 covers them for p large. The memo says so (§3.6) and does not re-prove it.

**What the memo adds beyond AGY:**
- Measurements of the distance of actual (1..C)-sets to sets invariant under arbitrary subgroups of PGL(3,q). This includes torus and Singer subgroups of every order and index, and is not limited to unions of curves.
- Lemma S (no large-overlap collineation ⇒ η_H ≥ (1 − 1/|H|)(1 − θ) for every H).
- Lemma P (split-torus almost-invariance ⇒ near-periodic pencil loads).
- Remark W: the S2-AI window is empty below p = 65536 (C ≤ 7) and below 2.18·10⁹ (C = 8..11).
- The lemmas and the remark are elementary. AGY contain no such statement. Novelty wording: "not found in the repo / literature read".

**Characteristic.** AGY's p > d is the hypothesis that fails for the q = 27 cap-4 set. The memo computes its stabiliser in PGL(3,27): order 52, containing H_{1,3} (width 3 = char), with a constant pencil at a vertex. In characteristic 3 the structure is present. At primes the corresponding statistics are at the level of uniform controls.

**Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## 2026-12-13 — Review check of W59-S2-bridge against AGY arXiv:2510.15332 (reviewer)

Source: the abstract page (v1 and v2 listed, no v3) and the v2 HTML, both downloaded again on 2026-12-13. Thm 1.2, 1.3, 1.4, 3.1 and Remark 3.3 were read verbatim. Details are in `notes/research/2026-12-13_wave59_s2_increment_bridge/review.md`.

- **Statements agree with the entries above.**
  - Thm 1.2: q odd, fewer than c₀ log q conics.
  - Thm 1.3: d ≥ 3, degrees in {2..d}, char p > d.
  - Thm 3.1: reflexive geometrically irreducible components of degree ≥ 2, q large in terms of the total degree.
  - Remark 3.3: p ∤ d − 1 suffices for nonsingular curves.
  - Thm 1.4: about c_d log q curves block.
- **Text search of v2.**
  - 0 hits each: Singer, torus, cyclic, subgroup, invariant, Jacobi, Fourier, incidence, periodic, automorph, collineation.
  - "orbit" (4 hits) means Frobenius orbits only. "symmetr" (1 hit) is the symmetric group S_d. "random" (6 hits) is the randomised proof of Thm 1.4.
- **Already treated, confirmed.** Unions of boundedly many bounded-degree reflexive curves, and their o(p)-perturbations through AGY's positive skew fraction, are AGY's. The memo does not re-prove them.
- **Beyond AGY, confirmed.** Theorem A, Corollary B and Proposition R concern arbitrary sets with bounded loads, or torus / Singer subgroups of unbounded order and index. They are asymptotic in q.
- **Repo-level novelty, corrected.**
  - Proposition P repeats W2-amplif in substance (a rearrangement).
  - Proposition R is a conditional reformulation (RB ⟺ X_C), with the same vacuity as W59-S1-robust, W33 S\* and W38 X_K.
  - Theorem A keeps "not found in the repo / literature read" and is elementary.
- **Char 3.**
  - For the 100% bridge with the full class K, the q = 27 failure is the bounded-t branch, i.e. AGY's reflexivity hypothesis (y = cx³ is a flex at every point, t = 3 = p).
  - The robust bridge RB of Prop R (class K^{(1)}, t ≥ r(C+1)) is false at q = 3^r: the two-graph (1..4)-sets are ≈ 2q from every K^{(1)}-invariant set (computed 1.992q at q = 243). So any proof of RB must use primality.
- **Citation.** The memo cites AGY (arXiv:2510.15332, DCC 94 (2026) 217). Any write-up must keep it.

### 2026-12-13 — reviewer check of W59-S2-data against AGY arXiv:2510.15332
- Re-fetched the v2 HTML. Thms 1.2, 1.3, 3.1 and Remark 3.3 match the entries above. There is no mention of Singer, torus, cyclic subgroups or invariant sets.
- Scope correction: the W59-S2-data measurements cover q ≤ 27 (Lemma S) and split-torus e ≤ 2 at p ≤ 83 (Lemma P) only. They make **no** statement about torus or Singer subgroups of unbounded order or index, and none asymptotic in q.
- AGY coverage of the H_{1,3}/H_{1,7}-invariant witnesses needs the positive-proportion-of-skew-lines form from the proof of Thm 3.1, plus ≤ C points per side line. The statement of Thm 3.1 alone (full C(F_q)) does not suffice.
- q = 27 set independently verified: Stab_PGL = C₂×C₂₆ (contains H_{1,3}), constant pencil at an unoccupied vertex. AGY's p > d is the hypothesis that fails. Cite AGY (arXiv:2510.15332, DCC 94 (2026) 217). Details: notes/research/2026-12-13_wave59_s2_conjecture_data/review.md.

## 2026-12-13 — W59-S1-torus-deep (deepen.md) against AGY arXiv:2510.15332: re-read of Thms 1.2, 1.3, 3.1 before continuing the torus and Singer tracks

Source: arXiv abstract page (v1 17 Oct 2025, v2 30 Sep 2026; no v3) and the v2 HTML, fetched again on 2026-12-13 and read for Thms 1.2, 1.3, 1.4, 3.1, Thm 3.2 (Entin), eqs. (3.1)–(3.2) and Remark 3.3. Work checked: `notes/research/2026-12-13_wave59_s1_torus_invariant/deepen.md`.

- **Statements re-verified.**
  - Thm 1.2: q odd prime power; no blocking set is a union of fewer than c₀ log q geometrically irreducible conics (c₀ absolute).
  - Thm 1.3: d ≥ 3; the least number ℓ(q) of curves with degrees in {2..d} forming a blocking set tends to ∞ over prime powers q of characteristic p > d. No constant; p > d is sharp (Bruen–Fisher, Boros).
  - Thm 3.1: C of total degree d̃, every geometrically irreducible component of degree ≥ 2 and reflexive ⇒ C(F_q) not blocking for q large in terms of d̃. **Correction to the first AGY entry of this log:** the statement of Thm 3.1 itself has no parity hypothesis; "q odd" is the standing assumption of AGY §3 ("Throughout the section, we assume that q is odd"), used for Entin's theorem in reflexive form. Only Thm 1.2 has q odd in its statement.
  - The proof of Thm 3.1 gives a skew-line fraction ≥ Π_i 1/d_i up to O_{d̃}(q^{−1/2}): ineffective, and it degenerates when the number of components grows. Thm 1.4: c_d log q curves of degree d do block.
  - Text search of v2: 0 hits for torus, Singer, subgroup, invariant, cyclic, moment.
- **Already treated (not claimed in deepen.md).** Sets invariant under H_{s,t}^{(e)} with e and t bounded lie on V ∪ (≤ Ce + 3 reflexive curves of degree t, p > t): AGY Thm 3.1/1.3 (W28 Cor. K*e effective). In deepen.md Theorem F (width 3, C = 7) the only surviving LP configuration is three whole cubics, i.e. AGY's class, and is disposed of by citing AGY Thm 3.1.
- **Beyond AGY (what deepen.md claims), all for sets invariant (or Hamming-close to invariant) under split-torus subgroups, asymptotic in p prime:**
  - index e → ∞ (unboundedly many curves, ≍ Ce; AGY Thm 1.4 shows that such unions can block, so the bounded cap is used through moments) or width/degree t → ∞;
  - Theorem B with explicit constant, Prop. B+ (moments up to 2t with an additive-energy term), Theorem D (c₀ = 1/25), Theorem R* (Hamming-robust form), Theorem E (fractional profiles, widths 2 and 3 at e up to p^{1/6} resp. p^{1/10}), Theorem F (widths 2, 3, all profiles, numerical LP certificate), Prop. 3M (|H| ≥ p^{3/4}: structure only).
  - The Singer track is not advanced here; nothing new was claimed for Singer subgroups.
- **Characteristic 3.** AGY's p > d corresponds to p > t in Lemma M1 (indecomposability and tameness). At q = 27 the H_{1,3}, H_{1,5}, H_{2,5} two-curve sets are (1..4)-sets (55 points, generic law {1: 468, 4: 208}, recomputed); H_{1,5}, H_{2,5} are not blocking at q = 243 (9680 empty lines). deepen.md states only prime results and records where each step fails at q = 27.
- **Novelty wording:** "not found in the repo / literature read". Lemma M1 is classical in substance (S. D. Cohen 1980, trinomials; recalled); the moment-LP/Bonferroni scheme is W28 §4 Prop. S.
- **Citation.** deepen.md and the revised memo.md cite AGY (arXiv:2510.15332, DCC 94 (2026) 217).
