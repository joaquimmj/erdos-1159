# W37-mine-blocking: prime-only lemmas on LARGE blocking sets (|S| ~ 1.5p .. Cp) in PG(2,p)

Status: research memo, reviewed (review.md); Result A and Lemma W verified, no route to proof; after cross-checking
with W1-A05 Thm 1(B)/(C) only 19 of the 185 sizes are new (count corrected after review).

Date: 2026-12-12. Branch dev. Read before writing: `notes/research/BARRIERS_INDEX.md`,
`TRIED_LOG.md` (W28-p6 and W30 rows), `notes/research/2026-12-12_wave30_lit_typeset/memo.md`,
`notes/research/2026-12-12_wave28_p6_cap4prime/memo.md`.
Sibling memo: `notes/research/2026-12-12_wave37_mine_polynomial/memo.md` (items T1-T22, classes H1-H4).
This memo does not repeat T1-T22. It adds the large-size and multiple-blocking literature and
reports two bookkeeping results, A and B, which come out of reading Ball 1996 in full.

Notation (as in W28-p6): S is a (1..C)-set, s = |S|, T = s - p - 1, x_L = |L ∩ S|.
U = {lines L : x_L >= 2} is a dual t-fold blocking set with t = ⌈T/3⌉ (W28-p6 Lemma 1, cap 4).

## 0. Verdict

- No prime-only lemma in the literature controls a blocking set of size ~2p..Cp unless it is
  already t-fold with small t, already has small defect (Szőnyi-Weiner / codeword range), or is
  already a graph-of-function or direction set.
- The obstruction to "bounded loads ⇒ structure" (BARRIERS_INDEX) is unchanged.
- New and useful:
  - (A) Ball's t-fold prime bound has no line-free hypothesis for t >= 2. W28-p6 Prop 3
    therefore holds on the whole cap-4 window. Against W1-A05 Thm 2 alone it removes 185 extra
    top-of-window sizes over 71 primes 13 <= p <= 397, but (corrected after review) 166 of these are
    already excluded by W1-A05 Thm 1(B)/(C): only 19 are new, all with T ≡ 1 (mod 3) and p ≡ 2 (mod 3)
    (the W28-p6 case-B gain, now valid on the upper half too).
  - (B) The dual multiset W = Σ(x_L - 1)[L] is always a weighted T mod p set of fixed size, so
    any "weighted Ball bound on W" is vacuous. This closes the W28-p6 untried variant.

## 1. Tool table (prime-only = needs q = p prime; "all q" = holds for every q)

Size range is stated in the paper's own parameter, then translated to our s where that makes sense.

