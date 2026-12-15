# Scan of 1337isnot1337/solved-conjectures for #1159 (2026-12-15)

Source: https://github.com/1337isnot1337/solved-conjectures, `main` at commit 7ab4f7d (MIT licence; proofs must be
credited as the repository asks: authors of the original problem, the specific proof file, itsdavis.com).
About 560 result folders. Review status below is as stated by each page; most are unrefereed, several only
internally reviewed. Nothing here is used as a proof in this repository until it has been read in full here.

Keyword scan of `results/` (folders containing the term): "projective plane" 18, "blocking" 24, "Property B" 15,
"transversal" 57, "hitting set" 5, "character sum" 18, "container" 8, "two-coloring" 27, "difference set" 25,
"Singer" 5, "Rédei" 1, "PG(2" 0. Every folder in the "projective plane", "blocking" and "Property B" lists was
opened at README level; the six below were read further.

## Already in PRIOR_ART.md (no change)
- `results/erdos-bounded-blocking-set` — bounded caps for translation planes with kernel of bounded
  characteristic; "The absolute bound for all finite projective planes remains open"; independent review pending;
  external Lean proof by Jaaaayden (`Jaaaayden/erdos-lean-proofs`, `Prove2MeErdosBlockingTranslationPlanes`).
  Does not cover prime q.
- `results/asgarli-ghioca-yip-blocking-pencil` — AGY Question 5.4 (Θ_d(log q)), Lean-verified pencil theorem;
  `REFLEXIVE.md`: effective AGY Thm 1.3 for unions of reflexive curves of bounded degree. Pre-empted lead C01
  (2026-12-10 entry).

## New leads (not yet tried here; check TRIED_LOG before any run)

**L1. Deletion core + random-order colouring (`results/erdos-901-property-b/CODEGREES.md`, 12 Dec 2026, no
independent review, no Lean).** Statement: an n-uniform family without Property B with at most 2^n n^α edges
contains a subfamily J with ≥ 2^n/(1024 n^a) edges (a = 1/(2−β)) in which ⌊βn⌋ vertices of each edge can be chosen
so that every ⌊cn/log₂n⌋ of them lie together in ≥ 2^{(1−β−c(α+a)−o(1))n} edges of J. Method: delete edges lacking
the internal codegrees; colour vertices with high conditional loads; charge each witness at the step revealing its
last vertex; finish by a random ordering (Cherkashin–Kozik, arXiv:1310.1368) and the local lemma.
Why it matters: it is a proved "few objects ⇒ structured core" step, the shape of the missing inverse step S\*
("bounded loads ⇒ intermediate-scale structure", wave 33 synthesis). Transfer question: replace "edges of a family
without Property B" by "lines carrying the load of S", and Property B by "S meets every line". Neither Cherkashin–Kozik
nor the deletion-core charging argument appears in this repository yet (checked 2026-12-15).

**L2. Deletion core for infinite Property B (`results/komjath-property-b`).** Repeatedly discard an edge when every
infinite subset contains a finite pattern occurring in at most countably many remaining edges; the family is
2-colourable iff the surviving core is. Same deletion-core idea as L1, infinite setting; context for L1 only.

**L3. Line-size distributions of point sets in PG(2,p), p prime (`results/erdos-block-size-multiplicity`,
Erdős–Purdy / Erdős #734; independent review pending).**
- `prime-planes.md`: every noncollinear v-set in PG(2,p) spans ≫ v^{5/7} lines of one size, via the pair count
  b ≪ v^{2/3}M^{2/3} and Stevens–de Zeeuw (arXiv:1609.06284, Cor. 14, range v ≪ p^{7/6}). A (1..C)-set has
  v ≍ p, inside that range. Stevens–de Zeeuw is already used here (wave 30 `incidence`); what is new is the
  "concentration in an arbitrary finite plane" lemma at the end of that file (random-line count X, (q+1)² = N + q),
  worth comparing with the load moments of the C = 4 window.
- `quadratic-subsets.md`: for P ⊆ F² of density ≥ α and boundedly many quadratic layers, one layer recovers all but
  O(q) of its intersections as whole blocks (large characteristic). A stability statement for point sets aligned
  with conic families; compare with the conic constructions (Illés–Szőnyi–Wettl, AGY Thm 5.1) and wave 60 (torus).
- `field-obstruction.md`: power gap M ≫ v^{1/2+ε} for point sets in a plane over any field.

**L4. Multipliers of abelian planar difference sets (`results/abelian-planar-difference-sets`, second internal
review 15 Dec 2026).** Fixed subplanes of scalar multipliers of order three, Sylow-3 restrictions. Low relevance:
background for the Singer-invariant sets of the current wave strategy only.

## Formalisation (plan, nothing done)
Their Lean package (`lean/`, toolchain leanprover/lean4:v4.35.0, Mathlib; `AsgarliGhiocaYip*.lean`: projective lines
over a finite field) and Jaaaayden's translation-plane proof already define projective planes, lines and blocking
sets. With these definitions:
1. state c(PG(2,13)) = 5 in Lean;
2. prove c(PG(2,13)) ≤ 5 by evaluation: the 29-point set of `paper/pg13` meets each of the 183 lines in 1–5 points
   (finite check, `decide` / `native_decide`, disclose which);
3. the lower bound (575,148 LRAT items) is out of reach for now; record it as the open part.
Reusing their code requires keeping the MIT notice and crediting the files used.

## Not found
No folder states anything about c(PG(2,p)) for primes p, about PG(2,13), or about the C = 4 window.
