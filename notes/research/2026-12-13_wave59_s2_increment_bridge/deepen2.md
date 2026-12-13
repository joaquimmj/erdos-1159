# Second round, track S2-bridge: the weakest inverse statement, and where a non-reformulation can live

Status: research memo, reviewed (review_deepen2.md; required corrections in the errata section below); every bridge with the proved partner is a nonexistence statement; the 1% split G is an observation with both halves open. Not a route to proof. Recorded as wave-59 second-round entry W59b-S2-bridge-weakest. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review_deepen2.md (authoritative where they differ from the text below)

1. **Weakest rung (§0, §3, §9).** Replace "the weakest 99% bridge not known to be equivalent to NO_C is Q_C^{(C+2)}" by:
   every Q_C^{(g)} with 1 ≤ g ≤ C+2 lies between NO_{C+1} and NO_C (W1-A13 Thm 1); the weakest is Q_C^{(1)} (affine,
   one skew line); none is known to be equivalent to NO_C. Q_C^{(C+2)} is the strongest rung in that range.
2. **Q1% false at q = 3^r (consequence 2 of Prop. T).** The bound E_H(S_3) ≤ 2·gcd(t − 3s, |H|)/|H| + 1/q is proved
   only for **diagonal** H. For conjugate tori the claim is restricted to diagonal H; a repair is sketched in the
   review (S_3 lies on two cuspidal cubics, Bezout gives |S ∩ hS| ≤ 38 unless h maps one cubic onto the other; such h
   form ≤ 4 cosets of a stabiliser of order q(q−1), whose cyclic 3′-subgroups lie in a torus fixing a triangle, back to
   the diagonal case), not written out. Numerically, random conjugates sit at the random level (q = 27: E ∈
   [0.096, 0.115]; q = 243: E ∈ [0.0117, 0.0188]).
3. **Theorem G(c).** S2 is proved only on the narrower window t ≥ 2j0, t^{2j0}e^{2j0−1} ≤ p^{1/2−ε}; read G(c) with H
   restricted to that sub-window and with a strict threshold η > 1 − (δ0 − ε)/(4C). The ranges "C ≤ 10" (G(c)) and
   "C ≥ 10" (G(d)) overlap at C = 10, where both apply; (c) and (d) are not a partition of the cases.
4. **"The only split in the Fourier family that is not a reformulation"** is a heuristic observation, not a theorem
   (the family is not defined). The 1% split is non-trivial only in the middle range: random level 1/|H| + |S|/N < η <
   1 − δ0/(4C); at or below the random level S1% is essentially NO_C.
5. **Provenance of Prop. T.** The sets S_σ = {y = x^{3^k}} ∪ {y = g x^{3^k}} ∪ two vertices are already in the repo for all
   k at q = 243 (W25-nondesarguesian §3: ℓ = x³, x⁹, x²⁷, x⁸¹ give cap 4) and in W33 Thm A (subfield case), besides
   Bruen–Fisher. Only the window-shape remark (H_{1,σ} = H_{3^{r−k},1}, width min(3^k, 3^{r−k})) is not found in the repo,
   and it is elementary.
6. **Nits.** "Z ≈ e^{−6} = 0.0025 at C = 5": the value used is Z_19(6) = 0.0013. Data table, q = 13, C = 4: the
   reviewer's annealer found 8 skew lines, below the 9 reported ("fewest found", not an optimum).

Date: 13 December 2026. TRIED_LOG id: **W60-S2-bridge-weakest**. Parent: W59-S2-bridge (`memo.md`, `review.md` in this
directory) and the wave-59 synthesis (`../2026-12-13_wave59_synthesis/plan.md`, §4 item 3). Scripts in
`scripts_deepen2/` (run from that directory), outputs in `out_deepen2/`. Compute: about 25 CPU-minutes, one core,
nice 19.

Labels: **solid** = complete proof here, or proof quoted with a reference; **solid (logic)** = a proved implication
that is a statement about how propositions relate and makes no mathematical progress by itself; **reformulation** =
proved equivalent (modulo results already proved) to a nonexistence statement; **computed**; **data**;
**heuristic**; **open**.

## 0. Results

