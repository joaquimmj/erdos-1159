# Wave 29: literature check for Conjecture J (Singer subgroups of order ≍ p) — W29-conjJ-lit

Date: 2026-12-12. Direction: literature + small checks for the NO side (family exclusion). Input: Conjecture J_j and
Proposition S of W28-p5-torusK (`2026-12-12_wave28_p5_torusK/memo.md`, §4). Read first: W25-singer-S1-S4, W28-p5-torusK,
W30-sumproduct, W30-lit-typeset, W1-B20-kestenband.
Scripts: `scripts/` (run from that directory). Outputs: `data/`. Raw query logs: `data/arxiv_hits_*.txt` (the arXiv API
rate-limited several queries; failed queries are marked in the logs). Total CPU about 5 min, one core, nice 19.

Reviewed adversarially (`review.md`, GO after required edits R1–R5 and recommended R6, all applied below).

Labels: **solid** (proved here, or a statement read in the cited source), **solver verdict** (LP output, floating point),
**heuristic**, **not evidence**. Read status: [tex] = TeX source read for the quoted part; [abs] = abstract only;
[recalled] = standard result recalled, not re-read here.

## 0. Summary

* **Verdict.** No theorem found proves Conjecture J, or any part of it that Proposition S could use, in the regime
  that matters. That regime is m | p²+p+1 with λ = (p+1)/m ∈ [λ0, C], so m ≍ p = q^{1/3} for q = p³. The Singer
  family at bounded cap stays conditional.
* **What exists, and why it misses.** Each tool below has its own gap.
  1. Weil (cyclotomic numbers). The error √q = p^{3/2} is larger than the main term q/m² ≍ p. Weil is nontrivial only
     for m < q^{1/4} = p^{3/4}. That range is already excluded trivially (λ > C), so it never helps (solid, §3.1).
  2. Equidistribution of Jacobi sums: Katz–Zheng; Lu–Zheng–Zheng 1305.3405; Xi 1809.04286; Lu–Zheng 2005.14358;
     Rojas-León 2207.12439. These results need families X, Y of characters with |X||Y|/q → ∞, or |X| ≥ q^{1/2+ε}.
     Our family is the m-torsion characters, with |X| = |Y| = m ≍ q^{1/3}. That is short by a factor q^{1/3} in
     |X||Y|. These results also give only o(1) for powers of the angle. We need a power saving q^{−1/6} against the
     twists χ(α)η(β) (solid as a reading of [abs]; §3.2).
  3. Katz / Forey–Fresán–Kowalski (FFK, 2109.11961). Mellin-transform equidistribution covers all characters of a
     commutative group, not thin subfamilies. For the 2-dimensional torus T = R_{F_{p³}/F_p}G_m / G_m (with
     T(F_p) = Singer group) and p → ∞, FFK v6 states that the case of tori of dimension ≥ 2 "is however not yet
     known" ([tex]). So even the full-family statement over \hat T(F_p) is not available.
  4. Sum-product and Stepanov: Bourgain–Glibichuk–Konyagin, Bourgain–Chang, Heath-Brown–Konyagin,
     Shkredov–Solodkova–Vyugin 1302.3839, Cochrane–Cochrane–Spencer 2611.28533. These target subgroups with
     |H| ≤ q^{1/2} (sums) or |H| < q^{2/3} (sumsets). Ours has |H| ≍ q^{2/3}. They give one-sided bounds, and
     their intersection bounds are not even of the right order. Upper bounds of any strength cannot close the
     family (LP, solver verdict, §4).
  5. Explicit cyclotomy. Uniform (semiprimitive) cyclotomy does not apply: ord_m(p) = 3 is odd (solid). Huczynska–
     Johnson–Paterson 2406.16805 evaluate all cyclotomic numbers of order dividing (q^n−1)/(q−1) through Singer
     lines ([tex]). That is an exact rewrite of our own counts, with no asymptotics. It also means W28's Identity 4.1
     (C_3 = cyclotomic numbers of F_{p³}) is **known in substance**.
  6. Upper bounds on cyclotomic numbers: 1109.6539 and 1903.07314. They cover the regime of small |H| = (q−1)/e only.
  7. Gaussian-period moments: Garcia–Lorenz–Todd 2112.13886. They cover prime fields with fixed index or fixed
     subgroup size.
  8. Singer orbits as blocking sets. The arXiv queries ("blocking set" + Singer; Singer cycle + orbit) found nothing
     relevant. The only structured analogue known in the repo is order q²−q+1 in PG(2,q²) (Kestenband arcs,
     W1-B20), which needs a square order.