| # | Statement (exact hypotheses) | Citation | Range | Prime-only? | Acts on our S? |
|---|---|---|---|---|---|
| B1 | B t-fold blocking set in PG(2,p), p > 3 prime. If t < p/2 then \|B\| >= (t+1/2)(p+1); if t > p/2 then \|B\| >= (t+1)p. No line-free hypothesis is needed for t >= 2 (see A). | S. Ball, "Multiple blocking sets and arcs in finite planes", J. London Math. Soc. (2) 54 (1996) 581-593, Thm 1.2 = Thm 4.2 | all t <= p, i.e. \|B\| up to ~p² | prime (lacunary Thm 3.1 + binomials C(t-1,r) ≠ 0 mod p) | yes, on the DUAL set U (t = ⌈T/3⌉); see A |
| B2 | Lacunary step: f in F_p[X], if f(X) = X^p - ... with m > 1 then m >= (p+1)/2 (the gap statement Ball uses). | Ball 1996 Thm 3.1 | n/a | prime | internal tool only |
| B3 | Affine t-fold blocking set in AG(2,q) with (t,q) = 1 has >= (t+1)q - 1 points; hence a t-fold set in PG(2,p) containing a line has >= (t+1)p points. | Blokhuis (affine t-fold), used in Ball 1996 Thm 2.5(1) | all t | all q for the affine bound; the corollary at q = p | covers the line-containing case of B1 |
| B4 | m_n(2,p) <= (n-1)p + 1 for n <= (p+3)/2, with equality at n = (p+1)/2, (p+3)/2. Hence a (0..C)-arc in PG(2,p) has <= (C-1)p+1 points. | Ball 1996 Thm 1.3 / Cor. | arcs of size ~(n-1)p | prime | complement form already in sibling T9 |
| B5 | Double blocking sets: q < 9 ⇒ \|B\| >= 3q; q = 11, 13, 17, 19 ⇒ \|B\| >= (5q+7)/2; q = p^{2d+1} > 19 ⇒ >= 2q + p^d ⌈(p^{d+1}+1)/(p^d+1)⌉ + 2; q square ⇒ >= 2q + 2√q + 2. | Ball-Blokhuis, "On the size of a double blocking set in PG(2,q)", Finite Fields Appl. 2 (1996) 125-137 | \|B\| ~ 2.5q | prime cases are the stronger ones | only on derived double-fold objects (U at T in {4,5,6}); weaker than B1 there |
| B6 | Triple blocking sets: q = 11, 13, 17 ⇒ \|B\| >= (7q+9)/2 (plus other small cases). | S. Ball, "On the size of a triple blocking set in PG(2,q)", European J. Combin. 17 (1996) 427-435 | ~3.5q | small primes | same remark as B5 |
| B7 | Double blocking sets of size 3q-1 exist for q = 13, 16, 19, 25, 27, 31, 37, 43. Hill: a 3q-1 double blocking set with two (q-1)-secants needs q ≢ 2 mod 3. Thm 1.1: none arises from the projective triangle pair by removing 6 points and adding 5. Conj 1.3 is stated there. | B. Csajbók, T. Héger, "Double blocking sets of size 3q-1 in PG(2,q)", arXiv:1805.01267 (Contrib. Discrete Math.); p = 13 example by Braun-Kohnert-Wassermann | 3q-1 | constructive, all q | no: our S is 1-fold |
| B8 | Weighted t mod p sets: a weighted t mod p multiset B in PG(n,p) ("weights < p" is not a hypothesis of Thm 2.9 as stated in the source; harmless, W satisfies it), with t <= 3p/8 + 1 and \|B\| <= (t+1)θ_{n-k} + p - 2, has \|B\| = tθ_{n-k} and is a sum of t subspaces (Thm 2.9). A minimal weighted t-fold blocking set with \|B\| <= (t+1/2)p^k - 1/2 and t <= 3p/8 + 1 is a sum of t subspaces (Thm 1.9). | A. Blázsik, T. Héger, T. Szőnyi, arXiv:1909.02867, Thms 1.9, 2.9 | t <= 3p/8 | prime | on W gives only s > 11p/8 + 2 (weaker than Blokhuis); see B |
| B9 | Minimal t-fold blocking set of size tq + t + k' with t + k' <= (q-1)/2 meets every line in t mod p points. | Ferret, Storme, Sziklai, Weiner, Adv. Geom. 12 (2012) (t mod p) | t + k' < q/2 | all q | U: hypothesis t + k' <= (p-1)/2 fails across the window |
| B10 | Blokhuis-Lovász-Storme-Szőnyi: t-fold minimal, t + c < (q+3)/2 ⇒ t mod p intersection property. | BLSS, Combinatorica/J. Geom. line of work (2007) | small t + c | all q | same as B9 |
| B11 | δ < √(q/2)(q+1) lines that are not k mod p (multiset) ⇒ ⌈δ/(q+1)⌉ points block them (Thm 1.1, all q including prime). Thm 1.2 needs h > 1 and fails at h = 1 (De Boeck-Vandendriessche, weight 3p-3). | T. Szőnyi, Zs. Weiner, "Stability of k mod p multisets and small weight codewords of the code generated by the lines of PG(2,q)", J. Combin. Theory Ser. A 157 (2018); arXiv:1901.09649 | δ = O(q^{3/2}) | Thm 1.1 all q | no: our defect is Θ(p²) (class H3) |
| B12 | C(2,p), p > 17 prime: codewords with 2p+1 < w <= 3p+1 are sums of 3 lines or Ex. 4.7 (Thm 4.8). w <= 4p - 22 ⇒ <= 3 lines or Ex. 4.7 (Cor 4.10). There are no weights in (kq+1, (k+1)q - (3/2)k² - (5/2)k - 1) (Cor 4.9). Chouinard: no weights in [p+2, 2p-1]. FFSVW: w <= 2p + (p-1)/2 ⇒ <= 2 lines. Bagchi: the fourth weight is 3p - 3. | Szőnyi-Weiner (as B11), Thm 4.8, Cors 4.9, 4.10, Result 4.5; B. Bagchi, arXiv:1712.07391 | w <= ~4p | prime | no: no codeword of small weight is attached to S |
| B13 | Blocking set of size 3(p+1)/2 with a (p+1)/2-secant ⇒ p <= 7. A blocking set of size p+1-k (in AG) has < (k+1)(p-1) nuclei. | A. Gács, P. Sziklai, T. Szőnyi, "Two remarks on blocking sets and nuclei in planes of prime order", Des. Codes Cryptogr. 10 (1997) | s = 3(p+1)/2 | prime | only at the bottom of the 1.5p range |
| B14 | At \|B\| = 3(p+1)/2, the number of lines with <= (p-3)/2 points of B is <= 3(3p-5)/20. Follow-up: r = p+2 occurs only for p = 3, 5, 7. | A. Blokhuis, R. Pellikaan, T. Szőnyi, J. Combin. Theory Ser. A 78 (1997); follow-up in J. Geom. 60 | s = 3(p+1)/2 | prime | bottom of range only |
| B15 | p - n points of AG(2,p) are collinear or determine >= (p+3-n)/2 directions. | T. Szőnyi, Discrete Math. 208/209 (1999) | n < ~√p | prime | only on graph-type subsets |
| B16 | A set of p points of AG(2,p) that is not a line determines >= ⌊2(p-1)/3⌋ + 1 directions. | A. Gács, "On a generalization of Rédei's theorem", Combinatorica 23 (2003) | p points | prime | sibling T5 |
| B17 | S ⊂ AG(2,p) blocking at least \|S\| - (p-1)/2 and at most p-1 parallel classes completely contains a line (Cor 4.4). Also Thm 4.3, Thm 5.5 (Gács, M(φ) > (p+2)/3), Thm 5.7 / Conj 5.8, Thm 7.2. | S. Ball, "The polynomial method in Galois geometries", ch. 5 of Current Research Topics in Galois Geometry (Nova, 2012) | \|S\| <~ 3p/2 | prime | no, above ~1.5p |
| B18 | Graph of f: F_p → F_p. If I(f) > (p-1-2ε)/t + t - 2 + ε, every line meets the graph in >= I(f)+3-t or <= t-1 points (Thm 2.4). If t-1 lines each contain >= t graph points, the graph lies in their union (Thm 2.6). Conj 2.5: the graph lies on a curve of degree t-1 (proved for t = 2, 3). Here I(f) >= M(f)+1. | S. Ball, A. Gács, "On the graph of a function over a prime field whose small powers have bounded degree", European J. Combin. 30 (2009) | needs I(f) >~ 2√p | prime | only after a graph structure is found inside S |
| B19 | Number of external nuclei (seminuclear sets) <= k(q-1); Ceva configurations. | A. Blokhuis, J. Geom. 40 (1991); Ball survey Thm 6.1 | all | all q | no |
| B20 | Klein-Metsch and Harrach unique reducibility of t-fold blocking sets to minimal ones. | Klein-Metsch; Harrach (Des. Codes Cryptogr.) | small excess | all q | no |
| B21 | Spectrum of minimal blocking set sizes (constructions up to ~q√q). | Szőnyi, Gács, Weiner, J. Geom. 76 (2003) | constructive | all q | YES-side context only |
| B22 | Minimal blocking sets of size q^{1+c} exist at prime q. | arXiv:2601.19879, Thm 1.13 | large | prime (constructive) | YES-side context only |
| B23 | 0 mod r sets. | Ball, Blokhuis, Gács, Sziklai, Weiner (2007) | all | all q; trivial in prime planes | no |
| B24 | Upper bound conjecture for minimal t-fold blocking sets. | Bishnoi et al., arXiv:1705.03775; arXiv:1703.07843 | all | field-agnostic | no |
| B25 | Semi-resolving sets vs. τ2. | Héger-Takáts, arXiv:1207.5469 | ~2q..3q | all q | no |

