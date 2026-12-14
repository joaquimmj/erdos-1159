# Wave 35 — Pseudorandomness / theoretical-CS lens on #1159

Status: research memo, reviewed (review.md); no route to proof: the parabola-pencil barrier is the known Paley-domination Weil bound (only new: factor-2 sharpening cap ≥ 2n_q), Prop. 3.1 repeats W30/W32, and zero-error two-sided list recovery is NO itself.

Directory: `notes/research/2026-12-12_wave35_pseudorandom/` (memo.md, scripts/, data/).
TRIED_LOG id: **W35-pseudorandom**. Labels: **solid** (proved here or standard with a reference), **heuristic**, **refuted**, **data**.

Scope check before starting: `TRIED_LOG.md` and `BARRIERS_INDEX.md` contain no entry on subspace-evasive sets, subspace designs, extractors/dispersers, list decoding / list recovery of Reed–Solomon codes or linear hashing. (Correction, review: Paley domination is already in the repo: W9-construct-C1 Lemma L5, known from Szőnyi 1992, Ughi 1988, AGY arXiv:2510.15332; W31-ultra-approx Prop. 4; W26-ergodic-bands for quadratic bands; W13-kestenband Lemma W and BARRIERS row 62 use the same Weil template.) The closest rows are W3-bohr (Bohr sets), W30-sumproduct / Barrier F-energy (sum-product), W32-program-search and open item 22 (order-sparse band atoms), W31 direction rigidity (Rédei, Lovász–Schrijver), W24 (spectral/moments) and AGY (bounded-complexity families). Those rows are used, not redone.

## 0. Summary