* **Additions from this check (not found in the repo).**
  (a) The **mean-square form of J_3 is an exact identity** (Parseval with |L̂|² = p). The deviations of C_3 from
  their degenerate-frequency part satisfy Σ_h dev(h)² = (m−1)(m−2)p³/m² exactly. So the root-mean-square
  deviation over all m² patterns is (1+O(1/p))√mean ≍ λ√p = o(p) for every m (solid, checked to 6 decimals at four
  (p,m)). W28's observation that "Singer has square-root cancellation, std/√mean = 0.92–0.99" (taken over generic
  patterns only) is bounded by, and asymptotically forced by, this identity; W28's random-phase comparison is forced
  by the same identity, since it uses the same |L̂|. It is **not evidence** for Conjecture J. Only the maximum over
  patterns, which Proposition S needs, is open.
  (b) **Which side is needed (solver verdict).** With the two exact moments, upper bounds on all higher factorial
  moments never exclude a {1..C}-valued load distribution for every μ on the grid (C = 4..12, slack 0–50%). The
  j = 3 upper bound does cut μ < 2 (for C = 5 the two-moment range [1.38, 3.63] shrinks to [1.99, 3.63]; C = 8, 12
  similar); upper bounds for j ≥ 4 add nothing on the grid. Since μ = kλ is chosen by the adversary, this does not
  close the family. Lower bounds help only at
  j = C+1, or j = 4 for C = 4, and there they just restate "some line has ≥ C+1 points". So Proposition S needs
  two-sided asymptotics (J_3, J_4 for C ≤ 7, as in W28).
  (c) Dictionary: L(γ) = (η_γ + d)/p, with η_γ the Gaussian periods of index m of F_{p³} (solid, checked). Also, T
  has no proper F_p-subtori, so the m-torsion family cannot be pushed down to a lower-dimensional algebraic group
  (solid).
* **Precisely what is missing (§5).** The missing statement (M3) is a uniform L^∞ bound o(m²p) on the twisted sums
  Σ χ(α)η(β)J(χ,η) over F_{p³}, over generic pairs χ, η ∈ X_m (χ, η, χη all nontrivial). This is a saving q^{1/6} = p^{1/2} over the trivial bound. Random
  phases would give a saving of p. The analogous statement for j = 4 is also needed. Every known method stops
  either at the trivial bound (Weil, which is the trivial bound in this dual form) or at family size ≥ q^{1/2+ε}.

ROUTE TO PROOF: no. Conjecture J is a thin-family (size q^{1/3}) power-saving equidistribution statement for Jacobi
sums of F_{p³}. It lies below every available threshold, and the parts that are provable (mean square, one-sided
bounds) cannot close the Singer family.

## 1. The statement to be proved (from W28-p5 §4)

Notation: N = p²+p+1, m | N, d = N/m, λ = (p+1)/m. H̄ ≤ Singer group Z_N has index m. L(γ) = #{z ∈ ℓ0 : class(z) = γ}
on Z_m. C_j(h) counts ordered j-tuples of distinct points of ℓ0 with class(z_i) − class(z_1) = h_i.
**J_j:** for fixed j and λ ∈ [λ0, λ1], max_h |C_j(h) − (p+1)_j/m^{j−1}| = o(p).
Proposition S (W28): two-sided J_3, …, J_{j0} (j0 = 4 for C ≤ 7, LP grid scan) excludes H̄-invariant cap-C blocking sets
for p large.
Relevant range (solid): one orbit has average load λ per line class. So λ > C forces a line with > C points, i.e.
m < (p+1)/C is excluded trivially. The open range is (p+1)/C ≤ m ≤ (p+1)/λ0, where m ≍ q^{1/3} with q = p³.