From the sibling memo: T1-T22 cover Rédei, Blokhuis, Lovász-Schrijver, BBBSS, Gács, Szőnyi,
DSW, BGS 2008, Ball 1996 Thm 2 complement form, Ball-Blokhuis double, BSS99, Szőnyi 1 mod p,
almost-Rédei, Szőnyi-Weiner k mod p, Blokhuis-Markó-Szőnyi, Ball-Blokhuis 2013, even/odd type,
Biró, Héger-Nagy, the Nullstellensatz family and DKSS. They are not restated here.

Prime-only and acting somewhere in 1.5p..Cp:
- B1 (via U, the only one that reaches the middle and top of the window, and only as a size
  bound);
- B2 (internal to B1);
- B4 (upper bound for arcs);
- B5 and B6 (small primes);
- B8 (vacuous for us, see B);
- B12 (codewords, not applicable);
- B13 and B14 (s ≈ 1.5p only);
- B15-B18 (need graph or direction structure first).

## 2. Result A: Ball's bound applies to every t >= 2, and W28-p6 Prop 3 extends to the whole window

Read status: Ball 1996 was read in full from the author's preprint (17 pages; Thm 1.2 is
restated as Thm 4.2 on preprint p. 8; page numbers corrected after review).

**Claim A1.** For p > 3 prime and 2 <= t < p, every t-fold blocking set B of PG(2,p) has
|B| >= min((t+1/2)(p+1), (t+1)p). B need not be minimal and may contain a line.