| # | statement | label | beyond AGY? |
|---|---|---|---|
| M1 | If Q ∧ S1′ ⊢ NO_C, then Q is at least as strong as NO_C modulo S1′. When S1′ is already proved and NO_C ⊢ Q (always the case when Q only speaks about (1..C)-sets), Q ⟺ NO_C. **No inverse statement is weaker than NO_C** when its Strategy-1 partner is proved; "not equivalent" can only mean "stronger" | solid (logic) | not about curves |
| M2 | **Emptiness collapse.** If the partner kills the conclusion Π on the whole hypothesis class A, then Q(A,Π) ⟺ Empty(A). Every bridge is then a nonexistence statement in disguise | solid (logic) | — |
| M3 | **Kill line of the proved S1.** The 99% conclusions (δp-closeness to a window-invariant set, E_H ≥ 1 − δ′, load-variance fraction ≥ 1 − δ″ on H-invariant characters) are killed by W59-S1-robust S1(i) on D(C,g) = {loads ≤ C, ≤ g skew lines} for g < (Z_r(C+1) − δ − o(1))p². In this range the bridge family is exactly the ladder NO_C^{(g)} = Empty(D(C,g)) | solid (reduction) | torus classes with e or t unbounded |
| L | **Ladder.** NO_{C+1} ⇒ NO_C^{(C+2)} ⇒ NO_C; NO_{C+2} ⇒ NO_C^{(g)} for (g−1)(g−2) ≤ 2p; NO_{Cm} ⇒ NO_C^{(N^{1−1/m})}; ∀C NO_C ⟺ ∀C,m NO_C^{(N^{1−1/m})}. So the weakest 99%-bridge not known to be equivalent to NO_C is Q_C^{(C+2)}, squeezed between NO_{C+1} and NO_C | solid (consequences of W1-A13 Thm 1 and W2-amplif; repeat in substance) | — |
| S | Above the kill line a 99%-bridge is a genuine stability statement, squeezed between two X_C statements (X_C(g/N) ⇒ Q ⇒ X_C(Z − δ)). It is false at C ≥ 12 ln p (Theorem A) and, heuristically, above the skew level reached by random-like capped sets | solid (sandwich) + heuristic (falsity) | — |
| F1 | Singer model, exact: fraction of the load variance carried by H-invariant characters = (E_H(S) − \|S\|/N)/(1 − \|S\|/N); torus version up to the degenerate correction of H2(d) | solid (corollary of H1) | — |
| F2 | E_H(S) ≥ η ⇒ the H-orbits filled to ≥ θ carry ≥ (η − θ)\|S\|/(1 − θ) points of S | solid (elementary) | — |
| F3 | **The R3 correlation barrier is vacuous for C ≤ 9 in the window**: it only gives NO_{C−t} with t ≥ j0(C), and C − j0(C) ≤ 3, while NO_3 is known for q ≥ 5. For C ≥ 10 it gives NO_{C−j0(C)} (open) | solid (refinement of W59-S1-robust R3) | — |
| G | **The 1% split.** NO_C ⟺ Q1%(C,η) ∧ S1%(C,η), where Q1% = "every (1..C)-set has H-energy ≥ η for some window H" (equivalently a load-variance fraction ≥ η′ on H-invariant characters), S1% = "no (1..C)-set has H-energy ≥ η for a window H". Each half follows from NO_C. For 4 ≤ C ≤ 9 and η < 1 − δ0(C)/(4C), neither half is known to imply any open NO_{C′}. This is the only split in the Fourier family that is not a reformulation on either side | solid (logic) + open (both halves) | yes: H of unbounded order and index |
| T | **Frobenius two-graph sets in window shape.** q = 3^r, gcd(k,r) = 1, σ = 3^k, g a non-square: S_σ = {y = xσ} ∪ {y = g xσ} ∪ {(1:0:0), (0:1:0)} is a (1..4)-set of size 2q, invariant under H_{1,σ} (order q − 1), of width min(3^k, 3^{r−k}). Choosing 3^k ≈ q^{1/9} puts H_{1,σ} in the shape of the S1 window. Computed: all k at q = 27 and 243, 13/25 and 121/241 values of g (exactly the non-squares) | solid (the sets are classical: Bruen–Fisher type, W33-type1n; the window-shape observation is not found in the repo) | yes: degree 3^k unbounded, char = 3 ≤ d |
| Q27 | q = 3^r: Q1% is false (the σ = 3 set has E_H ≤ 2·gcd(t−3s, \|H\|)/\|H\| + 1/q ≤ 6te/(q−1) + 1/q for every window H); S1% is false for large r (the window-shaped σ-sets have E_H = 1). At q = 27 the step that fails is Q1%: the window is empty, and the two-graph set has E_H = 1/9 for H_{1,2}, H_{1,5}, H_{2,3}, H_{1,9} (review computation) | solid + computed | — |
| N | data: F1 and F2 checked to 10⁻¹⁶ (p = 7, 11, 13); Prop T at q = 27, 243; annealed near-minimisers of the skew count, p = 7..19 and q = 9, 27, show no torus symmetry (stabiliser 1, overlaps at small-size noise). At q = 27, C = 4, the annealer stops at 93 skew lines, while the true optimum 0 is the structured two-graph set | data | — |

**ROUTE TO PROOF: no.**
- With the proved robust S1 as partner, every inverse statement in the natural family is a nonexistence statement in disguise (M1–M3). The weakest one not known to be equivalent to NO_C, Q_C^{(C+2)}, sits between NO_{C+1} and NO_C (L).
- The only split of NO_C into two halves that are not reformulations is the 1% split G at 4 ≤ C ≤ 9. Its inverse half Q1% has no mechanism: witnesses at primes have random-level torus energies, and Q1% is false at q = 3^r. Its Strategy-1 half S1% is a new open problem: (1..C)-sets containing a dense piece of a union of window orbits.

## 1. Asgarli–Ghioca–Yip: verification before continuing

Source: arXiv:2510.15332. The abstract page and the v2 HTML were fetched again on 2026-12-13.
- Versions: v1 of 17 Oct 2025, v2 of 30 Sep 2026; no v3.
- Journal reference: Des. Codes Cryptogr. 94 (2026), no. 10, Paper 217.

Statements, read verbatim:
- **Thm 1.2.** For q an odd prime power there is c₀ > 0 such that no blocking set is a union of fewer than c₀ log q
  geometrically irreducible conics.
- **Thm 1.3.** Let d ≥ 3, and let ℓ(q) be the least number of curves with degrees in {2, …, d} forming a blocking
  set. Over prime powers q of characteristic p > d, ℓ(q) → ∞.
- **Thm 1.4.** For d ≥ 3 there is c_d > 0 such that, for any q and any ℓ ≥ c_d log q, some family of ℓ curves of
  degree d blocks.
- **Thm 3.1.** Let C have degree d̃, and let every geometrically irreducible component have degree ≥ 2 and be
  reflexive. Then C(F_q) is not blocking for q large in terms of d̃.
  - The statement has no parity hypothesis. "q odd" is the standing assumption of §3.
  - The positive fraction of skew lines comes from the proof (Entin), not from the statement.