1. **Dictionary (solid, elementary).** A (1..C)-set is simultaneously (a) a hitting set for lines that is C-line-evasive; (b) a received word for list *recovery* of the Reed–Solomon code RS_q[q,2] (codewords = non-vertical lines) with input lists of size ≤ C, such that *every* codeword agrees in 1..C positions ("zero-error, covering" list recovery); (c) a point set that is perfectly load-balanced (all buckets hit, ≤ C per bucket) by *every* member of the linear hash family h_m(x,y) = y − mx, together with the vertical hash; (d) a weak (2, C) subspace design of 1-dimensional subspaces of F_q³ that is in addition hitting; (e) a fibre of a "C-bounded line disperser" if one asks for a partition. In every case TCS studies only one of the two halves (evasive *or* hitting) or a relaxation with error ≥ q^{−1/2}.
2. **Family barrier (solid; known reformulation + factor-2 sharpening): parabola pencils = bounded-degree domination in the Paley digraph.** For S(A) = {(x, x² + a) : a ∈ A} plus points at infinity, all line loads reduce exactly to a 1-D quantity L(β) = Σ_{a∈4A}(1 + χ(β − a)) (Prop. 2.1, brute-force checked at q = 9, 13, 27, 31). By the Weil e.c. lemma the family has cap ≥ 2n_q, n_q = max{n : n·2ⁿ ≤ √q} = (1/2)log₂q − log₂log₂q + O(1), i.e. **cap ≥ log₂ q − 2 log₂log₂ q − O(1)** (Theorem 2.3), for every choice of A, intervals included. The K-part (K ≥ n_q + 1) is W9-construct-C1 L5 / W31-ultra-approx Prop. 4 (Szőnyi, Ughi, AGY); the only new step is ε ≡ +1, which gives cap ≥ 2n_q instead of n_q + 1. The quadratic case of open item 22 (band atoms {|rep(y) − rep(f(x))| < K}, deg f = 2) is already settled by L5 / W26-ergodic-bands / W31 Prop. 4; Thm 2.3 sharpens the constant. Exact family optima (exhaustive): q = 9 → **4** (= c(PG(2,9))), 13 → 6, 27 → 8, 31 → 8; search upper bounds up to p = 499 in §2.4.
3. **The YES mechanism at 3^r is the TCS "subspace-polynomial" mechanism (solid).** The Bruen–Fisher set is the list-recovery word L_x = {x³, −x³}: x ↦ x³ − mx is F₃-linear, so the agreement with a codeword is 0, 1 or 3 per graph, and it is a *permutation* (agreement exactly 1) for every non-square m; −1 being a non-square (r odd) makes the two graphs cover complementary slope classes (Prop. 3.1; verified at q = 27: agreements {1,2,3,4}, none 0; agreement 2 on the lines with m = 0, b ≠ 0, and 3 on the lines through (0,0) with m ≠ 0). The F₃-linear argument is already in W30-sumproduct, the W30-incidence review and W32-vosper-critical Prop. K; the new element is only the coding-theory name. It is the mechanism behind the low-characteristic list-size lower bounds of Ben-Sasson–Kopparty–Radhakrishnan, and shows the same low-vs-prime characteristic dichotomy as arXiv 2610.15815 (binary fields, BCH/quadratic forms) and 2611.07607. At primes the same lists give P(agreement 0) ≈ 1/9 (data 0.10–0.12 for p = 101..499: independent S₃ fibres, i.e. AGY). The prime-field obstruction to such a word is Rédei/Lovász–Schrijver direction theory, already exhausted in W31.
4. **Regime barrier (solid).** Every TCS theorem that uses primality or large characteristic (BCPZZ "hidden-derivative" list decoding of prime-field RS codes up to capacity, Bourgain's prime-field extractors / sum-product, Burgess) acts at agreement ≥ γq, at agreement ≥ √|S| (Johnson/Guruswami–Sudan), or with error ≥ q^{−ε}; the window centre needs agreement ≤ C and zero error. A (1..C)-set of size s has at least s(s−1)/(C(C−1)) > q²/C² lines with load ≥ 2 (Prop. 4.1; ≥ 4q²/C² when s ≥ 2q, e.g. at C = 4), so list-size statements are vacuous there, and the "zero list + covering" property that is needed is not a list-decoding statement. The field-agnostic tools (spectral mixing, polynomial method, Dvir–Lovett / Sudakov–Tomon evasive sets, large-field affine extractors) hold at q = 3^r and so cannot give NO.
5. **ROUTE TO PROOF: no** (§6).

## 1. Dictionary

Coordinates: affine points (x, y) ∈ F_q², points at infinity (m) for slopes m ∈ F_q and (∞) for the vertical direction; ℓ∞ the line at infinity. For S ⊂ PG(2,q) write S_aff = S ∩ AG(2,q), S∞ = S ∩ ℓ∞, L_x = {y : (x,y) ∈ S}.

**Prop. 1.1 (RS list-recovery form; solid, by definition).** For c(x) = mx + b let agr(c) = #{x : c(x) ∈ L_x} = |S_aff ∩ {y = mx + b}|. S is a (1..C)-set iff
 (i) 1 ≤ |L_x| + [(∞) ∈ S∞] ≤ C for all x (vertical lines);
 (ii) 1 ≤ agr(c) + [(m) ∈ S∞] ≤ C for every codeword c = mx + b of RS_q[q, 2];
 (iii) 1 ≤ |S∞| ≤ C.
So the upper half of (ii) is list recovery with input lists of size ≤ C, agreement C+1 and *output list size 0*; the lower half says the lists form a covering of the code (no codeword is missed).

**Prop. 1.2 (linear hashing form; solid).** For each slope m the map h_m(x,y) = y − mx sends S_aff to F_q with fibre sizes |S ∩ {y = mx + b}|. Hence S is a (1..C)-set iff every h_m (and the vertical projection) is surjective on S_aff up to the correction by S∞, with all fibres ≤ C. Linear hashing results (Alon–Dietzfelbinger–Miltersen–Petrank–Tardos) bound E_h max-load for *every fixed set* under a *random* h; here one set must be good for *all* h simultaneously, the opposite quantifier; their lower-bound sets do not transfer.

**Prop. 1.3 (subspace designs; solid).** Identify points with 1-dim subspaces of F_q³ and lines with 2-dim subspaces W. "Σ_{P∈S} dim(P ∩ W) ≤ C for all W" is the weak (2, C)-subspace-design property of Guruswami–Kopparty / Guruswami–Xing; it is exactly the C-arc condition. Subspace-design theory has no hitting requirement; its constructions (moment curve / folded RS, function fields: arXiv 2604.13431, 2610.36215) give point sets on bounded-degree curves.

**Prop. 1.4 (evasive sets in the plane; solid).** The Dvir–Lovett construction (arXiv 1110.5696) and the random-algebraic construction of Sudakov–Tomon (arXiv 2207.13077) give, in dimension d = 2 and k = 1, sets contained in the common zero set of bounded-degree polynomials, i.e. in a bounded-degree curve, with line intersection bounded by Bézout. Such sets are never blocking for p > p₀ (AGY, the wave-25 bounded-union-of-curves row). The composition trick of arXiv 2611.14909 (subspace-design code over a subfield ∘ local evasive set) needs a proper subfield, which F_p does not have.

**Prop. 1.5 (dispersers; solid).** A map f : PG(2,q) → [M] whose restriction to every line is onto with fibres ≤ C is the same as a partition of the plane into M (1..C)-sets ("C-resolution"), a strengthening of #1159. A uniformly random f with M = (q+1)/t has each colour missing a given line with probability ≈ e^{−t}; a union bound over q² lines and M colours needs t ≈ 3 ln q, so the random C-resolution has C = Θ(log q). Disperser lower bounds of Radhakrishnan–Ta-Shma type are for arbitrary source families and do not see the line structure. No TCS result gives zero-error line dispersers with output length log q − O(1).

## 2. Parabola pencils: an exact 1-D reduction and the Paley e.c. barrier

### 2.1 Reduction

Let q be odd, χ the quadratic character (χ(0) = 0), A ⊂ F_q with |A| = K, A' = 4A, and

  S(A) = {(x, x² + a) : x ∈ F_q, a ∈ A} ∪ S∞,  S∞ ⊂ ℓ∞, 1 ≤ |S∞| ≤ C < q.

Put L(β) = Σ_{a∈A'} (1 + χ(β − a)).

**Prop. 2.1 (solid).** The loads of S(A) are: K + [(∞) ∈ S∞] on vertical lines; |S∞| on ℓ∞; and L(m² + 4b) + [(m) ∈ S∞] on y = mx + b.
*Proof.* y = mx + b meets y = x² + a where x² − mx + (a − b) = 0, which has 1 + χ(m² − 4(a − b)) = 1 + χ((m² + 4b) − 4a) solutions; the parabolas are disjoint, and S(A) ∩ AG(2,q) has Kq points. ∎
Checked by brute force over all lines of PG(2,q) (S∞ = {(∞)}, random A) at q = 9, 13, 27, 31 (`scripts/pencil.py check`): formula and brute force agree.

With S∞ = {(∞)} the family is a (1..C)-set iff K + 1 ≤ C and 1 ≤ L(β) ≤ C for all β. In graph language (q ≡ 1 mod 4, Paley graph P_q; for q ≡ 3 mod 4 the Paley tournament): L(β) = 2·deg_{A'}(β) + [β ∈ A'], where deg_{A'}(β) is the number of Paley neighbours of β in A'. So:

**Cor. 2.2 (solid).** The parabola-pencil family has a (1..C)-set iff the Paley graph (tournament) of order q has a set A' with |A'| ≤ C − 1 that dominates (every β ∉ A' has ≥ 1 neighbour in A') and has bounded degree into it (β ∉ A' has ≤ ⌊C/2⌋ neighbours in A', β ∈ A' has ≤ ⌊(C−1)/2⌋). Translates of A along y, and every affine change (x, y) ↦ (x, y + ux + v), give the same family: "bands" {(x,y) : y − f(x) ∈ A} with f quadratic are included.

### 2.2 The e.c. barrier

**Lemma W (Weil; standard, e.g. Bollobás, Random Graphs, §13.2).** Let B ⊂ F_q, |B| = n ≥ 1, ε ∈ {±1}^B, N_ε = #{x ∉ B : χ(x − b) = ε_b ∀ b ∈ B}. Then
 N_ε ≥ q/2ⁿ − (n/2 − 1 + 2^{−n})√q − n/2.
*Proof.* For x ∉ B the indicator is 2^{−n}Π_b(1 + ε_bχ(x − b)); for x ∈ B this product is between 0 and 1/2. Expand over T ⊆ B: T = ∅ gives q, |T| = 1 gives 0, |T| = t ≥ 2 gives at most (t − 1)√q (Weil, squarefree polynomial of degree t). Σ_{t≥2} C(n,t)(t − 1) = n2^{n−1} − 2ⁿ + 1. ∎
Hence N_ε > 0 whenever n·2ⁿ ≤ √q (and q ≥ 9). Let n_q = max{n ≥ 1 : n·2ⁿ ≤ √q}; n_q = (1/2)log₂q − log₂log₂q + O(1).

**Theorem 2.3 (solid).** If S(A) ∪ S∞ (any S∞ with 1 ≤ |S∞| ≤ C < q) is a (1..C)-set in PG(2,q), q odd, then K ≥ n_q + 1 and C ≥ 2n_q. In particular C ≥ log₂ q − 2 log₂log₂ q − O(1).
*Proof.* If K ≤ n_q, Lemma W with B = A', ε ≡ −1 gives β with L(β) = 0; pick a slope m with (m) ∉ S∞ (|S∞| < q) and b = (β − m²)/4: this line misses S. So K > n_q. Take B ⊂ A' with |B| = n_q and ε ≡ +1: some β ∉ B has χ(β − b) = 1 for b ∈ B, so L(β) ≥ 2n_q, and every line y = mx + (β − m²)/4 carries ≥ 2n_q points. ∎

Remarks.
- The bound is asymptotic: n_q ≥ 2 needs q ≥ 64, n_q ≥ 3 needs q ≥ 576. The exact data below are much larger than 2n_q.
- It holds for every odd q, including 3^r. This is consistent: the pencil family is *not* the Bruen–Fisher family, and §2.4 shows it has cap 8 already at q = 27.
- Compared with AGY: AGY says bounded unions of curves fail for p > p₀. Theorem 2.3 says this K-curve family needs K > n_q ≍ (1/2)log₂q curves and has cap ≥ log₂q(1 − o(1)) ≈ 1.44 ln q. (Corrected in review.) This family lower bound exceeds the fitted first-moment slope 1.05 ln p recorded in the repo, but not its local slopes (up to 1.6), and it lies below the caps that random and greedy constructions actually reach (≈ 2.2–2.3 ln p and 1.75–2.04 ln p, W1-B02-greedy). It does not show that the family is worse than random; the only evidence that it is weaker than the best known witnesses is the empirical data of §2.4.
- **Order structure (primality-specific, open item 22).** For A' an interval (a band of consecutive shifts), blocking needs every window of K consecutive elements (step 1 after scaling by 1/4) to contain a residue or 0. So K > h(p), the longest run of quadratic non-residues, and K = h(p) + 1 gives cap ≤ max(K + 1, 2K) = 2h(p) + 2. This matches the Abbott–Liu bound "cap < 2h(p) + 3" quoted in PRIOR_ART.md. We have not read Abbott–Liu, so the identification of their construction with the band is **heuristic**. Graham–Ringrose bound the least non-residue from below, which gives a long run of residues; a run of non-residues of length h(p) ≥ c·log p·logloglog p follows for infinitely many p ≡ 3 mod 4 (multiply by −1, with the congruence imposed in GR). For those p interval bands are even weaker than Theorem 2.3 (heuristic as to the exact GR statement with the congruence). The prime-field interval structure enters here, but only in the YES direction and with the wrong sign. (Interval bands with quadratic φ were already treated in W26-ergodic-bands.)
- **Double-line pencils (sketch).** For a pencil ⟨Q, ℓ²⟩ the discriminant of (Q − aℓ²)|_L is affine in a, for every line L (computed: the a² terms cancel). So the loads are Σ_a(1 + χ(u_L a + v_L)) and the same e.c. argument applies once the lines realise enough ratios v_L/u_L in both square classes. This is not checked beyond the parabola case.
- **Higher degree (heuristic).** For bands {y − f(x) ∈ A} with deg f = d ≥ 3, the load of y = mx + b is #{x : f(x) − mx − b ∈ A}. A line is missed iff b + A avoids the value set of f − mx. Chebotarev in the K-fold fibre product predicts P(miss) ≈ ρ_d^K (ρ_d ≈ 1/e), so K ≳ 2 ln q / ln(1/ρ_d). A proof needs product-monodromy fullness for K ≍ log q shifts, with error d^{O(K)}√q, so it covers only K ≤ c_d log q. Not attempted.

### 2.3 Why q = 9 is special

The exact optimum at q = 9 is cap 4 with A' = {0, 1+t, 2+2t} = F₃·(1+t) in F₉ = F₃[t]/(t²+1), an F₃-line (`scripts/subspace_pencil.py 9`: 2 of the 4 F₃-lines give cap 4, the other two give cap 5, the whole field gives cap 10). At q = 27 no F₃-subspace works (lines: blocking fails, min load 0; planes: cap 12). This is again additive (subfield-type) structure at a small 3-power, with no prime analogue.

### 2.4 Data (family optimum; `data/exact_pencil.txt`, `data/pencil_search*.txt`)

| q | exact family optimum (exhaustive, cap ≥ K+1 makes K ≤ cap−2 enough) | min blocking K | search upper bound | known c or repo best | 2n_q (Thm 2.3) |
|---|---|---|---|---|---|
| 9 | **4** (K = 3) | 3 | 4 | c = 4 | 2 |
| 13 | **6** | 3 | – | c = 5 (repo q = 13 cap-4 exclusion, `results/q13_cap4_status.md`) | 2 |
| 27 | **8** | 4 | 8 | c = 4 | 2 |
| 31 | **8** | 4 | 8 | ≤ 6 (Singer-orbit witness, PRIOR_ART) | 2 |
| 61 | – | – | 8 (7 not found; witness re-checked by brute force on all lines, `data/verify_q61.txt`) | ≤ 8 (repo) | 2 |
| 101 | – | – | 10 (9 not found) | ≤ 8 (repo) | 4 |
| 199 | – | – | 10 (9 not found) | ≤ 8 (repo) | 4 |
| 307 | – | – | 10 (lower C not tried) | ≤ 8 (repo) | 4 |
| 401 | – | – | 10 (lower C not tried) | ≤ 8 (repo) | 4 |
| 461 | – | – | 12 (in `data/`, lower C not listed) | ≤ 8 (repo) | 4 |
| 499 | – | – | 12 (10, 11 not found) | ≤ 9 (repo, cap 9 up to 1229) | 4 |

Search: ascending min-conflicts on the 1-D problem, 20–25 s per value of C, one core at nice 19. "not found" is not evidence of nonexistence. Exact rows: exhaustive with 0 ∈ A' (translation), all K ≤ 7 at q = 27, 31 and K ≤ 6 at q = 9, 13 (sufficient, since cap ≥ K + 1). The family search bound equals the repo witness at p = 61 (8 = 8) and is above it at p ≥ 101.

S∞ = {(∞)} is optimal within the family (review): Σ_β L(β) = Kq, so max L ≥ K; with S∞ = {(m₀)} the cap is max(K, max L + 1) ≥ max(K + 1, max L); and any β with L(β) = 0 forces q slopes into S∞.

## 3. Bruen–Fisher as a subspace-polynomial received word

**Prop. 3.1 (solid).** Let q = 3^r, r odd, L_x = {x³, −x³}, S = graph(x³) ∪ graph(−x³) ∪ {(∞)} (2q points). Then S is a (1..4)-set. (Not new in the repo: the same F₃-linear argument is in W30-sumproduct, the W30-incidence review and W32-vosper-critical Prop. K.)
*Proof.* x ↦ x³ − mx is F₃-linear with kernel {0} ∪ {x : x² = m}: size 3 if m is a non-zero square and 1 otherwise (including m = 0). The roots of x³ − mx = b form a coset of the kernel or are empty, and the map is a bijection (a permutation) exactly when m is not a non-zero square. The graph of −x³ meets y = mx + b where x³ − (−m)x = −b. Since r is odd, −1 is a non-square, so for m ≠ 0 exactly one of m, −m is a square. One graph therefore meets the line exactly once, the other in 0 or 3 points, so the sum is 1 or 4, except for b = 0, where both graphs pass through (0,0) and the shared point is counted once: agreement 3 (corrected in review). For m = 0 both maps are bijections, giving agreement 2, or 1 when b = 0 (the graphs share only (0,0)). So the agreements lie in {1, 2, 3, 4}, never 0. Vertical lines have 2 affine points (1 at x = 0) plus (∞); ℓ∞ has 1 point. ∎
Check (`scripts/bf_list.py 27`): agreement histogram over the 729 non-vertical lines {1: 469, 2: 26, 3: 26, 4: 208}, none 0.

This is the BKR / Guruswami–Rudra mechanism: agreements of codewords with a received word built from linearised (subspace) polynomials are quantised to {0} ∪ {p^j}, and permutation behaviour on a whole square class is free. The recent RS literature records the same characteristic dichotomy for list *sizes*: superpolynomial lists over binary and low-characteristic extension fields (arXiv 2610.15815, which works over binary fields with BCH weight enumerators and quadratic forms, not subspace polynomials; 2611.07607, subspace-polynomial attribution not verified beyond the abstract), against polynomial lists up to capacity over prime fields (BCPZZ; arXiv 2609.05870, 2609.08005, 2610.08610). The #1159 YES at q = 3^r is the "perfect" extreme of the low-characteristic side.

At primes the same lists behave generically (`data/bf_list.txt`, P(agreement 0) over all q² non-vertical lines):

| p | 31 | 101 | 307 | 499 | (q = 9, r even) |
|---|---|---|---|---|---|
| P(0) | 0.146 | 0.118 | 0.100 | 0.117 | 0.198 |
| max | 6 | 6 | 6 | 6 | 5 |

The Chebotarev prediction for two independent S₃ fibres is (1/3)² = 0.111. In F_p the only linearised polynomials are linear. The prime-field replacement ("f − mx is a permutation for many m") is capped by Rédei / Lovász–Schrijver at (p − 1)/2 slopes for non-linear f, and W31 showed the needed strengthening is equivalent to NO. So the TCS view adds a name, not a lever.

## 4. Regime barrier and transfer filter

**Prop. 4.1 (solid).** If S is a (1..C)-set with s points, then #{L : |S ∩ L| ≥ 2} ≥ s(s − 1)/(C(C − 1)). Unconditionally s ≥ q + 1 (the lines through a point off S partition S), so this is ≥ q(q+1)/(C(C−1)) > q²/C². For s ≥ 2q it is ≥ 4q²/C² (up to 1 + O(1/q)); s ≥ 2q is known from the variance count only at C = 4 (for large C the variance bound gives s ≳ q(1 + 1/C)).
*Proof.* Σ_L |S∩L|(|S∩L| − 1) = s(s − 1), and each term is ≤ C(C − 1). ∎
Consequence: in the RS_q[q,2] reading, Θ(q²) codewords agree with the received word in ≥ k = 2 positions. Every list-recovery bound in the literature (list size poly(n) or O(1)) needs agreement ≥ √(Σ|L_x|) ≥ √q (Johnson / Guruswami–Sudan) or ≥ γn (capacity, BCPZZ); in our regime it is false or vacuous. What #1159 needs (no codeword with agreement > C, *and* none with agreement 0) is a zero-error two-sided statement, outside list decoding.

**Heuristic 4.2 (square-root resolution).** A construction whose blocking is certified by a uniform discrepancy bound |S ∩ L| = s/(q+1) + O(E) with E from Weil/Deligne (E ≍ √q, attained on a positive proportion of lines by Sato–Tate) needs s/(q+1) > E, i.e. s ≳ q^{3/2}, and then has cap ≳ √q. Sum-product / Bourgain-type estimates give E = s/q · q^{−ε}, again useless for zero error at s ≍ q. This is the TCS form of "everything stops at intermediate scale": all quantitative pseudorandomness bounds are relative-error bounds; the window centre needs absolute error < 1 per line.

**Transfer filter (solid as bookkeeping).** A tool whose theorem holds for q = 3^r, r odd, cannot prove NO, because the Bruen–Fisher set exists there.

| Tool | Field dependence | Scale it controls | Can it give NO? |
|---|---|---|---|
| Expander mixing / spectral (λ = √q) | none | second moment | no (= W24 moments) |
| Polynomial method: Dvir–Lovett, Sudakov–Tomon evasive sets, Alon–Füredi, Kakeya/Nikodym | none | Bézout / degree | no; YES side gives curves (AGY) |
| Large-field affine extractors (Gabizon–Raz, DeVos–Gabizon) | none (q large) | error ≥ q^{−1/2} | no |
| Paley e.c. / domination (known: W9-construct-C1 L5, W31-ultra-approx Prop. 4; factor 2 here) | none | log q | family barrier only (Thm 2.3) |
| Bourgain (–Dvir–Leeman) prime-field extractors, two-source Paley extractor | prime field (sum-product) | error p^{−ε} | no: relative error; W30 meta-barrier (sum-product also holds in F_{3^r}, r prime) |
| BCPZZ hidden-derivative list decoding | large characteristic | agreement ≥ γn | no: Prop. 4.1 regime |
| Subspace-polynomial list lower bounds (BKR, 2610.15815, 2611.07607) | low characteristic | – | YES-side mechanism at 3^r (Prop. 3.1) |
| Burgess, Graham–Ringrose (interval structure) | prime field, order | runs of non-residues | YES-direction only, interval bands weaker than Thm 2.3 (§2.2) |

## 5. Literature read (abstracts or main statements)

Dvir–Lovett 1110.5696; Sudakov–Tomon 2207.13077 (evasive sets, d fixed); 2611.14909 (explicit evasive sets via subspace designs, composition over a subfield); 2604.13431 (rank extractors, weak subspace designs, strong blocking sets: near-optimal explicit constructions for *non-prime* q, weaker for prime fields: the same subfield dichotomy, no impossibility result); 2611.07607 and 2610.15815 (RS list-size lower bounds, low characteristic vs prime fields); 2609.05870, 2609.08005, 2610.08610, 2511.05176 (prime-field / large-characteristic RS list decoding up to capacity and deterministic Guruswami–Sudan); 2105.14754 (RS beyond Johnson for random evaluation sets); 2211.14497 (extractors for images of varieties). None of them considers sets that are both hitting and line-evasive in a plane, and none gives a statement at agreement O(1). Novelty (corrected in review): Prop. 2.1, Cor. 2.2 and Thm 2.3 are a known reformulation (W9-construct-C1 L5 = Szőnyi 1992, Ughi 1988, AGY; W31-ultra-approx Prop. 4; W26-ergodic-bands; Szőnyi's parabola construction, dossier C04) plus a factor-2 sharpening (cap ≥ 2n_q instead of ≥ n_q + 1) and the explicit bounded-degree half of Cor. 2.2. AGY already gives "≥ c₀ log q conics needed". The e.c. lemma and the Paley domination bound γ(P_q) ≥ (1/2 − o(1))log₂ q are classical. The BKR reading of Bruen–Fisher (Prop. 3.1) is a reformulation of W30-sumproduct / W32-vosper-critical Prop. K; its novelty is only as a viewpoint.

## 6. Verdict

ROUTE TO PROOF: **no**. On the YES side, every explicit pseudorandom object from the lens either is a bounded-degree variety (evasive sets, subspace designs: killed by AGY) or a character-defined level-set family. For the latter Theorem 2.3 (a known bound, sharpened by a factor 2) gives cap ≥ log₂q(1 − o(1)) in the quadratic case, and the higher-degree case is heuristically similar; this does not show the family is worse than random. The 3^r YES mechanism is identified as the subspace-polynomial mechanism, which has no prime analogue beyond Rédei/Lovász–Schrijver (W31). On the NO side, the TCS tools that see primality or large characteristic (BCPZZ, Bourgain, Burgess) operate at agreement ≥ √q or γq, or at relative error q^{−ε}. Prop. 4.1 shows the window centre lies outside these regimes, and the remaining tools are field-agnostic, hence valid at 3^r. The lens repeats, in coding language, the repo-wide conclusion "bounded loads ⇒ intermediate-scale structure" without supplying the missing intermediate-scale input. A zero-error "two-sided list recovery" theorem for RS_p[p,2] with input lists of size ≤ C would be exactly NO. A multiplicity/derivative attack at agreement O(1) is the Rédei polynomial with multiplicities (Lemma Δ / Szőnyi–Weiner), on which BARRIERS_INDEX row 75 is a no-route verdict; compare with it first: this is likely a repeat.

## 7. Scripts and reproduction

- `scripts/gf.py`: GF(p), GF(9), GF(27) tables and PG(2,q) incidence.
- `scripts/pencil.py check q K seed`: brute-force check of Prop. 2.1. `pencil.py search q C0 secs seed`: ascending min-conflicts on the 1-D problem.
- `scripts/exact_pencil.py q Kmax`: exhaustive family optimum (0 ∈ A').
- `scripts/subspace_pencil.py q`: F₃-subspace A' at q = 9, 27.
- `scripts/bf_list.py q ...`: agreement histograms for the lists {±x³}.
Total compute about 14 CPU-min, nice 19.

## 8. TRIED_LOG entry draft

### W35-pseudorandom — Pseudorandomness / TCS lens: evasive sets, subspace designs, extractors, RS list recovery, Paley e.c.
- **Wave / dir:** wave 35, `2026-12-12_wave35_pseudorandom/` (memo.md; scripts/gf.py, pencil.py, exact_pencil.py, subspace_pencil.py, bf_list.py; data/)
- **Direction:** both (YES families from explicit pseudorandom objects; NO via TCS lower-bound tools)
- **Method & exact parameters:**
  - Dictionary: (1..C)-set = hitting + C-evasive = zero-error covering list recovery of RS_q[q,2] with input lists ≤ C = perfect balancing by every linear hash y − mx = hitting weak (2,C) subspace design.
  - Parabola pencils S(A) = ∪_{a∈A}{y = x² + a} ∪ S∞: exact 1-D reduction L(β) = Σ_{a∈4A}(1 + χ(β − a)) (brute-force checked q = 9, 13, 27, 31); Paley e.c. (Weil) barrier.
  - Exhaustive family optimum q = 9, 13 (K ≤ 6) and 27, 31 (K ≤ 7); min-conflicts search p = 61..499 (20–25 s per C).
  - Bruen–Fisher read as the subspace-polynomial received word {±x³}; same lists at p = 31..499.
  - arXiv reading: 1110.5696, 2207.13077, 2611.14909, 2604.13431, 2611.07607, 2610.15815, 2609.05870, 2609.08005, 2610.08610, 2105.14754, 2211.14497.
- **Outcome:**
  - Solid, KNOWN + factor 2: Thm 2.3, parabola-pencil cap ≥ 2n_q, n_q = max{n : n2ⁿ ≤ √q} ~ (1/2)log₂q, so cap ≥ log₂q − 2log₂log₂q − O(1) for every A (bands and intervals included). The K-part is W9-construct-C1 L5 (Szőnyi, Ughi, AGY) / W31-ultra-approx Prop. 4 / W26-ergodic-bands; the new piece is cap ≥ 2n_q instead of n_q + 1. Item 22 for quadratic f was already settled by those entries. Family = bounded-degree domination in the Paley graph (Cor. 2.2). Not "worse than random": random/greedy caps are 1.75–2.3 ln p, above 1.44 ln q.
  - Data: exact family optimum 4 / 6 / 8 / 8 at q = 9 / 13 / 27 / 31 (q = 9 optimum is an F₃-line, cap 4 = c(PG(2,9))); search upper bounds 8 / 10 / 10 / 10 / 10 / 12 / 12 at p = 61 / 101 / 199 / 307 / 401 / 461 / 499, equal to the repo witness at p = 61 (8 = 8) and above it at p ≥ 101 (cap 8 up to 461, cap 9 up to 1229).
  - Solid, REPEAT (W30-sumproduct, W32-vosper-critical Prop. K): Prop. 3.1, Bruen–Fisher = permutation on a square class + kernel 3 on the other (subspace polynomials); agreements {1, 2, 3, 4}, never 0; at primes P(agreement 0) = 0.100–0.146 ≈ 1/9 (p = 31..499).
  - Solid: Prop. 4.1 regime barrier (≥ s(s−1)/(C(C−1)) > q²/C² lines of load ≥ 2; 4q²/C² only when s ≥ 2q, e.g. C = 4), so list-decoding bounds (Johnson, BCPZZ capacity) are vacuous at the window centre. Heuristic: Weil/sum-product certified constructions need |S| ≳ q^{3/2}.
  - Interval bands match the Abbott–Liu bound 2h(p)+3 (identification heuristic, AL unread).
- **Why it stopped:** finished. No TCS tool acts at agreement O(1) with zero error. The primality-sensitive ones (BCPZZ, Bourgain, Burgess) control only scales ≥ √q or relative errors, and the field-agnostic ones hold at 3^r.
- **Untried variants:**
  - Double-line conic pencils ⟨Q, ℓ²⟩ (sketch in §2.2) and general conic pencils (quadratic discriminant in the parameter).
  - Higher-degree bands with a product-monodromy proof for K ≍ log q shifts.
  - A two-sided (zero-list + covering) list-recovery theorem for RS_p[p,2] via hidden derivatives at agreement O(1); this would be NO itself, and it is the Rédei-with-multiplicities machinery (Lemma Δ, BARRIERS_INDEX row 75): compare first, likely a repeat.
  - Exact Paley bounded-degree domination numbers for q ≤ 100.
