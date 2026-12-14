# W63 central_generic — the centre of the C = 4 window: hole-leaving line covers, the degree barrier, and where the defect-support method stops

Status: research memo, wave 63, **not yet adversarially reviewed**. Direction: NO (target: no (1..4)-set of
PG(2,p), p prime large, in the central regime D = t2 + t3 ≈ 3p). Outcome: **no proof**. Three solid statements
(a degree barrier, a general "hole-leaving cover" theorem that subsumes every sub-arrangement version of the
defect-support identity, and a reduction showing what the centre would need), one NO-GO (p-rank, option (b)), and
data. Labels: **PROVED**, **SKETCH**, **HEURISTIC**, **NUMERICAL**, **FALSE**, and **CITED** (taken from elsewhere
with its own status).

Literature to respect throughout: Asgarli–Ghioca–Yip, arXiv:2510.15332 (Des. Codes Cryptogr. 94 (2026) 217),
Thms 1.2, 1.3, 1.4, 3.1: unions of a bounded number of curves of bounded degree never block for q large, and about
c_d log q curves of degree d can. Everything below that produces "S lies on a few curves of bounded degree" ends,
at best, in the situation that AGY Thm 3.1 and the external `curve_sieve.md` already handle; it does not reach
the general (non-curve) case.

External input: the external notes (research/alteration, fc1a5e3), read-only: `defect_support.md` (the polynomial
identity and component bound), `conic_mixing.md` (|S ∩ conic| = O(p^{1−δ}) at primes), `cubic_gap.md`,
`defect_deletion.md`, `grid_dispersion.md`. Their §1–2 of `defect_support.md` was checked by the wave-63 review
(`../2026-12-14_wave63_review_conic/memo.md`, "no error found that breaks a theorem"); conic_mixing and cubic_gap
are CITED as unreviewed beyond that review and `../2026-12-14_wave63_review_cubic/memo.md`.

Compute: one core per job, nice 19, all runs < 25 min wall clock. Scripts in `scripts/`, outputs in `out/`.

## 0. Summary

1. **Window geometry (§1, PROVED, elementary).** For a (1..4)-set, 8D = 24q + 9 − (2s − 4q − 5)². The
   defect-support identity of the external notes needs D ≤ 2q − 2; the complementary *central regime*
   D ≥ 2q − 1 is (2s − 4q − 5)² ≤ 8q + 17, i.e. asymptotically the central 1/√3 ≈ 57.7 % of the window sizes
   (same band as W62-c4-direct §5, "saturated band"). The structural statements of the external notes need
   D ≤ (2 − ε)q (or (7/4 − ε)q for the cubic route), i.e. |u| ≥ 1/√3 (resp. √(5/12)) for
   u := (2s − 4q − 5)/√(24q + 9), D/q → 3(1 − u²).
2. **Degree barrier (§2, PROVED).** The vanishing-sum identity Σ_{P∈Z} F(P)G(P) = 0 exists only for total degree
   2(q − 1) (homogeneous degrees ≡ 0 mod q − 1 below 3(q − 1)). In degree 3(q − 1) the projective sum equals the
   coefficient of x^{q−1}y^{q−1}z^{q−1} (Lemma 2.1), and the resulting "relation" carries no information: it
   reads H_Z(k) ≤ (|Z| + rk β_F)/2 with rk β_F ≤ H_Z(k) automatically (Prop. 2.2). Any gain there needs an a
   priori bound on the rank of the coefficient form β_F(f, g) = [x^{q−1}y^{q−1}z^{q−1}](F f g) for a product F
   of ≈ 3q linear forms, which is an open Alon–Füredi-type coefficient problem (target T_coef, §2.3). Curiously,
   the degree-3(q − 1) version would be *available* at every window size except s ∈ [2q, 2q + 5].