Word search of the v2 text: no occurrence of Singer, torus, cyclic group, subgroup, invariant (sets), Fourier, Jacobi
sums, characters (only "characteristic"), or load variance.

**Already treated, not re-proved.**
- Unions of boundedly many curves of bounded degree, and their o(p)-perturbations through the positive skew fraction
  in the proof of Thm 3.1.
- In torus language: sets invariant under H_{s,t}^{(e)} with t and e both bounded, which lie on ≤ Ce + 3 curves of
  degree t, with p > t.

**What this note claims beyond AGY.**
- All of M1–M3, L, S, F1–F3 and G concern arbitrary sets with bounded loads, or torus/Singer subgroups whose order and
  index both tend to ∞. These are not unions of boundedly many bounded-degree curves: in the window,
  t^{j0}e^{j0−1} ≤ p^{1/2−ε} with e or t unbounded.
- Prop. T concerns curves of unbounded degree 3^k in characteristic 3, so it lies outside AGY's hypothesis p > d.
- Every statement is asymptotic in q (in p prime for the NO statements).
- The citation AGY (arXiv:2510.15332, DCC 94 (2026) 217) must be kept in any write-up.

## 2. Setting

- q is a prime power, p a prime, N = q² + q + 1, and L_S(ℓ) = |S ∩ ℓ|.
- B_C(q) is the set of (1..C)-sets.
- D(C, g) is the set of all S with L_S ≤ C everywhere and at most g lines with L_S = 0.
- For a class A of point sets (one class per q), Empty(A) means: A(p) = ∅ for all large primes p.
- NO_C := Empty(B_C). NO_C^{(g)} := Empty(D(C, g)), so NO_C = NO_C^{(0)}.
- X_C(σ) := NO_C^{(⌊σN⌋)}, the positive-skew-fraction statement (W38 X_K, W59-S2-bridge Prop. R).

**Window.** W(C, p) is the set of conjugates of split-torus subgroups H = H_{s,t}^{(e)} with
- j0(C) ≤ t < p, and
- t^{j0} e^{j0−1} ≤ p^{1/2−ε}.

Here j0 = 4 for C = 4..7, 6 for C = 8..11, 8 for C = 12..14 (W59-S1-torus certificate). |H| = (p−1)/e and the index
in the torus are both unbounded whenever e or t → ∞. The Singer part of K has no moment theorem, so it plays no role
in the proved partner.

**Proved partner, "S1".**
- Theorem R* (W59-S1-torus deepen).
- S2-stability: every (1..C)-set S has d_1(S, H) ≥ (δ0(C) − ε)p − 3C for H in the S2 window
  (W59-S1-robust Theorem S2; δ0 = 0.0218, 0.0162, 0.0094, 0.0017 for C = 4..7).
- S1(i): an H-invariant set of size ≤ K(p − 1) misses ≥ (Z_r(K) − ε)(p − 1)² generic lines, where
  Z_r(K) → e^{−K}. Values: Z_17(5) = 0.0063, Z_19(6) = 0.0013, e^{−6} = 0.0025.
- Energy and distance: E_H(S) = mean_h |S ∩ hS|/|S|, and |S|(1 − E_H) ≤ d_1(S, H) ≤ 4|S|(1 − E_H)
  (W59-S1-robust L1).

**Bridge.** A pair (A, Π) with B_C ⊆ A, where Π is a property ("conclusion"). The bridge statement is
Q(A, Π): for all large p, every S ∈ A(p) has Π. Its Strategy-1 partner on a class A′ is S1[Π, A′] := Empty(A′ ∩ Π).
The chain is Q(A,Π) ∧ S1[Π, B_C] ⊢ NO_C.

## 3. Meta-theorems for the bridge (solid, logic and reduction)

**M1.**
(a) Q(A,Π) ∧ S1[Π, B_C] ⊢ NO_C.
(b) NO_C ⊢ Q(B_C, Π) and NO_C ⊢ S1[Π, B_C] (both vacuously).
(c) Modulo S1[Π, B_C]: Q(A, Π) ⟺ NO_C ∧ Q(A ∖ B_C, Π).

*Proof.* (a) If S ∈ B_C ⊆ A, then Q gives Π(S), and S1 forbids Π on B_C. (b) An empty class satisfies every universal
statement. (c) Split A = B_C ⊔ (A ∖ B_C) and apply (a). ∎

So once the partner is proved, every bridge with A = B_C is equivalent to NO_C, however its conclusion Π is phrased:
correlation, density increment, Fourier concentration, Hamming closeness, one-sided containment. This is the abstract
reason why S2-AI, RB, the density-increment variants and the S1-robust bridge conjecture all came out as
reformulations. **A bridge that is "weaker than NO_C" does not exist**: the requested "weakest Q not equivalent to
NO_C" must be a minimal strengthening. Strictly weaker halves exist only when the partner is not yet proved
(Section 4).

**M2 (emptiness collapse).** If S1[Π, A] holds, then Q(A, Π) ⟺ Empty(A).
*Proof.* ⇐ is vacuous. ⇒: every S ∈ A has Π by Q, and no S ∈ A has Π by S1. ∎

**M3 (kill line of the proved partner).** Fix C ≥ 4, K = C + 1, an odd r with Z := Z_r(K) > 0, and 0 < δ < Z. Let
Π_δ be any of the following:
- (i) d_1(S, H) ≤ δp;
- (ii) E_H(S) ≥ 1 − δ/(4(C+1));
- (iii) (Singer or torus model) the fraction of the load variance carried by H-invariant characters is
  ≥ 1 − δ/(4(C+1)) + O(C/p).

