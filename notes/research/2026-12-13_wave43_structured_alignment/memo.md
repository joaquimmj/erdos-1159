# Wave 43: can symmetry supply the alignment that Theorem A2* needs? (W43-structured-alignment)

Status: research memo, reviewed (review.md); barrier (SOLID for Lemma 0, S1, S2 and Theorem SA in the *forced* sense, after proof fixes; DATA for the families), NO-GO as a route: symmetry forces alignment on at most (p−1)/2 directions; data-specific whole-orbit alignment beyond that appears only in degenerate sets (d0 ≥ p−2); 0 A2* violations.

Review corrections applied (review.md edits 1–6): "at most (p−1)/2 aligned directions" restated as "symmetry *forces* alignment on at most (p−1)/2 directions" (one coincidence aligns a whole orbit, up to p−1 directions, seen only in degenerate sets); s2b does not cover singer:* or kr:r with r ∉ {2,3,4}; Theorem SA proof fixed (S ⊂ a, transvection top-form argument, |R̄| ≤ 2); corollary table restricted to the Blokhuis-feasible e (max biting d0 = 0 / 2 / 3 at p = 29 / 61 / 101); Lemma 0 multiplicity at ℓ* is 0; 0.30p → 0.29p.

Input: `2026-12-12_wave40_defect_ilp/` (memo.md: Theorem A2*, Props U, E, C3; s3_align.py), W37-recombine (Theorem
A2), BARRIERS_INDEX.md (read in full), TRIED_LOG.md searched for: A2, A2*, Lemma T, alignment, defect, cofactor,
Singer, PSL(2,7) / klein, conic stabiliser / csd / cnd, kr / K_r, Theorem K / K*, torus, Theorem T, lsinv,
invariant, Dickson. The lsinv / sweep existence searches are not repeated. This memo measures alignment.

Lens. Look for structured (group-invariant) (1..4)-configurations at p = 29..101 whose defects are aligned on more
than 5p/9 + O(d0) directions of one line at small d0 (< 0.3p). Such a family would be killed by A2*, giving a
family-level NO theorem. Report the maximum alignment per family against the null model.

Labels: **SOLID** (proof given here, or exact computation), **DATA** (finite computation), **HEURISTIC**.
Scripts in `scripts/`, outputs in `data/`. Total compute about 11 CPU-minutes, one core, nice 19.

Notation (W40). p prime, S a (1..C)-set, k = C−1, ℓ a line with V ∈ S∩ℓ, A = S∖ℓ, |A| = p+e. R_m is a point of
ℓ∖S (direction m), n_m(c) the load of y = mx+c, ε = (n−1) mod k, E_m = ∏(X−c)^ε of degree d_m, and D_m the
defect divisor Σ_c ε_m(c)·[y = mx+c]. M' is *aligned at degree d0* if d_m = d0 on M' and there is a Φ, monic of
degree d0 in X and of total degree d0, with Φ(X,m) = E_m on M'. A2*: |M'| ≤ h(p+e−h)/(e−ρ̄), h = (e+(k−1)d0)/k
(cofactor-free). At the C = 4 centre the bound is ≈ 5p/9 + (0.9..1.2)·d0.

---

## 0. Summary