3. **Theorem R — hole-leaving covers (§3, PROVED; re-derivation of external `defect_support.md` §2 with an
   arbitrary line set in place of the defect lines).** Let S ⊂ PG(2,q) (any q) have ≤ 4 points on every line and
   |S| ≤ 3q. Let L be a set of ℓ lines covering every point outside S but not all of S, Z_L := PG(2,q) \ ∪L ≠ ∅.
   If ℓ ≤ (2 − ε)q and q ≥ q0(ε), then Z_L ⊆ S lies on a union of absolutely irreducible F_q-curves of degrees
   2 ≤ r ≤ 1/ε + o(1), of total degree e ≤ 3/ε + o(1), each carrying ≥ r(2q − ℓ − e) points of S off the other
   components. No hypothesis on loads 2, 3, on D, on residues mod 3, or on primality.
   *Corollary R1 (PROVED):* if S is **dispersed** (o(q) points on every absolutely irreducible curve of degree
   ≤ R), then the hole-leaving cover number κ(S) := min{ℓ : such L exists} is ≥ (2 − 1/R − o(1))q; with
   dispersion at every fixed degree, κ(S) ≥ (2 − o(1))q.
   *Corollary R2 (conditional on conic_mixing, cubic_gap; CITED status):* at primes, κ(S) ≤ (2 − ε)p for a
   (1..4)-set forces a component that is either a cubic with ≥ 3(εp − O(1)) points of S (for ε > 2/9 this exceeds
   (2/3)p and cubic_gap then puts the whole smooth locus of the cubic in S up to ≤ 12 points), or a curve of
   degree 4 ≤ r ≤ 1/ε with ≥ r(εp − O(1)) points of S. Conics are excluded by conic_mixing, lines by the cap.
4. **Option (a) of the track reduces to Theorem R (§4, PROVED).** Every version of the defect-support argument
   obtained by (i) passing to a sub-arrangement L ⊆ Δ of the defect lines, (ii) reweighting by any product of
   linear forms, or (iii) adding a second-moment selection of L, is an instance of Theorem R: the identity holds
   for *every* set of ≤ 2q − 2 lines, and the only S-input is "Z_L ⊆ S". So in the centre the route works if and
   only if a hole-leaving cover with ≤ (2 − ε)q lines exists, and by Corollary R1 that existence already implies
   non-dispersion. **The route therefore needs, as input, a statement at least as strong as "central (1..4)-sets
   are not dispersed"** — the inverse step S\* of W33-synthesis, in the precise form of the dispersion hypothesis
   of the external `grid_dispersion.md`. No counting / second-moment argument can supply it (§4.3).
5. **Data (§5–6, NUMERICAL).** All stored and generated (1..4)-sets at p = 7, 11 (and controls q = 8, 9)
   have κ(S) = 2q − 5 or 2q − 6 (exact MILP at q = 7, 8; upper bounds at q = 9, 11): constant deficit, no linear
   gain. Every prime witness is in the central regime except the s = 12 sets at p = 7 (u = −0.68). The minimal
   sub-arrangement of Δ covering the off-S points, on 4-capped annealed sets at p = 13, 17, 19, has
   2p − ℓ_Δ ∈ {0, 1, 2, 3} even when D ≈ 5–7p (HEURISTIC model, see caveats). The isotropy bound
   H_{Z_L}(k) ≤ |Z_L|/2 (Prop. 3.1) holds on every optimum computed (it is a theorem; this is a code check).
6. **Option (b), p-rank (§5.3, NUMERICAL, NO-GO; partial repeat of W26-coding-schur and W46-prank-sg-invariant).**
   The F_p-span of the 4-lines (and of the defect lines) inside F_p^N has full rank |T4| (resp. D) on every p = 7
   set and on the p = 11 set, exactly like random line sets of the same size; the tangent lines lose exactly one
   dimension for the trivial reason ⟨1_ℓ, 1_S − 1⟩ = y_ℓ − 1 (PROVED, one line). Nothing prime-specific is seen.
7. **ROUTE TO PROOF: no.** The precise missing step is target (K_ε) of §7: "a central (1..4)-set of PG(2,p)
   admits a hole-leaving line cover with ≤ (2 − ε)p lines". (K_ε) is vacuously implied by NO_4, implies
   non-dispersion (Cor. R1), and together with curve exclusion at degrees 3..1/ε would imply NO_4 on the central
   band; it is a reformulation of the inverse step, not progress on it.

## 1. Setup and the window (PROVED)

S ⊂ PG(2,q), loads y_ℓ = |S ∩ ℓ| ∈ {1,2,3,4}, t_i = #{ℓ : y_ℓ = i}, s = |S|, N = q² + q + 1, D = t2 + t3, Δ the
set of defect lines (loads 2, 3). From Σ1 = N, Σy = s(q + 1), Σy(y − 1) = s(s − 1) and
Σ(y − 1)(4 − y) = 2D:

    2D = −s² + (4q + 5)s − 4N,   i.e.   8D = 24q + 9 − (2s − 4q − 5)².                     (1.1)

