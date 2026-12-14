# Wave 37, lens "mine the polynomial method over prime fields" (W37-mine-polynomial)

Date: 2026-12-12. Direction: literature (NO side), plus one reformulation and two small computations.

Status: research memo, reviewed (review.md); catalogue accurate in substance, Proposition R verified, review errors
E1–E5 corrected below (marked "corrected after review"). ROUTE TO PROOF: no. No tool found acts at the window centre |S| ≈ 2p..Cp.
Each primality-using polynomial tool needs at least one of these hypotheses:
- (H1) size below 3(p+1)/2;
- (H2) a long secant or Rédei type, i.e. a pencil covered exactly once;
- (H3) few "wrong" lines modulo p (defect ≲ p^{3/2});
- (H4) a size near the top, |S| ≈ (C−1)p.

A (1..C)-set at the centre satisfies none of the four.

Labels: **solid** (proved here, or quoted from a text that was read), **heuristic**, **data**.

Read status of each source:
- [notes]: Herranz, *Lacunary polynomials over finite fields*, course notes of S. Ball's 2002 UPC course. Read in full from Ball's UPC page.
- [slides]: Ball, *The maximum weight of a linear code*, talk slides (Brussels 2012). Read in full.
- [zb]: zbMATH Open review, read through the zbMATH API.
- [arXiv]: full text read.
- [abs]: abstract only.
- [mem]: standard statement not checked against a text here.

Only my own summaries and exact statements with citations are kept here. No third-party text is stored.

Context. BARRIERS_INDEX rows "Rédei discriminant", "Literature survey (wave 30)", "Prime-field direction rigidity (wave 31)",
"Ball–Blokhuis–Mazzocca (wave 31)", "Mod-p codes (wave 26)", "Ball's t-fold prime bound on the dual set U (wave 28)",
"Counting modulo primes / Chevalley–Warning (wave 31)", and W10-polymult (DKSS multiplicities, Theorem A) already cover
most single tools. This memo adds four things:
- the exact statements and size ranges, collected in one place;
- what Ball 1996 Thm 2(ii) and Ball–Blokhuis 2013 give for (1..C)-sets;
- the k mod p stability and two-colouring theorems of the Budapest group, checked against a (1..C)-set;
- the characteristic-0 (root-of-unity) Rédei polynomial, written as an exact Fourier-dual reformulation of
  blocking (Proposition R), and its scalar content computed (§3).

## 0. Summary

| # | Tool | Size / regime where it acts | Uses primality? | Acts at the centre? |
|---|---|---|---|---|
| T1 | Rédei, lacunary X^p + g over F_p | polynomials with a gap; geometrically \|S∖ℓ\| ≈ p | yes (q = p^h: weaker bound, Thm 2.2 of [notes]) | no (H2) |
| T2 | Blokhuis 1994 | \|B\| < 3(p+1)/2 | yes (fails at q = p², Baer) | no (H1) |
| T3 | Lovász–Schrijver 1981 | p points, (p+3)/2 directions | yes | no (H2) |
| T4 | BBBSS 1999 / Ball 2003 | q points (graph of a function) | stated for all q; at q = p only the rigid case | no (H2) |
| T5 | Gács 2003 | p points, < ⌊2(p−1)/3⌋+1 directions | yes | no (H2) |
| T6 | Szőnyi 1996/1999 (p − n points; extension) | ≤ p points | first part prime-only; extension all q | no (H2) |
| T7 | Di Benedetto–Solymosi–White 2021 | \|A×B\| < p | yes | no (H1-type: below p) |
| T8 | Ball–Gács–Sziklai 2008 (pair of functions) | p points in AG(3,p) | yes | no (H2) |
| T9 | Ball 1996, t-fold blocking sets | Thm 2(i) t < p/2; Thm 2(ii) t > p/2 | yes (p > 3 prime) | no: (i) is H1 for t = 1; (ii) applied to the complement is H4 |
| T10 | Ball–Blokhuis 1996, double blocking | 2-fold sets | bound depends on q = p^{2d+1} | not applicable (S is 1-fold) |
| T11 | Blokhuis–Storme–Szőnyi 1999 | t-fold, t small | best for square q | not applicable |
| T12 | Szőnyi 1997 (1 mod p) | \|B\| < 3(q+1)/2 | statement for all q; vacuous at q = p | no (H1) |
| T13 | Blokhuis–Pellikaan–Szőnyi 1997; Gács–Sziklai–Szőnyi; almost-Rédei classification | \|B∖ℓ\| ∈ (p, p+√p/2) | prime refinements | no (H2) |
| T14 | Szőnyi–Weiner 2018 (k mod p multisets) | defect δ < (√q/2)(q+1) | all q; stronger for prime | no (H3) |
| T15 | Blokhuis–Markó–Szőnyi 2026, two-colourings | ≤ max{3p+1, 4p−22} or < d√p(p+1) unbalanced lines | yes (prime-order theorems) | no (H3) |
| T16 | Ball–Blokhuis 2013, maximum weight (root-of-unity Rédei) | affine arcs near (r−1)p+1 | yes | no (H4; §3) |
| T17 | Sets of even / odd type; stability (Szőnyi–Weiner, Blokhuis–Szőnyi–Weiner, Adriaensen) | q even only | – | void for odd p (§2.6) |
| T18 | Csajbók 2016, bisecants of Rédei type; semiovals; few odd-secants | sets of size q + k, k small | partly | no (H1/H2) |
| T19 | Biró 2000 (polynomials taking two values on F_p^*) | degree < p | yes | no (needs a forced low degree) |
| T20 | Héger–Nagy 2025, f-avoiding sets (Nullstellensatz + permanent) | one forbidden value per line | modular version | no: needs C ≥ q (W30-lit-typeset) |
| T21 | Alon–Füredi; Ball–Serra punctured Nullstellensatz; Brink / Chevalley–Warning with restricted variables | affine covering, solution counts | field-agnostic, or mod p | no: same degree wall (§2.9) |
| T22 | DKSS multiplicities | Kakeya-type lower bounds on \|S\| | field-agnostic | no (W10-polymult Theorem A; Fact Z of W30) |