| # | Item | Statement | Label |
|---|---|---|---|
| 1 | Lemma 0 (dual form) | M' is aligned at degree d0 ⟺ there is a dual curve Γ of degree d0, not through the dual point ℓ*, with Γ ∩ pencil(R_m) = D_m for all m ∈ M' | SOLID |
| 2 | Prop S1 (transport, uniqueness) | collineations fixing S and ℓ carry aligned sets to aligned sets. If \|M'\| ≥ d0+1, Γ is unique, so an aligned orbit of G = Stab(S) ∩ Stab(ℓ) has a G-invariant Γ | SOLID |
| 3 | Prop S2 (invariant criterion) | if G fixes an affine point O (linear action on covectors α), an orbit O_dir with \|O_dir\| > d0+1 is aligned ⟺ the non-zero defect intercepts κ_i at one direction α0 satisfy ∏(1 − v/κ_i) = Σ_t F_t(α0) v^t with F_t G-invariant binary forms of degree t | SOLID |
| 4 | Theorem SA (symmetry ceiling) | S a (1..4)-set, p ≥ 29. An orbit on which alignment is forced by symmetry alone, for every admissible defect datum, has at most max((p−1)/2, 16) directions. This bounds *forced* alignment only: by Prop S1(c) one coincidence at one direction aligns a whole orbit (size up to p−1); this occurs in s2b (kr:4, Hesse) and, in the reviewer's diagonal-cyclic check, only in degenerate sets with d0 ≥ p−2. For p ≥ 37, equality (p−1)/2 only for the split conic torus {diag(a, ±a^{-1})}·μ_s and its dihedral extensions, with ℓ the secant through the two torus-fixed conic points. J3 unipotents never force alignment at d0 ≥ 1 | SOLID (case analysis §3, after the review's proof fixes) + DATA (s2b, which skips singer:* and kr:r for r ∉ {2,3,4}) |
| 5 | Corollary | (p−1)/2 < \|A\|/4 ≈ p/2 + ¼ (Prop U) < 5p/9 (A2*) at the C = 4 centre. So **no symmetry-forced alignment can trigger A2* or any Lemma-T count at the centre**. Below the centre, (p−1)/2 aligned directions trigger A2* only for d0 ≤ d*(p,e); restricted to the Blokhuis-feasible e, d* = 0 / 2 / 3 at p = 29 / 61 / 101 (ρ̄ = 0), and only for e ≤ 0.73p | SOLID (arithmetic; table corrected per review) |
| 6 | s1: line stabilisers | over all sweep/lsinv groups and the conic stabilisers at the 17 primes 29..101: the largest G_ℓ-orbit on a line (with an orbit ≤ 4 for V) is p−1 for kr / csd / split torus, 12 for Hesse, 10 for A5, 8 for cnd, 7 for Klein, 6 for S4, 3 for Singer:d:1 and A4 | DATA |
| 7 | s2b: forced alignment | transport of random admissible defect data (d0 ≤ 10): always aligned on (p−1)/2 directions exactly for kr:2 = split conic torus, csd:(p−1), csd:((p−1)/2) [dihedral]; (p−1)/3 for kr:3 and (p−1)/4 for kr:4 when the scalar part has order 3 or 4; for all other groups at most 8 directions are always aligned (cnd:8: 8; cnd:6, Hesse, torus:3: 6), and only special data align more (Hesse 12, A5 10, Klein 6, S4 6) | DATA |
| 8 | s3: full split torus family (unions of ≤ 4 hyperbolas xz = c) | exhaustive: a clean direction class exists only at p = 29, 31 (3 configurations each, e = 55 / 60, d0 = 16 / 24, A2* not admissible since h > p−2); none at 37 ≤ p ≤ 101; none for p > 2700 (Weil) | DATA + SOLID mod Weil |
| 9 | s3b: dihedral half-torus family (csd:(p−1)/2) | exhaustive over unions of ≤ 3 orbits (all p) and ≤ 4 orbits (p ≤ 47): clean aligned orbits of size (p−1)/2 exist for p ≤ 47 (3070–4878 distinct sets per prime), always with d0 ≥ 0.29p; best \|M'\|/A2* = 0.53, 0.56, 0.57, 0.53, 0.53, 0.50 (p = 29..47), i.e. A2* would need 0.86p–0.98p aligned directions; none with e < 0.75p for p ≥ 43; none at all among ≤ 3-orbit unions for p ≥ 53; 0 contradictions to A2* (consistency check) | DATA |
| 10 | s4/s4b: repo witnesses | Singer (p = 29, 31), G48 (41), Klein (43), A5 (59) and sweep cap-7 sets (71, 83, 101): at C = 5 the max aligned M' is 3–5 vs null 3–4, \|M'\|/A2* ≤ 0.13, min d_m/p = 0.20–0.51; at C = 7, d_m ≥ 1.15p everywhere, so A2 is not admissible; cofactor (u ≤ 1) targets exist on 2 of 60 lines and give 1 / 1 | DATA |
| 11 | s6: q = 9, 27 control | char-3 sets: 8 aligned (q = 9) and 24 aligned (q = 27) vs null 4. Compare (q−1)/2 = 4 and 13: the char-3 alignment exceeds the symmetry ceiling and comes from Prop C3, not from symmetry | DATA |

**Outcome.** Symmetry forces alignment, but never on more than half a line. (Data-specific alignment of a whole
orbit, up to p−1 directions, is possible by one coincidence at one direction, Prop S1(c); it occurs in s2b (kr:4,
Hesse) and, in the reviewer's diagonal-cyclic check at p = 29..47, only in degenerate sets with d0 ≥ p−2, where A2*
is vacuous.) The families that reach half a line by forced alignment
(split conic torus and its dihedral relatives) have defect degree d0 ≥ 0.29p on every clean orbit found. There A2*
needs 0.86p–0.98p directions. Where A2* could bite (d0 ≈ 0, e < 0.73p), the same families have no clean orbit at
all (p ≥ 43, exhaustive). The generic structured groups (Singer, Klein, A5, S4, Hesse) have line stabilisers of
order ≤ 24, and alignment there is at the null level. No family-level NO theorem results. The factor between what
symmetry forces ((p−1)/2) and what A2* needs (> 5p/9 + O(d0)) is structural (Theorem SA). Char-3 sets cross it only
through the congruence n−1 ≡ ε.

---

## 1. Dual form of alignment, transport (Lemma 0, Prop S1)