(Same as the external `defect_support.md` (2) and the task statement; checked by `assert` in `scripts/analyze.py`
on every set.) Put u = (2s − 4q − 5)/√(24q + 9) ∈ [−1, 1]; then D = (24q + 9)(1 − u²)/8, D/q → 3(1 − u²).

- *Defect-support range:* D ≤ 2q − 2 ⇔ (2s − 4q − 5)² ≥ 8q + 25.
- *Central regime* (this track): D ≥ 2q − 1 ⇔ (2s − 4q − 5)² ≤ 8q + 17 ⇔ |u| ≤ √((8q+17)/(24q+9)) → 1/√3.
  The proportion of window sizes is → 1/√3 ≈ 0.577.
- *Exact centre* D ∈ [3q − 2, 3q + 1]: 2s − 4q − 5 ∈ {±1, ±3, ±5}, i.e. s ∈ [2q, 2q + 5]. (These six sizes are
  exactly the char-3 range of W54/W42 Theorem C3 for q = 3^h, h ≥ 4 — a coincidence of (1.1), not a structural
  link: there Z ⊄ S fails differently, see `../2026-12-14_wave63_qmodel_test/memo.md`.)

Point counts (PROVED, standard): at X, let a, b, c be the numbers of 2-, 3-, 4-lines; then
a + 2b + 3c = s − 1 on S and s − q − 1 off S. The external notes use this mod 3: when q ≢ 0 and s − q − 1 ≢ 0
(mod 3), every off-S point is on a defect line, so Z := S \ ∪Δ is the whole complement of ∪Δ.

## 2. The degree barrier (PROVED)

**Lemma 2.1.** For a homogeneous H ∈ F_q[x, y, z] of degree m(q − 1), with one representative v_P per point,
Σ_P H(v_P) = 0 if m ∈ {1, 2}, and Σ_P H(v_P) = [x^{q−1}y^{q−1}z^{q−1}]H if m = 3.

*Proof.* Σ_{x∈F_q} x^a is −1 if a > 0 and (q − 1) | a, and 0 otherwise (including a = 0, where it is q = 0).
Hence Σ_{v∈F_q³} H(v) = −Σ (coefficients of monomials with all exponents positive multiples of q − 1); for total
degree < 3(q − 1) there are none, for 3(q − 1) only x^{q−1}y^{q−1}z^{q−1}. On the other side,
Σ_v H(v) = Σ_P Σ_{λ≠0} λ^{m(q−1)} H(v_P) = −Σ_P H(v_P). □

So for a product F = F_L of ℓ linear forms (the lines of L) and Z = PG(2,q) \ ∪L,

    Σ_{P∈Z} F(P) G(P) = 0              for every G of degree 2q − 2 − ℓ    (ℓ ≤ 2q − 2),     (2.1)
    Σ_{P∈Z} F(P) G(P) = c_top(F G)     for every G of degree 3q − 3 − ℓ    (ℓ ≤ 3q − 3).     (2.2)

(2.1) with L = Δ is the external identity (3). Non-homogeneous (affine) variants are no better: on AG(2,q) the
vanishing needs total degree ≤ 2q − 3.

**Proposition 2.2 (no information in degree 3(q − 1)).** Let k = ⌊(3q − 3 − ℓ)/2⌋, V_k the forms of degree k,
I = ev_Z(V_k) (so dim I = H_Z(k)), and β_F(f, g) := c_top(F f g · λ^{3q−3−ℓ−2k}) with λ a line of L. Then (2.2)
says B_Z(ev f, ev g) = β_F(f, g) for the nondegenerate form B_Z(a, b) = Σ_Z F λ^{·} a b on F_q^Z. The only
consequence of the type used in §3 is 2 H_Z(k) ≤ |Z| + rk β_F, and rk β_F = rk(B_Z|_I) ≤ H_Z(k) holds for
every Z; the inequality is then the triviality H_Z(k) ≤ |Z|.

