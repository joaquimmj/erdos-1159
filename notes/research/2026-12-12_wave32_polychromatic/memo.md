# Wave 32 — polychromatic colourings, cover-decomposition and discrepancy of the line hypergraph

Status: research memo, reviewed (review.md); no route: the toolbox is parameter-blind existence (c = O(log q)), its lower-bound side repeats the second moment (W26, BARRIERS rows 15/29), and the only prime-sensitive fact (Blokhuis count, already in W30-lit-typeset) acts at |S| ≈ 1.5p; required review edits applied.

Lens: links between c(Π) and (a) the polychromatic / cover-decomposition numbers of Bollobás–Pritchard–Rothvoss–Scott (BPRS), (b) t-fold covers and partitions of the point set into blocking sets, (c) property B / discrepancy of the line hypergraph. Questions: (i) what BPRS implies for c(Π); (ii) whether their methods (LLL, Beck–Fiala, Chernoff + LLL discrepancy, partial colouring, Spencer, entropy) can prove c(PG(2,p)) → ∞ with a prime-sensitive input, and which input; (iii) exact relations of the form "c(Π) ≤ C iff ...".

Notation: Π a projective plane of order q, N = q²+q+1, A the N×N line–point incidence matrix (AAᵀ = qI + J). A *cap-C set* is a blocking set S with 1 ≤ |S∩L| ≤ C for every line L. pc(Π) is the polychromatic number of the hypergraph (points, lines), i.e. the maximum number of pairwise disjoint blocking sets. pc_C(Π) is the maximum number of pairwise disjoint cap-C sets. cpart(Π) is the least C for which the whole point set can be partitioned into cap-C sets.

## 0. Summary

* **Reference correction.** The arXiv ID given for BPRS in the original brief was wrong (it belongs to an unrelated physics paper). BPRS "Cover-decomposition and polychromatic numbers" is arXiv:1009.6144 (v3). I read the statements below in that text (SIAM J. Discrete Math. 27 (2013)).
* **(i) Implications.** BPRS gives no lower bound and no new upper bound on c(Π). Applied to the plane, it gives only pc(Π) ≥ (q+1)/(ln(q+1) + O(ln ln q)) for every plane (Prop. 2; for PG(2,p) a linear lower bound pc ≥ (1/3 − o(1))p is already known, BMPS06, logged in W30-lit-typeset). The same LLL/union-bound proof also gives a partition into Θ(q/ln q) blocking sets of cap O(ln q). That is the known random bound c = O(log q), not an improvement. Their tightness examples (Thm 2) are not projective planes and have different parameters, so nothing transfers to planes (§2).
* **Prime-sensitive by-product (Theorem 1, solid, elementary; the Blokhuis count is already in TRIED_LOG W30-lit-typeset (3), new here are the line-containing case via Jamison and pc(PG(2,7)) = 4).** pc(PG(2,p)) ≤ ⌊N/⌈3(p+1)/2⌉⌋ ≈ 2p/3 for p prime (Blokhuis + Jamison). In contrast, pc(PG(2,r²)) = r²−r+1 = q−√q+1 (Baer partition + Bruen). So the integrality gap of the polychromatic number is ≥ 3/2 − o(1) at primes and 1 + o(1) at square orders. In data, pc = 2, 3, 3, 4 for q = 3, 4, 5, 7 (proved: Theorem 1 bound plus witness), and pc(9) = 7. Theorem 1 acts at |S| ≈ 1.5p, the lower edge of the window, and says nothing about c (§3).
* **(iii) Exact relations (§1).** (R1, a recap of the W26-meta-spencer discrepancy reformulation) c(Π) ≤ C iff the "sparse linear discrepancy" D_Π((C+1)/2) ≤ (C−1)/2. (R2) c(Π) ≤ C iff the pencils contain a cover of the lines in which every line is covered at most C times. (R3) c(Π) ≤ cpart(Π), and cpart(Π) ≤ cap(S) when S is a blocking set that is a coset of a subgroup of a point-regular collineation group. Data: c = cpart for q = 2, 3, 4, 5, 7, 9. At q = 7 the partition is the 3 cosets of the order-19 Singer subgroup; at q = 9 it is the 7 Baer subplanes. At q = 8, c = 4 and cpart ∈ {4, 5}: cap-5 partition found, cap-4 partitions undecided, none Frobenius-invariant with 3 or 4 classes.
* **(ii) Methods.** Every BPRS tool is an existence theorem whose hypotheses read only (degree, edge size, number of edges, codegree). These parameters coincide for all planes of order q, so on their own these tools cannot give c → ∞ (Prop. 5, solid; a recap of BARRIERS row 29 and W26-meta-spencer). The lower-bound tools of discrepancy theory (eigenvalue / second moment, determinant / volume, LP or fractional duality) are either field-agnostic or vacuous at the point that matters, the uniform sparse fractional point (Prop. 6 (a), (c), (d) solid, (a)/(c) recaps of BARRIERS rows 29/15; (b) heuristic). A NO proof built this way must have the form "cap-C set ⟹ (method) object O ⟹ contradiction with a prime-only theorem T". Every known prime-only size theorem (Rédei/Lovász–Schrijver directions, Blokhuis, Szőnyi, Ball t-fold) sits at size (t + ½ + o(1))p for t-fold objects. The objects the methods produce from a cap-C set (sub-blocking sets, unions of t disjoint images, sums) all satisfy those bounds with room once s ≥ 2p (Prop. 7 (1)–(4) solid; the conclusion that a contradiction can come only from such a theorem T is heuristic). The missing input is a prime-only non-existence theorem at scale ≥ 2p, i.e. the wave-30 missing step "bounded loads ⟹ intermediate-scale structure". It does not exist in the literature read.