Reason, in my words:
- Ball's proof takes a t-secant ℓ∞ (or applies B3 if none exists) and writes the affine part in
  Rédei form.
- The only point where "B contains no line" enters is the subcase m = 0 of the lacunary
  dichotomy. That subcase would put p + t - 1 > p affine points on one line, which is
  impossible for t >= 2. So for t >= 2 the hypothesis is never used.
- Independently, if B contains a line L, take L as the line at infinity. Every affine line
  meets L in exactly one point, so B \ L is an affine (t-1)-fold blocking set. B3 with t-1
  (1 <= t-1 < p, so (t-1,p) = 1) gives |B| >= (tp - 1) + (p+1) = (t+1)p. This is the content
  of Ball Thm 2.5(1).

**Claim A2 (W28-p6 Prop 3 on the full window).** Let S be a (1..4)-set in PG(2,p), p > 3 prime,
with T = s - p - 1 >= 4 and t = ⌈T/3⌉ <= p. Then |U| >= min((t+1/2)(p+1), (t+1)p), with no
minimality assumption and no restriction s <= 2p+1. Combined with 3|U| = T(p+1) + p + 2t2 + t3
this gives the lower bounds on 2t2 + t3 for every s in the window.

Computation (`scripts/prop3_fullwindow.py`, output `data/prop3_fullwindow.json`):
- The script re-runs the W28-p6 window cut with A2 and compares it against cut1 plus the old
  cut2 only.
- For 5 <= p <= 397 the extension newly excludes 185 sizes over 71 primes, all with
  s >= 2p+2, at most 4 per prime. Examples: p = 13: s = 37; p = 23: s = 58, 60;
  p = 397: s = 841, 844, 845.
- Nothing new at p = 5, 7, 11.
- The centre of the window is untouched.
- Cross-check (done in the review): W1-A05 Thm 1(B) and Thm 1(C) already exclude 166 of the 185.
  Only **19** are new, all with T ≡ 1 (mod 3) and p ≡ 2 (mod 3); e.g. p = 23: s = 58 only; p = 13
  and p = 397: none. With Thm 1(B) alone (elementary), 58 are new. Over 13 <= p <= 1009 the
  corresponding count is 70 (W37-recombine, corrected).

Sanity check (`scripts/tfold_with_line.py`, `data/tfold_with_line.json`):
- Minimum t-fold blocking sets containing a fixed line, computed with a CP-SAT run.
- p = 5: 15, 20, 25 for t = 2, 3, 4 (optimal, equal to (t+1)p).
- p = 7 and p = 11: best found 21, 28, 35 and 33, 44, 55. These are not proved optimal, and
  all are >= the bound.

## 3. Result B: the dual weighted set W is always T mod p

**Lemma W.** For any blocking set S of PG(2,p), let W = Σ_L (x_L - 1)[L], a multiset of lines.
- The dual line of a point Q has W-weight Σ_{L∋Q}(x_L - 1) = s - 1 - p + [Q∈S]p, which is T
  for Q ∉ S and T + p for Q ∈ S.
- Hence W is a weighted T mod p dual set with |W| = Σ_L(x_L - 1) = s(p+1) - N = T(p+1) + p.

Checks (`scripts/wdual_check.py`, `data/wdual_check.json`): verified on the cap-4 witnesses at
p = 7, 11, on the cap-5 witness at p = 13, and on the projective triangle at p = 7, 11, 13.