*Proof.* For a nondegenerate symmetric form on an n-space, a subspace I has dim(I ∩ I^⊥) ≥ dim I − rk(B|_I)
and ≤ n − dim I; so 2 dim I ≤ n + rk(B|_I). The kernel of ev lies in the radical of β_F, so rk β_F = rk(B_Z|_I). □

**2.3 What would be needed (target T_coef, not attempted).** A bound rk β_F ≤ |Z| − 2H_Z(k) + 2(something small)
derived *from the coefficients* of the ≈ 3q − 3 linear forms of Δ, without knowing Z. For Δ = Δ(S) this is a
statement about the top coefficient of F_Δ · f · g, an Alon–Füredi / Combinatorial-Nullstellensatz-type quantity
for a product of ≈ 3q linear forms. Not found in TRIED_LOG / literature read; no handle is visible, and at the
exact centre (D ≥ 3q − 2) even (2.2) is unavailable.

## 3. Theorem R: hole-leaving covers (PROVED)

Notation: L a set of ℓ ≥ 1 lines, F = F_L, Z = Z_L = PG(2,q) \ ∪L, H_Y(j) = dim of the space of evaluations on
Y of forms of degree j.

**Proposition 3.1 (isotropy, PROVED).** If 1 ≤ ℓ ≤ 2q − 2 and Z ≠ ∅, then H_Z(k) ≤ |Z|/2 for
k = ⌊(2q − 2 − ℓ)/2⌋.

*Proof.* Write d = 2q − 2 − ℓ = 2k + η, η ∈ {0, 1}, and let λ be the linear form of any line of L (λ ≠ 0 on Z).
By (2.1) with G = f g λ^η, the form B(a, b) = Σ_{P∈Z} F(P)λ(P)^η a(P) b(P), nondegenerate on F_q^Z because the
weights are nonzero, vanishes on ev_Z(V_k) × ev_Z(V_k). A totally isotropic subspace has dimension ≤ |Z|/2. □

(The weights F(P) depend on the representatives, but each is nonzero and (2.1) holds for any fixed choice, since
F G has degree 2(q − 1).)

**Theorem R (PROVED).** Let S ⊂ PG(2,q) have at most 4 points on every line and |S| ≤ 3q. Let L be a set of
ℓ ≤ (2 − ε)q lines with ∅ ≠ Z_L ⊆ S. Then for q ≥ q0(ε):
(i) Z_L lies on a reduced curve, all of whose components are absolutely irreducible and defined over F_q, of
total degree e with e(2q − ℓ − e) ≤ |Z_L|; hence e ≤ 3/ε + o(1);
(ii) every component C of degree r carries n_C ≥ r(2q − ℓ − e) points of Z_L lying on no other component;
(iii) r ≥ 2, and r ≤ 1/ε + o(1).

