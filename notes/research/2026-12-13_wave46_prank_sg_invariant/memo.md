# Wave 46: a characteristic-sensitive replacement of the SG core, the p-rank of the 3-rich incidence matrix

Status: research memo, reviewed (review.md); NO-GO: full p-rank rk_p(M_3) = |S| on 446/446 prime witnesses (428 independently re-checked), on random sets and on the main YES sets, so p is not special; this is a variant of W31-entropy-slicerank §2.3 and is already barred by its Prop SR4 (monotone rank ≤ |S|); Props 1–3 are standard (Smith form; Hamada / Assmus–Key), Identity 4 (formerly Prop 4) gives no kernel information. Required edits 1–10 applied.

Lens (from the W44-sg-core-bounded-kelly untried variants): replace SGcore(S) with the dimension of the
F_p-span of the incidence matrix mod p of the 3-rich lines of S (a Hamada-style p-rank). Compare the prime
witnesses, the q = 9 and q = 27 YES sets, and the KSzT 19-point F_11 set. Stop if the p-rank turns out to be
a function of the load spectrum.

**Verdict.** It is (on the data). On every prime witness in the repo (446 sets, p = 7..193, caps 4..8) the 3-rich
incidence matrix has full column rank over F_p and over Q, so p-rank = |S|. The characteristic p is not
special: for the near-square C-rich matrices, defects at l = p occur as often as at control primes l ≈ p.
On the YES side the invariant does not separate either. The Hermitian unital (q = 9), the q = 27 two-graph
set and the 22-point (1..4)-sets of PG(2,9) all have full 3-rank. Only Baer subplanes (q = 9, 16) and some
20-point q = 9 sets are deficient. ROUTE TO PROOF: no.

## 0. Repetition check

- **W26-coding-schur** (wave 26, crossdomain memo §1.2) proved that the mod-p line code C_p of PG(2,p) has
  C_p^{*2} = F_p^N and 1 ∈ C_p, so no purely mod-p code argument (p-rank, weights, MacWilliams, polynomial
  functions of loads) sees anything beyond C = 2. That result is about the code of the whole plane (or its
  Schur powers), not about the submatrix (3-rich lines of S) × S. So the present matrix is not literally
  covered, but it is covered in spirit. Identity 4 below is the corresponding (weaker) remark for this matrix.
- **W26-coding-R1** is about integer multiplicities, not ranks. There is no overlap.
- **W12-flat** is about Fourier flatness and discrepancy. There is no overlap.
- **W44-sg-core-bounded-kelly** lists this exact variant as untried.
- **W31-entropy-slicerank §2.3 (closest prior repo work; added in review).** It computed ranks of A[·,S],
  T1 = [collinear] and T2 = [distinct and collinear] (columns 1_{L∩S} − e_Q − e_R on lines with ≥ 3 points
  of S) over F_2, F_3, F_char and Q, on prime witnesses, Baer q = 9/25, the unital, cap-4 q = 9/27 sets and
  random controls, with the same outcome: full rank s on witnesses and controls, deficits only on 3^r /
  subfield sets. M_3 is a different matrix (over F_l with l > C its row space is contained in span(T2
  columns), so full T2 rank does not imply full M_3 rank), so this memo is a variant. W31's Prop SR4
  (monotone separation) already rules out separation by any rank of this type: rk M_3 is monotone in S and
  ≤ |S|. W3-supersat4 also computed F_3 ranks of (ambient) incidence matrices.

## 1. Definitions

S ⊂ PG(2,q), q = p^h, is a (1..C)-set: every line meets S in 1..C points, with C < p (C < q for q = 9, 27).
For k ≥ 2, L_k(S) is the set of lines with |L ∩ S| ≥ k. M_k is the |L_k| × |S| 0/1 incidence matrix.
"free_k" is the number of points of S on no line of L_k. For a prime l, rk_l is the rank over F_l, and the
defect is δ_l = rk_Q − rk_l ≥ 0. The lens invariant is rk_p(M_3). I also report M_C (lines with exactly the
top load), because it is close to square.

## 2. Statements and proofs

**Prop 1 (solid, standard).** δ_l(M) is the number of invariant factors in the Smith form of M that are
divisible by l. Hence δ_l > 0 only for the finitely many l that divide the gcd of the maximal minors of
some maximal-rank column set. For M_3 and M_k this gcd is a number attached to the abstract incidence
structure (S, L_k). (This holds for any integer matrix. Which lines are k-rich is itself the field
geometry, e.g. Baer subplanes or the (x, x³) core, so the field does matter through that choice.)