## 2. Dictionary (solid)

* **(D1) Gaussian periods.** Let g be primitive in F_{p³}, H = ⟨g^m⟩ ⊇ F_p^* (index m), and
  η_γ = Σ_{x∈g^γH} e(Tr x/p). Then η_γ = p·L(γ) − d.
  *Proof:* split g^γH into the d projective points z, and use Σ_{a∈F_p^*} e(a·Tr z/p) = p·1[Tr z = 0] − 1.
  *Check:* `scripts/gauss_period_check.py` gives max error ≤ 10^{−11} at (p,m) = (67,31), (79,43), (23,553)
  (`data/gauss_period_check.out`).
* **(D2) Gauss sums.** For χ ≠ 1 trivial on F_p^*, g(χ) = p·Σ_{z∈ℓ0}χ(z) (same computation), so |L̂|² = p (W25 S1).
* **(D3) Cyclotomic numbers.** C_3(h2,h3) = (h2,h3)_m over F_{p³} (W28 Identity 4.1). This is known in substance:
  Huczynska–Johnson–Paterson, *Beyond uniform cyclotomy* (2406.16805, [tex] §3–5). For n = 3 they show
  Δ(C_k^e, C_0^e) = ∪_{j∈S_k∖{0,k}} C_j^e, with e = q²+q+1 and S_k the Singer line through 0 and k. Orders ε | e are
  then obtained by summing over residues. Their method computes the numbers exactly by walking Singer lines. It is
  the same combinatorial object, with no asymptotic content.
* **(D4) No algebraic subfamily.** Characters of order | m are the m-torsion of \hat T(F_p), where
  T = R_{F_{p³}/F_p}G_m / G_m and T(F_p) = F_{p³}^*/F_p^* = PG(2,p). Its character lattice is {a ∈ Z³ : Σa = 0}, with
  Frobenius acting by cyclic shift. That is Z[ζ3] with multiplication by ζ3, irreducible over Q. So T has no
  F_p-subtori other than 1 and T, and the m-torsion family is not the dual of the F_p-points of any
  lower-dimensional torus. *Heuristic contrast:* the solved analogue (order q²−q+1 in PG(2,q²), orbits = Kestenband
  arcs, W1-B20) has extra algebraic structure that comes from the square order.

## 3. Literature by topic

### 3.1 Weil / Deligne [recalled; solid as arithmetic]
m²(i,j)_m = q + Σ over (m−1)(m−2) generic pairs (χ,η) of terms of modulus √q, plus O(m). So |(i,j)_m − q/m²| ≲ √q.
For q = p³ and m ≥ (p+1)/C, the main term is ≤ C²p and the error is ≍ p^{3/2}. This is vacuous. In the dual form,
Weil **is** the trivial bound on the sum of m² Jacobi sums. The j-point counts are point counts on Fermat-type varieties
of degree m ≍ q^{1/3} over F_{p³}. Their Betti numbers grow polynomially in m, so Deligne is vacuous there too
(heuristic, standard).