**ROUTE TO PROOF: no.** The polychromatic / cover-decomposition / discrepancy toolbox only proves existence (upper bounds O(log q)). Its lower-bound side reduces to the second moment (c ≥ 4) or to LP duality (vacuous). The one prime-sensitive fact it touches (Theorem 1, via Blokhuis) lives at |S| ≈ 1.5p, not at the window centre.

## 1. Exact relations (iii)

**R1 (discrepancy form; solid, trivial; a recap of the W26-meta-spencer discrepancy reformulation).** For t ≥ 0 put D_Π(t) = min_{y∈{0,1}^N} ‖Ay − t·1‖_∞. Then c(Π) ≤ C ⟺ D_Π((C+1)/2) ≤ (C−1)/2, since 1 ≤ (Ay)_L ≤ C is the same as |(Ay)_L − (C+1)/2| ≤ (C−1)/2. The fractional problem is solved exactly by y = t/(q+1)·1 (every load equals t). So c(Π) measures how well the *most symmetric* fractional point t·1/(q+1), with t = O(1), can be rounded. That is a single sparse point, not the worst case (lindisc) and not density 1/2 (disc).

**R2 (cover form; solid, trivial).** Dualise: the pencil of P is the set of lines through P. S is a cap-C set ⟺ {pencil(P) : P ∈ S} covers every line at least once and at most C times. Hence c(Π) is the least multiplicity of a pencil cover of the lines. The cover-decomposition number of BPRS asks instead for many disjoint pencil covers, with no multiplicity bound.

**R3 (partition form; solid).**
(a) c(Π) ≤ cpart(Π). Also cpart(Π) ≥ ⌈(q+1)/k⌉ whenever the partition has k classes, so k ≥ (q+1)/C.
(b) Suppose G is a collineation group acting regularly on points (a Singer group, cyclic of order N), H ≤ G, and S = Hx is one H-orbit which is a blocking set. Then the H-orbits are images of S under G, so they partition the points into cap(S)-sets and cpart(Π) ≤ cap(S). Proof: G is abelian (cyclic), so gHx = Hgx, and the orbits Hgx are images of S.
(c) In particular cpart(PG(2,r²)) ≤ r+1 (the Baer partition: orbits of the Singer subgroup of order r²+r+1, loads 1 or r+1). This gives cpart(PG(2,9)) = 4 = c(9).
(d) For a one-orbit Singer witness from the repo, *if* it is a single coset of a Singer subgroup, then (b) turns it into a partition of PG(2,p) into cap-C sets. I did not check which repo witnesses (wave 25b) have this form.