**Lemma 0 (SOLID).** Write the line m x − y + c z = 0 as the dual point [m : −1 : c] and use the affine dual chart
(X, Y) = (c, m). The chart's line at infinity is the dual line V* (the pencil of V), and ℓ* = [0:0:1] lies on it in
the X-direction. A polynomial Φ of total degree d0, homogenised, has value at ℓ* equal to its X^{d0}-coefficient, so
"monic of degree d0 in X" ⟺ ℓ* ∉ Γ_Φ. The pencil of R_m is the dual line Y = m, which passes through ℓ*.
Hence Γ_Φ ∩ pencil(R_m) = (roots of Φ(X,m)), the intersection multiplicity at ℓ* being 0, and alignment of M' ⟺ Γ_Φ ∩ pencil(R_m) = D_m
for every m ∈ M'. Conversely, every dual curve of degree d0 that misses ℓ* gives such a Φ. ∎

**Prop S1 (SOLID).** (a) If g ∈ PGL(3,p) fixes ℓ and S, then g permutes the points of ℓ∖S and the clean
directions, maps pencils to pencils with loads preserved (so D_{gm} = g·D_m), and maps an aligning curve Γ of M' to
an aligning curve gΓ of gM' (degree is preserved and gℓ* = ℓ*).
(b) If M' is aligned and |M'| ≥ d0+1, then Φ is unique. Each coefficient of Φ − Φ' has degree ≤ d0 in Y and
vanishes on M'.
(c) Hence, for G ≤ Stab(S) ∩ Stab(ℓ) and a G-orbit O_dir with |O_dir| ≥ d0+1: O_dir is aligned ⟺ there is a
G-invariant dual curve of degree d0 missing ℓ* that cuts D_{m0} on pencil(R_{m0}) for one m0 ∈ O_dir. Alignment of
an orbit is all-or-nothing, and it depends only on the datum at one direction. ∎

## 2. Linear stabilisers: the invariant criterion (Prop S2)

**Prop S2 (SOLID).** Let G fix ℓ and an affine point O (origin). G acts linearly on covectors: the line
⟨α,u⟩ = γ is sent to ⟨αg^{-1},u⟩ = γ. Let O_dir be a G-orbit of directions, m0 ∈ O_dir with covector α0, and
D_{m0} = a·[⟨α0,u⟩ = 0] + Σ_i [⟨α0,u⟩ = κ_i] (κ_i ≠ 0, with multiplicity), d0 = a + #κ < |O_dir| − 1. Then
O_dir is aligned ⟺ there are G-invariant binary forms F_t of degree t (F_0 = 1) with
∏_i (1 − v/κ_i) = Σ_t F_t(α0) v^t.

*Proof.* In coordinates (α, γ), a dual curve of degree d0 missing ℓ* = (0, 1) is F = Σ_{t ≤ d0} γ^{d0−t} F_t(α)
with F_0 = 1. By S1(c) it may be taken G-invariant. Comparing the γ^{d0} coefficients gives F∘g = F, so each F_t is
G-invariant. On the pencil {(τα0, γ)}, F = Σ_t F_t(α0) τ^t γ^{d0−t}. Its roots other than γ = 0 are at v := τ/γ =
1/κ (the line ⟨α0,u⟩ = κ), and γ = 0 has multiplicity d0 − deg_v. So F cuts D_{m0} iff the displayed identity holds
(a is then forced). ∎

*Consequences.* Let Λ ⊂ F_p^* be the group of multipliers by which Stab_G(m0) acts on the intercepts of pencil(R_{m0}).
It contains the scalar part μ_s of G, and s' := |Λ| divides p−1. Admissible data (Stab_G(m0)-invariant D_{m0})
have only exponents t ≡ 0 mod s'. **Alignment is forced for every admissible datum** ⟺ some G-invariant form of
degree s' does not vanish at α0. (⇐: take F_{s'j} = b_j F^j / F(α0)^j. ⇒: the datum Λ·κ gives
∏(1 − v/κ_i) = 1 − κ^{−s'} v^{s'}.) For random admissible data the probability of alignment is ≈ p^{−r}, where r is
the number of exponents t ≤ d0 with t ≡ 0 mod s' that have no invariant non-vanishing at α0 (HEURISTIC).

Example (SOLID): G ⊇ T = {diag(a, a^{-1})} (the split torus of the conic stabiliser, kr:2 in lsinv), with ℓ the
secant line. α1α2 is invariant and s = 2, so every T-orbit of directions (a square class, (p−1)/2 directions) is
aligned for every defect datum. In this case the d0 = 2 reading of Prop E is: "the defect lines are the tangents of
one hyperbola xz = c". Through a direction of the other square class the tangents to the same hyperbola are not
rational. So the two classes are never aligned together unless all defects lie on the line through O.

## 3. Theorem SA — the symmetry ceiling

Definition. Let G ≤ Stab(S) ∩ Stab(ℓ). A G-orbit O_dir of directions is *symmetry-aligned* if, for every
d0 ∈ [1, |O_dir| − 2] and every admissible datum of degree d0 at m0, the transported data are aligned on O_dir.
The actual D_{m0} of S is one admissible datum. Symmetry-aligned means alignment holds by symmetry alone, whatever
the loads are.

