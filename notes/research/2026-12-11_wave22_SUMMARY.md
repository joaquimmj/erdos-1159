# Wave 22 (11–12 December 2026): small-cap witnesses from the sweep — summary

Four leads (A–D), each with an adversarial review that recomputed the claims with independent code. Memos and reviews
are in `2026-12-11_wave22_{A_p41_structure,B_local_invariant_search,C_invariant_first_moment,D_novelty}/`.
Nothing here resolves #1159.

## Solid (recomputed by the reviewers)
- **The cap-5 set of PG(2,41) (99 points) is explained.**
  - Its stabiliser in PGL(3,41) is G48 = (μ4 × μ4) ⋊ C3, monomial. A full check over all monomial maps finds exactly 48.
  - It has an explicit recipe: S = Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17), where Δ is the coordinate triangle.
  - It is the unique G48-invariant cap-5 set up to the normaliser. This is a solver verdict without a proof certificate.
  - It lies on no curve of degree ≤ 11, and on exactly one curve of degree 12, the pullback of a cubic by the Fermat 4-cover. That curve is forced by the symmetry.
- **The recipe does not extend to a family.**
  - It blocks every line only at p = 13, 17, 29 and 41.
  - Pullbacks of invariant conics and cubics leave lines unblocked for p ≥ 67.
  - The G_m-invariant searches (m = 3..7) give nothing below the known caps.
- **New verified cap-7 sets** (each checked by at least three verifiers):
  - p = 127: 390 points, torus:3;
  - p = 131: 468 points, torus:5;
  - p = 163: 513 points, singer:57:1;
  - p = 191: 637 points, singer:91:1.
  - So c(PG(2,p)) ≤ 7 at these four primes. Witnesses are in the B and C directories.
- **Exact counts of invariant cap-7 sets:**
  - 2 singer:127:1-invariant sets at p = 107;
  - 1 Hesse-invariant set at p = 97;
  - 1 Klein-invariant set at p = 71.
- **Novelty.**
  - The 14 sweep values and the 4 values above are not in any source we could read (11 Dec 2026).
  - The Illés–Pisinger 2001 annealing tables (q ≤ ~600) are still unread: the publisher's login host is blocked. So the status is "not found", not "new". Announce nothing.
  - erdosproblems.com/1159 is unchanged: still open, no proof claims.

## Heuristic (models, not theorems about planes)
- **Symmetry does not change the growth law** in any version of the first-moment model.
  - (P1) For orbit-independent models with every line meeting enough orbits, the expected count decays. This is proved, but only about the model.
  - The few-orbit "lottery" explains the cap-7 hits up to p ≈ 200 and predicts that they run out around p ~ 300–500.
- **The data cannot tell "logarithmic" from "levelling off".**
  - The smallest found caps, from p = 29 to 197, fit 1.47 ln p (RSS 3.75).
  - Curves that level off at 7.5–8 fit better (RSS 3.0–3.1). Cap 7 holds at least up to p = 197.
- **The repo model's "1.05 ln p" is an affine-fit slope.** The local slopes between its thresholds rise from 0.97 to 1.60.

## Refuted or overstated in the leads (caught by review)
- Lead B's "new" bounds at p = 31, 37, 43, 47, 53, 61, 79 and 149 were already in the repo or in plasma. Only 127 and 131 are new to the repo.
- "Looks logarithmic, consistent with NO" is an overclaim; see above.
- The reading of arXiv:2612.09330 (every finite partial plane embeds in a finite plane) as bearing on #1159 is our interpretation. It gives no bound on c.

## Consequence for the next wave
The one sharp empirical test available: do cap-7 (or cap-8) sets keep existing at p ≈ 300–1000?
- Yes there contradicts the models' prediction and points toward a plateau (YES-leaning).
- A clean failure of strong searches there supports growth.