**R4 (polychromatic with caps).** 1 ≤ pc_C(Π) ⟺ c(Π) ≤ C. And pc_C(Π) ≤ pc(Π) ≤ (bounds of Theorem 1).

## 2. What BPRS proves, exactly (i)

Text read: arXiv:1009.6144v3. Definitions: p(H) is the polychromatic number; cd(H) = p(H*) is the cover-decomposition number; Hyp(R) is the family of hypergraphs with edges of size ≤ R.

* Thm 1: cd(Hyp(R), δ) ≥ δ/(ln R + O(ln ln R)). Proof: Prop. 9 (LLL: cd ≥ ⌊δ/ln(eRδ²)⌋), then split-and-shrink by the Beck–Fiala theorem (Prop. 11, Ω(δ/ln R)) or by an LLL + Chernoff discrepancy bound 2√(R ln(RΔ)) (Prop. 12).
* Thm 2(i): cd(Hyp(R), δ) ≤ max{1, O(δ/ln R)}. Example: the dual of the complete k-uniform hypergraph on 2k−1 points, replicated.
* Thm 2(ii): cd(Hyp(R), δ) ≤ (1+o(1))δ/ln R for δ = ω(ln R). Example: a random hypergraph with n = R²δ vertices and m = Rδ² edges, where every cover has ≥ (1−o(1))(1/p)ln(pn) edges.
* Projective planes appear only in the remark that the Fano plane has p = 1 (no property B).

**Prop. 2 (implication for planes; solid; an all-planes statement only).** For every projective plane of order q, pc(Π) ≥ (q+1)/(ln(q+1) + O(ln ln q)). For PG(2,q) this is weak: a linear lower bound pc ≥ (1/3 − o(1))p is already known (BMPS06, recorded in TRIED_LOG W30-lit-typeset item (3)). Proof: apply Thm 1 to the dual hypergraph (lines, pencils). Every line lies in q+1 pencils (δ = q+1) and every pencil has q+1 lines (R = q+1); and pc(Π) = p(points, lines) = cd(lines, pencils).

**Prop. 3 (balanced version; solid, routine).** For q ≥ q₀ and k = ⌊(q+1)/(4 ln q)⌋, a uniformly random k-colouring of the points has, with positive probability, every colour on every line between 1 and e²·4 ln q times. Proof: each (line, colour) load is Bin(q+1, 1/k) with mean m ≥ 4 ln q. P(load = 0) ≤ e^{−m} ≤ q^{−4}. By Chernoff, P(load ≥ e²m) ≤ e^{−(e²+1)m}. A union bound over Nk < q³ pairs finishes the proof. Consequence: cpart(Π) = O(log q) for every plane. That is the known random bound for c, not an improvement. Data (balanced.txt, 200 random colourings per k): at q = 41, uniform random colourings with all classes blocking reach k = 5 with best cap 18, against c(41) = 5. Random colourings sit far from the structured optimum.

**What does not transfer.** The Thm 2 examples are not linear spaces with planar parameters. The random model has n = R²δ = Θ(q³) vertices against N = Θ(q²) for a plane. In a plane, the pencils of the q+1 points of a line already cover all lines, so the minimum cover has size q+1 = R. In the random model it is R ln R. The ln R loss of Thm 2 comes from this "large minimum cover" phenomenon, which planes do not have. So BPRS gives no lower bound on pc(Π), on pc_C(Π) or on c(Π) for any plane. The first-moment heuristic of the repo (c ≈ 1.05 ln p for random-like planes, wave 15) is the plane analogue of Thm 2(ii). It is heuristic, and it is false for PG(2,3^r).

## 3. A prime-sensitive bound on the polychromatic number (Theorem 1)