### 3.2 Equidistribution of Jacobi sums [abs]
* Katz–Zheng (1996, [recalled]): J(χ,η)/√q over all pairs is equidistributed on the circle.
* Lu–Zheng–Zheng 1305.3405: any number of characters; two of the sets "sufficiently large" (|X||Y| > q log² q, as quoted
  in Xi's abstract).
* Xi 1809.04286: X × Y with |X| > q^{1/2+ε} and |Y| > q^ε. The main tool is Katz's bound for hypergeometric sums.
* Lu–Zheng 2005.14358: #A_1 ≥ q^{1/2+ε} and #A_2 ≥ (log q)^{1/δ−1}, or #A_1#A_2/q → ∞.
* Rojas-León 2207.12439: independent equidistribution of Gauss sums of monomials in r character variables. All
  characters vary, so this is a full family.

Gap (solid, arithmetic). Our X = Y = {χ : χ^m = 1, χ|F_p^* = 1}, with |X| = m ≍ q^{1/3} and |X||Y| ≍ q^{2/3}.
Even in their range these theorems control ∫ f(J/√q) for f on the circle. What J_3 needs is
Σ_{χ,η∈X generic} χ(α)η(β) J(χ,η) = o(m²·p) uniformly in α, β (generic: χ, η, χη ≠ 1; see §5) (from §1 and (D3)). This is a correlation with characters
of the character group, not a function of the angle, and it needs a rate q^{−1/6}. None of these papers gives it
(not stated in any abstract read). Missing factor: q^{1/3} in |X||Y| for qualitative equidistribution, plus the rate.

### 3.3 Katz Mellin transforms; FFK 2109.11961 [abs + tex]; Fresán 1910.08572 [abs]
These give equidistribution of Mellin/Fourier transforms of trace functions over **all** characters of G(k). Applied to
T and the line ℓ0 (Mellin transform = L̂ = Gauss sum / p, by D2), they would describe the whole Singer character group.
That case (d = 1) is exactly known anyway. For p → ∞ (FFK "horizontal equidistribution") the result is unconditional
for G_a^n and G_m (Katz, *Convolution and equidistribution*, Th. 28.1) and for abelian varieties. FFK v6 (2025)
states: "The case of tori of dimension ≥ 2 is however not yet known" ([tex], equidistribution chapter). Thin
subfamilies (m-torsion, size |\hat T|^{1/2}) are not treated, and by (D4) they do not reduce to a smaller torus.

### 3.4 Sum-product, Stepanov, subgroups [abs; recalled for BGK/HBK]
BGK (Kowalski's exposition 2401.04756), Bourgain–Chang (Kurlberg 0705.4573) and Heath-Brown–Konyagin bound
exponential sums over subgroups with |H| ≥ q^δ, for |H| below √q. Here |H| = (q−1)/m ≍ q^{2/3}. By D1,
|η_γ| = |pL(γ) − d| ≤ max(d, p·max L − d) ≍ p = q^{1/3}, far below √q (measured: max|η| = 188 at (67,31) and 248 at
(79,43), against √q = 548 and 702). It is the Gauss sums g(χ) that have modulus exactly √q (D2). Subgroup-sum bounds
of the form |H|q^{−δ} are therefore much weaker than what D1 already gives, and a pointwise bound on η_γ is
equivalent to a one-sided bound on loads, so §4.2 applies to it.
Stepanov-type intersection bounds |H ∩ (H+a)| ≪ |H|^{2/3} hold in prime fields for |H| < p^{3/4} ([recalled]). They
are prime-field results: in F_{p³}, with H ⊇ F_p^*, they are not available at all. As an illustration only, at
|H| = q^{2/3} the bound would be q^{4/9} = p^{4/3}, larger than the true size ≍ p, so it is not even the right order.
Cochrane–Cochrane–Spencer 2611.28533 prove |A+A| ≥ |A|^{3/2}/8 for subgroups with |A| < q^{2/3} in any F_q; ours sits
at the boundary, and this is a sumset lower bound, which is irrelevant here. Shkredov–Solodkova–Vyugin 1302.3839 and
Cochrane–Yip–Yoo 2608.02568 work in prime fields and give one-sided results. All of these give upper bounds on
energies or intersections, or lower bounds on sumsets. §4 shows that upper bounds are the wrong side.
Collinear-triple and incidence bounds over F_p (e.g. Macourt 1707.08268) are upper bounds aimed at smaller sets
(heuristic: for sets of size ≍ p their error terms exceed the main term |A|³/p).

### 3.5 Explicit cyclotomy [tex/abs]
* Uniform cyclotomy (Baumert–Mills–Ward 1982) needs −1 ∈ ⟨p⟩ mod m. Here m | p²+p+1 with m > 3 gives ord_m(p) = 3,
  which is odd, so −1 ∉ ⟨p⟩ (solid). It does not apply.
* Huczynska–Johnson–Paterson (D3): exact, combinatorial, the same object.
* Upper bounds (Betsumiya–Hirasaka–Komatsu–Munemasa 1109.6539; Do Duc–Leung–Schmidt 1903.07314): values ≤ ⌈k/2⌉,
  or ≤ 3 when p > √14^{k/ord_k p}, with k = |H|. These are useful only for small subgroups. Here k ≍ p², and in any
  case they are upper bounds.
* Garcia–Lorenz–Todd 2112.13886: fourth moments of Gaussian periods in F_p with k or d fixed. Not our regime (q = p³,
  both index and subgroup growing).

### 3.6 Singer orbits as blocking sets / line intersections
The arXiv queries returned nothing relevant (logs in `data/arxiv_hits_4.txt`). The literature the repo already knows
(Kestenband 1981, Ebert 1985, Fisher–Hirschfeld–Thas 1986, per W10-status and W1-B20) treats Singer subgroups of
PG(2,q²) of order q²−q+1 and their arcs and caps. No source found treats line intersections of orbits of Singer
subgroups of order ≍ p in PG(2,p), p prime (not found; a statement about what was read, not about the whole
literature).

## 4. Small checks

**4.1 Mean square of J_3 is exact (solid).** Write C_3 = D + dev, where D(h) collects the Fourier frequencies with a,
b or a+b = 0:
D(h) = [(p+1)³ + (p+1)p((m·1[h2=0] − 1) + (m·1[h3=0] − 1) + (m·1[h2=h3] − 1))]/m².
Parseval on Z_m², together with |L̂(a)|² = p for a ≠ 0, gives Σ_h dev(h)² = (m−1)(m−2)p³/m² exactly.
`scripts/meansquare_J3.py` (`data/meansquare_J3.out`) confirms this to 6 decimals and reports the maximum |dev|/mean:

| (p, m) | λ | RMS dev / mean | max dev / mean | fraction of patterns with dev > mean/2 |
|---|---|---|---|---|
| (67, 31) | 2.19 | 0.050 | 0.137 | 0 |
| (79, 43) | 1.86 | 0.057 | 0.175 | 0 |
| (211, 111) | 1.91 | 0.034 | 0.250 | 0 |
| (373, 147) | 2.54 | 0.020 | 0.086 | 0 |

The max values agree with W28 (0.254 and 0.087 at the last two). Consequences:
* At most p³/(ε²p²) = p/ε² of the ≈ m² = p²/λ² patterns have |dev| > εp. So J_3 holds for all but a fraction
  O(λ²/(ε²p)) of patterns. This is a theorem.
* Proposition S needs every pattern that the adversarial orbit set T produces, so this does not suffice.
* The identity fixes the RMS of dev over all m² patterns at (1+O(1/p))√mean (review: measured ratio 1.0000–1.0001).
  The W28 statistic "std/√mean = 0.92–0.99" is taken over generic patterns only; it is bounded by, and
  asymptotically forced by, this identity (review: 0.916, 0.960, 0.943, 0.981 at the four (p,m); the gap is the
  4–16% of Σdev² on the ≈ 3m degenerate patterns). W28's random-phase comparison is forced by the same identity,
  since it uses the same |L̂|. It is **not evidence** for J_3.
* The same Parseval computation gives RMS dev ≍ √p for every fixed j (sketch, not checked).

**4.2 Which side is needed (solver verdict; `scripts/onesided_lp.py`, `data/onesided_lp.out`).** The load X on
{1..C} has mean μ ∈ [1, C] and the first two factorial moments exact (J2, slack 10^{−3}). For 3 ≤ i ≤ j we impose
one side only. Least j making the LP infeasible for every μ on a 300-point grid:

| side | C = 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| upper only (slack 0, 0.1, 0.5) | never | never | never | never | never | never | never | never | never |
| lower only (slack 0, 0.1) | 4 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |

* "Never" means: no j up to 2C+2 excludes every μ on the grid. The j = 3 upper bound does cut μ < 2: for C = 5 the
  two-moment range [1.38, 3.63] shrinks to [1.99, 3.63], and C = 8, 12 are similar (review). Upper bounds for j ≥ 4
  add nothing on the grid. Since μ = kλ is chosen by the adversary, this does not close the family.
* Lower bounds alone help only at j = C+1, which only restates "some line has ≥ C+1 points", or at j = 4 for C = 4.
* So the inputs that sum-product and Stepanov methods could at best supply (upper bounds on the counts, even with
  sharp constants) cannot close the family.
* Two-sided asymptotics are needed, as in W28 (j0 = 4 for C ≤ 7).
* Grid scan with floating-point LP, not a certificate.

## 5. Precisely what is missing

* **(M3)** Uniformly for m | p²+p+1 with (p+1)/m ∈ [λ0, C], and for all α, β ∈ Z_m:
  Σ_{χ,η: χ^m = η^m = 1; χ, η, χη ≠ 1} χ(α)η(β) J_{F_{p³}}(χ,η) = o(m²·p).
  (Restriction to generic pairs is needed: χ = η = 1 gives J(1,1) = q − 2 ≍ λ²·m²p; pairs with exactly one trivial
  character contribute O(m) in total. Equivalently, the full sum is q + o(m²p). The condition χ|F_p^* = 1 is
  automatic, since m | N.)
  Equivalent forms:
  * max_h |dev(h)| = o(p);
  * #{x ∈ αH : 1−x ∈ βH} = (q/m²)(1 + o(1)), the F_{p³}-points of the curve αu^m + βv^m = 1 divided by m²,
    with m ≍ q^{1/3}.
* **(M4)** The analogue for 4-point patterns (generalised cyclotomic numbers of 3-term type).
* **Sizes (solid).**
  * Trivial bound for the sum in (M3): m²√q. Required saving: q^{1/6} = p^{1/2}.
  * Random phases would give m√q, a saving of p.
  * Known theorems need family size ≥ q^{1/2+ε} (ours is q^{1/3}) and do not give rates against character twists.
  * Mean square is free (§4.1); only the L^∞ form is open.
* **Heuristic.** This is a thin-family equidistribution problem below the square-root barrier: the family has size
  |\hat T(F_p)|^{1/2}, and completing it to the full family costs exactly the factor that Deligne would save. Proving
  it would be a new result in the analytic theory of Gauss sums, not a lemma. There is no sign in the literature read
  that it is within reach.

## 6. Consequences for the repo
* BARRIERS_INDEX row "Symmetry exclusion beyond K_r … Singer conditionally on Conjecture J": after this check the
  condition is an open analytic number theory problem (M3/M4), not a gap in the literature search.
* W28 Identity 4.1 is known in substance (HJP 2406.16805).
* W28's square-root-cancellation statistic is bounded by, and asymptotically forced by, an identity; not evidence (§4.1).
* No change to any c(PG(2,p)) bound.

## TRIED_LOG entry draft

### W29-conjJ-lit — Literature check for Conjecture J (Jacobi/cyclotomic equidistribution, order m ≍ p, F_{p³})
- **Wave / dir:** wave 29, 2026-12-12_wave29_conjJ_lit
- **Direction:** NO (family exclusion), literature + small checks
- **Method & exact parameters:**
  - About 20 arXiv API queries: Jacobi/Gauss sums equidistribution, cyclotomic numbers, Gaussian periods,
    multiplicative subgroups / additive energy / Stepanov, collinear triples, Singer orbits / blocking. Several were
    rate-limited; logs are in data/.
  - TeX read: Huczynska–Johnson–Paterson 2406.16805 §3–5; Forey–Fresán–Kowalski 2109.11961 (horizontal
    equidistribution section).
  - Abstracts: 1305.3405, 1809.04286, 2005.14358, 2207.12439, 1109.6539, 1903.07314, 2112.13886, 2611.28533,
    1302.3839, 2401.04756, 0705.4573, 2608.02568, 1707.08268, 1910.08572.
  - Checks: gauss_period_check.py at (67,31), (79,43), (23,553); meansquare_J3.py at (67,31), (79,43), (211,111),
    (373,147); onesided_lp.py for C = 4..12, slack 0–0.5, 300-point μ grid.
- **Outcome:**
  - No theorem proves J_3 or J_4 for m ≍ p.
  - Weil is vacuous: in the open range m ≥ (p+1)/C, the error √q ≍ p^{3/2} exceeds the main term ≍ p.
  - Jacobi-sum equidistribution (Katz–Zheng, LZZ, Xi, Lu–Zheng, Rojas-León) needs |X||Y| ≫ q or |X| ≥ q^{1/2+ε};
    ours is |X| = |Y| ≍ q^{1/3}, and it needs character-twisted sums with saving q^{1/6}.
  - FFK states that p → ∞ equidistribution is "not yet known" for tori of dimension ≥ 2.
  - Sum-product/Stepanov give one-sided bounds in other size ranges (Stepanov: p^{4/3} vs true size p).
  - Uniform cyclotomy is inapplicable (ord_m p = 3 is odd).
  - Known in substance: C_3 = cyclotomic numbers via Singer lines (HJP 2406.16805).
  - Not found in the repo, solid: L(γ) = (η_γ + d)/p (Gaussian periods); T has no proper F_p-subtori.
  - Not found in the repo, solid: the mean-square form Σ_h dev² = (m−1)(m−2)p³/m² is exact (checked to 6
    decimals). W28's std/√mean (generic patterns, 0.92–0.99) is bounded by, and asymptotically forced by, this
    identity, so it is not evidence; J_3 fails on at most a fraction O(λ²/(ε²p)) of patterns.
  - Solver verdict: upper bounds on factorial moments never exclude the whole μ-grid (C = 4..12; the j = 3 upper
    bound cuts μ < 2, e.g. C = 5: [1.38, 3.63] → [1.99, 3.63]); lower bounds only at j = C+1 (j = 4 for C = 4).
    Since μ is adversarial, two-sided asymptotics are needed.
  - Gaussian periods have |η_γ| ≍ p = q^{1/3} (D1), far below √q; only Gauss sums have modulus √q. Stepanov-type
    bounds are prime-field results and unavailable in F_{p³}.
  - Reviewed adversarially (review.md): GO after R1–R5 (Gaussian-period modulus, (M3) restricted to generic pairs,
    W28 statistic wording, one-sided LP cut); ROUTE TO PROOF: no confirmed.
- **Why it stopped:** finished. The missing statement (M3) is an L^∞, character-twisted, power-saving (q^{1/6})
  equidistribution of Jacobi sums of F_{p³} over generic pairs of m-torsion characters (χ, η, χη ≠ 1; family size q^{1/3}),
  plus (M4) for 4-point patterns. It is below every known threshold.
- **Untried variants:**
  - Look for exceptional-pattern structure: is the set of patterns with |dev| > εp additively structured, so that an
    adversarial T could not live in it? This would combine with §4.1.
  - Exact rational LP certificate for the one-sided table.
  - Search the Fermat-curve literature (Garcia–Voloch type bounds over F_{p³} for degree m | (q−1)/(p−1)); upper
    bounds only, so §4.2 predicts no help.
  - MathSciNet/journal-only sources (not reachable here).