*Proof.* This is the argument of the external `defect_support.md` §2 with Δ replaced by L and "Z ⊆ S by the
mod-3 count" replaced by the hypothesis Z_L ⊆ S; we repeat the steps we rely on. Choose a form of minimal degree e
vanishing on Z (over F̄_q); e ≤ E with binom(E + 2, 2) > |Z|, so e = O(√q). For a component C (degree r), let Y be
its points of Z on no other component, n = |Y|; multiplying test forms by the product H′ of the other components
(degree e − r, nonzero on Y) and applying (2.1) by linearity over F̄_q gives a full-support isotropy relation on Y
in degree d − e + r, d = 2q − 2 − ℓ; with k′ = ⌊(d − e + r)/2⌋ this gives 2H_Y(k′) ≤ n (Prop. 3.1 on Y).
Minimality of e: no nonzero form of degree r − 1 vanishes on Y, so H_Y(r − 1) = binom(r + 1, 2) and (if
k′ ≥ r − 1) n ≥ r(r + 1). Bézout: for jr < n every degree-j form vanishing on Y contains C, so
2H_Y(j) = 2rj − r² + 3r for r − 1 ≤ j < n/r. If k′ ≥ ⌊(n − 1)/r⌋ then 2H_Y(k′) ≥ 2n − r² + r > n, a
contradiction; so k′r < n and n ≥ 2rk′ − r² + 3r ≥ r(d − e + 2) = r(2q − ℓ − e). The q-Frobenius image of C
contains Y and n > r², so it equals C: C is defined over F_q. The hypotheses k′ ≥ r − 1 hold when
2q − 2 − ℓ ≥ e + r − 2, which is true for q large since 2q − ℓ ≥ εq and e, r = O(√q). Summing (ii) over
components (disjoint Y's): e(2q − ℓ − e) ≤ |Z| ≤ 3q; with e = O(√q) first, then e ≤ 3q/(εq − e) → 3/ε.
(iii): a line contains ≤ 4 points of S < 2q − ℓ − e; for r ≥ 2, n_C ≤ |C(F_q)| ≤ q + 1 + (r − 1)(r − 2)√q
(Aubry–Perret, as cited in the external note), so r(εq − e) ≤ q + O_r(√q). □

Checked numerically (code, not proof): Prop. 3.1 on every optimal cover computed in §5 (column
`H_Z(k)<=|Z_L|/2:True` in `out/analyze*.txt`, `out/controls_*.txt`).

**Corollary R1 (PROVED).** Say S is (R, M)-dispersed if every absolutely irreducible curve of degree 2 ≤ r ≤ R
contains ≤ M points of S. If S (≤ 4 per line, |S| ≤ 3q) is (R, o(q))-dispersed, then
**κ(S) ≥ (2 − 1/(R + 1) − o(1))q**; if S is dispersed at every fixed degree, κ(S) ≥ (2 − o(1))q.
*Proof.* Suppose ℓ ≤ (2 − ε)q with ε > 1/(R + 1) fixed. By Theorem R (iii) every component has degree
2 ≤ r ≤ 1/ε + o(1) < R + 1, so r ≤ R, and by (ii) it carries ≥ r(εq − O(1/ε)) points of S, contradicting
M = o(q). □

**Corollary R2 (conditional; CITED inputs).** p prime. If κ(S) ≤ (2 − ε)p for a (1..4)-set S, then besides
lines (excluded) and conics (excluded by conic_mixing, |S ∩ conic| = O(p^{1−δ})), some component is either a
cubic with ≥ 3(εp − O(1)) points of S — for ε > 2/9 this is > (2/3 + ε′)p and cubic_gap gives h ≤ 12 (S contains
the smooth locus of the cubic up to 12 points) — or a curve of degree 4 ≤ r ≤ 1/ε with ≥ r(εp − O(1)) points.
No exclusion of degree ≥ 4 components with a positive proportion of points of S is known in the repo
(AGY Thm 3.1 / curve_sieve need S to be essentially *contained* in boundedly many curves, which Theorem R does
not give: only Z_L is).

## 4. Option (a): sub-arrangements, reweighting, second moment (PROVED reduction + HEURISTIC)

**4.1 Reduction (PROVED).** Every identity of the form (2.1) with F a product of linear forms of a sub-arrangement
L ⊆ Δ (with any multiplicities, provided the total degree is ≤ 2q − 2 including G) is an instance of
Prop. 3.1 / Theorem R for the line set L: (2.1) is a property of the line set, valid for *every* line set of size
≤ 2q − 2, and S enters only through Z_L. Multiplicities only lower the available degree of G. Hence:

- If Z_L ∩ (PG \ S) ≠ ∅, the conclusion concerns a set with off-S points, where loads give no constraint (an
  off-S point on a curve component costs nothing); no contradiction can come from it. This is the generic case for
  random L ⊆ Δ: with δ(X) := #Δ-lines through X Poisson-like of mean ≈ 3 at the centre (W62: δ ≥ 2 off S on the
  saturated band), a random L of size 2q − 2 leaves ≈ q² e^{−2} points uncovered (HEURISTIC).
- If Z_L ⊆ S, Theorem R applies with ℓ = |L|, and is informative only when ℓ ≤ (2 − ε)q.

So option (a) is exactly: *find L ⊆ Δ, |L| ≤ (2 − ε)q, covering PG \ S, not covering S.* Equivalently: a set
R = Δ \ L of ≥ D − (2 − ε)q ≈ (1 + ε)q defect lines that contains no full Δ-star Δ(X) of an off-S point X, and
whose deletion uncovers some point of S.