**Theorem 1 (solid; elementary corollary of known theorems).** The Blokhuis count of disjoint blocking sets and the prime-vs-square contrast are already in TRIED_LOG W30-lit-typeset (3); new here are the line-containing case (Jamison), which makes the bound rigorous, and the exact value pc(PG(2,7)) = 4.
(a) For every projective plane of order q ≥ 4, pc(Π) ≤ max(⌊N/⌈q+√q+1⌉⌋, 1 + ⌊q²/(q+√q+1)⌋) = q − √q + 1 + O(1).
(b) For PG(2,p), p prime, pc ≤ max(⌊N/⌈3(p+1)/2⌉⌋, 1 + ⌊p²/(2p−1)⌋). The right-hand side equals ⌊N/⌈3(p+1)/2⌉⌋ ≈ 2p/3 for p ≥ 7.
(c) pc(PG(2,r²)) = r² − r + 1.

*Proof.* Take pairwise disjoint blocking sets B_1, …, B_k. Two lines meet, so at most one B_i contains a line. Every other B_i is a nontrivial blocking set, so |B_i| ≥ q+√q+1 (Bruen, any plane) and ≥ 3(p+1)/2 for q = p prime (Blokhuis 1994). If some B_1 ⊇ L, the other B_i avoid L, so they are blocking sets of the affine plane Π∖L. In AG(2,q) such a set has ≥ 2q−1 points (Jamison 1977; Brouwer–Schrijver 1978); for (a) use Bruen's bound instead. Counting points gives the bounds. For (c), the Singer subgroup of order r²+r+1 has q−√q+1 orbits, each a Baer subplane, which is blocking. This gives the matching lower bound. ∎

Table (pc_bounds.txt): the bound/q ratio is 0.57–0.67 at primes p ≤ 1009, and 0.75–0.94 at q = 4, 8, 9, 16, 25, 27, 49, 81, 243 (Bruen form). The prime form fails at q = 9, as a primality-using statement must: the prime-type bound would give ⌊91/15⌋ = 6 < 7 = pc(9). At q = 27 the prime form would give 18. I could not decide whether pc(PG(2,27)) ≥ 19: a Frobenius-invariant 19-colouring search returned UNKNOWN in 90 s.

Exact values (CP-SAT; poly_q*.json; only the sizes of the colourings were saved, not the colourings themselves, except the Singer/Baer partition files). Note: poly_q7.json records "cpart": 5 (cap-4 k = 3, 4 UNKNOWN); this is stale and superseded by the Singer witness singer_part_q7_d19_k3_C4.json, which gives cpart(7) = 4.

| q | c | pc | pc_c | pc_{c+1} | cpart | how cpart is attained |
|---|---|---|---|---|---|---|
| 2 | 3 | 1 | 1 | 1 | 3 | one class (a line has cap 3) |
| 3 | 3 | 2 | 2 | 2 | 3 | 2 classes |
| 4 | 3 | 3 | 3 | 3 | 3 | 3 Baer subplanes |
| 5 | 4 | 3 | 3 | 3 | 4 | 3 classes |
| 7 | 4 | 4 (= Thm 1 bound) | 4 | 4 | 4 | 3 cosets of the order-19 Singer subgroup (k = 4 with an order-3-invariant colouring also works) |
| 8 | 4 | ≥ 5 (bound 6) | ≥ 3 | ≥ 5 | 4 or 5 | cap 5 with 3 classes; cap-4 partitions UNKNOWN (30 s) for k = 3, 4, none Frobenius-invariant (INFEASIBLE, k = 3, 4) |
| 9 | 4 | 7 | ≥ 7 | ≥ 7 | 4 | 7 Baer subplanes |

The q = 7 value pc = 4 combines a solver lower bound (witness) with the Theorem 1 upper bound (k = 5 timed out in the solver). The pc values for q ≤ 7 are proved (Theorem 1 bound plus witness); the other q = 2..5 values are solver-exact (INFEASIBLE verdicts from CP-SAT, no DRAT certificate). The q = 8 entry "pc ≥ 5" comes from the cap-5 run. The uncapped run timed out at k = 5, an artefact of the solver.