In each case H ranges over the S1 window (the S1 class K^{(1)} of W59-S1-robust). Then S1[Π_δ, D(C, g)] holds for
g < (Z − δ − o(1))p². Hence for these g:

  **Q(D(C, g), Π_δ) ⟺ NO_C^{(g)}.**

*Proof.*
- (ii) ⇒ (i) because d_1 ≤ 4|S|(1 − E_H) and |S| ≤ (C + 1)p for S ∈ D(C, g).
- (iii) ⇒ (ii) up to O(C/p): this is F1 below, with the degenerate correction of H2(d).
- For (i), argue as in W59-S1-robust / W59-S2-bridge Prop. R(i). The trace S″ on the torus of an H-invariant S′
  with |S Δ S′| ≤ δp is H-invariant, and |S″| ≤ K(p − 1).
- S1(i) gives ≥ (Z − o(1))p² generic lines missing S″. At most δp(p + 1) + 3C(p + 1) of them meet S.
- So S has > g skew lines, a contradiction. Then apply M2. ∎

**Ladder L (solid; consequences of known reductions).**
- (L1) NO_{C+1} ⇒ NO_C^{(C+2)}. W1-A13 Thm 1: e_C ≤ C + 2 ⇒ c ≤ C + 1, by adding one point on each skew line
  through a common point.
- (L2) NO_{C+2} ⇒ NO_C^{(g)} whenever (g − 1)(g − 2) ≤ 2p. W1-A13 Thm 1(b): choose an arc transversal to the skew
  lines greedily.
- (L3) NO_{Cm} ⇒ NO_C^{(g)} for g < N^{1−1/m}. W2-amplif: the union of m random collineation images has expected
  skew count N(e_C/N)^m < 1.
- (L4) [∀C NO_C] ⟺ [∀C ∀m NO_C^{(N^{1−1/m})}]: (L3) and the trivial direction. This is the W2-amplif criterion
  "NO needs e_K ≥ p^{2−o(1)} for all K".
- X_C(σ) is reached only from a rate, c(p) ≥ a ln p (W59-S2-bridge Prop. P, a rearrangement of W2-amplif).

**Answer to the brief inside the 99% family.** The weakest bridge with the proved partner that is not known to be
equivalent to NO_C is

  **Q_C^{(C+2)}**: for p ≥ p0, every S with loads ≤ C and at most C + 2 skew lines is δp-close to an H-invariant
  set, H ∈ K^{(1)}(C) (the S1(i) window of W59-S1-robust, t ≥ r(C+1), t^r e^{r−1} ≤ p^{1/2−ε}).

- Q_C^{(C+2)} + S1 ⊢ NO_C (M1). By M3, Q_C^{(C+2)} ⟺ NO_C^{(C+2)}, and NO_{C+1} ⊢ Q_C^{(C+2)} (L1).
- NO_C does not visibly imply it: from NO_C alone one only gets e_C ≥ 1.
- There is no separating model. In every plane where the values are known, e_C is either 0 or ≥ C + 3. Examples:
  e_3(5) = 3, e_3(7) = 7 (W2); e_4(13) ≤ 9 here, while c(13) = 5. These finite values say nothing asymptotically.
- Constraints of the brief:
  - **Theorem A barrier.** Q_C^{(g)} is false for C ≥ 12 ln p, since Theorem A gives (1..C)-sets at distance
    ≥ (3/4 − o(1)) p ln p from every invariant set. So p0(C) ≥ e^{C/12}.
  - **Primality.** Q_4^{(g)} is false at q = 3^r: the σ = 3 two-graph set has 0 skew lines and d_1 ≈ 2q from
    the class (computed 1.992q at q = 243, W59-S2-bridge review).
  - **q = 27.** Q_4^{(g)} visibly fails at q = 27: the two-graph set lies in B_4(27) and W(4, 27) = ∅.
- Label: **reformulation** (of NO_C^{(C+2)}, a nonexistence statement between NO_{C+1} and NO_C).

**Above the kill line (S).** For g ≥ (Z − δ)p² the proved partner no longer kills Π_δ on D(C, g). Then Q is a
genuine stability statement: "sets with loads ≤ C and few skew lines are near-symmetric".
- **Sandwich (solid).** X_C(g/N) ⇒ Q(D(C, g), Π_δ) (vacuous), and Q ∧ S1 ⇒ X_C(Z − δ). So Q lies between two X_C
  statements, both a priori stronger than NO_C.
- **Falsity (heuristic).** Random-like capped sets reach skew fractions near the Poisson level e^{−K} and above it
  (W38-thinning local-search floor 0.20 at K = 5; W1-B02 capped random). Theorem A, in its fixed-density form, makes
  them far from every invariant set. So the window of skew fractions in which a stability statement can hold is
  (Z_r(C+1) − δ, σ_rl(C)), heuristically about (0.003, 0.2) at C = 5.
- The data minimisers at (307, 8) are kr:3, i.e. t = 3, which is AGY's class. A true stability statement would
  therefore have to output "close to a bounded-degree curve union **or** window-invariant". Its partner would be the
  proof of AGY Thm 3.1 (positive skew fraction, p > d) together with S1(i).
- Label: open; the falsity part is heuristic.

## 4. The Fourier / Jacobi family and the 1% split

