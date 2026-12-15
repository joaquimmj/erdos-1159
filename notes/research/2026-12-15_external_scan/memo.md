# External scan, 2026-12-15: teorth/erdosproblems, Erdosproblems-llm-hunter, we-solve, plby/lean-proofs

## LLM-hunter / we-solve record for #1159
- One attempt: GPT 6 Astra Ultra, posted 2026-09-23 (attacks/open_problems/erdos/GPT_6_Astra_Ultra/1159.tex),
  mirrored on we-solve as ERDOS-1159-A1. Content: the two moment identities, C = 2 excluded (negative discriminant),
  O(log q) by independent sampling, PG(2,2) enumeration (max load 3). Status "unresolved".
- The "10%" is `completion_source: "llm"` in docs/data/erdos_catalogue.js: the model's own subjective estimate, no
  human review, no reviews or comments on we-solve. It is not a measured fraction of the proof.
- Everything in it is Erdős–Silverman–Stein (1983) level and is contained in this repository (README §moments,
  ENCODING.md), which goes beyond it: c(PG(2,q)) exact for q ≤ 13 including c(PG(2,13)) = 5 (C = 4 impossible at 13),
  C = 3 uniform SoS refutation, barriers W19 etc.

## teorth/erdosproblems (data/problems.yaml, 1221 problems)
- #1159: open, last_update 2026-01-23; statement formalized (formal-conjectures, all finite planes); no comments field.
- Pace: 124 status changes to a solved state in 2026-11 alone; solution formalizations hosted mostly on GitHub
  (200, largely plby/lean-proofs) and palomar-registry.org (27).
- Neighbours that touch projective planes: #664 disproved (Lean, plby, 2026-11-28; Alon's random half-lines),
  #903, #732, #926, #21 proved/solved with plane constructions; #901 (Property B type), #602 (Property B), #665, #723
  open. No technique there that this repo has not already screened (Alon/Nie, W11, W35, 2026-12-15 #901 scan).

## plby/lean-proofs: reusable Lean (the concrete gain)
- `ErdosProblems/Erdos707.lean`: `pdsProjectivePlane` builds a Mathlib `Configuration.ProjectivePlane (ZMod v)
  (ZMod v)` from any perfect difference set mod v = q²+q+1 (Lean v4.33.0, Mathlib v4.33.0). With a Singer
  difference set mod 183 this gives PG(2,13) as an instance of exactly the structure used by the formal statement,
  so the witness half c(PG(2,13)) ≤ 5 becomes a finite `decide` check against that structure. (The ≥ 5 half needs
  the UNSAT certificate in Lean; out of scope for now.)
- `ErdosProblems/Erdos664/{Probability,Analysis}.lean`: affine-line counting lemmas over a finite field, independent
  Bernoulli vectors, sub-Gaussian tail bounds, union bound over lines. Adapting them gives a formal
  c(PG(2,p)) = O(log p) (needs the upper tail as well as the lower tail they prove).
- Both are candidates for the Lean plan in 2026-12-15_solved_conjectures_scan/memo.md (Prove2Me defs): prefer the
  Mathlib `Configuration.ProjectivePlane` route, since that is the type the formal-conjectures statement quantifies over.