**4.2 Where it fails (PROVED + NUMERICAL).** By Corollary R1, if S is dispersed then *every* such L has
ℓ ≥ (2 − o(1))q, whatever S's loads are. So the existence of the required L is itself a non-dispersion statement:
the method can only re-output the structure it needs as input. Numerically, the minimal sub-arrangement
ℓ_Δ = min{|L| : L ⊆ Δ covers PG \ S} sits at 2p − 3 … 2p on 4-capped annealed sets at p = 13, 17, 19 even though
D ≈ 5–7p there (`out/hyper.txt`; MILP optimal at p = 13, time-limited upper bounds at 17, 19); on the real
(1..4)-sets of PG(2,7) it is 10 … 14 = 2q − 4 … 2q (column `kappaDelta`), and infinite (no cover inside Δ avoiding any
point z of S) at s = 12, 14, 20 and for 5 of the 6 sets at s = 17 (mostly the residue class s ≡ q + 1 (mod 3),
where off-S points on no defect line exist).

**4.3 Why no second moment can produce L (HEURISTIC, with a PROVED core).** Lower bounds on ℓ come from the
polynomial method (Theorem R, Jamison, Blokhuis), not from counting: counting gives only ℓ ≥ (N − s)/(q − 1)
≈ q + 2 for L ⊆ Δ (each defect line covers ≤ q − 1 off-S points; PROVED), and Cauchy–Schwarz on the coverage
multiplicities c_L(X) only bounds |∪L| from *below*. An *upper* bound κ(S) ≤ (2 − ε)q is an existence statement
for a highly structured line set (by Theorem R its holes lie on curves), and the first and second moments of
(δ(X))_X, which are determined by (s, t2, t3) and the pair counts, are the same for dispersed and for curve-rich
configurations with the same profile. A moment argument cannot distinguish them, so it cannot produce L.
(Prime-specific side remark, PROVED from Blokhuis 1994: if L ⊆ Δ covers the *whole* plane and contains no full
pencil, then ℓ ≥ 3(p + 1)/2 by dualising Blokhuis' bound on nontrivial blocking sets; covers that leave holes are
the Theorem R case. Neither gives an upper bound on κ.)

## 5. Data (NUMERICAL)

### 5.1 Where the (1..4)-sets live

Sets: stored `q7_cap4*.txt` (5), `q11_cap4.txt`; the wave-32 sets at q = 8, 9, 16 (controls, not primes); 54
(1..4)-sets of PG(2,7) generated by CP-SAT with random objectives, 6 per size s = 12..20 (`out/gen_sets_p7.json`;
CP-SAT found none at s ≤ 11 or s ≥ 21 within 10 s per try, and **none at all at p = 11** for s = 17..30 within
4 × 25–30 s per size: p = 11 (1..4)-sets are rare, `out/gen_sets_p11.log`).

| q | s | (t1,t2,t3,t4) | D | D/q | u | central (D ≥ 2q−1) | |Z| (S off Δ) | off-S on no defect line |
|---|---|---|---|---|---|---|---|---|
| 7 | 16 | (23,9,13,12) | 22 | 3.14 | −0.08 | yes | 0–1 | 0 |
| 7 | 17 | (20,10,12,15) | 22 | 3.14 | +0.08 | yes | 0 | 2 |
| 7 | 19 | (16,9,10,22) | 19 | 2.71 | +0.38 | yes | 3 | 0 |
| 7 | 20 | (14,10,6,27) | 16 | 2.29 | +0.53 | yes | 0 | 3 |
| 7 | 12 (gen) | (36,12,0,9) | 12 | 1.71 | −0.68 | no | 0 | 0 |
| 7 | 13–20 (gen, 48 sets) | see `out/analyze_gen.txt` | 16–22 | 2.3–3.1 | −0.53…+0.53 | yes | 0–3 | 0–4 |
| 11 | 21 | (84,0,28,21) | 28 | 2.55 | −0.42 | yes | 0 | 28 |
| 8 | 18 / 23 | (30,15,10,18) / (23,1,14,35) | 25 / 15 | 3.12 / 1.88 | −0.07 / +0.63 | yes / borderline | 0 | 0–4 |
| 9 | 18 (2 sets analysed; run stopped there) | (50,9,16,16) | 25 | 2.78 | −0.33 | yes | 0 | 0 |