**Why Theorem 1 does not touch c.** Its only prime input is Blokhuis's bound, which concerns sets of size ≈ 1.5p. Cap-4 sets of interest lie in the window centre |S| ≈ 2p..3p, and their blocking subsets have size ≥ 3(p+1)/2 (Blokhuis) and are still cap-4. (Corrected in wave 37: an earlier version said "Cap-4 sets have size ≥ 2p (paper, Lemma Δ(ii))". That is false: Lemma Δ(ii) is the squarefreeness of G and excludes no sizes; the Klein set has s = 21 < 2p at p = 11.) For C ≥ 5 the window centre is |S| ≈ 2p..Cp by assumption. Disjointness costs nothing at that scale: k·s ≤ N only needs k ≤ p/(C−1)·(1+o(1)), which Theorem 1 allows. The fractional polychromatic number is ≥ N/(q+1) ≈ q in every plane (all lines with weight 1/(q+1)). So the prime-sensitivity of pc is an integrality-gap phenomenon at the lower edge, the same scale as Blokhuis itself.

## 4. Can the methods prove c(PG(2,p)) → ∞? (ii)

**Prop. 5 (parametric blindness; solid; a recap of BARRIERS row 29 and W26-meta-spencer).** Let Φ be any of: LLL (symmetric or lopsided), BPRS Prop. 9 / Prop. 11 / Thm 1, Beck–Fiala, Spencer's six-standard-deviations, Lovett–Meka partial colouring, Banaszczyk, entropy compression. Its hypotheses on the incidence structure are functions of (N, number of edges, edge sizes, degrees, codegrees, column ℓ₂ norms). These are identical for all planes of order q, and each Φ concludes the *existence* of a colouring or rounding. Hence (1) Φ alone proves only upper bounds on c (at best c = O(log q), Prop. 3; the log is tight for random hypergraphs with these parameters by the W26-meta-spencer barrier), and (2) any inequality c(Π) ≥ f(q) derived from Φ by contraposition with a parameter-only statement also holds for PG(2,3^r). Since c(PG(2,3^r)) = 4, f ≤ 4.

**Prop. 6 (lower-bound side of discrepancy; solid).**
(a) *Eigenvalue / second moment* (recap of BARRIERS row 29). For y = 1_S, Σ_L((Ay)_L − t)² = s(q+s) − 2ts(q+1) + t²N, from AAᵀ = qI+J. This is the moment identity pair, which yields c ≥ 4 for q ≥ 5 and nothing more (W24). The spectrum is the same for every plane of order q.
(b) *Determinant / volume* (Lovász–Spencer–Vesztergombi; **heuristic**). It bounds herdisc and lindisc, which are worst cases over subsets or over all fractional points x. c concerns the single point x = t·1/(q+1). There no volume argument applies, because the rounding problem at one point has no covering structure.
(c) *LP / Farkas / fractional cover-decomposition* (recap of BARRIERS row 15 for higher levels). {1 ≤ Ax ≤ C, 0 ≤ x ≤ 1} contains x = 1/(q+1)·1 for every C ≥ 1, so there is no linear infeasibility certificate. Fractional pc and fractional cd are ≥ N/(q+1) in every plane. Higher-level relaxations on bounded point types are covered by the W19 Tarski–Seidenberg barrier.
(d) *Disc and property B.* For a ±1 colouring χ, Σ_L χ(L)² = χᵀ(qI+J)χ ≥ qN, so disc ≥ √q in every plane. PG(2,q) has property B for q ≥ 3 (pc ≥ 2). Both facts live at density 1/2 and say nothing at density C/q.