**Prop 2 (solid, trivial; load-arithmetic artefact).** If every row of M_k has weight ≡ 0 (mod l), then
the all-ones vector lies in ker_{F_l} M_k, so δ_l ≥ 1 whenever rk_Q is full. For M_3 with C < p, the row
weights lie in {3..C} and are nonzero mod p, so this mechanism never acts at l = p. It explains the
l = 5 defects of M_5 for the cap-5 witnesses: 241 of 420 W16 sets have δ_5(M_5) > 0, and 233 of them have
rk_Q(M_5) = |S|, where the mechanism forces δ_5 ≥ 1 (for the other 8 "explains" is too strong). It also
explains some of the l = 2 defects of M_8.

**Prop 3 (solid; Gram bound, classical in the design setting: Hamada; Lander; Assmus–Key).** Over any
field, rk M ≥ rk(MᵀM), and MᵀM = D + A. Here D = diag(r_P), r_P is the number of k-rich lines through P,
and A is the adjacency matrix of the graph "PQ is k-rich". Suppose every pair of points of S is joined by
a k-rich line (S an SG-free linear space) and r_P = r is constant. Then MᵀM = (r−1)I + J, with eigenvalues
r−1 (multiplicity n−1) and n+r−1. So δ_l ≤ 1 unless l | r−1, and δ_l = 0 unless l | (r−1)(n+r−1).
Checks (all matching the computations):
- KSzT 19-point set: r = 9, n = 19, so (r−1)(n+r−1) = 8·27. The data show δ_3 = 1 and δ_11 = 0.
- PG(2,3) Baer subplane: r = 4, n = 13, so the product is 3·16. The data show δ_3 = 6 (the rank 7 is
  Hamada's value) and δ_2 = 1.
- Hermitian unital in PG(2,9): r = 9, n = 28, so the product is 8·36. The data show δ_2 = 7 and δ_3 = 0.
  For l = 3 the Gram bound allows a defect of at most 1, and the actual defect is 0.
So for linear-space-type pieces, a defect at l = p needs p | r−1 or p | n+r−1. That is a congruence on
counts, not on geometry.

Sharper form (suggested in review, same proof: ker M ⊆ ker MᵀM): if l ∤ r−1, then δ_l ∈ {0, 1}, and δ_l = 1
iff every k-rich line meets S in a multiple of l. This gives KSzT δ_3 = 1 (all lines of size 3) and unital
δ_3 = 0 (3 ∤ 4) exactly. It is the classical fact that for p ∤ r−λ the p-rank is v or v−1 (Hamada;
Assmus–Key). At l = p with C < p, δ_p > 0 needs p | r−1, i.e. r ∈ {1, p+1}.

**Identity 4 (pencil identity; no kernel information).** Let w ∈ F_p^S and let
Rw(L) = Σ_{P∈L∩S} w_P. For every point X of PG(2,p), Σ_{L∋X} Rw(L) = W + p·w_X·[X∈S] ≡ W := Σ w (mod p).
This holds for every w, and the sum runs over all lines through X, not only 3-rich ones (the sum over the
3-rich lines through X is not W). It is an identity in w and gives no information on ker_{F_p} M_3. (The
earlier claims that restricting to 3-rich lines gives back the identity and that "the plane adds nothing to
ker M_3" are withdrawn: the Baer deficiency δ_3 = 6 and the (x, x³)-core deficiency δ_3 = 4 are char-p
geometric, so the field does affect ker M_3 through which lines are 3-rich.) Compare W26 "1 ∈ C_p".

**Heuristic 5 (not proved).** For a (1..C)-set with |S| = σp and σ ∈ [2, C], M_3 has about
p²·P(Po(σ) ≥ 3) ≍ p² rows and only σp columns, and every column has Θ(p) ones. A random-matrix count makes
an F_p-kernel vector improbable by a factor p^{−Θ(p²)}. So rk_p(M_3) = |S| is the generic value. The
reason it cannot drive a NO proof is W31-entropy-slicerank Prop SR4: rk M_3 is monotone in S and bounded by
|S|, so it cannot separate.

## 3. Numerical tests

All runs used 1 core at nice 19, about 22 CPU-minutes in total. Ranks over F_l use random compression
followed by dense elimination. rk_Q is the maximum of the ranks modulo 1000003, 999983 and 1048573.

**3.1 Prime witnesses** (`run_witnesses.py small|big`, `out/witnesses_*.txt`). The sets are: q7_cap4,
q11_cap4, q13_cap5, q17_cap5, q19_cap5; the 420 W16 cap-5 sets (p = 11..43); p41_K5; PG2_47_cap6; the K7
sets for p = 59..139; the K8 sets for p = 151..193. That is 446 blocking (1..C)-sets.
- M_3: free_3 = 0 and rk_p = rk_Q = |S| in **446/446** sets. Example: p = 193, |S| = 770, 27872 rows,
  rank 770.
- Defects of M_3 at any l < 50 (small sets) and at l ∈ {2, 3, 5, p±} (large sets), prime witnesses only:
  10 sets at l = 2, 4 sets at l = 3, 1 set at l = 41 (PG2_13_cap5_s22_1, where p = 13). There are none at
  l = p. (`summarize.py` counts over all 429 small rows, which also include the Baer, unital, q = 27
  two-graph and KSzT sets; that mixed count is 13 / 6 / 1.)
- M_C: often fewer rows than columns, so rk_Q < |S| − free in 192 sets. rk_Q < min(rows, |S| − free)
  in 12 sets. The l-defects are dominated by l = 2, 3, 5 (Prop 2).

**3.2 Is p special?** (`ell_window.py`, `out/ell_window.txt`). This covers 425 small-prime sets and every
prime l < 200. The count is the number of sets with δ_p > 0, compared with the count expected from control
primes l ∈ [p/2, 2p], l ≠ p, l > C, on the same sets:
- M_3: no l-defect at any l > 41 on any witness, so the l-window comparison ("0 at l = p, 0.00 expected")
  has no power for M_3.
- M_C: 1 at l = p (PG2_19_cap5_s47_1, δ_19 = 1), 1.39 expected (a single event; descriptive only).

Large-l defects of M_C occur at l = 11, 13, 19, 23, 29, 41, 43, 47, 61, 97. That is the pattern of random
determinant divisibility. **p is not special (data, heuristic interpretation).**

**3.3 Random controls** (`random_control.py`). These are uniformly random sets of the witness sizes
(p, |S|) = (13, 29), (23, 57), (41, 99), with 80 sets in total. All have free = 0 and rk_p = rk_Q = |S|.
So the invariant does not tell blocking sets from random sets either. (This duplicates W31's random controls
in substance.)

**3.4 YES side and the KSzT set** (`char_side.py`, `out/char_side.txt`; q = 9 sets from `gen_sets.py`, CP-SAT):

| set | n | lines in L_3 | rk_Q | defects |
|---|---|---|---|---|
| q = 9 Baer PG(2,3) (also 12 CP-SAT minima of size 13) | 13 | 13 | 13 | δ_3 = 6, δ_2 = 1 |
| q = 9 Hermitian unital | 28 | 63 | 28 | δ_2 = 7, **δ_3 = 0** |
| q = 9 CP-SAT (1..4)-sets, n = 20 | 20 | 27 / 33 | 20 | δ_3 = 2 / none; δ_2, δ_7 |
| q = 9 CP-SAT (1..4)-sets, n = 22 (2 sets) | 22 | 34 / 36 | 22 | **δ_3 = 0** |
| q = 27 two-graph + ideal point (cap 4) | 54 | 260 | 54 | δ_2 = 2, **δ_3 = 0** |
| q = 27 core {(x,x³)} (SG-free, not blocking) | 27 | 117 | 27 | δ_3 = 4 |
| q = 16 Baer PG(2,4) (cap 5) | 21 | 21 | 21 | δ_2 = 11, δ_5 = 1 |
| p = 11 KSzT 19-point set (not blocking) | 19 | 57 | 19 | δ_3 = 1, **δ_11 = 0** |

The char-p deficiency appears only on subgeometries (Baer subplanes) and on the SG-free curve core. In the
two-graph set, the 3-defect of the core disappears: the mixed 3-rich lines through both copies kill the
kernel. So the cap-4 YES set at q = 27 has full 3-rank, exactly like the prime witnesses.

## 4. Conclusion

- REFUTED as a separating invariant (data). rk_p(M_3) = |S| − free_3 = |S| on all prime witnesses, on
  random sets, on the unital, on the q = 27 YES set, on the 22-point q = 9 sets and on the KSzT set. The
  stop criterion of the lens is met: on the data, the invariant is a function of point-wise load counts.
- SOLID, standard: Props 1–3 (Smith form; row-weight congruences, never at p for M_3 since C < p; Gram
  bound / Hamada–Assmus–Key rank theorem for linear-space pieces). Identity 4 is correct but gives no
  kernel information.
- HEURISTIC: full p-rank is generic (Heuristic 5). Separation by this rank is barred by W31 Prop SR4
  (monotone, ≤ |S|). It is again the missing step "bounded loads ⇒ structure".
- Novelty: variant of W31-entropy-slicerank §2.3. Props 1–3 are standard (Smith form; Hamada / Assmus–Key
  rank theorem for p ∤ r−λ). Not found in the repo / literature read: only the M_3 data on 446 witnesses
  and the l-window count. The unital 2-rank 21 = q³ − q² + q (q = 3) is known: it agrees with the
  literature on 28-point unitals (Brouwer 1981; Jaffe–Tonchev 1998; McGuire–Tonchev–Ward 1998) and with
  W31-entropy-slicerank ("T1 rank 21/28 over F_2").

ROUTE TO PROOF: no. The p-rank of the 3-rich incidence matrix is full (= |S|) on every prime witness, on
random sets and on the main YES sets (unital, q = 27 two-graph); it is a monotone rank already barred by
W31 Prop SR4.

## 5. Reproduction

From `scripts/` (pg2.py and constructions.py are copied unchanged from the wave-44 SG-core directory):
`python3 run_witnesses.py small; python3 run_witnesses.py big; python3 summarize.py small big;
python3 ell_window.py; python3 random_control.py; python3 gen_sets.py 9 4 12 10 1;
python3 gen_sets.py 9 4 12 8 2 16,18,20,22,24,26; python3 char_side.py`.
Outputs are in `out/`. The `.txt` files hold one JSON object per set, and the `.json` files hold the same
rows.

## TRIED_LOG entry draft

### W46-prank-sg-invariant — p-rank of the 3-rich incidence matrix as a characteristic-sensitive SG-core replacement
- **Wave / dir:** wave 46, `2026-12-13_wave46_prank_sg_invariant/` (memo.md, review.md; scripts/prank.py, run_witnesses.py, summarize.py, ell_window.py, random_control.py, gen_sets.py, char_side.py, plus pg2.py and constructions.py from wave 44; out/)
- **Direction:** NO (invariant search) / barrier; variant of W31-entropy-slicerank §2.3
- **Method & exact parameters:** M_k = (k-rich lines of S) × S, 0/1. rk_l for primes l via random compression plus elimination; rk_Q = max of the ranks modulo three primes near 10^6. Sets: 446 prime blocking witnesses (p = 7..193; W16 cap-5 ×420, q7/11/13/17/19, p41_K5, p47 cap 6, K7 p = 59..139, K8 p = 151..193); 80 random sets; q = 9 Baer, unital and 16 CP-SAT (1..4)-sets; q = 27 two-graph and its 27-point core; q = 16 Baer; KSzT 19-point F_11 set. l-window test: all l < 200 against l = p on 425 sets. About 22 CPU-min, 1 core, nice 19.
- **Outcome:** reviewed: rk_p(M_3) = rk_Q = |S| (free_3 = 0) in 446/446 prime witnesses (428 independently re-checked) and 80/80 random sets. p is not special: M_3 has no l-defect for any l > 41 on any witness (so the l-window test has no power for M_3); M_C has 1 set with δ_p > 0 (1.39 expected; descriptive). M_3 defects at small l (witnesses only): 10 at l = 2, 4 at l = 3, 1 at l = 41. The YES sets do not separate: unital q = 9, two-graph q = 27 and 22-point q = 9 sets have full 3-rank; only Baer subplanes (q = 9: δ_3 = 6; q = 16: δ_2 = 11), some 20-point q = 9 sets (δ_3 = 2) and the non-blocking 27-point SG-free core (δ_3 = 4) are deficient. KSzT 19: δ_11 = 0, δ_3 = 1 (from MᵀM = 8I + J). SOLID, standard: Smith-form reading of δ_l; the row-weight artefact (never at p since C < p; 241/420 W16 sets have δ_5(M_5) > 0); a Gram/Hamada bound for linear-space pieces (sharp form: for l ∤ r−1, δ_l = 1 iff every k-rich line meets S in a multiple of l). The pencil identity is an identity with no kernel information (the "plane adds nothing" claim is withdrawn). The unital 2-rank 21 is known (and already in W31). HEURISTIC: full p-rank is generic (p² rows, σp columns). Novelty: only the M_3 data on 446 witnesses and the l-window count were not found in the repo / literature read.
- **Why it stopped:** stop criterion met. On the data the invariant is |S| − free_3, a function of the load data, and it does not separate prime witnesses from YES sets or from random sets. It is a monotone rank ≤ |S|, already barred by W31 Prop SR4. ROUTE TO PROOF: no.
- **Untried variants:** ranks over Z/p² (p-adic level, Chandler–Sin–Xiang style) of M_3, expected generic for the same reason (Heuristic 5). The Smith-form p-part of the full restricted code C_p|_S (all lines) is largely dead: W31 Lemma SR3 (tangent rows are unit vectors, so the Smith form is trivial when every point lies on a tangent), and W31 already has the A[·,S] ranks.
