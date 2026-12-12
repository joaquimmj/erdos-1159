# Review — W31-elliptic-pencil (coset unions on a pencil of cubics; projected genus-1 quartics)

Scope: I re-derived every labelled claim by hand. I wrote independent code (own F_p plane, own Hesse
pencil, own tangency test by interpolating the restriction to a line, sympy factorisation, own CP-SAT
model built from the coset groups). I re-ran the memo's local search with other seeds and with the
singular-member mode switched. I cross-checked against TRIED_LOG.md, BARRIERS_INDEX.md and PRIOR_ART.md.
Compute was about 6 CPU-min at nice 19. Reviewer scripts were kept outside the repo and are not part of
the commit.

## Verdict per claim

| Claim | Memo label | Verdict |
|---|---|---|
| Lemma 1 (partition; fibres of f_ℓ have degree 3−b) | solid | **CONFIRMED.** Trivial for a pencil. Over q = 9 and 27 (random pencils), b has to be counted over the algebraic closure with multiplicity. |
| Lemma 2 (collinear sum is a constant K_t; K_t = O iff O is a flex) | solid-std | **CONFIRMED** (standard). The memo's check covers only lines with 3 distinct rational points. |
| Lemma 3 (closed coset ⇒ loads {0,1,3}, else {0,1,2}) | solid | **CONFIRMED only with multiplicity. False for distinct-point loads**, which are what the problem and the solvers count. Take a closed coset a+H and P ∈ a+H with 3P ≠ K_t. The tangent at P meets E_t again at R = K_t − 2P ∈ a+H, so that line gets 2 distinct points. Independent count over lines with fewer than 3 rational points: p = 31, m = 3 gives 180 load-2 incidences from closed cosets; p = 37, m = 6 gives 630. Open cosets: never 2 on such lines, as predicted. `test_lemmas.py` skips tangent lines (`if len(on) != 3: continue`), so it never tests this case. |
| Cor. 3a ("closed coset puts every pair on a line of load ≥ 3") | solid | **WRONG AS STATED** for the same reason. A pair {P, Q} with Q = K−2P lies on the tangent at P and gets distinct load 2. Correct form: "load 3 counted with multiplicity, i.e. ≥ 2 distinct". The qualitative point (the group law only concentrates load) survives. |
| Remark (p ≡ 1 mod 3, \|H_t\| = 3 cosets are orbits of order-3 elements of H₉) | solid | **CONFIRMED** (H₉ elements have no fixed points on smooth members, so they act as translations; an orbit {P, P+T, P+2T} is collinear iff 3P = O, i.e. P ∈ B). **The last sentence is wrong.** If every member uses the same subgroup ⟨g⟩, the set is ⟨g⟩-invariant (order 3), not H₉-invariant. So it does not reduce to the hesse / hesse_sub / hesse36 sweeps, which imposed groups of order 9, 36 or 216. |
| Prop. 4 (origin (1,−1,0): union over t of E_t[2] \ {O} = {x = y} ∩ smooth members) | solid | **CONFIRMED.** Proof: σ = swap is an order-2 automorphism of (E_t, O), and the unique such automorphism is −1. Sympy gives the quintic as z(x−y)(x+y+z)(x²+2xy−xz+y²−yz+z²), which equals z(x−y)((x+y)³+z³). Independent code gives equality at p = 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, including p ≡ 2 mod 3, which the memo did not check. Counts 24 / 30 / 38 at p = 31 / 37 / 41 agree. **Wording fix:** no base point lies on x = y, so "minus base points" is vacuous. What has to be removed is the points of x = y on singular members (8 at p = 31; 4 when p ≡ 2 mod 3). Novelty: classical, as the memo says. |
| Heuristic 4' (m-torsion loci are bounded-degree curves ⇒ AGY) | "SOLID-std in substance" in §3, "not written out" in §6 | **Labels are inconsistent; the scope is overclaimed.** The curve-degree part is standard (degree ≍ m²). But "or more generally is a definable set, and AGY rules it out" is not what AGY (arXiv:2510.15332, Thm 1.3 / 3.1) proves: AGY covers unions of boundedly many bounded-degree curves, not definable sets. Label: HEURISTIC / standard sketch, restricted to bounded-degree curves. |
| Dichotomy "coherent in t ⇒ curve; incoherent ⇒ Poisson" | heuristic | **HEURISTIC, and not exhaustive.** It misses choices that depend on t arithmetically (on |E_t(F_p)|, on a character of t, and so on), and bounded-index subgroups such as 2E_t(F_p) on O(log p) members. The latter are definable, and on whole members they reduce to cubic-curve unions (W1-B05, row "cubics 2.41"). The memo must say that the dichotomy is a framing, not a case split. |
| Coset vs unrestricted LS table | data | **CONFIRMED as data, with confounds that must be disclosed.** (a) The columns do not use the same mode: m = 1 uses `free` (points on singular members allowed) and m ≥ 3 uses `off`. I re-ran m = 1 in `off` mode: K = 7 FEASIBLE at p = 43 (0.2 s) and p = 61 (1.1 s), so the gap survives. (b) H_t is fixed per member by a single random draw (seed 1). The search does not optimise over the choice of H_t, so the table compares one fixed coset partition with free points. (c) One seed per entry. I re-ran p = 43, m = 3, K = 7 with seeds 2 and 3 (best cost 17, 17) and p = 61, m = 3, K = 8 with seed 2 (cost 15): the gap reproduces. (d) "Repo best known" for 31 / 43 / 61 / 97 are upper bounds (≤ 5, ≤ 5, ≤ 6, ≤ 7). The memo's main table drops the "≤" for 31, 43 and 61. |
| "3 and 5 line violations short" (lead summary) | – | **Wrong unit.** `best_cost` is the summed penalty Σ max(0, 1−load) + max(0, load−K), not a count of violated lines. Say "penalty 3 / 5". |
| CP-SAT q = 9, m = 3, K = 4 INFEASIBLE | uncertified | **REPRODUCED** with my own model (BoolOr + ≤ 4, seed 11): INFEASIBLE in both modes. **Scope overclaimed in the lead summary** ("the \|H_t\| ≤ 3 coset family cannot reach cap 4 at q = 9"). It holds for one random pencil (seed 1, 1 rational base point, 9 smooth members) and one fixed choice of H_t per member (orders 3,3,3,2,3,3,2,2,2). It is not a statement about the family. |
| Random-coset dispersion (var/mean 0.92–0.93; P0 ≈ e^{−mean}) | data/heuristic | **CONFIRMED as data** (script read; numbers match the log). At q = 27 and 31 the dispersion is 0.84, i.e. under-dispersed, so "Poisson-like" is loose there. Targets differ (mean 3.40–4.07, not 4). |
| Projected quartics (cap ≤ 4 per curve; miss ≈ 0.375^k) | data | **CONFIRMED as data, with a caveat.** `quartic_proj.py` does not check that Q₁ ∩ Q₂ is smooth or irreducible, so "genus 1" is assumed. The point counts are in the Hasse range, so this is plausible. Load is counted on E, not on the image; nodes can only lower it. Nothing new relative to W1-B05 / W22A-curvefam, as the memo says. |

