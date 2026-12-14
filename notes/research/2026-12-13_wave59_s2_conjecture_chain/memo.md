# Wave 59, track S2: the structure conjecture and the chain to NO

Date: 13 December 2026. One core, nice 19, about 6 min of compute in total. Scripts are in `scripts/` (run them from
that directory). Raw output is in `out/`. TRIED_LOG id: **W59-S2-conjecture**.
Labels: **solid** (complete proof here, or a cited solid statement), **computed** (solver or high-precision output,
no certificate), **heuristic**, **refuted**.

Status: research memo, reviewed (review.md; required edits in the errata section below); the chain CH is correct and works with a constant tolerance η*(C) = ξ(C)/(2C(C+1)), but S2-AI is equivalent to NO_C for p large (a reformulation, not progress). Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

Original status line (qualified by the errata): the chain "structure conjecture + Strategy 1 ⇒ c(PG(2,p)) → ∞" is
proved completely for one conjecture (S2-AI, §5); the conjecture itself is open, has no mechanism, and fails at
q = 3^r under the tame (char > t) reading. Density-increment versions and versions with a tolerance independent of C
are NO in disguise or as hard as NO (§3). ROUTE TO PROOF: no.

## Errata after review.md (authoritative where they differ from the text below)

1. **Constant tolerance (§3.3(ii), §4 V2/V3, §5.3, §5.5, summary).** Theorem CH uses only C(C+1)η ≤ ξ(C). It holds
   verbatim for **S2-AI*(C)**: every (1..C)-set at a large prime has η_H(S) ≤ η*(C) := ξ(C)/(2C(C+1)) for some window
   H (ξ(4) = 3/8). The o(1) version implies it. S2-AI* is not union-reachable either. The verdict "fixed η is as hard
   as NO" holds only for tolerances independent of C (η ≫ ξ(C)/C²); for η ≤ ξ(C)/(C(C+1)) the S1 statement is *proved*
   by Lemma R + R2, so Prop M(ii) cannot apply there.
2. **Attribution (§0 row CH, §9, TRIED_LOG draft).** Theorem CH is the rigorous completion of the W59-S1-torus memo §8
   robustness sketch (δp-closeness chain), with t ≤ C added and the requirement 2j0 − 2 ≤ t removed. Majority rounding
   (Lemma R) is folklore; only the exact-cap bound (b) and the missed-line bound (c) are not found in the repo /
   literature read.
3. **q = 3^r (§7(a), q3 row).** "S2-AI fails at q = 3^r" holds under the tame / char > t reading (for C = 4 the only
   width is t = 4, and both width-4 representations are wild in characteristic 3). Under the unrestricted reading it is
   not established: R2 is unknown for wild groups, and the data cover only exact invariance, e ≤ 2, q ≤ 729, far below
   the quantitative window (4⁴e³ ≤ q^{1/2−ε} needs q > 65536). At q = 27 the class is already empty because 4⁴ > √27.
   The sentence "the 54-point sets are not symmetric under any width-4 torus group" is withdrawn (checked only in the
   standard frame, e ≤ 2, exact invariance). Review data (CP-SAT, uncertified): at q = 27, H_{1,4} and H_{3,4} at e = 1
   and e = 2 carry no invariant (1..4)-set; H_{1,5} (54 points), H_{2,5} and H_{1,8} (55 points), H_{1,3} (54 points) do.
4. **BARRIERS row numbers (§1, §7(c)) are shifted by +9.** Read: W33 S* row 70 (not 79); W30 dichotomy 51 (not 60);
   W31 ultra-approx 56 (not 65); W49 union–averaging 138 (not 147); trivial-stabiliser witnesses 149 (not 158);
   stabilisers = search groups (W25) 23 (not 32); first-moment models 15/18 (not 27); Conjecture J 41 (not 50);
   Theorem T 43 (not 52). Row numbers drift as the index grows; cite by wave id.
5. **Labels.** Cor. Z2: solid at sketch level (it inherits the growth of A_j from S1-torus Theorem D, since made
   explicit in the torus deepen.md, A_j = 5(j+4)).
6. **§5.3.** The order bound is |H| ≥ p^{1 − 1/(2j−2) + ε/(j−1)}, not + ε.
7. **Equivalence with NO_C.** By Lemma R + R2 (proved), S2-AI(C) and S2-AI*(C) are *equivalent* to NO_C for p large:
   their conclusion is provably unsatisfiable by (1..C)-sets, so any proof of S2-AI is a proof of NO_C routed through a
   symmetry statement. §5.5 ("not NO in disguise") is to be read as "not union-reachable", not as "weaker than NO_C".

## 0. Results