**F1 (solid).** In the Singer model (W59-S2-bridge H1), for every subgroup H ≤ Z_N:

  Σ_ℓ (P_H L − L̄)² / Σ_ℓ (L − L̄)² = (E_H(S) − |S|/N) / (1 − |S|/N).

*Proof.* H1(b) for H and for the whole group Z_N (where P L = L̄ and E = |S|/N) gives:
- Σ(L − L̄)² = q|S|(1 − |S|/N);
- Σ(L − P_H L)² = q|S|(1 − E_H);
- (P_H L − L̄) ⊥ (L − P_H L) (orthogonal projections), so Σ(P_H L − L̄)² = q|S|(E_H − |S|/N). ∎

The random level of the left side is 1/|H|. In the torus model (H2) the same holds on the generic lines, up to the
degenerate mass ≤ 3C|S∩T|/n³ of H2(d). So "a fraction ≥ η of the load variance sits on characters of a torus
subgroup" is the same as "E_H ≥ η + O(|S|/N + C/p)". Checked to 10⁻¹⁶ (`out_deepen2/varfrac.txt`).

**F2 (solid).** Let f = P_H 1_S (the orbit fill ratios). Then Σ_{x∈S} f(x) = E_H|S| and f ≤ 1. Hence for θ < E_H:

  #{x ∈ S : f(x) ≥ θ} ≥ (E_H − θ)|S|/(1 − θ).

Checked numerically with θ = η/2 (ratio ≥ 2.19 against the bound 1).

**F3 (solid; refinement of W59-S1-robust R3).**
- R3: if a (1..c)-set exists and H = H_{s,t}^{(e)}, then adding m H-orbits gives a (1..c + mt)-set with
  E_H ≥ (1 − o(1))m/(e(c + mt)). So S1[E_H ≥ η, B_C] for a class containing H, with η < (1 − o(1))/(eC), implies
  NO_{C−t}.
- In the window t ≥ j0(C), and C − j0(C) = 0..3 for C = 4..7 and 2, 3 for C = 8, 9.
- NO_c for c ≤ 3 is known: no plane of order ≥ 5 has a (1..3)-set (OVERVIEW).
- **So for 4 ≤ C ≤ 9 the R3 barrier gives nothing open.** For C = 10, 11 it gives NO_4, NO_5; for C = 12..14 it
  gives NO_{C−8}.
- The variant that adds a sub-orbit arc instead of whole orbits does not help: a sub-orbit with no three collinear
  points has density ≲ e/√p in its orbit (deletion bound), hence energy o(1).

**Definition.**
- Q1%(C, η): for p ≥ p0, every (1..C)-set S ⊂ PG(2,p) has E_H(S) ≥ η for some H ∈ W(C, p). By F1 this is the same,
  up to O(C/p), as: a fraction ≥ η of the load variance lies on H-invariant characters of the Jacobi transform (H2).
- S1%(C, η): for p ≥ p0, no (1..C)-set has E_H(S) ≥ η with H ∈ W(C, p).

**Theorem G (solid, logic).**
(a) NO_C ⟺ Q1%(C, η) ∧ S1%(C, η), for every η.
(b) NO_C ⊢ Q1% and NO_C ⊢ S1%.
(c) For η ≥ 1 − δ0(C)/(4C) and C ≤ 10 (S2-stability with L1; S2 needs the narrower window with 2j0 in place of
j0), S1% is proved, so Q1% ⟺ NO_C (reformulation). Here δ0 = 0.0218, 0.0162, 0.0094, 0.0017 for C = 4..7, and
δ0 = ρ² = 0.0015, 0.0009 for C = 8, 9 (W59-S1-robust cert_margins).
(d) For C ≥ 10 and η < (1 − o(1))/(eC), S1% ⊢ NO_{C−j0(C)} (F3), so the Strategy-1 half contains an open NO
statement.
(e) For 4 ≤ C ≤ 9 and η < 1 − δ0(C)/(4C), no reduction in the repo or in the literature read shows that either half
implies an open NO_{C′}.

*Proof.* (a), (b) are M1 with Π = {E_H ≥ η, H ∈ W}. (c) is S2 and d_1 ≤ 4|S|(1 − E_H). (d) is F3. (e) is a statement
about the available reductions. R3 (F3) is the only known one, and amplification only multiplies caps, so it does not
apply to a fixed-C energy statement. ∎

So the 1% split at 4 ≤ C ≤ 9 is the **only split of NO_C in the Fourier family that is not a reformulation on either
side**. This is the precise sense in which a candidate "Q(C) not provably equivalent to NO_C" exists.

The price is that its partner S1% is **not** among the proved results. By F2, S1% asks to exclude (1..C)-sets in which
a fraction ≥ (η − θ)/(1 − θ) of the points lies on window orbits filled to ≥ θ. The rest of the set is arbitrary.
Neither Theorem B (invariant sets) nor Corollary C♭ (every curve met filled to ≥ e^{−a}, and all of S inside) covers
this mixed configuration. The one-sided S1(ii) gives only η ≥ 1 − O(e^{−2C−2}/C), which is weaker than S2.

**Does Q1% have a mechanism? (heuristic: no).**
- W59-S1-robust §8.3 and W59-S2-data: the witnesses at primes p ≤ 103 have coordinate-torus energies at the random
  level 1/|H| + |S|/N.
- Here: annealed near-minimisers of the skew count at p = 7..19 have trivial torus stabiliser and overlaps at
  small-size noise (§6).
- The window is empty below p = 65536 for C ≤ 7, so these data cannot test Q1% itself. They show only that its
  finite-p analogue (1% energy on moderate tori) fails wherever (1..C)-sets exist.