**Theorem SA.** Let p ≥ 29 be prime, S a (1..4)-set of PG(2,p), ℓ a line, G ≤ Stab(S) ∩ Stab(ℓ). Every
symmetry-aligned orbit has at most max((p−1)/2, 16) directions. For p ≥ 37, an orbit of size (p−1)/2 occurs only
when the linear part of G lies in the stabiliser of a split quadratic form α1α2 (scalar part μ_2), or of (α1α2)²
(scalar part μ_4, p ≡ 1 mod 4). Such an orbit is a square class of directions.

*Proof.* We use that S is a (1..4)-set: every line has ≤ 4 < p points of S.
(i) *Elations.* An elation with centre P and axis a has orbits of size p on every line through P other than a.
Since lines carry ≤ 4 < p points of S, this forces S ⊂ a (P ∈ a) (review correction; the earlier text had
"a ∪ {P}"). Then S is contained in a line, which is impossible for a (1..4)-set (|S∩a| ≤ 4 < p+1 cannot block
every line). So G has no elations.
(ii) *J3 unipotents.* Let u ∈ G have order p with one Jordan block. Then u fixes exactly one line, so it fixes ℓ
and a point P ∈ ℓ, and permutes ℓ∖{P} in one orbit of size p. Normal form u: (x,y) ↦ (x+1, y+2x+1). It acts on the
dual chart by (m,c) ↦ (m+2, c−m−1), with invariant w = c + m²/4. Since p > d0+1, S1(b) forces Γ to be u-invariant.
(Proof as corrected by the review.) The top-degree form H of Φ (total degree d0) must be invariant under the
linear part of the action, the transvection (m,c) ↦ (m, c−m). With deg H = d0 < p this forces H ∈ F_p[m]. But H
contains c^{d0} with coefficient 1 (Φ is monic of degree d0 in X = c), which is impossible unless d0 = 0. So
nothing is symmetry-aligned at d0 ≥ 1. (The original assertion "in degrees < p the invariants are the polynomials
in w" was unproved; the reviewer checked numerically that the invariant space of total degree ≤ d has dimension
⌊d/2⌋+1 for p = 5, 7, 11 and all d < p.)
(iii) *p′ case.* If p ∤ |G|, G fixes an affine point O (coprime action on the translation module), so G = L ⊂
GL(2,p). Its image L̄ ⊂ PGL(2,p) has an orbit of size ≤ 4 on ℓ (the set S∩ℓ ∋ V). The scalar part is μ_s with
s ≤ 4, because a point P ≠ O of S has s images on the line OP. A homology diag(1,b) (or diag(b,1)) with centre on
ℓ has orbits of size ord(b) on the lines through its centre. Those lines carry points of S (S is blocking and not
contained in a line), so ord(b) ≤ 4.
(iv) *Dickson.* The p′-subgroups of PGL(2,p) are: split and non-split cyclic, split and non-split dihedral, A4, S4,
A5. Orbits of size ≤ 4 exclude S4 (minimal orbit 6), A5 (12), non-split cyclic of order > 4 (semiregular), and
non-split dihedral D_{2n} with n > 4 (minimal orbit n). What remains: A4 (orbits ≤ 12), non-split groups with
orbits ≤ 8, and split cyclic / dihedral groups with torus part T (diagonal in a basis of the two fixed points).
(v) *Torus case.* Let R̄ ⊂ F_p^* be the ratio image a/b of T, and take m0 with |O_dir| > 16. Forced alignment
needs an L-invariant form F of degree s' with F(α0) ≠ 0. F is T-invariant, so it is a sum of T-invariant monomials
α1^iα2^j, i+j = s'. Here α0 has both coordinates non-zero, because m0 is not a fixed point.
 - j = 0 (or i = 0) for all monomials of F: then a^{s'} = 1 on T, and the kernel of T → a is T ∩ {a = 1}
   (homologies) of order ≤ 4. So |T| ≤ 4s', |R̄| = |T|/s ≤ 8, and |O_dir| ≤ 2|R̄| ≤ 16.
 - some monomial with i, j ≥ 1: on T, b^{s'} r^i = 1 with r = a/b, so r^i ∈ (F_p^*)^{s'} and
   R̄ ⊂ (F_p^*)^{s'/gcd(s',i)}. Since s' | p−1 and 1 ≤ i < s', the index is ≥ 2, so |R̄| ≤ (p−1)/2. If Stab_L(m0)
   contains a reflection, O_dir = R̄·m0 and we are done. Otherwise O_dir = R̄m0 ∪ ρR̄m0 for a reflection ρ, and
   s' = s. Two cases:
     * i ≠ j: the swapped monomial must also be T-invariant, so r^{i−j} = 1 and |R̄| ≤ 2 (|i−j| ≤ 2; review).
       The reflection-in-stabiliser case with s' = 2s is only sketched, but the bound |R̄| ≤ (p−1)/2 does not
       depend on it.
     * i = j = s/2: F ∝ (α1α2)^{s/2}. ρ = antidiag(x,y) preserves it iff (xy)^{s/2} = 1, and maps the ratio class
       of μ to that of μ^{-1}xy. For s = 2, xy = 1. For s = 4, p ≡ 1 mod 4 (μ_4 ⊂ F_p), so −1 is a square. In both
       cases ρ preserves the square class, and |O_dir| ≤ (p−1)/2.
 Equality needs R̄ = (F_p^*)² and i = j, which is the split conic torus case. ∎

