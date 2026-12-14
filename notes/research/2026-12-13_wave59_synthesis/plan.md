# Wave 59 synthesis: state of the chain for Erdős #1159

Status: research synthesis of the reviewed wave-59 memos (review*.md in each lead directory); only survivor W59-S1-torus, a restricted-class theorem, not a route to proof (about 1% route to proof, about 40% publishable restricted-class note). Second-round results (deepen2.md in the torus, Singer and bridge directories) are not summarised here; see those files and their reviews.

Date: 13 December 2026. Sources: the six wave-59 lead directories
(`notes/research/2026-12-13_wave59_{s1_torus_invariant,s1_singer_invariant,s1_almost_invariant,s2_conjecture_chain,s2_increment_bridge,s2_conjecture_data}/`),
their reviews, and `novelty_log.md` (wave-59 entries).
Labels: **solid** (complete proof, checked by a reviewer), **solid (numerical certificate)**, **sketch**,
**conditional**, **heuristic**, **refuted**, **reformulation** (proved equivalent to the open problem).

## 0. Prior art that bounds this work: Asgarli–Ghioca–Yip

Asgarli, Ghioca, Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2),
Des. Codes Cryptogr. 94 (2026) 217 ("AGY"). Re-read by all six tracks and their reviewers; entries in
`novelty_log.md`.

- Thm 1.2: q odd; no blocking set is a union of fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: d ≥ 3, char p > d; the least number ℓ(q) of curves of degrees in {2..d} forming a blocking set
  tends to ∞.
- Thm 3.1: if every geometrically irreducible component has degree ≥ 2 and is reflexive, C(F_q) is not blocking
  for q large in terms of the total degree. The statement has no parity hypothesis; "q odd" is the standing
  assumption of AGY §3 (this corrects the first AGY entry of `novelty_log.md`, which listed Thm 3.1 with
  "(q odd)"). The positive proportion of skew lines comes from the *proof* (Entin's Thm 3.2), not the statement.
- Thm 1.4: about c_d log q curves of degree d do block.
- The v2 text never mentions torus, Singer, subgroup, cyclic, invariant or moment.

**Consequence.** A set invariant under the split-torus subgroup H_{s,t}^{(e)} (width t, index e) lies on the
triangle plus at most Ce + 3 curves of degree t. If e and t are both bounded this is AGY's class, and no wave-59
result claims it. Everything below that is claimed beyond AGY concerns e → ∞ or t → ∞ (torus), or Singer subgroups of
unbounded order and index, and is asymptotic in q (in fact in p prime). Every write-up must cite AGY and state this
comparison.

## 1. The chain

    (S2 conjecture)  bounded loads  ⇒  S is Hamming-close to a set invariant under a member H of K
    (S1 theorem)     no set close to an H-invariant set (H ∈ K) has bounded loads, p large
    (chain)          S2 conjecture + S1 theorem  ⇒  c(PG(2,p)) → ∞

Here K = split-torus or Singer subgroups whose order and index both tend to ∞.

### 1.1 Strategy 1 (class K proved NO): partly done, torus only

| result | lead | status | beyond AGY? |
|---|---|---|---|
| Lemmas M1, M2 (monodromy S_t, S_t^k; replaces the W28 K*3 Goursat step) | S1-torus deepen §2 | solid (M1 classical in substance, S. D. Cohen 1980) | tool |
| Lemma N (bad characters: none for j ≤ 2t−1; only (a, −a) full-curve pair at j = 2t) | S1-torus deepen | solid; numerically sharp | tool |
| Theorem B: \|M_j − μ^j\| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2}, j ≤ t, p ≥ (2j+3)² | S1-torus deepen | solid | yes: e → ∞ allowed |
| certificate j0(C) (4 for C=4..7, 6 for 8..11, 8 for 12..14); j0(C) ≤ C for even C, odd C ≤ 41 | S1-torus / S2-conjecture W | solid / computed (60 digits) | yes |
| Corollary C / Theorem D: C ≥ min{(t−1)/ℯ², (1/25) log p / log(te log p), (p−1)/(et)} | S1-torus deepen | solid | yes |
| Theorem R* and S2-stability: no (1..C)-set within δ(C)p of an invariant set (window j0 ≤ t, t^{j0}e^{j0−1} ≤ p^{1/2−ε}) | S1-torus deepen, S1-robust S2 | solid (δ(C) from compactness; δ0 numerical for C ≤ 7) | yes |
| Theorem E (thin profiles, half width) | S1-torus deepen | solid | yes |
| Theorem F (widths 2, 3, all profiles, e ≤ p^{1/6} or p^{1/8}) | S1-torus deepen | solid (numerical certificate, margins 0.009–0.036); residual of three whole cubics closed by the proof of AGY Thm 3.1 or by Lemma M2 | yes for e unbounded |
| Prop. 3M (\|H\| ≥ p^{3/4}: law forced to (2/3)δ₁ + (1/3)δ₄) | S1-torus deepen | solid, structure only, no exclusion | yes |
| Singer Theorem A (C ≥ (1−o(1)) d/q) | S1-singer | solid, essentially known | Singer, not in AGY |
| Singer Theorem B (no curve of degree < √d contains an invariant (1..C)-set) | S1-singer | solid, not found in the repo / literature read; gives no bound on C | separates Singer class from AGY's |
| Singer zone d ≤ Cq | S1-singer | conditional on Conjecture J | — |
| Singer moment theorem (analogue of torus Theorem B) | S1-robust T | **missing** | — |