- If NO_C is true, Q1% is vacuously true, and a proof of Q1% would have to recognise that.
- **Separating model (q = 3^r, §5).** Q1% is false and NO_4 is false. So Q1% is not a consequence of any
  field-agnostic argument; any proof must use primality. This is the separation the brief asks for: a family of
  planes where NO_C fails and so does Q1%. It is not a model where NO_C holds and Q1% fails, since NO_C ⊢ Q1%
  vacuously, so no such model can exist.

**How it plugs into the chain.** Strategy 2 = Q1%(C, η); Strategy 1 = S1%(C, η), a middle-energy extension of
S2-stability that is not yet proved. Together: NO_C. With η pushed to 1 − δ0/(4C), S1% becomes the proved S2, and
Q1% collapses to NO_C (G(c)).

## 5. Characteristic 3: Frobenius two-graph sets in window shape

**Prop. T (solid).** Let q = 3^r, 1 ≤ k < r with gcd(k, r) = 1, σ = 3^k, and g ∈ F_q^* a non-square. Then
S_σ = {(x, xσ), (x, g xσ) : x ≠ 0} ∪ {(1:0:0), (0:1:0)} is a (1..4)-set with |S_σ| = 2q. The loads are:
- 2 on the q − 1 lines y = ax (a ≠ 0) and on z = 0;
- 3 on the lines y = b (b ≠ 0) and x = c (c ≠ 0), which pass through exactly one vertex;
- 1 on y = 0 and x = 0, and on the lines y = ax + b (a, b ≠ 0) missing the "square" curve;
- 4 on the lines y = ax + b (a, b ≠ 0) meeting the square curve in a coset of its kernel.

Histogram at q = 243: {1: 39206, 2: 243, 3: 484, 4: 19360}. S_σ is invariant under H_{1,σ} = {diag(λ, λσ, 1)},
which has order q − 1.

*Proof.*
- **Lines y = ax + b, a ≠ 0.** For c ∈ {1, g}, f_c(x) = c xσ − a x is F_3-linear. Its kernel is {0} ∪
  {x^{σ−1} = a/c}, of size 3 or 1, because gcd(σ − 1, q − 1) = 3^{gcd(k,r)} − 1 = 2. It has size 3 iff a/c is a
  square.
- Since g is a non-square, exactly one c ∈ {1, g} has |ker f_c| = 3.
- That curve contributes 3 or 0 points if b ≠ 0 (an affine coset of the kernel, or nothing; the image is an index-3
  subgroup), and 2 points if b = 0. The other curve contributes exactly 1 point if b ≠ 0 (f_c is bijective) and 0
  if b = 0 (x = 0 is excluded).
- So the loads are 1 or 4 (b ≠ 0) and 2 (b = 0).
- **Lines through a vertex.** y = b: each curve meets it once (xσ is bijective), plus (1:0:0), so 3 for b ≠ 0 and 1
  for b = 0. x = c: 2 + 1 = 3 for c ≠ 0 and 1 for c = 0. The line z = 0 has load 2.
- **Invariance.** diag(λ, λσ) maps y = c xσ to itself. ∎

The case σ = 3 is the classical two-graph set (Bruen–Fisher; W25-nondesarguesian, W33-type1n "two graphs x^Q, νx^Q",
W49). Computed for every admissible k at q = 27 and q = 243 (`out_deepen2/sigma_sets.txt`): exactly the non-squares g
work (13/25 and 121/241).

**Width.** As a subgroup of the torus, H_{1,σ} = H_{3^{r−k}, 1} (substitute λ = μ^{3^{r−k}}). Its minimal width is
min(3^k, 3^{r−k}). Take r large, gcd(k, r) = 1 and 3^k ∈ [q^{1/10}, q^{1/9}]. Then t = 3^k ≥ j0(4) = 4, e = 1 and
t^{j0} ≤ q^{4/9} < q^{1/2−ε}: **H_{1,σ} has the shape of the S1 window, and S_σ is an exactly invariant
(1..4)-set.**