**Prop. 7 (scale mismatch of the contrapositive template; items (1)–(4) solid, the concluding "hence" heuristic).** Suppose S is a cap-C set in PG(2,p) with s = |S| ≥ 2p. Every object the methods can build from S satisfies every known primality-using size theorem:
(1) blocking subsets S' ⊆ S: still cap ≤ C. For C = 4, |S'| ≥ 3(p+1)/2 by Blokhuis itself, so Blokhuis is satisfied (corrected in wave 37: the earlier "|S'| ≥ 2p (Lemma Δ(ii))" was false; Lemma Δ(ii) excludes no sizes). For C ≥ 5, a minimal cap-C set of size < 3(p+1)/2 would contradict Blokhuis directly, so this step is no stronger than Blokhuis itself, which acts at the lower edge;
(2) the union of t pairwise disjoint images g_iS: a t-fold blocking set of size ts ≥ 2tp > (t+½)(p+1) (Ball, t < p/2);
(3) multiset sums Σ_i 1_{g_iS}: the same count;
(4) a set U of size ≈ p in AG(2,p) determines ≥ (p+3)/2 directions (Rédei; Lovász–Schrijver). This only constrains sets of size exactly p, and the pieces of S produced by halving are not blocking (a minimal S has a tangent at every point, so no proper subset blocks).
*Heuristic* (the list of objects the methods can build is not closed): hence a contradiction can only come from a theorem T that (a) uses primality (it fails at q = 3^r), and (b) excludes some object of size ≥ 2p that is derived from a bounded-load set. No such T is known. Any T of this kind is, in substance, the statement "bounded loads ⟹ intermediate-scale structure" isolated in wave 30 (W30 dichotomy / sum-product rows), which wave 30 showed every available tool misses.

**Which input exactly (answer to (ii)).** The template "cover-decomposition / discrepancy method + prime-sensitive input" would close the problem if the input were:

> (I_C) For p prime, p ≥ p₀(C): PG(2,p) has no family of t ≥ 1 pairwise disjoint blocking sets, each with all loads ≤ C, whose union has size ≤ (C−1)·t·(p+1).

For t = 1, (I_C) is exactly "c(PG(2,p)) > C". So the input is the conclusion. The decomposition methods cannot lower t or the scale: they only split (losing blocking) or merge (raising size proportionally). This is a judgement backed by Prop. 7 and is labelled heuristic for the word "only". Every other ingredient of this section is solid.

## 5. Labels

* Solid: R1–R4, Prop. 2, Prop. 3, Theorem 1, Prop. 5, Prop. 6 (a), (c), (d), Prop. 7 (1)–(4). Recaps of earlier repo results: R1, Prop. 5, Prop. 6(a)/(c) (W26-meta-spencer, BARRIERS rows 15 and 29); Theorem 1's Blokhuis count (W30-lit-typeset (3)).
* Data (solver, no certificates): the table in §3. pc(7) = 4 is exact (Theorem 1 + witness). cpart(7) = cpart(9) = 4 by explicit, checked witnesses. Cap-4 partitions at q = 8 and the q = 27 searches are undecided (UNKNOWN; not evidence).
* Heuristic: Prop. 6(b); the concluding sentence of Prop. 7 ("a contradiction can only come from T"); "(I_C) is the only usable input" (§4); "pc(PG(2,p)) ~ 2p/3 is attained" (no data beyond p = 7; known lower bound (1/3 − o(1))p, BMPS06 via W30).
* Refuted: nothing in this lens yields a lower bound on c beyond 4. An all-planes version of any statement here would be false (c(PG(2,3^r)) = 4).
* Open, possibly worth a variant: whether cpart(PG(2,p)) = c(PG(2,p)) (true for p ≤ 7); whether pc(PG(2,p))/p → 2/3; whether pc(PG(2,3^r)) ≥ (3/4 − o(1))·3^r using F₃-linear blocking sets of size q+q/3+1. None of these bears on A03 by Prop. 7.

## 6. Scripts and data (in this directory)