Required text fixes (review_deepen.md, applied at recording time): §6.1 M_4 coefficient 3μm_3, not 6μm_3; use
general base points (B0) for curve orbits; the three-cubics residual needs the proof of AGY Thm 3.1, not its
statement; memo Theorem D reads (t−1)/ℯ².

**What is not covered by S1.**
- Torus with \|H\| ≤ p^{3/4} at every width (the error e^{j−1} p^{−1/2} is too large); at \|H\| = O(1) the class
  is all sets.
- Singer subgroups in general: no moment theorem, and the class is empty for about 36% of primes in [10⁴, 10⁵]
  and at q = 27.
- A heuristic improvement of the error to e^{(j−1)/2} would reach \|H\| ≥ p^{2/3} at C ≤ 7.

### 1.2 Strategy 2 (the conjecture): stated, chain proved, conjecture without mechanism

- **Chain theorem CH** (S2-conjecture §5): Conjecture S2-AI(C) ⇒ no (1..C)-set in PG(2,p) for p large; for all C
  ⇒ c(PG(2,p)) → ∞. **Solid**, with constant tolerance η*(C) = ξ(C)/(2C(C+1)), ξ(4) = 3/8. Uses torus
  Theorem B as a black box.
- **S2-AI itself: reformulation.** For p large it is equivalent to NO_C. The same holds for the robust bridge RB
  (⟺ X_C), for the S1-robust bridge conjecture, and for every density-increment variant (triage M, R1, R2, W).
- **Barrier (S2-bridge Theorem A, solid):** any bridge "(1..C)-sets are δp-close to an invariant set" needs
  p₀(C) ≥ e^{C/12}, because random-like (1..12 ln q)-sets are far from every subgroup-invariant set.
- **Characteristic 3:** S2-AI is false at q = 3^r under the tame (char > t) reading (S2-conjecture review); RB restricted to K^(1) is refuted at q = 243 (distance
  ≈ 1.992q). Any proof of the bridge must use primality.
- **Data (S2-data):** lemmas correct; the comparison on p = 23..83 is heuristic, since the window is empty for
  p < 65536 when C ≤ 7.

## 2. Where q = 27 (c = 4) stops each link

- S1-torus: Lemma M1 needs p > t (tame, indecomposable). At q = 27 the H_{1,3}, H_{1,5}, H_{2,5} two-curve sets are
  (1..4)-sets with 55 points and generic law {1: 468, 4: 208}. This is AGY's reflexivity hypothesis (p > d)
  failing. H_{1,5} and H_{2,5} sets stop blocking at q = 243 (9680 empty lines); the H_{1,3} set stays a (1..4)-set.
  The earlier claim "only H_{1,3} carries cap-4 sets at q = 27" is **refuted**.
- S1-singer: the class is empty at q = 27.
- S2: S2-AI and RB fail at q = 3^r. No link passes q = 27 unduly.

## 3. Honest status

- **Proved:** NO for the torus class with e → ∞ or t → ∞ in the window t ≥ j0(C), t^{j0} e^{j0−1} ≤ p^{1/2−ε}, in
  exact and Hamming-robust forms; the chain CH.
- **Open:** the S2 conjecture, which is NO in disguise; the torus range \|H\| ≤ p^{3/4}; any Singer moment theorem.
- **Main obstruction:** there is no mechanism for "bounded loads ⇒ quasi-invariance". Witnesses at finite p have
  trivial stabilisers and random-level defects, and invariance forces Poisson-like statistics, so the class K is
  excluded for the same reason random sets are.
- **Estimates:** about 1% that this line yields c(PG(2,p)) → ∞. About 40% for publishing the restricted torus
  result (e unbounded, citing AGY), once the text fixes above are made.

## 4. Second-round priorities

1. Torus: make the result publishable (fixes plus a precise AGY comparison), and try to lower the index loss
   e^{j−1} to e^{(j−1)/2} by averaging over cosets. That would extend the window toward \|H\| ≥ p^{2/3}.
2. Singer: an unconditional moment theorem for Singer subgroups of unbounded order and index, in some range. This
   is the missing input for transfer T and for the Singer half of K.
3. Bridge: look for the weakest inverse statement that, combined with the robust S1 (R*, S2-stability), still gives
   NO, and that is *not* provably equivalent to NO_C. Otherwise prove that every such statement is equivalent to
   NO_C. It must respect the e^{C/12} barrier and fail at q = 27.
