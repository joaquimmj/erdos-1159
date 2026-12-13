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