## Repeat / novelty check

- Not a repeat. The closest entries are W3-elliptic (single cubic E(F_p) ∪ R), W22A-curvefam (curve
  pullbacks), W1-B05 (cubic unions) and W26-arith-frobcoset (cosets). The hesse / hesse_sub group sweeps
  (W22, SW) used global group invariance, not per-member subgroups.
- The memo does not cite W3-elliptic or W26-arith-frobcoset. Add both.
- Novelty wording ("not found in the repo or the literature read"; Prop. 4 classical) is acceptable.
- Hygiene: no absolute paths and no tooling or authorship mentions in memo.md or the scripts. Nothing staged.

## REQUIRED edits (before commit)

1. Lemma 3 and Cor. 3a: state "counted with multiplicity". Add that distinct-point loads from a closed
   coset are in {0,1,2,3}, with 2 on tangent lines; Cor. 3a should read "load 3 with multiplicity (≥ 2
   distinct)". Note that `test_lemmas.py` checks only lines with 3 distinct points.
2. Remark (H₉): replace "reduces to the H₉-invariant sets of the earlier group sweeps … only when every
   member uses the same subgroup" with "a uniform choice gives ⟨g⟩-invariant sets (order 3), a weaker
   symmetry than any group in the earlier hesse / hesse_sub / hesse36 sweeps".
3. Prop. 4: replace "minus the base points" with "minus its points on singular members (x = y contains
   no base point)". Optionally add that it holds for p ≡ 2 mod 3 as well (reviewer check, p = 11..41).
4. Heuristic 4': use one label (HEURISTIC / standard sketch) in both §3 and §6. Delete "or more generally
   is a definable set, and AGY rules it out", or replace it with "AGY (Thm 1.3/3.1) covers bounded
   unions of bounded-degree curves; definable sets are not covered".
5. Dichotomy: say explicitly that it is not exhaustive (arithmetic-in-t choices; bounded-index
   subgroups on few members, which are cubic unions, W1-B05).
6. LS table / §4: disclose (a) the m = 1 column uses mode `free` and the coset columns use `off`
   (reviewer re-run in `off`: m = 1 still K = 7 at p = 43, 61); (b) H_t is one random draw per member,
   not optimised; (c) one seed. Put "≤" on the repo-best entries for 31, 43, 61 (and keep it for 97).
7. CP-SAT q = 9 result: scope it as "for this pencil (seed 1) and this fixed choice of H_t per member",
   in §4 and in the TRIED_LOG draft. In any summary, "best cost 3 / 5" means penalty units, not violated
   lines.
8. §5: add "smoothness of Q₁ ∩ Q₂ not checked (point counts are within the Hasse range)".
9. Section 1: the singular members t³ = 1 are in the 3t·xyz normalisation. The code uses F + t·xyz,
   where they sit at t³ = −27. Either keep one normalisation or say so.
10. Cite W3-elliptic and W26-arith-frobcoset in the related-work sentence and in the TRIED_LOG draft.

## GO / NO-GO for commit

**GO after the required edits 1–10.** These are wording and scope fixes. No numerical conclusion
changes: the coset family is equal or 1–2 worse than unrestricted local search at every q tested, and
this held under my mode switch and extra seeds. The memo is a correctly labelled negative result.

SURVIVES AS ROUTE TO PROOF: no — the group law only constrains the ≤ 3 points a line shares with one member (and Lemma 3 / Cor. 3a hold only with multiplicity); t-coherent choices are bounded-degree curves (AGY), other choices behave like random sets in the data, and the coset family is never better than unrestricted search at q = 9..97.