**Consequences.**
1. The window conditions (t ≥ j0, t^{j0}e^{j0−1} ≤ q^{1/2−ε}) do not by themselves exclude YES sets. Theorem B,
   R*, S2 and S1% need **char > t** (tame S_t monodromy, Lemma M1). At q = 3^r the polynomial c xσ − a x − b is
   additive and its monodromy is affine, not S_t. This sharpens the synthesis §2 statement "Lemma M1 needs p > t".
   - The failure at q = 3^r is not confined to bounded t (AGY's reflexivity, y = cx³). It also occurs at
     window-shaped width t = q^{1/9}, with curves of unbounded degree.
   - In the window language: S1% and every exact or robust Strategy-1 statement over W are **false** at q = 3^r for
     r large, since S_σ has E_H = 1 and d_1 = 0.
2. Q1% at q = 3^r is also false, because of the σ = 3 set S_3. Its torus part is two curves y = c x³, and
   h = diag(λ^s, λ^t) maps the curve c to the curve cλ^{t−3s}. Hence
     E_H(S_3) ≤ 2·gcd(t − 3s, |H|)/|H| + 2/|S| ≤ 6te/(q − 1) + 1/q → 0 on the window.
   - At q = 27 the window is empty, and E_H = 1/9 for H_{1,2}, H_{1,5}, H_{2,3}, H_{1,9} (W59-S2-bridge review). The
     general bound above covers every H_{s,t}^{(e)} with t ≠ 3s.
   - There the σ = 9 set coincides in width with σ = 3, since min(9, 3) = 3.
3. **Step that fails at q = 27 (c = 4).**
   - For the 1% split G: Q1%(4, η) fails, since W(4, 27) is empty while the (1..4)-sets S_3, S_9 exist. Their
     energy is 1 only on subgroups of H_{1,3} (width 3 = char < j0(4) = 4) and 1/9 on the other computed torus
     subgroups.
   - For the 99% ladder L: Q_4^{(g)} fails for the same reason.
   - For large r both halves fail, Q1% via S_3 and S1% via the window-shaped S_σ. Any proof of either half must use
     primality (or char > t).

## 6. Numerics (data)

- **varfrac.py.** F1 at p = 7, 11, 13, every proper Singer subgroup, 6 random sets per prime: max error ≤ 6·10⁻¹⁶.
  F2: min ratio 2.19 (bound 1).
- **sigma_sets.py.** Prop. T at q = 27 (k = 1, 2) and q = 243 (k = 1..4): loads in [1, 4] exactly for the
  non-squares g. About 10 s.
- **window.py.** Simulated annealing minimising (#skew + 3·overload), with a final greedy repair. Every
  cap-feasible set met is kept. For a selection of sets it reports the max overlap |S ∩ gS|/|S| over the full
  diagonal torus (ov_T) and over 1500–3000 random PGL elements (ov_R), and the diagonal stabiliser.

| q | C | min skew found | s/N | known | ov_T at the best set | random level \|S\|/N | stabT |
|---|---|---|---|---|---|---|---|
| 7 | 3 | 7 | 0.12 | e_3(7) = 7 (W2, exact) | 0.62 | 0.23 | 1 |
| 9 | 3 | 14 | 0.15 | — | 0.33 | 0.17 | 1 |
| 11 | 3 | 26 | 0.20 | e_3 ≥ 19 (W1-A13 Thm 2) | 0.41 | 0.13 | 1 |
| 13 | 3 | 39 | 0.21 | e_3 ≥ 29 | 0.32 | 0.10 | 1 |
| 13 | 4 | 9 | 0.05 | c(13) = 5, so e_4(13) ≥ 1 | 0.32 | 0.15 | 1 |
| 17 | 4 | 23 | 0.075 | c(17) ∈ {4, 5} | 0.26 | 0.11 | 1 |
| 19 | 4 | 35 | 0.092 | c(19) ∈ {4, 5} | 0.25 | 0.10 | 1 |
| 27 | 3 | 406 | 0.54 | annealer failure (e_3 ≥ 155) | — | — | — |
| 27 | 4 | 93 | 0.12 | **e_4(27) = 0** (two-graph set, structured) | 0.17 | 0.07 | 1 |

Reading:
- At these sizes no near-minimiser shows torus symmetry. The overlaps sit at the small-size noise floor and do not
  decrease with s. No sign of "low skew ⇒ symmetry" is visible.
- At q = 27, C = 4, the unstructured search stops at a random-like floor of 0.12. The true optimum is skew 0, and it
  is the structured S_3 / S_9. This is consistent with the stability shape of §3 S: the region between the optimum
  and the random-like floor holds only structured sets. At q = 27 that structure is char-3 additive and outside the
  window.
- Small-q data only; they cannot test asymptotic statements.

## 7. Assessment and place in the chain

**What is proved.**
- M1–M3: with a proved partner, an inverse statement is never weaker than NO_C. With the proved robust S1, every
  99%-bridge over D(C, g) below the kill line is exactly the nonexistence statement NO_C^{(g)}. This includes the
  Fourier/Jacobi phrasing at the 99% level (F1).
- The ladder (L) shows that the weakest bridge not known to be equivalent to NO_C is Q_C^{(C+2)}, between NO_{C+1}
  and NO_C. It is a repeat in substance of W1-A13 and W2-amplif.
- The only non-reformulation split in the Fourier family is the 1% split G at 4 ≤ C ≤ 9. F3 shows that R3 does not
  block it there.
- Prop. T: in characteristic 3, YES sets are exactly invariant under window-shaped torus subgroups. So "char > t",
  not the window shape, is what any Strategy-1 or bridge statement must use.

**Plug into the chain.**
- Strategy 2 = Q1%(C, η), Strategy 1 = S1%(C, η), and NO_C = Q1% ∧ S1% (G).
- The proved S1 (R*, S2, S1(i)) is the special case η ≈ 1, where Q1% collapses to NO_C.
- So the work for the 1% split is the **middle-energy Strategy-1 problem S1%**, which is new and open, plus an inverse
  theorem Q1% with no known mechanism.

**Step that fails at q = 27.** Q1% (and every 99% bridge): the window is empty while the YES sets S_3, S_9 exist.
Their torus energy is 1 only on subgroups of H_{1,3} (width 3 = char), and 1/9 on the other computed subgroups. For large r, S1% also fails at q = 3^r, through the
window-shaped Frobenius sets of Prop. T.

**Novelty.**
- M1–M3: the logic is elementary. As a general statement covering all bridge variants it was not found in the repo
  or the literature read. The individual vacuities are W33 S*, W38 X_K, W59-S1-robust item 7 and W59-S2-bridge
  Prop. R.
- L: repeat in substance (W1-A13 Thm 1, W2-amplif, W1-B03 Cor 2).
- F1: corollary of H1.
- F2: elementary.
- F3 (R3 vacuous for C ≤ 9), Theorem G (the 1% split as the unique non-reformulation split), and the window-shape
  observation of Prop. T: not found in the repo or the literature read.
- The sets S_σ are classical.

**AGY.** AGY (arXiv:2510.15332, DCC 94 (2026) 217) treat unions of boundedly many bounded-degree reflexive curves.
Nothing here re-proves them. Every class above has unbounded order and index (window tori), or no curve structure
(arbitrary bounded-load sets), or unbounded degree in characteristic ≤ degree (Prop. T).

**ROUTE TO PROOF: no.**
- In the natural family, every inverse statement whose Strategy-1 partner is proved is a nonexistence statement: NO_C
  itself, or a stronger rung NO_C^{(g)} / X_C.
- The single non-reformulation split, at the 1% level for C ≤ 9, needs a new middle-energy Strategy-1 theorem S1%
  and an inverse theorem Q1%. Q1% has no mechanism, is contradicted at small p by random-level energies, and is
  false at q = 3^r.

## 8. Files

- `scripts_deepen2/ff.py`: copy of the finite-field helper (unchanged).
- `scripts_deepen2/varfrac.py`: F1, F2 checks; output in `out_deepen2/varfrac.txt`.
- `scripts_deepen2/sigma_sets.py`: Prop. T at q = 27, 243; output in `out_deepen2/sigma_sets.txt`.
- `scripts_deepen2/window.py`: annealing data of §6; output in `out_deepen2/window.txt`.

## 9. TRIED_LOG entry draft

### W60-S2-bridge-weakest — Weakest inverse statement for the bridge; emptiness collapse; the 1% split; Frobenius window sets
- **Wave / dir:** wave 60 (Strategy 2, second round), `2026-12-13_wave59_s2_increment_bridge/deepen2.md`
  (scripts_deepen2/varfrac.py, sigma_sets.py, window.py, ff.py; out_deepen2/)
- **Direction:** NO (Strategy 2 bridge); meta-theorem, reduction, char-3 control, data
- **Method & exact parameters:**
  - Bridges as pairs (hypothesis class A ⊇ B_C, conclusion Π) with Strategy-1 partner Empty(A′ ∩ Π).
  - Logic M1/M2; kill line from W59-S1-robust S1(i); ladder from W1-A13 Thm 1 and W2-amplif.
  - Singer variance-fraction identity from H1; orbit fill lemma.
  - R3 against the j0 certificate (j0 = 4, 6, 8).
  - Frobenius two-graph sets y = x^{3^k}, g x^{3^k} at q = 27, 243.
  - Annealing (skew + 3·overload, greedy repair) at q = 7, 9, 11, 13, 17, 19, 27 with C = 3, 4; symmetry statistics
    over the full diagonal torus and 1500–3000 random PGL elements.
  - About 25 CPU-min.
  - AGY v2 re-fetched 2026-12-13 (Thms 1.2, 1.3, 1.4, 3.1; word search).
- **Outcome:**
  - SOLID (logic): with a proved partner no inverse statement is weaker than NO_C. Every bridge with A = B_C is
    equivalent to NO_C, and every bridge whose partner kills Π on A is Empty(A).
  - SOLID (reduction): the proved S1 kills the 99% conclusions on D(C, g) for g < (Z_r(C+1) − δ)p². There the
    family is the ladder NO_C^{(g)}: NO_{C+1} ⇒ NO_C^{(C+2)} ⇒ NO_C, NO_{Cm} ⇒ NO_C^{(N^{1−1/m})}. The weakest
    rung not known to be equivalent is Q_C^{(C+2)} (repeat in substance of W1-A13 and W2-amplif).
  - Above the kill line: a stability statement squeezed between X_C statements. Heuristically false above the
    random-like floor (about 0.2 at C = 5); false at C ≥ 12 ln p (Theorem A).
  - SOLID: Singer load-variance fraction on H-invariant characters = (E_H − |S|/N)/(1 − |S|/N). Orbit fill lemma.
  - SOLID: the R3 barrier is vacuous for 4 ≤ C ≤ 9 in the window (C − j0 ≤ 3, NO_3 known).
  - SOLID (logic): NO_C = Q1% ∧ S1% (1% energy on a window torus). This is the only split of NO_C in the Fourier
    family that is not a reformulation on either side, for 4 ≤ C ≤ 9. S1% (middle energy) is open; Q1% has no
    mechanism.
  - SOLID (sets classical): Frobenius two-graph sets S_σ, σ = 3^k, gcd(k, r) = 1, g a non-square, are (1..4)-sets
    exactly invariant under H_{1,σ}, of width up to √q; the window shape is reached at 3^k ≈ q^{1/9}. So Strategy 1
    and S1% need char > t, not the window shape; both halves of the split are false at q = 3^r for r large. At
    q = 27 the failing step is Q1% (energies ≤ 1/9 outside H_{1,3}).
  - DATA: near-minimisers at p ≤ 19 show no torus symmetry. At q = 27, C = 4, the annealer floor is 93 skew lines
    against the structured optimum 0.
  - ROUTE TO PROOF: no.
- **Why it stopped:** finished. The question "weakest non-equivalent Q" is answered by the meta-theorem (only
  strengthenings exist with a proved partner). The single genuine split needs the open middle-energy Strategy-1
  theorem S1%.
- **Untried variants:**
  - Attack S1%(C, η) at C = 4..7: (1..C)-sets with a θ-dense part on window orbits plus an arbitrary rest. Try mixed
    moments (Theorem B on the invariant part, with a cap on the rest) or an LP over (L_U, L_rest).
  - Compute δ0(C) for C = 8, 9 to fix the exact middle range.
  - Test the stability shape at p ≈ 300–1000 with a stronger optimiser (do low-skew cap-C sets land near AGY-class
    or window-invariant sets?).
  - Singer analogue of Prop. T: subfield Singer orbits at q = 3^{2r}.