Consequences:
1. B8 (Blázsik-Héger-Szőnyi Thm 2.9, prime-only):
   - It needs T <= 3p/8 + 1 and |W| <= (T+1)(p+1) + p - 2 (W also has weights < p, which the
     source does not require).
   - Since |W| = T(p+1) + p always satisfies the size condition, the theorem would force
     |W| = T(p+1), a contradiction.
   - So it only shows T > 3p/8 + 1, i.e. s > 11p/8 + 2. This is weaker than Blokhuis
     (s >= 3(p+1)/2).
2. The projective triangle (T = (p+1)/2, W not a sum of lines) shows that no such structure
   theorem can hold at t ≈ p/2, so the method cannot be pushed into our window.
3. A "weighted Ball bound on W" (W28-p6 untried variant) is vacuous, because |W| is determined
   by s. The variant is closed.

## 4. What would be needed (unchanged, with sharper wording)

- Every prime-only tool above needs one of the following:
  - (i) a fold parameter t < p/2 together with excess < p/2 (B1, B8-B10);
  - (ii) a defect o(p^{3/2}) from a union of lines (B11, B12);
  - (iii) a graph or direction structure (B15-B18, sibling T1-T5).
- A (1..C)-set at s ≈ 2p..Cp offers none of these.
- The only bridge found is U (t ≈ T/3, a size bound only), and it is already fully used by A2.
- Done afterwards in W37-recombine A3: I(f) (B18) for the transversal graphs inside the known
  witnesses is at most 4 at primes p <= 31, against the threshold ≈ 2√p, so the Ball-Gács
  bounded-intersection dichotomy is not close to applicable.

## 5. Source read status

- Read in full (author preprints):
  - Ball 1996 (B1-B4);
  - Ball double and triple blocking sets (B5, B6);
  - Ball polynomial-method survey (B17);
  - Ball-Gács 2009 (B18);
  - Szőnyi-Weiner arXiv:1901.09649 (B11, B12);
  - Csajbók-Héger arXiv:1805.01267 (B7);
  - Blázsik-Héger-Szőnyi arXiv:1909.02867 (B8);
  - Bagchi arXiv:1712.07391;
  - Ferret-Storme-Sziklai-Weiner (B9, via real.mtak.hu).
- Reviews and abstracts only: B10, B13-B16, B19-B25 (zbMATH reviews and abstracts; metadata in
  `data/zbmath_meta.json` and `data/oa_lookup.json`).
- Not reachable: web.cs.elte.hu (timeouts), sciencedirect PDFs (403), research.tue.nl
  (challenge page).

## 6. Files

- `scripts/oa_find.py`: Crossref, Unpaywall, OpenAlex and arXiv metadata lookup for `data/queries.json`.
- `scripts/zb_reviews.py`: zbMATH metadata query; writes `data/zbmath_meta.json`.
- `scripts/prop3_fullwindow.py`: produces `data/prop3_fullwindow.json` (claim A2).
- `scripts/tfold_with_line.py`: produces `data/tfold_with_line.json` (B3 sanity check).
- `scripts/wdual_check.py`: produces `data/wdual_check.json` (Lemma W).

## 7. Draft rows

TRIED_LOG:
- W37-mine-blocking: mined the literature on large, double, triple and weighted blocking sets
  for prime-only statements.
- Found: Ball t-fold bound valid for t >= 2 with no line-free hypothesis. W28-p6 Prop 3 now
  holds on the full window; it excludes 185 top-of-window sizes (71 primes, 13 <= p <= 397)
  beyond W1-A05 Thm 2, of which only 19 are new after W1-A05 Thm 1(B)/(C) (corrected after review).
- Lemma W: Σ(x_L-1)[L] is a weighted T mod p set of fixed size. The weighted-Ball variant is
  closed (vacuous), and BHSz Thm 2.9 gives only s > 11p/8+2.
- No tool acts at the window centre.

BARRIERS_INDEX (amend the W28-p6 row):
- "Ball t-fold prime bound on U: valid for every s in the window (no line-free hypothesis for
  t >= 2). It is a size bound only and cannot reach the centre."
- New row: "weighted t mod p results (BHSz) on W: T <= 3p/8 forced; the triangle shows they
  are sharp-blocked at T ≈ p/2."