The proof is a case analysis written out here once. The cases are also checked numerically (s2b) on 17 primes, but
s2b skips every singer:* group and every kr:r with r ∉ {2,3,4}, so the check covers only part of the s1 group list.
Among the groups checked, the largest always-aligned orbit is exactly (p−1)/2, attained only by kr:2 / csd(p−1) /
csd((p−1)/2) / the split torus. Next come kr:3 at (p−1)/3 (s = 3, invariant α1²α2) and kr:4 at (p−1)/4.

**Corollary (SOLID arithmetic).** At the C = 4 window centre (e ≈ p+1): (p−1)/2 < |A|/4 = (2p+1)/4 (Prop U,
universal ceiling for any Lemma-T/Bezout count on one line) < 5p/9 (A2*). So symmetry-forced alignment can never
trigger these counts at the centre. With |M'| = (p−1)/2 exactly, A2* is violated only on this set of (e, d0)
(s3, using ρ̄ ∈ [0, d0/2]):

| p | e with A2* < (p−1)/2 at d0 = 0 | largest d0 that bites at Blokhuis-feasible e (ρ̄ = 0 / ρ̄ = d0/2) |
|---|---|---|
| 29 | 1..19 | 0 / 0 |
| 61 | 1..43 | 2 / 1 |
| 101 | 1..73 | 3 / 2 |