Reading: at p = 7 the sets fill s = 12..20 (u ∈ [−0.68, +0.53]); every prime witness except s = 12 is in the
central regime, and |Z| is 0 for most — the external Z-argument has nothing to act on. The p = 11 witness
(the Klein-type 21-point set, t2 = 0) has 28 off-S points on no defect line (its residue class s ≡ q + 1 mod 3
allows them; these are the "clean" points of W62). This is small-q data: at p ≤ 11 the window is too narrow for
asymptotic statements.

### 5.2 Hole-leaving cover numbers κ(S) = min_z κ_z(S)

κ_z = min #lines not through z covering every point outside S (HiGHS MILP, `scripts/kappa.py`); exact at
q = 7, 8, upper bounds at q = 9, 11 (time limit; lower bounds in the files).

- p = 7 (5 stored + 54 generated sets, exact): κ = 9 = 2q − 5 for s = 12..18 (except 2 sets at s = 17) and
  κ = 8 = 2q − 6 for those 2 sets, 5 of 6 sets at s = 19, all sets at s = 20 and `q7_cap4_k6_s20`.
  |Z_L| = 8..12; minimal curve degree through Z_L: e = 2..3. κ_Δ (covers inside Δ) ∈ {10, …, 14}, or ∞ at
  s = 12, 14, 20 and for 5 of the s = 17 sets.
- p = 11 (Klein-type set, 3 choices of z): κ ≤ 16 = 2q − 6 (MILP lower bound 13), |Z_L| = 15, e = 4.
- q = 8: κ = 2q − 5 (s = 18) or 2q − 6 (s = 23), exact. q = 9: κ ≤ 13 = 2q − 5 on the two s = 18 sets analysed
  (the run was stopped before the other q = 9 sets and before q = 16).
- Controls p = 13, 19 (`out/controls_*.txt`; 4-capped random sets of size ≈ 2p + 2, not blocking; MILP with
  15 s per z, 4 z per set, so upper bounds only): dispersed sets κ ≤ 2p − 5; sets containing a whole conic
  κ ≤ 2p − 6 (p = 13) and ≤ 2p − 5 (p = 19); sets containing 9 (p = 13) or 26 (p = 19) points of an elliptic cubic
  κ ≤ 2p − 6 / 2p − 5. In one conic case (p = 13, rep 1) the 12 holes lie on the conic (e = 2), as Theorem R
  predicts for a curve-rich set. The ≈ 1.5p covers that Theorem R *allows* for conic-rich sets were not found
  (the theorem allows, it does not construct; the MILP is weak for these covering problems).
- q = 27 control (char 3, `out/q27.txt`): κ_z ≤ 53 = 2q − 1 for one stored 54-point (1..4)-set, 2 choices of z
  (MILP, 120 s, lower bound 27; the run stopped after this set): inconclusive.

Interpretation (HEURISTIC): the deficit 2q − κ is a small constant (5–6) on all small sets, consistent with
Corollary R1's "dispersed ⇒ κ ≥ 2q − O(1)" and giving no sign of a linear deficit εq.

### 5.3 Option (b): p-rank of the 4-lines (NO-GO)

`scripts/prank4.py`, `out/prank4.txt`: for the stored p = 7, 11 sets and two generated sets per size at p = 7,
rk_{F_p} of the incidence vectors (in F_p^N) of the 4-lines equals |T4| (9..27 lines) in every case; same for Δ;
random line sets of the same size have the same full rank. Tangent lines: rank = dim C_p − 1 when t1 ≥ dim C_p
(e.g. 66 = 67 − 1 at p = 11), with one more deficit at s = 13, p = 7 (27) — the first by the one-line reason that
every word of span(tangents) is orthogonal to 1_S − 1 (⟨1_ℓ, 1_S − 1⟩ = y_ℓ − 1, PROVED). Sizes t4 ≈ q²/3 and
D ≈ 3q are below dim C_p = (p² + p + 2)/2, so full rank is the generic expectation. This adds a full-plane
variant to W46 (which used the S-restricted matrix) and agrees with W26's barrier "mod-p arguments see nothing
beyond C = 2". Option (b) closed.

## 6. Where q = 3^r and the other controls stand

- Lemma 2.1, Prop. 2.2, Prop. 3.1, Theorem R and Corollary R1 hold over every F_q, including q = 3^r: they are
  not NO ingredients by themselves. At q = 27 the stored (1..4)-sets are built from two "cubic" graphs
  y = x³, y = νx³ (W25/W47): they are curve-rich, so Theorem R does not forbid small κ there.