| # | statement | label | relation to AGY / repo |
|---|---|---|---|
| U | union into K: from any (1..C)-set T one gets a (1..C+k)-set with a δ-density increment on any prescribed set W of size ≤ K(p+1), k = ⌈(1+δ)(C+1)K⌉ | solid, elementary | extension of W49 Thm 1 to K (repeat in substance) |
| Z | for H = H_{s,t}^{(e)} with t ≥ a+1: an H-invariant set with all generic loads ≤ a has ≤ (A t^{a+1}(1+e^a))^{1/(a+1)} p^{1−1/(2a+2)} torus points | solid (from S1-torus Thm B) | not found in the repo / literature read |
| Z2 | an H_{s,t}^{(e)}-invariant (1..C)-set has C ≥ min{t, c₀ log p / log(t e log p)} | solid modulo the A_j growth used in S1-torus Thm D | improves the first term (t−2)/ℯ² of S1-torus Thm D to t |
| M | triage: a conjecture "every (1..C)-set has property X" is (i) NO in disguise if X is incompatible with loads ≤ C and \|S\| ≥ p; (ii) useless if X is produced from any (1..C−k)-set by adding a bounded-cap piece | solid (definitions + U, Z) | explains W33 S\*, W49 |
| R | rounding: if S is a (1..C)-set and η = average H-defect of S, then A = {m_S > C\|H\|/(C+1)} is H-invariant, has all loads ≤ C, misses ≤ C(C+1)ηN lines, \|S Δ A\| ≤ 2(C+1)η\|S\| | solid, any group H, any plane | not found in the repo / literature read |
| R2 | robust Corollary C: no H_{s,t}^{(e)}-invariant set with loads ≤ C missing ≤ ξ(C)N lines (t ≥ j0(C), t^{j0}e^{j0−1} ≤ p^{1/2−ε}, p large) | solid (Thm B + j0 certificate + compactness) | beyond AGY: Ce → ∞ curves allowed |
| W | the window [j0(C), C] is non-empty: j0(C) ≤ C for every even C (proof), for odd 5 ≤ C ≤ 41 (60-digit computation) | solid / computed | j0(C) ≤ 14 known before only for C ≤ 14 (S1-torus) |
| CH | **chain theorem**: Conjecture S2-AI(C) ⇒ no (1..C)-set in PG(2,p) for p large; S2-AI(C) for all C ⇒ c(PG(2,p)) → ∞ | **solid** (complete proof, §5) | uses S1-torus Thm B as a black box |
| q3 | S2-AI fails at q = 3^r: width-4 torus groups are all wild in char 3; no tame width 4..8 group carries an invariant (1..4)-set at q = 81, 243, 729 | solid (wildness) / computed (CP-SAT, uncertified) | consistent with S1-torus §6 |
| D | at p = 31, 37, 41, 43, 61, 101: no H_{s,t}^{(e)}-invariant (1..4)- or (1..5)-set for t ∈ {4,5}, e ≤ 3 (74 instances) | computed (uncertified) | consistent with S1-torus §7.2 |

## 1. Prior work respected

**Asgarli–Ghioca–Yip, arXiv:2510.15332 v2, Des. Codes Cryptogr. 94 (2026) 217 (AGY).** Re-read today (abstract page,
v2 HTML, text of the PDF); entry added to `novelty_log.md`.
- Thm 1.2: for odd q, no blocking set of PG(2,q) is a union of fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: for d ≥ 3 and char p > d, the least number ℓ(q) of curves of degrees in {2..d} whose F_q-points block
  tends to ∞.