The lower end of the window is e ≥ ⌊3(p+1)/2⌋ − 4 − p = 12, 28, 48 for p = 29, 61, 101 (Blokhuis:
|S| ≥ 3(p+1)/2). Review correction: the earlier table (d0 ≤ 1 at p = 29, ≤ 4 at p = 101) used maxima attained
at e below this floor. The corrected column is restricted to feasible e; the ρ̄ = 0 values were computed by the
reviewer and are not stored in data/ (data/s3_split_torus.json stores only ρ̄ = d0/2). The error was conservative
(it overstated A2*'s reach), so the conclusion is unchanged. So A2* applied to a symmetry-aligned
half line needs nearly exact-cube directions (d0 ≤ 0.03p) in the lower half of the window.

## 4. The families that reach half a line

### 4.1 Full split conic torus T (s3)

T-orbits in the chart (x, z) with ℓ the secant: O, the two axes minus O (size p−1, excluded since a line would carry
p−1 points), and the hyperbolas H_c: xz = c. So S = [O] ∪ ⋃_{c∈R} H_c ∪ (part of {X∞, Z∞}). The lines z = κ carry
|R| + [X∞ ∈ S] points, so |R| ≤ 4. Load of z = μx + κ (μ ≠ 0): Σ_{c∈R} (1 + χ(κ² + 4μc)) + [κ = 0][O ∈ S].
Cleanliness depends only on the square class of μ.

- DATA (exhaustive over R up to scaling, both classes, O in or out): a clean class exists only at p = 29
  (R = {1,9,15}, {1,13,21}, {1,2,18}) and p = 31 (three sets with O ∈ S). There the clean class has 14 / 15
  directions, all aligned (cross-checked with the generic code, s5), d0 = 16 / 24, e = 55 / 60, and h > p−2, so A2
  is not admissible. None at 37 ≤ p ≤ 101. The least number of violating κ grows from 2 (p = 37..53) to 10–16
  (p = 83..101).
- SOLID mod the Weil bound: for |R| = k, the number of κ with all χ(κ² + 4μc_i) equal to a prescribed sign vector is
  ≥ 2^{−k}(p − Σ_{I≠∅}(2|I|−1)√p) − 2k − 1, since each product of |I| distinct factors κ² + a is squarefree of degree 2|I|. Σ = 1, 5, 17, 49 for k = 1..4, and the bound is positive for p > 10, 58, 393, 2681 respectively. The forbidden patterns are all −1 for
  k ≤ 3 and all +1 for k = 4. So no clean class exists for p > 2700. The gap 103 ≤ p ≤ 2700 was not computed.

### 4.2 Dihedral half torus D = csd((p−1)/2) (s3b)

D = ⟨(x,z) ↦ (tx, z/t), t ∈ F_p^{*2}; (x,z) ↦ (z,x)⟩, of order p−1. Point orbits: half hyperbolas (c a square,
size (p−1)/2), full hyperbolas (c a non-square), O. S∩ℓ = {X∞, Z∞} (w = 2). Orbits of directions have size (p−1)/2
or (p−1)/4, and all are symmetry-aligned (s2b).

| p | distinct D-sets with a clean orbit | e range | clean orbits with e < 0.75p | least d0 (d0/p) | best \|M'\| / A2* (A2* needs) |
|---|---|---|---|---|---|
| 29 | 3542 | 14..70 | yes (d0 ≥ 14) | 9 (0.31) | 0.531 (0.91p) |
| 31 | 3070 | 14..60 | yes (d0 ≥ 12) | 12 (0.39) | 0.558 (0.87p) |
| 37 | 4878 | 18..90 | yes (d0 ≥ 18) | 11 (0.297) | 0.565 (0.86p) |
| 41 | 4785 | 20..79 | yes (d0 ≥ 20) | 17 (0.41) | 0.533 (0.94p) |
| 43 | 4326 | 41..84 | none | 18 (0.42) | 0.532 (0.92p) |
| 47 | 4025 | 45..69 | none | 24 (0.51) | 0.499 (0.98p) |
| 53..101 | 0 among unions of ≤ 3 orbits | — | none | — | — |

(≤ 4 orbits enumerated for p ≤ 47, ≤ 3 orbits for p ≥ 53. The latter covers every D-set with |A| < 1.75p, i.e.
the whole region where A2* can bite at |M'| = (p−1)/2, but not the window centre for p ≥ 53.) There are 0 clean
orbits exceeding their A2* bound, which is a consistency check of Theorem A2* on thousands of instances in a
regime (d0 ≈ 0.3–0.7p) not tested in W40. Cross-check (s5, generic pencil code and exact max_fit over all clean
directions of the secant): in every sampled set the clean directions are exactly one orbit of (p−1)/2, all aligned,
and no direction outside the orbit is added.

HEURISTIC reading. A clean direction with d0 ≈ 0 needs almost all loads in {1, 4} (an exact-cube direction). In the
structured families the loads of a clean pencil are spread over 1..4, as in the random families, so d0 = Θ(p).
In random invariant sets of all the s1 groups (s2: 11,604 orbit samples, formal defects) d/p has median 0.99 and
minimum 0.34.

## 5. The other structured families (s1, s4, s4b)

Line stabilisers (s1, DATA, 17 primes): for lines with an orbit ≤ 4 on ℓ, the largest stabiliser orbit is 3 for
Singer:d:1 (the Singer cycle is regular on lines, so only the Frobenius part survives), 3 for tetra, 6 for octa
and torus:3, 7 for Klein (at the three primes ≡ 1 mod 7 the construction covers: 29, 43, 71), 10 for A5, 12 for
Hesse, and 8 for non-split conic stabilisers cnd. kr, csd and the split torus reach p−1, but only half of that can
be aligned by symmetry (Theorem SA). By Prop S1 a non-aligned orbit is aligned only through a coincidence of
probability ≈ p^{−r} (HEURISTIC). So these groups add at most 12 symmetry-aligned directions. The A2* need is
5p/9 + O(d0) ≥ 16.

Repo witnesses at their own cap (s4, DATA; 30 lines per set: 25 random + 5 with the most clean directions; exact
max_fit with a 2·10⁴ base-trial budget; null as W40):

| set | p | C | s | min d_m/p | max aligned, d0 ≤ 0.3p (real / null) | max aligned, any admissible d0 (real / null) | max \|M'\|/A2* |
|---|---|---|---|---|---|---|---|
| Singer-orbit | 29 | 5 | 78 | 0.48 | 0 / 0 | 3 / 3 | 0.10 |
| singer:3:1 | 31 | 5 | 75 | 0.39 | 0 / 0 | 4 / 4 | 0.13 |
| (structure not recorded) | 37 | 5 | 77 | 0.27 | 3 / 3 | 4 / 4 | 0.12 |
| G48 | 41 | 5 | 99 | 0.20 | 1 / 1 | 5 / 3 | 0.13 |
| Klein PSL(2,7) | 43 | 5 | 101 | 0.51 | 0 / 0 | 4 / 3 | 0.09 |
| A5 | 59 | 7 | 195 | 1.53 | — | — (d0 ≥ p: A2 not admissible) | — |
| sweep cap 7 | 71, 83, 101 | 7 | 189, 304, 327 | 1.15–1.72 | — | — | — |

Cofactors (s4b; u ≤ 1, all p² affine P₁, exact on levels ≥ 2): among 12 sampled lines per set at p ≤ 43, only 2
lines (G48) have a direction with d_m = d0 − k ≤ 0.3p − k. Their maximum is 1 / 1 (real / null). The cofactor
variant has nothing to act on in these sets.

## 6. q = 9, 27 control (s6)

W40's exact search, rerun on the char-3 sets (all 91 lines at q = 9, 40 sampled lines at q = 27): the largest
aligned M' is 8 (d0 = 2) on the q = 9 sets (75 (line, d0) pairs where all ≥ 6 directions of that degree are aligned) and 24 (d0 = 5) on the
q = 27 54-set (40 such pairs, one per sampled line). The null model gives 4 throughout. The symmetry ceiling of Theorem SA would be
(q−1)/2 = 4 and 13. Theorem SA is proved here only for prime q; over F_{3^r} the semilinear part and char-3
invariants need a separate check. So the char-3 alignment is of a different kind (Prop C3: n−1 ≡ ε mod 3), and it
exceeds anything a linear p′-symmetry of the prime-field type can force. This is the characteristic filter seen from
the symmetry side: at primes, symmetry-forced alignment is capped at half a line, while in characteristic 3 the congruence gives
whole lines.

## 7. Conclusion

- The lens asked for structured families aligned on > 5p/9 + O(d0) directions at small d0. Theorem SA says that
  symmetry alone forces alignment on at most (p−1)/2 directions (p ≥ 37). Data-specific whole-orbit alignment
  beyond that (up to p−1 directions, by one coincidence) was seen only in degenerate sets with d0 ≥ p−2. This is below Prop U's universal |A|/C at the centre. The families
  attaining it are the split conic torus and its dihedral relatives (csd), which the sweeps already contain
  (kr:2, csd).
- In those families the clean orbits that exist (p ≤ 47) have d0 ≥ 0.29p, where A2* needs 0.86p–0.98p. Where A2*
  could bite (d0 ≲ 0.04p, e < 0.73p), there are no clean orbits at all for p ≥ 43 (exhaustive). So A2* is never
  the deciding argument in any structured family found.
- Generic structured groups (Singer, Klein, A5, Hesse, S4) have line stabilisers with orbits ≤ 12. Their alignment
  is at the null level (≤ 5 vs null ≤ 4 on the witnesses), and at C = 7 their defects have degree > p.
- To go further, A2* needs alignment on more than half a line without symmetry. That is the Prop E / S* structure
  statement of W40 (C-secants on one dual curve of degree ≈ p/3). Nothing here forces it.

ROUTE TO PROOF: no — symmetry forces alignment (for every defect datum) on at most (p−1)/2 directions of a line (Theorem SA), below the 5p/9 + O(d0) that A2* needs and below Prop U's ≈ p/2 at the window centre. Data-specific alignment of a whole orbit (size up to p−1) is possible by one coincidence at one direction (Prop S1(c)); it occurs in s2b (kr:4, Hesse) and, in the reviewer's diagonal-cyclic check, only in degenerate sets with d0 ≥ p−2. The only families reaching (p−1)/2 by forced alignment (split conic torus, csd) have d0 ≥ 0.29p on every clean orbit (A2* then needs ≈ 0.9p), and they have no clean orbit in A2*'s biting range (p ≥ 43). Witness sets align at the null level (≤ 5 vs ≤ 4).

Novelty: Lemma 0, Props S1, S2 and Theorem SA were not found in the repo / literature read. They are routine
consequences of W40's Prop E, Dickson's subgroup list and the invariant theory of diagonal groups. No external
literature search was made beyond these standard facts.

### BARRIERS_INDEX row draft
| Symmetric (group-invariant) configurations as a source of A2*-alignment: transport of aligned sets by Stab(S) ∩ Stab(ℓ), invariant criterion for linear stabilisers, symmetry ceiling (wave 43) | barrier (SOLID + DATA): alignment of a stabiliser orbit is all-or-nothing and holds for every defect datum only if the linear stabiliser has a non-vanishing invariant of degree equal to its multiplier order; for (1..4)-sets this caps symmetry-forced alignment at (p−1)/2 directions (p ≥ 37), reached only by the split conic torus / csd (data-specific whole-orbit alignment beyond this, by one coincidence, seen only in degenerate sets with d0 ≥ p−2), below Prop U's \|A\|/C at the centre and below A2*'s 5p/9 + O(d0); in those families every clean orbit found has d0 ≥ 0.29p (A2* needs ≈ 0.9p), and there are no clean orbits in A2*'s biting range (e < 0.75p) for p ≥ 43; the full split-torus family has no clean direction class for 37 ≤ p ≤ 101 and p > 2700; sweep / lsinv groups (Singer, Klein, A5, Hesse, S4) have line-stabiliser orbits ≤ 12 and null-level alignment on the witnesses; char-3 sets exceed the ceiling (8 > 4, 24 > 13) through n−1 ≡ ε | 2026-12-13_wave43_structured_alignment |

### TRIED_LOG entry draft

### W43-structured-alignment — Symmetry-forced alignment for Theorem A2*: transport, invariant criterion, symmetry ceiling (p−1)/2, structured families at p = 29..101
- **Wave / dir:** wave 43, `2026-12-13_wave43_structured_alignment/` (memo.md; scripts/pgp.py, groups_lsinv.py (copy of compute/lsinv/groups.py), s1_line_stabilisers.py, s2_forced_alignment.py, s2b_transport_check.py, s3_split_torus.py, s3b_dihedral_halftorus.py, s4_witness_alignment.py, s4b_cofactor.py, s5_examples_crosscheck.py, s6_char3.py (imports W40 scripts read-only); data/)
- **Direction:** NO (family-level, via W40 Theorem A2*); barrier / measurement (no novelty claimed; the statements were not found in the repo / literature read)
- **Method & exact parameters:**
  - Lemma 0 (alignment = dual curve of degree d0 missing ℓ*), Prop S1 (transport by Stab(S) ∩ Stab(ℓ), uniqueness for |M'| ≥ d0+1), Prop S2 (linear stabilisers: alignment ⟺ ∏(1 − v/κ_i) = Σ F_t(α0) v^t with invariant F_t), Theorem SA (elations excluded, J3 never aligns at d0 ≥ 1, p′ case: Dickson + monomial invariants of the torus part; ceiling max((p−1)/2, 16)).
  - s1: stabiliser orbits of every line under tetra, octa, icosa, hesse, hesse_sub, torus:3, toruscyc:3, klein, singer:d:1 (3 smallest d), all kr classes (K = 4), csd:m (m | p−1), cnd:m (m | p+1), split torus; 17 primes 29..101.
  - s2: random G_ℓ-invariant sets (|S| ≈ 2p, 4 per line orbit), whole-orbit alignment of formal defects. s2b: transport of random admissible defect data (d0 = 2..10, 3 draws), whole-orbit alignment, 17 primes.
  - s3: full split conic torus, exhaustive over R (|R| ≤ 4, up to scaling), both direction classes, O in/out; Weil bound. s3b: dihedral half torus csd((p−1)/2), exhaustive over unions of ≤ 3 orbits (all p) and ≤ 4 orbits (p ≤ 47); clean orbits, d0, ρ, A2* bound. s5: cross-check through the generic pencil / max_fit code.
  - s4: repo witnesses (Singer p = 29, singer:3:1 p = 31, p = 37 s = 77, G48 p = 41, Klein p = 43, A5 p = 59, sweep cap 7 p = 71, 83, 101), 30 lines each, exact max_fit (budget 2·10⁴), d0 ≤ 0.3p and any admissible d0, W40 null. s4b: u ≤ 1 cofactors at p ≤ 43. s6: W40 search on the q = 9, 27 sets.
  - About 11 CPU-minutes, one core.
- **Outcome:**
  - SOLID: Lemma 0, Props S1, S2. Theorem SA (case analysis, proof fixed per review; checked by s2b at 17 primes on the groups it covers, which exclude singer:* and kr:r, r ∉ {2,3,4}): symmetry-forced alignment ≤ (p−1)/2 for p ≥ 37, equality only for the split conic torus / its dihedral extensions on the secant line; below |A|/4 and 5p/9 at the centre. Not "at most (p−1)/2 aligned directions": one coincidence aligns a whole orbit (up to p−1), seen only in degenerate sets (d0 ≥ p−2; reviewer's diagonal-cyclic scan p = 29..47, 0 A2* violations). Corollary: max biting d0 at Blokhuis-feasible e = 0 / 2 / 3 at p = 29 / 61 / 101.
  - DATA: forced alignment exactly (p−1)/2 (kr:2, csd), (p−1)/3 (kr:3), (p−1)/4 (kr:4), ≤ 8 for all other groups (cnd:8 8; cnd:6, Hesse, torus:3 6). Full split torus: clean class only at p = 29, 31 (d0 = 16, 24, A2 not admissible), none at 37..101. Dihedral half torus: clean (p−1)/2-orbits at p ≤ 47 with d0 ≥ 0.29p, best |M'|/A2* = 0.565, none with e < 0.75p at p ≥ 43, none among ≤ 3-orbit unions at p ≥ 53, 0 violations of A2*. Witnesses: aligned 3–5 vs null 3–4 (C = 5), d_m ≥ 1.15p (C = 7). Cofactors: 1 / 1. Char 3: 8 and 24 vs null 4, above the (q−1)/2 ceiling.
  - No route: no structured family reaches A2*'s hypothesis. Symmetry forces at most half a line, and the half-line families have d0 = Θ(p).
- **Untried variants:** D-family and split-torus window centre (4-orbit unions) for 53 ≤ p ≤ 101 and the gap 103 ≤ p ≤ 2700 for the full torus. Theorem SA over F_{3^r} (semilinear groups, modular invariants) to quantify the char-3 crossing. Non-group "partial symmetry" (half a line aligned by symmetry plus the other half by a second structure, e.g. two tori sharing ℓ). Cofactors u ≥ 2. Klein at p ≡ 2, 4 mod 7 (not constructed by lsinv).