- The only prime-specific input on this route is conic_mixing (PSL₂(F_p) growth; fails over F_{p^h} with
  subfield conics) and, for cubics, cubic_gap's conic exclusion. Any NO proof via §3 must fail at q = 27 at the
  curve-exclusion step (cubics in char 3), not at Theorem R.
- The route also does not distinguish q = 8, 16 (κ = 2q − 5, 2q − 6 at q = 8, like the primes).

## 7. Precise target and verdict

**(K_ε) (open; not found in TRIED_LOG / literature read).** There are ε > 0 and p0 such that every (1..4)-set S of
PG(2,p), p ≥ p0 prime, with D ≥ 2p − 1 admits a set of ≤ (2 − ε)p lines covering PG(2,p) \ S but not S.

- NO_4 (no (1..4)-sets for large p) ⇒ (K_ε) vacuously.
- (K_ε) ⇒ S is not dispersed (Cor. R1), and ⇒ (with conic_mixing, cubic_gap) S has ≥ r(εp − O(1)) points on an
  F_p-irreducible curve of degree 3 ≤ r ≤ 1/ε.
- (K_ε) + an exclusion of positive-proportion curve pieces of degree 3..1/ε ⇒ NO_4 on the central band. Neither
  half is available; the first is the inverse step S\* (W33-synthesis; grid_dispersion's hypothesis), the second is
  beyond AGY Thm 3.1 / curve_sieve (which need containment, not a proportion).
- Data at p ≤ 11 show 2p − κ = 5–6: no evidence for or against (K_ε) (window too small).

**Verdict.** Option (a) (polynomial identity + second moment through points of 2/3-lines) is reduced exactly to
Theorem R and fails at the existence of a cheap hole-leaving cover, which is equivalent in strength to the
universal blocking point "bounded loads ⇒ structure". Option (b) (p-rank) is a NO-GO, partly a repeat. The degree
barrier D ≤ 2q − 2 of the defect-support identity is sharp for the power-sum mechanism (Prop. 2.2).
ROUTE TO PROOF: no.

## 8. Prior-work check and files

- TRIED_LOG / BARRIERS_INDEX searched for: p-rank, code, rank (W26-coding-schur, W31-entropy-slicerank,
  W46-prank-sg-invariant — option (b) is a partial repeat), defect / D = t2 + t3 / saturated band
  (W62-c4-direct §5: same band, different method), Jamison, Blokhuis, covering, isotropic (only in the wave-63
  review of defect_support). The hole-leaving cover number κ(S), Theorem R as a statement about arbitrary line
  covers of the complement of a 4-capped set, Prop. 2.2 and target (K_ε) were not found in TRIED_LOG / literature
  read. Theorem R's proof is the external defect_support §2 argument; only its formulation and the reduction §4
  are ours. Jamison-type statements ("covering all but few points by few lines") are classical (Jamison 1977,
  Brouwer–Schrijver 1978, Blokhuis 1994) and the isotropy device is the external note's.
- Scripts: `scripts/pg.py` (plane), `scripts/gen_sets.py` (CP-SAT generation), `scripts/kappa.py` (κ_z MILP,
  Hilbert function, isotropy check), `scripts/analyze.py`, `scripts/analyze_gen.py` (window statistics + κ),
  `scripts/controls.py` (dispersed / conic / cubic controls), `scripts/hyper.py` (ℓ_Δ on annealed 4-capped sets),
  `scripts/prank4.py` (option (b)), `scripts/q27.py` (char-3 control).
- Outputs: `out/analyze.txt`, `out/analyze_gen.txt`, `out/controls_13.txt`, `out/controls_19.txt`, `out/hyper.txt`,
  `out/prank4.txt`, `out/q27.txt`, `out/gen_sets_p7.json`, `out/gen_sets_p11.json` (empty lists), logs.
  `out/analyze.txt` stops at q = 9 (run stopped by hand after ≈ 40 min).
- Caveats: the annealer of `hyper.py` leaves 10–40 empty lines at p = 13..19 (so its "D" is not the (1..4)
  value and (1.1) does not hold there) and fails badly at p ≥ 23 (hundreds of empty lines; those rows are not
  used). MILP bounds at q ≥ 11 are time-limited upper bounds.