* scripts/pg.py — PG(2,q) toolkit (copied from wave-32 mobius_helfgott; GF(4), GF(8), GF(16) added).
* scripts/poly.py — c, pc, pc_C, cpart by CP-SAT (1 worker); outputs poly_q{2,3,4,5,7,8}.json and logs q7_targets.log, q8_poly.log. (poly_q7.json's "cpart": 5 is stale; cpart(7) = 4 by the Singer witness.)
* scripts/singer_part.py — partitions invariant under a Singer subgroup (q7_singer.log, q9_singer.log, singer_part_*.json).
* scripts/frob_part.py — Frobenius-invariant colourings and partitions (frob.log).
* scripts/pc_bounds.py — Theorem 1 table (pc_bounds.txt).
* scripts/balanced.py — random balanced polychromatic colourings (balanced.txt).

Compute: about 50 CPU-minutes, 1 worker, nice 19.

References: Bollobás, Pritchard, Rothvoss, Scott, arXiv:1009.6144; Blokhuis, "On the size of a blocking set in PG(2,p)", Combinatorica 14 (1994); Bruen (1970); Jamison (1977); Brouwer–Schrijver (1978); Ball, "Multiple blocking sets and arcs in finite planes" (1996); Lovász–Spencer–Vesztergombi (1986).

## 7. TRIED_LOG entry draft

```
### W32-polychromatic — Polychromatic / cover-decomposition numbers and discrepancy of the line hypergraph
- **Wave / dir:** wave 32, notes/research/2026-12-12_wave32_polychromatic
- **Direction:** NO (lower bound) via cover-decomposition / discrepancy; literature; data
- **Method & exact parameters:** read BPRS (arXiv:1009.6144v3; the arXiv ID in the original brief was wrong) and extracted exact statements; exact reformulations of c (sparse linear discrepancy D((C+1)/2) ≤ (C−1)/2; C-bounded pencil cover; partition into cap-C sets, cpart); Theorem 1: pc(PG(2,p)) ≤ ⌊N/⌈3(p+1)/2⌉⌋ (Blokhuis + Jamison), pc(PG(2,r²)) = r²−r+1 (Baer + Bruen); CP-SAT (1 worker, 30–300 s/call) for c, pc, pc_C, cpart at q = 2,3,4,5,7,8; Singer-subgroup-invariant partitions q = 7 (d = 3, 19), q = 9 (d = 13); Frobenius-invariant searches q = 8, 27; random balanced colourings q = 7..41.
- **Outcome:** BPRS implies only pc(Π) ≥ (q+1)/(ln q + O(ln ln q)) and cap-O(log q) partitions (= known random bound); its tightness examples are not planes (for PG(2,p), pc ≥ (1/3 − o(1))p is already known, BMPS06 via W30-lit-typeset). pc is prime-sensitive (≤ ~2p/3 at primes vs q−√q+1 at squares) but only at |S| ≈ 1.5p; the Blokhuis count is already in W30-lit-typeset (3), new here are the line-containing case (Jamison) and pc(PG(2,7)) = 4. c = cpart for q = 2,3,4,5,7,9 (q = 7: Singer 3×19; q = 9: Baer 7×13); q = 8: c = 4, cpart ∈ {4,5}, no Frobenius-invariant cap-4 partition with 3 or 4 classes; cpart: 3,3,3,4,4,(4 or 5),4 for q = 2,3,4,5,7,8,9; pc: 1,2,3,3,4,≥5,7 (proved for q ≤ 7). This computes the W30 untried variant k_C(q) (max number of disjoint (1..C)-sets) for q = 7, 8, 9. Methods are parameter-blind existence tools (Prop. 5, recap of BARRIERS row 29 / W26-meta-spencer); discrepancy lower bounds = second moment (c ≥ 4) or vacuous LP (recaps of rows 29/15; R1 recaps W26-meta-spencer); scale-mismatch proposition (items solid, the conclusion heuristic): all prime-only size theorems sit at (t+½)p, objects built from a cap-C set have size ≥ 2tp. Needed input (I_C) is equivalent to the conclusion for t = 1. Reviewed (review.md), required edits applied. ROUTE TO PROOF: no.
- **Why it stopped:** barrier (parametric blindness + scale mismatch); same missing step as wave 30.
- **Untried variants:** cpart(PG(2,p)) vs c(PG(2,p)) for p = 11, 13 by other means (the review found that the 7 cosets of the order-19 Singer subgroup at p = 11 are not blocking, and the 3 cosets of the order-61 subgroup at p = 13 give only cpart(13) ≤ 7); pc(PG(2,27)) ≥ 19 via F₃-linear blocking sets; whether the repo's one-orbit Singer witnesses are single cosets (then cpart ≤ 8 at p = 461); certified (DRAT) versions of the q = 8 cap-4 partition verdicts.
```