**New in this memo (solid):** Proposition R (§3) and its two scalar consequences, computed:
- the upper-load scalar criterion excludes exactly the affine sizes n > (C−1)p+1 (p = 11, 13, 17, 31; C = 4, 5, 6, 8);
- the lower-load scalar criterion is automatic for n ≥ p (by Lucas's theorem).

So the characteristic-0 Rédei polynomial gives no size information in the window either. What it adds is an exact algebraic
encoding: blocking is equivalent to constancy of signed subset-sum counts along pencils. Its use would need exactly the
missing "bounded loads ⇒ structure" step.

## 1. Setting

S ⊂ PG(2,p) is a (1..C)-set if 1 ≤ x_L := |S∩L| ≤ C for every line L. Let s = |S|, N = p²+p+1, and C < p/2.

The window:
- s ≥ 3(p+1)/2 by T2;
- (corrected after review) no repo result removes s ≤ 2p: an earlier draft said "the repo's Lemma Δ(ii) and W17
  remove s ≤ 2p", which is false. Lemma Δ(ii) is the squarefreeness of G, and W17 Thm 1(a) says s ≤ 2p ⇒ G
  squarefree; neither excludes sizes (Klein set: s = 21 < 2p at p = 11; BBW 12-set at p = 7; the open sizes 24–26
  at p = 13, 30–34 at p = 17, 34–38 at p = 19 in results/counting). The lower end stays 3(p+1)/2, trimmed only by
  W1-A05 and W28-p6;
- for minimal S, s ≤ 1 + (C−1)(p+1), and T9/T16 sharpen this to s ≤ (C−1)p + 1 + x_ℓ for every line ℓ (§2.4).

"Acts at the centre" means two things. The hypothesis of the tool can be met by S itself or by a canonically derived object
(complement, dual set, S∖ℓ, the per-pencil load vectors) when s ∈ [2p, (C−1)p]. And the conclusion is not already implied
by the two moment identities Σx_L = s(p+1) and Σx_L(x_L−1) = s(s−1).

## 2. The tools

### 2.1 Rédei's lacunary theorem over F_p (T1) [notes, Thm 2.1 and 2.2; Rédei 1970/1973]
- **Statement.** Let f = X^p + g ∈ F_p[X] split into linear factors over F_p, with deg g < p. Then g is constant, or
  g = −X, or deg g ≥ (p+1)/2. Equality deg g = (p+1)/2 forces f = X^p + αX^{(p+1)/2} + βX up to X ↦ X + a ([notes] p. 3).
- **q = p^h ([notes] Thm 2.2).** Let e be maximal with f ∈ F_q[X^{p^e}]. Then deg g ≥ p^e⌈(q/p^e + 1)/(p^e + 1)⌉, unless
  f = (X+c)^q or g = −X. This is weaker; the gap allows subfield (trace) examples.
- **Use / range.** It applies to the Rédei polynomial of a pencil only when the polynomial has degree about p, i.e.
  |S∖ℓ| ≈ p: Rédei-type sets, or sets of size < 3(p+1)/2 (Blokhuis's proof, [notes] Thm 4.2). At the centre the pencil
  polynomial has degree 2p..Cp and no gap. This is the "2/3 barrier" row of BARRIERS_INDEX and W2-footprint.

### 2.2 Blokhuis 1994 (T2) [notes, Thm 4.2 with proof; Combinatorica 14 (1994) 111–114]
- **Statement.** p prime, B a blocking set of PG(2,p) containing no line ⇒ |B| ≥ 3(p+1)/2.
- **Proof shape (read).** Put |B| = p+k+1 with a tangent at infinity. Then R(X,Y) = ∏(X + aY + b) =
  (X^p−X)G + (Y^p−Y)H with deg G = k and deg H ≤ k. The top homogeneous part gives f = X^p g + h, a polynomial that splits
  into linear factors, and f | (Xg+h)(h′g − g′h). So either k ≥ (p+1)/2, or (gh^{p−1})′ = 0, which forces p-th powers
  and hence k ≥ p or a full line.
- **Primality.** Used in "p-th power ⇒ degree ≥ p": over F_q the obstruction is a q-th power and √q appears (Baer).
- **Range.** |B| < 3(p+1)/2 only.

### 2.3 Directions (T3–T8)
- **T3, Lovász–Schrijver [zb 0535.51009; notes Thm 5.1].** A set of p non-collinear points of AG(2,p) determines at least
  (p+3)/2 directions, with equality iff it is affinely equivalent to the graph of x^{(p+1)/2}.
- **T4, Blokhuis–Ball–Brouwer–Storme–Szőnyi [zb 0945.51002; JCTA 86 (1999) 187–196] and Ball [zb 1045.51004; JCTA 104
  (2003) 341–350].** Let U be the graph of f: F_q → F_q, q = p^n, with N directions. Let e be maximal such that every
  secant meets U in a multiple of p^e points. Then one of the following holds:
  - e = 0 and (q+3)/2 ≤ N ≤ q+1;
  - p^e ≥ 2 [Ball 2003 removes the BBBSS exception p^e = 2], e | n, and q/p^e + 1 ≤ N ≤ (q−1)/(p^e−1);
  - e = n and N = 1.

  If p^e > 2, U is F_{p^e}-linear. At q = p only the first and last cases exist.
- **T5, Gács [zb 1050.51006; Combinatorica 23 (2003) 585–598].** p prime, U a set of p points of AG(2,p). Then U is a
  line, or N = (p+3)/2 (Lovász–Schrijver example), or N ≥ ⌊2(p−1)/3⌋ + 1. The bound is nearly sharp (examples with
  2(p−1)/3 + 2 directions for p ≡ 1 mod 3). [notes] quotes ⌈2(q−1)/3⌉ + 1; the zbMATH form is quoted here.
- **T6, Szőnyi [zb 0852.51006; JCTA 74 (1996) 141–146; survey zb 0952.11027, Discrete Math. 208/209 (1999) 557–575].**
  - (a) A set of p − n points of AG(2,p), p prime, n ≥ 0, is contained in a line or determines at least (p+3−n)/2
    directions.
  - (b) For any q: a set of q − n points with n ≤ √q/2 that determines fewer than (q+1)/2 directions extends to a q-set
    determining the same directions.
- **T7, Di Benedetto–Solymosi–White [arXiv:2001.06994, abs; Combinatorica 2021].** A, B ⊂ F_p with |A|, |B| ≥ 2 and
  |A||B| < p. Then A × B determines at least |A||B| − min{|A|,|B|} + 2 directions (tight). The tool is the Rédei
  polynomial with Szőnyi's extension.
- **T8, Ball–Gács–Sziklai [zb 1142.11081; JCTA 115 (2008) 505–516].** p prime. Suppose f(x) + a g(x) + b is a permutation
  polynomial of F_p for more than (2s+1)(2s+p)/2 pairs (a,b), where s = ⌈(p−1)/6⌉. Then f = c g + d x + e.
- **Range for (1..C)-sets.** All of T3–T8 need a set of at most p points in the affine part, or exact transversal
  structure (H2). W31-directions showed that the reduction "(1..C)-set ⇒ transversal with ≥ (p−1)/2 undetermined
  directions" is circular. It measured ν ≤ 3 on about 3,300 prime flags. Nothing new here.

### 2.4 Multiple blocking sets and arcs (T9–T11) and what they give for (1..C)-sets
- **T9, Ball [zb 0904.51002; J. London Math. Soc. (2) 54 (1996) 581–593].**
  - Thm 1 (all q): a t-fold blocking set containing no line has at least tq + √(tq) + 1 points.
  - Thm 2 (p > 3 prime), part (i): if t < p/2 then |B| ≥ (t + ½)(p+1).
  - Thm 2, part (ii): if t > p/2 then |B| ≥ (t+1)p.
  - Here a t-fold blocking set meets every line in ≥ t points, and some line in exactly t. Via complements, m_n(2,q) and
    the minimum size of a (q+1−n)-fold blocking set are equivalent.
- **Consequence for a (1..C)-set (solid, one line).** The complement T = PG(2,p) ∖ S is a t-fold blocking set with
  t = p+1−max x_L ≥ p+1−C > p/2. Thm 2(ii) gives N − s ≥ (p+2−C)p, i.e. **s ≤ (C−1)p + 1**.
  - This gains C−1 over the trivial s ≤ (C−1)(p+1) + 1.
  - It is a statement about the **top** of the window (H4).
  - Thm 2(i) with t = 1 is T2 (H1). The derived dual set U of W28-p6 is ⌈T/3⌉-fold for every s (corrected after
    review); only its line-freeness (for minimal S) needs s ≤ 2p+1, and W37-mine-blocking Result A shows that
    line-freeness is not needed for t ≥ 2.
- **T10, Ball–Blokhuis [zb 0896.51008; FFA 2 (1996) 125–137].** A double blocking set of PG(2,q) has:
  - for q a square > 16: |S| ≥ 2q + 2√q + 2;
  - for 3 < q = p^{2d+1}: |S| ≥ 2q + p^d⌈(p^{d+1}+1)/(p^d+1)⌉ + 2. At d = 0 (q = p) this reads 2p + ⌈(p+1)/2⌉ + 2.

  A (1..C)-set is not 2-fold (it has tangents: every point of a minimal S lies on one), so this does not apply.
- **T11, Blokhuis–Storme–Szőnyi [zb 0940.51007; J. London Math. Soc. 60 (1999) 321–332] [zb + abs].** Lower bounds for
  sets with ≥ t points on every line, from a lacunary theorem when the derivative vanishes. They are sharp for square q and
  small t (unions of disjoint Baer subplanes). Not applicable (t = 1 for S; t > p/2 for the complement, covered by T9(ii)).

### 2.5 Small blocking sets, 1 mod p, almost Rédei (T12, T13)
- **T12, Szőnyi [zb 0912.51004; FFA 3 (1997) 187–202].** A minimal non-trivial blocking set of PG(2,q), q = p^n, with
  fewer than 3(q+1)/2 points meets every line in 1 mod p points. At q = p it is vacuous (T2). [notes] states the theorem
  with the extra hypothesis p ≥ 5; the zbMATH review has no such restriction.
- **T13, Blokhuis–Pellikaan–Szőnyi [zb 0877.51010; JCTA 78 (1997) 141–150] and the follow-up [zb 0897.51004; J. Geom.
  60 (1997) 65–73].** These treat minimal blocking sets with r points off a line, q < r < q + √q/2. In PG(2,p) the
  almost-Rédei sets of size 3(p+1)/2 have r ∈ {p, p+1, p+2}, and r = p+2 occurs only for p = 3, 5, 7. Both H1 and H2 hold.

### 2.6 Sets of even and odd type (T17), and their mod-p generalisation (T14)
- **Void for odd q (solid, elementary).** Let S have all line loads even. For P ∉ S, summing over the q+1 lines through P
  gives |S| ≡ 0 mod 2. For P ∈ S, Σ(x_L − 1) = |S| − 1 is a sum of q+1 odd numbers, which is even when q is odd, so |S|
  is odd. So S = ∅ or S = PG(2,q). The same parity count excludes nonempty proper sets of odd type for odd q. Even/odd type
  theory (Blokhuis–Szőnyi–Weiner [zb 1029.51001; DCC 29 (2003) 91–98]: a nonempty tangent-free set in PG(2,q), q even, not
  of even type, has ≥ q + 1 + √(q/6) points; Adriaensen arXiv:2302.04718 [abs]) is therefore about q = 2^h only.
- **T14, Szőnyi–Weiner, k mod p multisets [arXiv:1901.09649, full, Thm 1.1 and 3.6].**
  - Let M be a multiset in PG(2,q), 17 < q = p^h. Suppose the number δ of lines meeting M in a number of points
    ≢ k mod p satisfies δ < (√q/2)(q+1). Then some ⌈δ/(q+1)⌉ points block all these lines (Thm 1.1).
  - For q not prime there is a stronger repair statement (Thm 1.2). Thm 3.6 also covers h = 1, 2 under an extra
    hypothesis (their Property 3.5).
  - Corollary 4.10 (p > 17 prime): a codeword of C(2,p) of weight ≤ 4p − 22 is a combination of at most three lines or
    their Example 4.7.
  - **(1..C)-sets.** Since C < p, "x_L ≡ k mod p" means x_L = k. For every k, the number of lines with x_L ≠ k is
    ≥ Σ(x_L − x̄)²/(C−1)² − O(1) = Θ(p²) by the variance identity Σ(x_L − x̄)² = s·p·(1 − s/N). That is far above
    (√p/2)(p+1). So H3 fails by a factor of about √p. The multiset/mod-3 versions were tried in W28-p1; this is the
    same wall.
- **T15, Blokhuis–Markó–Szőnyi [arXiv:2610.41357, full for §1 and §5].** Colour PG(2,p) red/blue; a line is
  (r,b)-coloured (balanced) if it has exactly r red points.
  - Thm 5.13 (p ≥ 19): if at most max{3p+1, 4p−22} lines are unbalanced, the colouring is one of four explicit types:
    trivial pencil colouring, ≤ 2 switched points, r = 1 line + ≤ 3 points, the r = (p±1)/2 example 5.1, or
    (case (5), added after review: the theorem has five cases) r = 3 with the red set formed from the three sides of a
    triangle (vertices possibly switched).
  - Thm 5.18 (p prime): suppose 0 ≤ r < c√p and δ < d√p(p+1), with 8d(c+d) + (20c+28d)/√p + 19/p < 1. Then
    recolouring ≤ ⌈d√p⌉ points gives r full red lines.
  - For S = red, every value r leaves Θ(p²) unbalanced lines (same variance count). This is H3 again.

### 2.7 The root-of-unity Rédei polynomial (T16) [slides; zb 1279.51001; SIAM J. Discrete Math. 27 (2013) 575–583]
- **Statement (zb).** Let C be a linear [n,k] code over F_p, p prime, with minimum weight d and maximum weight m. Then
  m ≤ (n−d)p − e(p−1), with e ∈ {0, …, k−2} maximal such that binom(n−d, e) ≢ 0 mod p^{k−1−e}.
  - If C contains a codeword of weight n, then n ≥ d/(p−1) + d + e.
  - Geometric form [slides]: an (n, r)-arc of AG(k−1, p) (≤ r points on a hyperplane) has n ≤ (r−e)p + e. In the plane
    (k = 3, r < p) e = 1, so n ≤ (r−1)p + 1. This is Blokhuis's proof of the Lunelli–Sce conjecture, n ≤ (r−1)q + (r,q),
    specialised to q = p.
- **Method [slides].** Let η = e^{2πi/p} and f(T,x) = ∏_{s∈S}(T + η^{x·s}) over C. The loads of the parallel class x are
  the multiplicities of the roots −η^a. If loads are ≤ r, then f(T,x) | (T^p + 1)^r for every x ≠ 0. A coefficient
  identity gives an integer combination g of characters that vanishes off x = 0, so p^{k−1} | g(0), and g(0) is a binomial
  sum in |S|.
  - Primality: over F_q one must use η^{Tr(·)}, which merges p^{h−1} parallel hyperplanes into one root, so the
    divisibility becomes much weaker.
  - Ball's slides list two open questions (paraphrased after review): whether the complex Rédei polynomial of other
    affine sets with some regularity property yields new information, and how to set it up for a projective set. §3 answers this for blocking (lower load) and computes the
    scalar content for the cap (upper load).

### 2.8 Polynomials with few values (T19)
- **Biró [zb 0984.11064; FFA 6 (2000) 302–308].** p an odd prime, f ∈ F_p[X], deg f ≤ p−2, taking only two values on
  F_p^*. Then one of the following holds:
  - f = a + bX^{(p−1)/2};
  - p ≡ 1 mod 3 and f is a polynomial in X^{(p−1)/3};
  - deg f ≥ 3(p−1)/4.

  Prime-only.
- **Use.** Value-set results bite only when the interpolating polynomial is forced to have low degree. That happens for
  slope functions of graphs (Rédei type, H2). A pencil load function of a (1..C)-set takes ≤ C values, but its degree is
  not constrained by anything, so there is no foothold. (Szőnyi's own "few values" statements in the 1999 survey are
  direction statements, T6.)

### 2.9 Nullstellensatz family (T20, T21, T22)
- **T20, Héger–Nagy** (arXiv:2409.14213, read in W30-lit-typeset): the method needs Σ_ℓ |f*(ℓ)| ≤ N, i.e. C ≥ q.
- **T21, Alon–Füredi** [zb 0773.52011; Eur. J. Comb. 14 (1993) 79–83]: covering all but one vertex of {±1}^n needs n
  hyperplanes. The general form: a polynomial that is nonzero somewhere on a grid ∏A_i has many nonzeros there.
  - Ball–Serra, punctured Nullstellensatz (Combinatorica 29 (2009)) [mem]: affine and t-fold covering bounds,
    field-agnostic.
  - Brink, Chevalley with restricted variables [zb 1249.11057; Combinatorica 31 (2011) 127–130; review unavailable] and
    the ground-field improvement [zb 1479.11205; FFA 58 (2019) 216–221]: if Σ_i(|A_i| − 1) > (q−1)Σ_j deg F_j, the
    restricted solution set is not a singleton.
  - For (1..C)-sets: the 0/1 variables give Σ(|A_i| − 1) = N, while the line constraints "x_L ∉ {0, C+1, …}" cost degree
    about (p−C) per line, so Σ deg ≈ N(p−C) ≫ N. This is the same wall as T20 and W31-modcount.
- **T22, DKSS multiplicities** (Dvir–Kopparty–Saraf–Sudan, SICOMP 2013; arXiv:0901.2529): Kakeya-type lower bounds on
  |S|, capped at 3p/2 by the projective triangle (W30 Fact Z). The two-valued multiplicity argument is Cantelli plus O(1)
  (W10-polymult Theorem A).

## 3. Proposition R: the characteristic-0 Rédei polynomial of a blocking set (new here, solid)

Setting: p an odd prime and S ⊂ PG(2,p). Choose a tangent ℓ∞ with S ∩ ℓ∞ = {d0}, and work in coordinates where
ℓ∞ is the line at infinity. Let S' = S ∖ ℓ∞ ⊂ F_p², with n = |S'| = s − 1. Further:
- η = e^{2πi/p};
- for x ∈ F_p² ∖ 0, f(T,x) = ∏_{a∈S'}(T − η^{x·a});
- x0 is the nonzero functional whose level lines are the lines through d0 (the "bad pencil");
- for r ∈ {0, …, p−1} and y ∈ F_p², Φ̂_r(y) = Σ_{A⊆S', |A| ≡ r (mod p), ΣA = y} (−1)^{(|A|−r)/p} (an integer).

**Proposition R.** All lines not through d0 meet S' ⟺ for every r, the function Φ̂_r is constant on every affine line
through d0. In particular, S is a blocking set ⟺ the same condition holds, since lines through d0 meet S at d0.

*Proof.*
- The class x is a pencil; its lines are the level sets {x·a = c}. Every line of the class meets S' iff every root of
  T^p − 1 is a root of f(T,x), i.e. iff (T^p − 1) | f(T,x). Reducing f mod T^p − 1, this holds iff, for each residue
  class, the alternating sum of the coefficients in that class vanishes:
  Φ_r(x) := Σ_k (−1)^k E_{r+kp}(x) = 0 for all r, where E_i(x) = Σ_{|A|=i} η^{x·ΣA} (p odd fixes the signs).
- Φ_r(x) = Σ_y Φ̂_r(y) η^{x·y}, and the condition is Galois-invariant on each class (x ↦ tx). So "every class x ∉ ⟨x0⟩
  is fully met" ⟺ Φ_r vanishes off ⟨x0⟩ ⟺ by Fourier inversion, Φ̂_r = constant + ψ(x0·y), i.e. constant along each
  line through d0. ∎

**Checks (data, `scripts/prop_r_check.py`, `data/prop_r_check.json`).**
- On results/q7_cap4, q11_cap4 and q13_cap5 the constancy holds.
- After deleting one point that is the unique point of a line not through d0, it fails.
- Constancy along another direction fails at p = 11 and 13. At p = 7 it holds, because d0 has no second tangent there, so
  Φ_r vanishes for all x ≠ 0 and Φ̂_r is globally constant, as predicted.

**Scalar content (solid).**
- *Lower load (blocking).* Summing over y gives p | Φ_r(0) = Σ_k (−1)^k binom(n, r+kp). This is automatic for n ≥ p:
  by Lucas, with n = n1·p + n0 and r < p, binom(n, r+kp) ≡ binom(n0, r)·binom(n1, k), and Σ_k (−1)^k binom(n1, k) = 0 for
  n1 ≥ 1. So blocking alone gives no size information beyond n < p.
- *Upper load (cap C).* For x ≠ 0, f(T,x) | (T^p − 1)^C. So the power-series coefficients of (T^p − 1)^C / f(T,x) vanish
  in degrees m > Cp − n, and Ball–Blokhuis integrality gives p² | [T^m] (T^p − 1)^C (T − 1)^{−n} for all m > Cp − n.
  `scripts/bb_scalar.py` (`data/bb_scalar.json`) checked this with m running over a window of length 3p² for
  p ∈ {11, 13, 17, 31} and C ∈ {4, 5, 6, 8}. The excluded sizes are **exactly n ∈ [(C−1)p + 2, Cp]**, which is the arc
  bound n ≤ (C−1)p + 1 (T16, and T9(ii) via complements). Every size in the window passes.
- *Joint use.* Two-sided divisibility per pencil, (T^p − 1) | f | (T^p − 1)^C, is just the conjunction of the two. The
  joint coefficient conditions are the conjunction too, because (T^p − 1)^{C−1} / (f/(T^p − 1)) = (T^p − 1)^C / f.

**Reading.**
- Proposition R is an exact reformulation (equivalent to blocking), not a lever.
- The full (1..C) condition becomes: in the group ring Z[Z][F_p²], with F = ∏_{a∈S'}(1 + Z[a]), every quotient map
  π_H: F_p² → F_p²/H ≅ Z/p (H a line through 0) sends F to ∏_{c∈Z/p}(1 + Z[c])^{n_c} with n_c ∈ [1, C] (or [0, C−1] for
  the pencil of d0).
- The root-of-unity encoding is prime-specific: for q = p^h, η^{Tr} merges lines. The group-ring statement itself is
  field-agnostic in form. So primality enters through the encoding, not through the problem.
- (heuristic) A NO proof along this line would have to show that ∏(1 + Z[a]) cannot have all p+1 projections "flat with
  multiplicities in [1,C]" when C is fixed. That is again a "bounded loads ⇒ additive structure of S'" statement
  (Barrier F of W30-sumproduct).
- Novelty: this was not found stated in the sources read. It is a routine Fourier step after Ball–Blokhuis 2013, so
  treat it as probably folklore.

## 4. Conclusion (heuristic synthesis, backed by §2)

Every primality-using polynomial tool found has its hypothesis in H1–H4. Each has a sharp threshold, and the
(1..C)-sets at the centre are far from it:
- H1: size < 3(p+1)/2, while the centre has s ≥ 2p;
- H2: an exact cover of one pencil, impossible for |S∖ℓ| > p (W31);
- H3: defect < (√p/2)(p+1) lines, while the centre has Θ(p²) by the variance identity;
- H4: s ≈ (C−1)p (T9(ii), T16, §3), while the centre has s ≤ (C−1)p − Ω(p).

The scalar content of the most flexible prime-only tool (T16, the root-of-unity Rédei polynomial) is computed in §3 and
lies entirely at H4. Its structural content is an exact reformulation (Proposition R), with no inequality attached.
This matches the BARRIERS_INDEX joint conclusion: the missing step is "bounded loads ⇒ intermediate-scale structure",
and no polynomial-method source supplies it.

## 5. Searches and sources (2026-12-12)

- zbMATH Open API (`scripts/zbmath_reviews.py`; metadata in `data/zbmath_meta_*.json`; review texts were read in local
  scratch only): 26 title queries; reviews read for T3–T6, T8–T13, T16, T19, T21, BSW03, Hirschfeld–Szőnyi 1991, and
  Adriaensen–Szőnyi–Weiner.
- Ball's UPC page: the course notes [notes] and four talk slide sets (only [slides] was relevant).
- arXiv (`scripts/arxiv_q.py`, `data/arxiv_*.json`): 1901.09649, 2610.41357, 1504.06748 (theorem list), 2302.04718
  (abstract), 2411.19201 (W31 already), 2001.06994 (abstract), 1407.5638 (title only).
- Unpaywall / OpenAlex (`scripts/oa_lookup.py`, `data/oa_lookup.json`): open-access locations. Most classical papers are
  on sciencedirect, which answered 403 to scripted requests; the Elsevier open-archive PDFs were therefore not read.
- Not reachable: web.cs.elte.hu (TLS reset by the server, even after the host was allowed), research.tue.nl (not
  allowed). scholar.archive.org and Semantic Scholar were rate-limited and returned nothing.
- (Corrected after review: Ball 1996 is available as the author preprint on Ball's UPC page,
  simeon.michael.ball/blocking.pdf, and was read in W37-mine-blocking.) Not read, worth a library copy: Blokhuis–Storme–
  Szőnyi 1999 (prime-order content); Ball–Blokhuis 2013 §3 (the general congruence, to see whether a two-sided version
  is stated); Sziklai's book manuscript *Polynomials in finite geometry* (ELTE page).

## 6. Files

- `scripts/oa_lookup.py`: Crossref / Unpaywall / OpenAlex metadata.
- `scripts/zbmath_reviews.py`: zbMATH API. Repo output is metadata only; review text goes to a scratch directory given
  as an argument.
- `scripts/arxiv_q.py`: arXiv API search.
- `scripts/bb_scalar.py`: §3 upper-load scalar criterion. `python3 bb_scalar.py 11,13,17,31 4,5,6,8` takes about 1 CPU-min.
- `scripts/prop_r_check.py`: Proposition R on witnesses. Run from the repo root:
  `python3 notes/research/2026-12-12_wave37_mine_polynomial/scripts/prop_r_check.py 13 results/q13_cap5.txt`.
- `data/`: JSON metadata and the two computed outputs.

## 7. TRIED_LOG entry draft

```
### W37-mine-polynomial — Polynomial-method tools over prime fields: statements, ranges, primality; root-of-unity Rédei
- **Wave / dir:** wave 37, 2026-12-12_wave37_mine_polynomial
- **Direction:** literature (NO side) + reformulation + data
- **Method & exact parameters:** zbMATH reviews / course notes / arXiv full texts for Rédei, Blokhuis 1994, Lovász–Schrijver, BBBSS, Ball 2003, Gács 2003, Szőnyi 1996/1997/1999, DSW 2021, Ball–Gács–Sziklai 2008, Ball 1996 (multiple blocking sets and arcs), Ball–Blokhuis 1996 (double), Blokhuis–Storme–Szőnyi 1999, Blokhuis–Pellikaan–Szőnyi 1997, Szőnyi–Weiner k mod p (1901.09649), Blokhuis–Markó–Szőnyi (2610.41357), Ball–Blokhuis 2013 (maximum weight, root-of-unity Rédei), Biró 2000, BSW03, Alon–Füredi, Brink, Héger–Nagy, DKSS. Computation: Ball–Blokhuis scalar p²-criterion for affine sets with ≤ C per line, p ∈ {11,13,17,31}, C ∈ {4,5,6,8} (bb_scalar.py, ~1 CPU-min); Proposition R checked on q7_cap4, q11_cap4, q13_cap5 and damaged copies (prop_r_check.py).
- **Outcome:** 22 tools catalogued with exact statements and ranges. Every prime-only tool needs H1 (|S| < 3(p+1)/2), H2 (exact pencil cover / Rédei type), H3 (defect < (√p/2)(p+1) lines: Szőnyi–Weiner, Blokhuis–Markó–Szőnyi) or H4 (|S| ≈ (C−1)p: Ball 1996 Thm 2(ii) on the complement gives s ≤ (C−1)p+1; Ball–Blokhuis 2013). New: Proposition R (solid): with a tangent at d0, blocking ⟺ the signed subset-sum counts Σ_{|A|≡r mod p, ΣA=y} (−1)^{(|A|−r)/p} are constant along every line through d0 (exact Fourier dual of (T^p−1) | f(T,x)); its scalar content is automatic for n ≥ p (Lucas); the cap side excludes exactly n > (C−1)p+1 (computed). Sets of even/odd type are void for odd q.
- **Why it stopped:** finished; no tool acts at the centre; the root-of-unity Rédei polynomial is an exact reformulation whose scalar content is the top-of-window arc bound.
- **Untried variants:** group-ring form of the (1..C) condition (all p+1 projections of ∏(1+Z[a]) flat with multiplicities in [1,C]) as a target for an additive-structure argument; read Ball–Blokhuis 2013 §3 (Ball 1996 was read in W37-mine-blocking); ELTE sources (Sziklai's book) once web.cs.elte.hu answers.
```

## 8. BARRIERS_INDEX row draft

| Polynomial method over prime fields, mined (Rédei/Blokhuis/LS/BBBSS/Gács/Szőnyi; Ball t-fold and arcs; Szőnyi–Weiner k mod p; Blokhuis–Markó–Szőnyi; Ball–Blokhuis root-of-unity Rédei; Nullstellensatz family) (wave 37) | no route: every prime-only tool needs \|S\| < 3(p+1)/2, an exact pencil cover, defect < (√p/2)(p+1) lines, or \|S\| ≈ (C−1)p (Ball 1996 Thm 2(ii) on the complement: s ≤ (C−1)p+1); Proposition R (blocking ⟺ signed subset-sum counts constant along lines through a tangent point) is an exact reformulation, scalar content automatic (blocking) or top-of-window (cap: excludes exactly n > (C−1)p+1, computed) | 2026-12-12_wave37_mine_polynomial |

(Corrected after review: the dual set U of W28-p6 is ⌈T/3⌉-fold for every s, and Ball's bound applies to it on the whole window, W37-mine-blocking Result A.)