- Thm 3.1: if every geometrically irreducible component of C (total degree d̃) has degree ≥ 2 and is reflexive, then
  C(F_q) is not blocking for q large in terms of d̃. The proof (Entin's Chebotarev theorem, eq. (3.1)) gives at least
  q²/Π d_i (1 + o(1)) skew lines, a positive proportion.
- Text search of the v2 HTML: "Singer", "torus", "cyclic", "subgroup", "invariant", "almost", "increment" do not occur.

**What AGY already treat, and what this note does not re-prove.** Exact unions C(F_q) of boundedly many curves of
bounded degree. By the positive proportion in Thm 3.1 the same holds for such a union plus o(q) arbitrary points
(o(q)·(q+1) lines are too few). So the case "t and e bounded" of every statement below is AGY's class, near-invariance
included; it is only a special case here.

**How this note goes beyond AGY.** The structured class of §5 is "η(p)-almost invariant under a split-torus subgroup
H_{s,t}^{(e)} of index e unbounded (e ≤ p^γ)". The rounded set A of Lemma R is a union of 1/e-fractions of up to
Ce(1 + o(1)) curves y^s = c x^t. AGY's statements need a bounded number of curves, and AGY Thm 1.4 shows that
c_d log q curves of degree d do block. So the bounded cap is used, through moments (Lemma R2). The Strategy 2 layer
(the conjecture and the chain) has no counterpart in AGY.

**Repo.**
- W49-proportion-AGY: Thm 1 (union–averaging) and Cor. (c) on property classes. Prop U is its transplant to K.
- W33-synthesis: S\*(C) is equivalent to NO_C (vacuity).
- W30-dichotomy: branch (b) needs an inverse theorem with no mechanism.
- W31-ultra-approx: no approximate-stabiliser input from bounded loads.
- W59-S1-torus: Thm B (moment theorem), the j0 certificate, Cor. C, Thm D, §6 (q = 27).
- W59-S1-singer: Thm A, Thm B, the robust-variance remark, window emptiness.
- BARRIERS rows 27, 30, 32, 38, 45, 50, 52, 60, 65, 79, 147, 158.

## 2. Notation

- p prime, N = p² + p + 1; generic line = line through no vertex of the coordinate triangle.
- H_{s,t}^{(e)} = {diag(a^s, a^t, 1) : a ∈ (F_p^*)^e}, 1 ≤ s < t, gcd(s,t) = 1, e | p − 1; t is the width (curve
  degree), e the index in H_{s,t}. "Conjugate to H_{s,t}^{(e)}" allows any coordinate frame.
- For a finite group H of collineations and a point set S:
  - m_S(P) = #{h ∈ H : P ∈ hS};
  - η_H(S) = 1 − (|H||S|)^{−1} Σ_{h∈H} |S ∩ hS| ∈ [0, 1], the average defect. η_H(S) = 0 iff S is H-invariant.
- j0(C) = least j such that for every μ ∈ [1, C] no probability law on {1..C} has factorial moments μ, μ², …, μ^j.
  S1-torus certified j0 = 4 (C ≤ 7), 6 (8 ≤ C ≤ 11), 8 (12 ≤ C ≤ 14). It always exists: (x)_{C+1} vanishes on
  {1..C} while μ^{C+1} > 0, so j0(C) ≤ C + 1.
- M_j(X) = average over generic lines of (|ℓ ∩ X|)_j.

## 3. What a Strategy-2 conjecture must avoid (solid)

### 3.1 Prop U (union into K: density increments are free)

**Prop U.** Let T be a (1..C)-set of PG(2,p), δ ∈ (0, 1], K ≥ 1. Let W be any point set with |W| ≤ K(p+1). Choose
A ⊂ W with |A| = min(|W|, k), k = ⌈(1+δ)(C+1)K⌉, and put S = T ∪ A. Then S is a (1..C+k)-set and, for p ≥ p0(C, K),

  |S ∩ W| / |W| ≥ (1 + δ) |S| / N.

*Proof.* Loads lie in [1, C + |A|]. By incidence counting, |T|(p+1) ≤ CN, so |S| ≤ CN/(p+1) + k ≤ (C+1)N/(p+1) for
p large. If |A| = k then |S ∩ W|/|W| ≥ k/(K(p+1)) ≥ (1+δ)(C+1)/(p+1) ≥ (1+δ)|S|/N. If A = W the left side is 1. ∎

**Consequence.** Let K be any class containing a set of size ≤ K(p+1). This covers every orbit of a torus subgroup,
and every Singer coset of order d ≤ K(p+1). Then the Strategy-1 statement "no (1..C')-set has a δ-increment on a
member of K" implies NO_{C'−k}. The same holds for correlation ⟨1_S − |S|/N, 1_W⟩ ≥ δ|W||S|/N, which is the same
condition. So every increment/correlation version of the conjecture needs an S1 that is as hard as NO. The proof is
W49 Thm 1 with W in place of a cubic; only the remark that K-members of size O(p) are enough is new.

### 3.2 Lemma Z (wide torus groups admit no capped set of linear size)

**Lemma Z.** Let 1 ≤ s < t, gcd(s,t) = 1, a ≥ 1, t ≥ a + 1, p > t, e | p − 1, H = H_{s,t}^{(e)}. Let S_0 be an
H-invariant set of torus points whose generic loads are all ≤ a, and put μ_0 = |S_0|/(p−1). With A_{a+1} the constant
of S1-torus Thm B: if A_{a+1} t^{a+1}(1+e^a) < √p, then

  μ_0 ≤ (A_{a+1} t^{a+1} (1 + e^a))^{1/(a+1)} p^{−1/(2a+2)}.

*Proof.* Every generic load is ≤ a, so (|ℓ∩S_0|)_{a+1} = 0 and M_{a+1}(S_0) = 0. Thm B with j = a + 1 ≤ t gives
μ_0^{a+1} ≤ A_{a+1} t^{a+1} (1 + e^a) max(μ_0, 1)^{a+1} p^{−1/2}. If μ_0 ≥ 1, this reads 1 ≤ A t^{a+1}(1+e^a)p^{−1/2},
which is false. So μ_0 < 1, and the bound follows. ∎

**Cor. Z1 (energy and almost-invariance are impossible for capped sets of linear size).** Let S have all loads ≤ C,
and let Σ_h |S ∩ hS| ≥ δ|H||S| for H as in Lemma Z with a := ⌊2C/δ⌋, t ≥ a + 1 and t^{a+1}e^{a} ≤ p^{1/2−ε}.
Then |S| = o(p).
In particular S is not blocking for p large.
*Proof.* Put θ = δ/2 and A = {m_S ≥ θ|H|}. Then A is H-invariant. For every line, Σ_{P∈ℓ} m_S(P) =
Σ_h |hS ∩ ℓ| ≤ C|H|, so |ℓ ∩ A| ≤ C/θ. Also Σ_{P∈S} m_S(P) = Σ_h |S ∩ hS| ≥ δ|H||S| and m_S ≤ |H|, so
|S ∩ A| ≥ (δ − θ)|S|. Lemma Z with a = ⌊2C/δ⌋ gives |A ∩ torus| = o(p). Each side is a line, so it holds ≤ C/θ
points of A. Hence |S| ≤ 2|A|/δ = o(p). ∎

**Cor. Z2 (improves S1-torus Thm D, first term).** An H_{s,t}^{(e)}-invariant (1..C)-set has
C ≥ min{t, c₀ log p / log(t e log p)} for p ≥ p0.
*Proof.* Suppose C ≤ t − 1. Points of S on the sides block at most 3C(p−1) generic lines, so
μ_0 = M_1(S ∩ torus) ≥ 1 − 3C/(p−1). Also μ_0 ≤ 1.1C. Thm B with j = C + 1 ≤ t gives
μ_0^{C+1} ≤ A_{C+1} t^{C+1}(1+e^C)(1.1C)^{C+1} p^{−1/2}. With A_j ≤ A^j (the exponential growth used in the proof of
Thm D), this is impossible unless (A' t e C)^{C+1} ≥ √p/4, i.e. unless C ≥ c₀ log p / log(t e log p). ∎
Thm D had (t−2)/ℯ² (Bonferroni); M_{C+1} = 0 gives t.

### 3.3 Prop M (triage of conjectures)

Write Q_X(C) for "for p large, every (1..C)-set has property X". Every Q_X(C) is implied by NO_C (vacuously), and
every chain proves Q_X(C) ⇒ NO_C. So Q_X(C) is equivalent to NO_C as soon as the chain is proved. This is
unavoidable and says nothing about usefulness. The real tests are these:

- (i) **NO in disguise.** X ∧ (all loads ≤ C) ∧ |S| ≥ p + 1 is impossible for p large, by a proof that never uses
  loads ≥ 1. Then the structure in Q_X is never used: Q_X(C) is "(1..C)-sets do not exist" restated. This is the
  case for X = "δ-energy, or η-almost invariance (η < 1 fixed), under H_{s,t}^{(e)} with t > 2C/δ", by Cor. Z1. The
  same holds for X = "invariant under a Singer subgroup of order d ≫ p" (S1-singer Thm A uses only the size bound).
- (ii) **As hard as NO.** For every (1..C−k)-set T some (1..C)-set S ⊇ T has X. Then the S1 statement "no
  (1..C)-set has X" implies NO_{C−k}, so S1 is as hard as NO. This is the case for every increment or correlation
  version (Prop U). It is also the case for δ-energy or fixed-η almost invariance under narrow torus groups
  (t ≤ C) and Singer subgroups of order ≍ p. Add to T an H-invariant capped piece A of size about |T|/η: whole
  curves y^s = c_i x^t, or one Singer coset. The cost is bounded for fixed η (use the identity of Prop L(2) below).
- (iii) **Useful.** X is satisfied by some capped H-invariant set of linear size (so not (i)) and is destroyed by
  adding an arbitrary set (so not (ii)). §5 gives the only candidate found that passes both tests, using the S1 that
  is actually proved.

## 4. Candidate conjectures (each with its verdict)

The conclusion always lies in K. K_wide = torus groups of width t > C. K_win(C) = torus groups with
j0(C) ≤ t ≤ C and e ≤ p^γ. K_Sing = Singer subgroups.

| # | conjecture (for every (1..C)-set S, p large) | verdict |
|---|---|---|
| V1 | S has a δ-density increment (or correlation δ) on some H-invariant W, H ∈ K | killed: M(ii) by Prop U, for every K |
| V2 | S has H-energy ≥ δ (Σ_h \|S∩hS\| ≥ δ\|H\|\|S\|) for some H ∈ K | K_wide: M(i) (Cor. Z1); K_win, K_Sing: M(ii) |
| V3 | η_H(S) ≤ η for a fixed η > 0, H ∈ K | as V2 (V3 = V2 with δ = 1 − η) |
| **V4 = S2-AI** | η_H(S) ≤ η_C(p) → 0 for some H ∈ K_win(C) | **passes (i) and (ii); chain proved (§5)**; open, no mechanism, false at 3^r |
| V5 | existential: a (1..C)-set exists ⇒ a K_win(F(C))-invariant (1..F(C))-set exists | chain trivial (Cor. C extended); a comparison of two covering numbers; see §6 |
| V6 | V4 with K_Sing in the window d ≍ p | chain needs a robust Singer S1 = Conjecture J (W28/W29, open); K_Sing is empty at about 1/3 of primes (S1-singer §5) |

V4 is the best per-set version. V5 is the weakest form that still plugs into an S1 proved for exact invariance.

## 5. The chain (complete proof)

### 5.1 Lemma R (rounding)

**Lemma R.** Let S be a (1..C)-set in a projective plane of order n, H a finite group of collineations,
η = η_H(S), m = m_S, and A = {P : m(P) > C|H|/(C+1)}. Then:
- (a) A is H-invariant;
- (b) every line meets A in at most C points;
- (c) at most (C+1)(n+1)η|S| ≤ C(C+1)η(n²+n+1) lines miss A;
- (d) |S \ A| ≤ (C+1)η|S| and |A \ S| ≤ (C+1)η|S|/C.

*Proof.*
- (a) For g ∈ H, m(gP) = #{h : h^{−1}gP ∈ S} = #{h' : h'^{−1}P ∈ S} = m(P), with h' = g^{−1}h. So m is
  H-invariant, and so is A.
- (b) For a line ℓ, Σ_{P∈ℓ} m(P) = Σ_h |hS ∩ ℓ| = Σ_h |S ∩ h^{−1}ℓ| ∈ [|H|, C|H|]. If ℓ contained C + 1 points of A,
  the sum would exceed (C+1)·C|H|/(C+1) = C|H|.
- (c) Σ_P m(P) = |H||S| and Σ_P m(P)² = Σ_{h,h'} |hS ∩ h'S| = |H| Σ_h |S ∩ hS| = |H|²|S|(1 − η). Hence
  Σ_P m(P)(|H| − m(P)) = η|H|²|S|. For P ∉ A, |H| − m(P) ≥ |H|/(C+1), so Σ_{P∉A} m(P) ≤ (C+1)η|H||S|. A line ℓ
  missing A has Σ_{P∈ℓ\A} m(P) ≥ |H| by (b). Each point lies on n + 1 lines, so
  #missed · |H| ≤ (n+1)(C+1)η|H||S|. Finally |S|(n+1) = Σ_ℓ |S ∩ ℓ| ≤ C(n²+n+1).
- (d) Σ_{P∈S}(|H| − m(P)) = η|H||S|, and each P ∈ S \ A contributes ≥ |H|/(C+1). Also
  Σ_{P∉S} m(P) = |H||S| − Σ_{P∈S} m(P) = η|H||S|, and each P ∈ A \ S contributes > C|H|/(C+1). ∎

Lemma R uses no field structure: it holds in every plane and for every group, at q = 27 included. It is
majority-type averaging; the point is that (b) keeps the cap **exactly** C, so the rounded set has loads in [0, C]
with few zeros.

*Check* (`scripts/rounding_test.py`, `out/rounding_test.txt`).
- Setup: S = an H-invariant (1..6)-set W, plus 3–12 random points, minus 0–4 points of W, kept inside the
  (1..C)-range, C = 7, 8. Primes p = 31 (H_{1,4}) and p = 37 (H_{1,5}). Defect η = 0.03–0.15.
- In all 5 runs, A is H-invariant with max load 6 ≤ C, and A misses 0 or 1 line, against bounds 1700–10900.
- |S \ A| and |A \ S| are well inside the bounds of (d). At p = 31 the rounding returns exactly W.

### 5.2 Lemma R2 (robust Corollary C)

**Lemma R2.** Fix C ≥ 4, j = j0(C) and ε > 0. There are ξ = ξ(C) > 0 and p1(C, ε) such that the following holds for
every prime p ≥ p1 and every H conjugate to H_{s,t}^{(e)} with t ≥ j and t^j e^{j−1} ≤ p^{1/2−ε}: no H-invariant point
set A has all line loads ≤ C and misses at most ξN lines.

*Proof.* Choose coordinates in which H is diagonal.
1. **Sides.** A non-vertex H-orbit on a side has ≥ (p−1)/(e·max(s, t, t−s)) ≥ (p−1)/(et) > C points for p large.
   The side is a line, so it holds ≤ C points of A. Hence A ∩ sides ⊂ vertices, which lie on no generic line.
2. **Load law.** Generic loads of A therefore come from A_0 = A ∩ torus. Their law ν on {0..C} has
   ν(0) ≤ ξN/(p−1)² ≤ 2ξ for p large. Its mean is μ_0 = M_1(A_0) ∈ [1 − 2ξ, C].
3. **Moments.** Thm B (S1-torus; j ≤ t, μ_0 ≤ C) gives |M_i(A_0) − μ_0^i| ≤ A_i C^i t^i (1 + e^{i−1}) p^{−1/2}
   ≤ A' p^{−ε} for 1 ≤ i ≤ j.
4. **Compactness.** There is ξ(C) > 0 such that no law ν on {0..C} with ν(0) ≤ 2ξ and mean μ satisfies
   |M_i(ν) − μ^i| ≤ 2ξ for i = 1..j. Otherwise take ξ_n → 0 and such laws ν_n. A subsequence converges (finite
   support) to a law ν with ν(0) = 0, mean μ ∈ [1, C] and factorial moments exactly μ^i for i ≤ j0(C). That
   contradicts the definition of j0(C).
5. For p ≥ p1 we have A'p^{−ε} ≤ 2ξ, and steps 2–4 contradict each other. ∎

*Explicit size of ξ* (`scripts/margin_lp.py`, `out/margin_lp.txt`; LP on a μ-grid, illustration only). The least
mass at 0 of a law on {0..C} with exact Poisson factorial moments up to j0 is:

| C | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| ξ\* | 0.375 | 0.196 | 0.094 | 0.033 | 0.086 | 0.049 | 0.018 | 0.0010 | 0.022 |

With (c) of Lemma R, the admissible defect is roughly η < ξ\*/(C(C+1)). That is 0.019 at C = 4, 0.0065 at C = 5 and
6·10⁻⁴ at C = 7.

### 5.3 The conjecture

**Conjecture S2-AI(C)** (C ≥ 4, j = j0(C)). There are ε > 0 and a function η_C(p) → 0 with the following property.
For every large prime p and every (1..C)-set S ⊂ PG(2,p), some H ≤ PGL(3,p) conjugate to an H_{s,t}^{(e)} with

  j0(C) ≤ t ≤ C,  e | p − 1,  t^{j} e^{j−1} ≤ p^{1/2−ε}

satisfies η_H(S) ≤ η_C(p).

In words: a bounded-load blocking set at a prime is, up to o(1) of its incidences with H, symmetric under a tame
split-torus subgroup of width at most C and order at least p^{1−1/(2j−2)+ε}. The width condition t ≤ C keeps the
class out of Prop M(i). The index e may tend to ∞; that is the part beyond AGY.

### 5.4 Theorem CH

**Theorem CH.** S2-AI(C) implies that PG(2,p) has no (1..C)-set for all large primes p. Hence, if S2-AI(C) holds for
every C ≥ 4, then c(PG(2,p)) → ∞ as p → ∞ over primes.

*Proof.*
1. Let S be a (1..C)-set at a large prime p, and take H from S2-AI(C).
2. Lemma R gives an H-invariant set A with all loads ≤ C that misses at most C(C+1)η_C(p)N lines.
3. Since η_C(p) → 0, for p large this is ≤ ξ(C)N, and H satisfies the hypotheses of Lemma R2. Lemma R2 says no such
   A exists, a contradiction.
4. If c(PG(2,p)) ≤ C held for infinitely many primes, each of them would carry a (1..C)-set, against the first part. ∎

The only steps used are Lemma R (elementary averaging) and S1-torus Thm B with the j0 certificate, via compactness.
If the conjecture gives exact invariance (η = 0), step 2 is void and Cor. C of S1-torus is used as stated.

### 5.5 S2-AI is not NO in disguise (Prop L)

- **(L1) Capped invariant sets of linear size exist.** Let t ∈ [j0(C), C] (non-empty by Lemma W). The curve
  y^s = c x^t is H_{s,t}-invariant (so η = 0), has p − 1 points, and every line meets it in ≤ t ≤ C points.
  So the conclusion of S2-AI is compatible with loads ≤ C and |S| ≥ p − 1. In Lemma R2 the lower bound (loads ≥ 1
  off ξN lines) is used essentially, through the certificate on {1..C}. Prop M(i) does not apply.
- **(L2) Union identity.** If A is H-invariant and T is any set, put T' = T \ A. Then

    η_H(T ∪ A) = |T'| η_H(T') / (|T'| + |A|),

  because hA = A gives |S ∩ hS| = |A| + |T' ∩ hT'|. An invariant piece with loads ≤ k has |A| ≤ kN/(p+1). To push the
  defect of T ∪ A below η_C(p) from a non-symmetric T, one needs k ≳ η_H(T')/η_C(p) → ∞. So union with
  bounded-cap pieces never produces the conclusion. Prop M(ii) does not apply.
- **(L3) Testable shape.** The conclusion is a property of each set, which can be measured on witnesses. It is not a
  counting statement equivalent to emptiness.

**Lemma W (window non-empty).** j0(C) ≤ C for every even C ≥ 4, and for every odd C with 5 ≤ C ≤ 41.
- *Proof for even C.* F(x) = −Π_{r=1}^{C}(x − r) vanishes on {1..C}. Since deg F = C, E[F(X)] is a linear
  combination of factorial moments of order ≤ C. Under Poisson(μ) it equals
  −e^{−μ}[(−1)^C C! + Σ_{k≥C+1} μ^k/k! Π_r (k − r)] < 0 for even C and every μ > 0. A law on {1..C} with the same
  factorial moments would give E[F] = 0. ∎
- *Odd C* (`scripts/window_nonempty.py`, `out/window_nonempty.txt`, 60 digits). The same ±F certificate works except
  at the unique root μ\* of the increasing tail (Σ_{k>C} … = C!). At μ\*, a law on {1..C} with factorial moments
  μ\*^i (i ≤ C−1) must equal the Lagrange weights w_x(μ\*) = E_{Poisson}[ℓ_x(X)]. The computation gives
  min_x w_x(μ\*) < 0 for every odd C ≤ 41. Examples: −1.26 at C = 5, −15.2 at C = 11, −1.8·10⁶ at C = 41.
  Computed, not a symbolic proof for all odd C.

Lemma W is needed only for (L1), not for the chain.

## 6. The existential version V5 (symmetrisation inequality)

**V5(C, F).** For p large: if PG(2,p) has a (1..C)-set, then it has a (1..F(C))-set invariant under some
H_{s,t}^{(e)} with j0(F(C)) ≤ t ≤ F(C) and t^{j0}e^{j0−1} ≤ p^{1/2−ε}.

- **Chain (solid, trivial).** Cor. C of S1-torus holds for every C' as soon as j0(C') exists: its proof uses only
  the existence of j0 and compactness, and j0(C') ≤ C' + 1 always. So no such invariant set exists for p large, and
  V5(C, F) ⇒ NO_C.
- **Test at small primes** (`out/torus_window_primes.txt`, S1-torus §7.2):
  - With F(C) = C: at p = 31, 37, 41, 43, 61, 101 no window group (t ∈ {4,5}, e ≤ 3) carries an invariant (1..4)- or
    (1..5)-set (74/74 INFEASIBLE, uncertified). c(p) = 5 at p = 31..43, so V5 fails there with F(C) = C (finite p, so
    no contradiction with the asymptotic statement).
  - S1-torus finds invariant (1..6)-sets with t = 4 (p = 31), t = 6 (p = 41), t = 5 (p = 43). That is consistent with
    F(C) = C + 1 on this range.
- **Reading.** V5 says that symmetric sets of the window type are within a bounded loss of the best sets. By Thm B
  such sets are Poisson-like, so V5 is a "random-model optimality" principle. Its asymptotic content is a quantitative
  NO, not a structure theorem. It is not killed by U, Z or M. Heuristic support: BARRIERS row 27 (symmetric
  first-moment models keep the c ≈ 1.05 ln p law). It is not proposed as the main conjecture because nothing in it
  explains why a bounded cap would force anything.

## 7. Checks (a), (b), (c) for S2-AI

**(a) q = 3^r: false, and visibly so.**
- Width 4 is wild in characteristic 3. For t = 4 the only coprime s < 4 are s = 1 (t − s = 3) and s = 3 (s = 3).
  The ramification of Z^t + Z^{t−s} = κρ above ρ = 0 is then wild: Z^3(1 + Z) for s = 1, Z(1 + Z^3) = Z(1 + Z)^3
  for s = 3. So the window of S2-AI(4) contains no tame group in characteristic 3, and S2-AI(4) read in PG(2,3^r)
  says "no (1..4)-set". That is false: c(PG(2,3^r)) = 4.
- **Data** (`scripts/torus_window.py`, `out/torus_window_char3.txt`, CP-SAT, INFEASIBLE uncertified):
  - At q = 81, 243, 729 the only torus group tested that carries an invariant (1..4)-set is H_{1,3}: width 3 = char,
    sets of size 2q + 1 or 2q, generic loads {1, 4}, moments (2.0, 4.0, 8.0, 8.0) against Poisson (2, 4, 8, 16).
  - H_{1,4}, H_{3,4}, H_{1,5}, H_{2,5}, H_{2,7}, H_{1,8} (e ≤ 2) carry none.
  - At q = 27, the groups with tame representations (1,5) and (1,8) do carry 54-point (1..4)-sets, with the same
    histogram {1: 18, 4: 8} and moments (1.92, 3.69, 7.39, 7.39). This is a small-q coincidence: Thm B's error
    t^j/√27 exceeds 1. These groups are outside the C = 4 window (t ≥ 5 > C) and vanish from q = 81 on.
  - At q = 9 width-4 groups carry (1..4)-sets of size 28 with loads 1 and 4 (the size of a unital; q = 9 is far
    below any asymptotics).
- So the char-3 YES sets carry only wild structure (y = x³, width = characteristic), and S2-AI must fail there. At a
  prime p every width t < p is tame, so the conjecture uses primality exactly through "only tame torus structure is
  available". This is the form the "only linear additive maps" input takes here. On the S1 side: Lemma R holds at
  q = 27; Lemma R2 fails for the wild H_{1,3} (moments (2,4,8,8), S1-torus §6). For tame widths over F_{3^r} the proof
  of Thm B is expected to transfer; this was not checked line by line.
- **Failing step at q = 27:** the conjecture S2-AI. Its class has no tame member of width 4, and the 54-point cap-4
  sets are not symmetric under any width-4 torus group (no width-4 invariant (1..4)-set exists at q = 27, 81, 243).
  This agrees with BARRIERS row 52: prime sensitivity must sit in the structure step.

**(b) Not literally NO:** Prop L (§5.5). The general caveat of Prop M also applies: once the chain is proved,
S2-AI(C) and NO_C are equivalent, as for any reduction.

**(c) BARRIERS rows.**
- Row 79 (W33 S\*): S\* asks for almost all of S on boundedly many bounded-degree curves, which is the AGY class plus
  vacuity. S2-AI asks for o(1)-almost invariance with e → ∞, i.e. unboundedly many curves, and its S1 is proved.
  Not refuted. It is also an inverse step with no mechanism, the same status as S\*.
- Row 147 (W49 union–averaging): avoided by η_C(p) → 0 (L2); every fixed-tolerance version is caught (Prop M(ii)).
- Row 60 (W30 dichotomy) and row 65 (W31 ultra-approx): S2-AI is exactly the missing "bounded-C inverse theorem /
  approximate stabiliser". Row 65 shows that overlap moments up to order 4 supply no approximate-group input. Not a
  refutation, but no mechanism.
- Rows 27, 32, 158: witnesses at C ≈ ln p have bounded-order stabilisers, and trivial-stabiliser witnesses exist at
  p = 59..139. That is not a refutation (S2-AI is about fixed C, p → ∞), but it is evidence against any finite-p
  analogue. S1-torus §8 reached the same judgement for δp-closeness.
- Rows 45, 50, 38: the Singer version V6 is conditional on Conjecture J. That is why K_Sing is left out of S2-AI.
- Rows 15, 76 (Tarski–Seidenberg): the chain uses Weil (Thm B), not a polynomial-in-q certificate. Not affected.
- Row 52: consistent (structure step false in char 3, see (a)).

## 8. What exactly must be proved

1. **S2-AI(C) for every C ≥ 4.** Open; the whole difficulty. A proof would have to produce o(1)-almost symmetry under a
   tame torus subgroup of index ≤ p^γ from bounded loads alone. No mechanism is known (W30, W31). At primes where
   (1..C)-sets exist (small p, C ≈ ln p) they are far from such symmetry (rows 32, 158).
2. Thm B of S1-torus (solid there, with A_j depending on j only).
3. The j0(C) certificate: exists for all C (trivially j0 ≤ C + 1, enough for the chain); j0 ≤ C (Lemma W) only for
   non-literality.
4. Lemma R, Lemma R2: proved here.
5. For a Singer component: a robust Singer S1 in the window d ≍ p, i.e. Conjecture J (W28 Prop S); open.

Nothing else is needed: Theorem CH is complete.

## 9. Novelty

- Not found in the repo / literature read:
  - Lemma R: the exact-cap majority rounding with the missed-line bound C(C+1)ηN.
  - Lemma R2: the robust Cor. C, by compactness.
  - Theorem CH.
  - Lemma Z and Cor. Z1/Z2: one-line consequences of Thm B.
  - The even-C proof and odd-C computation of Lemma W.
  - The union identity (L2).
  - The characteristic-3 width-4 wildness remark, and the q = 81..729 data.
- Repeat in substance: Prop U (W49 Thm 1, with W in place of a cubic).
- Known: the ingredients (averaging, Weil via Thm B, compactness, Lagrange interpolation).
- Citation: AGY, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217. Beyond AGY only where e → ∞ (§1).

## Files

- `scripts/ff.py`: GF(p^r) arithmetic. `scripts/torus_orbits.py`: orbits of H_{s,t}^{(e)}, line representatives,
  width and tame representations.
- `scripts/torus_window.py`: CP-SAT existence of invariant (1..C)-sets and their moments.
  `out/torus_window_char3.txt` (q = 9, 27, 81, 243, 729), `out/torus_window_primes.txt` (p = 31..101).
- `scripts/rounding_test.py`: Lemma R check, `out/rounding_test.txt`.
- `scripts/margin_lp.py`: ξ\*(C), `out/margin_lp.txt`.
- `scripts/window_nonempty.py`: Lemma W for odd C, `out/window_nonempty.txt`.
- `scripts/lemmaZ_maxsize.py`: largest invariant set with loads ≤ 3, `out/lemmaZ_maxsize.txt`. Illustration only.
  - For t = 4, 5 > 3 the optimum is often 0 torus points: a single 1/e-orbit already has a 4-rich line.
  - It is 0.5–1.4(p − 1) for some (t, e) up to p = 211; the p^{−1/8} decay of Lemma Z is invisible at p ≤ 421.
  - For t = 3 one whole curve (p − 1 points) is optimal.

## TRIED_LOG entry draft

```
### W59-S2-conjecture — Strategy 2: structure conjecture with conclusion in K, and the chain to NO
- **Wave / dir:** wave 59, notes/research/2026-12-13_wave59_s2_conjecture_chain
- **Direction:** NO (Strategy 2: conjecture + Strategy 1 => c(PG(2,p)) -> infinity)
- **Method & exact parameters:** triage of candidate conjectures (density increment, correlation, H-energy,
  fixed-eta and o(1)-almost invariance, existential symmetrisation) for K = split-torus subgroups H_{s,t}^{(e)}
  (wide t > C, window j0(C) <= t <= C with e <= p^gamma) and Singer subgroups; union into K (Prop U), Lemma Z
  (M_{a+1} = 0 + S1-torus Thm B), exact-cap majority rounding (Lemma R), robust Cor. C by compactness (Lemma R2);
  checks: CP-SAT invariant (1..4)/(1..5)-sets for t in 4..8 at q = 9, 27, 81, 243, 729 and p = 31..101 (e <= 3),
  rounding test p = 31, 37, LP margins xi*(C) C = 4..12, 60-digit Lagrange test of j0(C) <= C for odd C <= 41.
  AGY arXiv:2510.15332 Thms 1.2, 1.3, 3.1 re-read (novelty_log.md).
- **Outcome:** Solid: Theorem CH (S2-AI(C) => no (1..C)-set for p large; all C => c -> infinity), where S2-AI(C) =
  every (1..C)-set has average defect o(1) under some H_{s,t}^{(e)} with j0(C) <= t <= C, t^{j0} e^{j0-1} <=
  p^{1/2-eps}. Lemma R (A = {m_S > C|H|/(C+1)}: invariant, loads <= C, <= C(C+1) eta N missed lines). Lemma R2.
  Prop U kills every increment/correlation version (S1 for it => NO_{C-k}); Cor. Z1 makes energy/almost-invariance
  under width t > 2C/delta incompatible with capped sets of linear size (NO in disguise); fixed-eta versions are
  union-reachable. Cor. Z2: invariant cap >= min(t, c log p/log(te log p)) (Thm D had (t-2)/e^2). Lemma W: j0(C)
  <= C (even C proved, odd C <= 41 computed). q = 3^r: width-4 torus groups are wild in char 3; only H_{1,3} carries
  invariant (1..4)-sets at q = 81, 243, 729 (computed), so S2-AI fails there. p = 31..101: 74/74 window instances
  INFEASIBLE (uncertified).
- **Why it stopped:** the chain is complete; the conjecture S2-AI has no mechanism, is false in char 3 by design,
  and finite-p witnesses (bounded or trivial stabilisers) are far from almost-symmetry. Singer version needs
  Conjecture J.
- **Untried variants:** existential version V5 with F(C) = C + 1 tested at more primes (c_K(p) vs c(p)); a
  Singer analogue of Lemma R2 under (M3)/(M4) of W28; checking Thm B over F_{3^r} for tame widths line by line.
```
