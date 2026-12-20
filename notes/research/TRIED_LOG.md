# Record of everything tried for Erdős #1159 (TRIED_LOG)

Last update: 2026-12-19 (wave 66 cap-4 chain added; wave 60 on 2026-12-13; wave 59, with its second round as W59b- entries, and waves 50, 54, 55, 51, 52, 53 before).

## Purpose

This file records every attempt made so far on Erdős #1159: every lead, every computation, every literature check and every tool. It exists so that no attempt is repeated identically. Variants are encouraged: other parameters, other primes, groups or families, another order of steps, combinations of two leads, other solvers or encodings. Each entry therefore lists what was done with its exact parameters, what came out, why it stopped, and which variants remain untried.

The record is built from the memos (`notes/research/<dir>/memo.md`), their reviews (`review.md` where present), `BARRIERS_INDEX.md`, `notes/OBJECTIVE_1159.md`, `PRIOR_ART.md`, `notes/RESEARCH_BRIEF_2026-12-05.md`, `results/q13_cap4_status.md` and the `compute/*/README.md` / `NOTE.md` files. Where a later wave already covered a variant, the entry says so ("later: …"), so that it is not proposed again as untried.

## How to use it

1. Before starting a lead, search this file (by method name, family, group, prime or solver) and `BARRIERS_INDEX.md`. If the same method with the same parameters is listed, do not redo it. Pick an untried variant instead, or state explicitly what differs.
2. Barriers in `BARRIERS_INDEX.md` apply to whole classes of methods. A variant that falls inside such a class (for example a polynomial-in-q LP on ≤ 6-point types, or a weight-linear p-adic method) is not new, even with new parameters.
3. Solver verdicts marked "uncertified" or "timeout" are not evidence of non-existence. Re-running them with a proof-producing solver is a legitimate variant.
4. For every new lead, append an entry in the matching theme section, in wave order, with exactly the format below, and add one line to the table of contents. Update "Last update" at the top.

Entry format:

```
### <ID> — <short name>
- **Wave / dir:** <wave>, <directory or file>
- **Direction:** <YES (construction) / NO (lower bound) / data / literature / tooling / reduction>
- **Method & exact parameters:** <what was done, in order, with primes, sizes, groups, solvers, limits>
- **Outcome:** <results, verdict of the review (SOLID / NOT SOLID / flawed), corrections>
- **Why it stopped:** <barrier, budget, finished, pre-empted>
- **Untried variants:** <variants not yet done; "(later: …)" when a later wave did one>
```

ID prefixes: `W<n>-` wave n; `DS2-` dossier step 2; `XR-` cross-ratio panel check; `SW-` sweep p = 41..151 before wave 22; `Q13-` PG(2,13) cap-4 pipeline. Notation: c(Π) is the least cap C such that Π has a blocking set with at most C points on every line; "cap-C set" means such a blocking set; t_i is the number of i-secants; s = |S|; A03 is the target "no cap-4 blocking set in PG(2,p) for p large".

Deduplication: the 285 entries (recounted 2026-12-13 after adding wave 60, from the `### ` entry headings, excluding the format template and the table-of-contents section headings; the earlier figure 195 was off by one) come from four extraction passes over waves 1–25 plus an audit pass (which added W25-cap8-401, W25-structure-recipes, W25-structure-stabilisers, W25-lit and Q13-round3), plus W25b-singer-oneorbit and 15 wave-26 entries (W26-*, from 2026-12-12_wave26_crossdomain), plus 6 wave-28 entries (W28-p1-mod3stab … W28-p6-cap4prime, from the 2026-12-12_wave28_* directories), plus W27-r1-signed-kr, plus 3 wave-29 entries (W29-violcost, W29-pg64cap4, W29-conjJ-lit, from the 2026-12-12_wave29_* directories), plus 7 wave-30 entries (W30-sumproduct, W30-closure, W30-stepanov, W30-lit-typeset, W30-incidence, W30-dichotomy, W30-yes-recursive, from the 2026-12-12_wave30_* directories; W30-sumproduct includes its deepening), plus 7 wave-31 entries (W31-directions, W31-bbm-arcs, W31-ultra-approx, W31-entropy-slicerank, W31-elliptic-pencil, W31-q17-route, W31-modcount, from the 2026-12-12_wave31_* directories), plus 6 wave-32 entries (W32-mobius-helfgott, W32-vosper-critical, W32-classify-small, W32-polychromatic, W32-program-search, W32-target-cap4, from the 2026-12-12_wave32_* directories; W32-target-cap4 includes its deepening), plus 4 wave-33 entries (W33-sdp-prime-axioms, W33-type1n-primepowers, W33-nie-adapt, W33-synthesis, from the 2026-12-12_wave33_* directories; W33-type1n-primepowers includes its deepening), plus 6 wave-34 entries (W34-c1_tangentfree_shapeB, W34-c2_linefree_ball_rich, W34-c3_direction_load_tradeoff, W34-c4_structured_f_sat_absorber, W34-c5_intergraph_perspectivity, W34-c7_singer_conic_absorber_quickkill, from the 2026-12-12_wave34_* directories), plus 5 wave-35 entries (W35-statmech, W35-pseudorandom, W35-proofcomplexity, W35-pfr-km, W35-linearforms, from the 2026-12-12_wave35_* directories), plus 5 wave-36/37 entries (W36-cites-ip, W36-keyword-sweep, W37-mine-blocking, W37-mine-polynomial, W37-recombine, from the 2026-12-12_wave36_* and 2026-12-12_wave37_* directories), plus 6 wave-38 entries (W38-pencil-uniform-c4, W38-m4-upper-half, W38-chebotarev-closure, W38-joint-uncertainty, W38-fixedchar-falsifier, W38-thinning-extremal, from the 2026-12-12_wave38_* directories), plus 4 wave-39 entries (W39-cuttingplanes, W39-operator, W39-hjelmslev, W39-mixed-order, from the 2026-12-12_wave39_* directories; W39-mixed-order includes its deepening), plus 2 wave-40 entries (W40-topological, W40-defect-ilp, from the 2026-12-12_wave40_* directories), plus 2 wave-41 entries (W41-oa-hunt, W41-forward-boros, from the 2026-12-12_wave41_* directories), plus 4 wave-43 entries (W43-pencil-variance-ladder, W43-structured-alignment, W43-p5-seed-lift, W43-cp-certified-mining, from the 2026-12-13_wave43_* directories), plus 3 wave-44 entries (W44-dual-gowers-nonclassical, W44-sg-core-bounded-kelly, W44-wigner-mub-tensor-magic, from the 2026-12-13_wave44_* directories), plus 6 wave-42 entries (W42-loweredge-2p, W42-coresecant-partial-blocking, W42-twoabsorber-cubic-centre, W42-szonyi-weiner-defect, W42-tangency-bezout, W42-cofactor-fibres, from the 2026-12-13_wave42_* directories; W42-szonyi-weiner-defect includes its deepening), plus 4 wave-45 entries (W45-f3-incidence-test, W45-q7-core-extraction, W45-vstar-arithmetic, W45-b0-ble2-q9-q11, from the 2026-12-13_wave45_* directories), plus 4 wave-46 entries (W46-curve-incidence-test, W46-exact-u4-u5, W46-prank-sg-invariant, W46-yes-outside-char3, from the 2026-12-13_wave46_* directories; W46-exact-u4-u5 includes its deepening), plus 4 wave-47 entries (W47-C3-deepen, W47-cap6-p59-target, W47-loweredge-decay, W47-light-pencil-C6, from the 2026-12-13_wave47_* directories; W47-C3-deepen includes its deepening), plus 4 wave-48 entries (W48-multicentre-joint, W48-char3-q27, W48-b0-p11, W48-v8-close, from the 2026-12-13_wave48_* directories), plus 4 wave-49 entries (W49-p103-partial-hesse, W49-proportion-AGY, W49-prime-T1-normalised, W49-exact-cubic-richness, from the 2026-12-13_wave49_* directories), plus 4 wave-50 entries (W50-cap6-71-73, W50-heavy-pencil-census, W50-heavy-pencil-lemma, W50-BBB27, from the 2026-12-13_wave50_* directories; wave 50 was stopped during deepen, so no entry includes a deepening), plus 3 wave-51 entries (W51-b0-p11-finish, W51-multicentre-SA2, W51-gap-audit, from the 2026-12-13_wave51_* directories), plus 3 wave-52 entries (W52-bounded-tangent-lemma, W52-N3-barrier-theorem, W52-asymmetric-witnesses, from the 2026-12-13_wave52_* directories), plus 1 wave-53 entry (W53-direction-weights, from 2026-12-13_wave53_direction_weights), plus 3 wave-54 entries (W54-propO-char3, W54-charC-corridor, W54-tangent-census, from the 2026-12-13_wave54_* directories; W54-propO-char3 includes its deepening), plus 3 wave-55 entries (W55-D3-lemma, W55-A2star-alignment, W55-BR7-completion, from the 2026-12-13_wave55_* directories), plus 9 wave-59 entries (W59-S1-torus, W59-S1-singer, W59-S1-robust, W59-S2-conjecture, W59-S2-bridge, W59-S2-data, and the second-round entries W59b-S1-torus-extend, W59b-S1-singer-moments, W59b-S2-bridge-weakest, from the 2026-12-13_wave59_* directories; W59-S1-torus includes its deepening), plus 7 wave-60 entries (W60-monodromy-check, W60-torus-narrow, W60-torus-small, W60-singer-J, W60-inverse-algebraic, W60-inverse-spectral, W60-torus-note, from the 2026-12-13_wave60_* directories; W60-torus-narrow and W60-torus-note include their deepening). Waves 56 and 57 are not yet recorded (in progress); wave 61 is in progress. Leads that appeared in two passes (the PG(2,13) audit and pipeline; the K_r family across waves 9, 23, 24, 25; the Alon Conjecture 3.2 entries of waves 1, 12, 13) are kept as separate entries only when they are separate attempts, and point to each other. Where two sources disagreed, the reviewed (corrected) figure is kept.

## Table of contents

### 1. Constructions and upper bounds (YES direction, and barriers to construction families)

- W1-A01-defin — Definable bounded-cap blocking sets — no: definable sets miss ≥ δq² lines.
- W1-A16-singer — Singer-subgroup-invariant sets — invariant caps 6–8 for p ≤ 107; window conjecture open.
- W1-B01-gggkkp — Port of GGGKKP no-(k+1)-in-line machinery — Poisson-load obstruction; random matching overloads Θ(q²) lines.
- W1-B05-nibble — Nibble / conflict-free matching + repair — generic methods capped at e·ln q (barrier).
- W1-C01-agyq54 — AGY Q5.4 unions of curves C_α — Θ_d(log q) cap; pre-empted (published 2026-11-26).
- W1-A13-repair — e_C repair lemma and e_C data — reduction holds; e_5 ≈ cp² refuted by Singer sets.
- W1-B02-greedy — Random greedy capped process — spread processes need Σ K_t ≥ (1−ε)(q+1) ln q.
- W1-B03-absorb — Absorption: repair phase is free — #1159 ⇔ e_K ≤ q^{1−δ}; superseded by W2.
- W1-B20-kestenband — H-invariant sets in PG(2,q²) — cap ≥ (1/2−o(1)) log₂ q for the class.
- W2-amplif — Amplification e_{K1+K2} ≤ e_{K1}e_{K2}/N — #1159 ⇔ e_K ≤ q^{2−a}; probably folklore.
- W2-eK-sandwich-witnesses — e* sandwich, e_K tables, witnesses — c(37) ≤ 5, c(53), c(61) ≤ 6 verified.
- W2-bulk — Independent-PGL-placement barrier — independent placements give cap ≳ α(1+δ) ln q.
- W2-nondef — o-minimal / order-definable constructions — o-minimal families force C ≥ c p^{1/6}.
- W2-pencil — Strongly Rayleigh random constructions — SR measures need cap ≥ (2e−δ) ln q (barrier).
- W3-sporadic — Sporadic sets as exceptional-group configurations — c(31), c(37), c(43) ≤ 5; fixed configurations block ≤ 2 orders.
- W3-bohr — Bohr sets with repairs — Bohr sets dominated by greedy; headline claim withdrawn.
- W4-upper-sweep — Group-invariant SAT upper bounds, Singer coset lemma — c(47) ≤ 6 new; c(67), c(79) ≤ 6 known.
- W9-construct-C1 — Known witnesses as group-orbit unions — classification; "only Singer and K_r survive" refuted.
- W9-construct-C2 — Singer-coset scan with CP-SAT, m ≤ 1500 — failed; timeouts misread as UNSAT.
- W9-construct-C3 — Split-torus family K_r, p ≤ 227 — new c(197) ≤ 7; gcd filter not exhaustive then.
- W12-otherfamily — Kestenband-arc unions in PG(2,q²) — cap Θ(log q) for the class; exact minima q ≤ 13.
- W12-flat — Flat convolutions / discrepancy rounding — Spencer rounding stuck at Θ(log q); closes B07.
- W13-kestenband — Kestenband arcs: conic structure, orbit unions — Θ(log q) cap, robust to o(q²) patching.
- W14-tangents-A17p — p-part of stabiliser of a cap-C set — no order-p element once p ≥ ((C−1)2^{C−2})².
- W15-growth-witnesses — Re-derived witnesses at p = 31, 43 — cap 5 confirmed; new 75-point set at 31.
- W15-growth-search — Invariant search: cap 5 at 47, cap 6 at 83 — nothing found; exclusions uncertified, coverage incomplete.
- W15-sq-witnesses — Singer-subgroup orbits at Q = 25, 49 — c(PG(2,25)) ≤ 5, c(PG(2,49)) ≤ 6.
- W15-sq-lemmaP-thmT — Perspectivity Lemma P, non-split-torus Theorem T — solid restrictions; likely folklore.
- SW-sweep-main — Group-invariant SAT sweep p = 41..151 — 12 verified cap-7 sets; no cap 5/6.
- SW-sweep-redispatch — Re-dispatch p = 41, 61, 109 — c(41) ≤ 5 (99 points), c(109) ≤ 7.
- W22A-transplant — p = 41 recipe at other p ≡ 1 mod 4 — blocks only at 13, 17, 29, 41.
- W22A-curvefam — Unions of Fermat-cover curve pullbacks — miss a positive fraction of lines for p ≥ 67.
- W22A-Gm-SAT — toruscyc:m invariant SAT, m = 2..7 — cap 7 up to 109; timeouts from 113.
- W22B-ls2-sweep — Weighted tabu LS + CaDiCaL, p = 29..151 — new c(127), c(131) ≤ 7.
- W22C-fewcheck — Unions of ≤ 3 orbits, 57 primes ≤ 400 — new c(163), c(191) ≤ 7.
- W22C-predictions — Model-ranked K = 5 targets — handed off; top targets never run long.
- W23-largep-K7 — Cap-7 search p = 199..397 — nothing found (weak search, not evidence).
- W23-largep-K8 — Cap-8 search p = 199..397 — 34 witnesses at 27 primes.
- W23-krmu — μm-coset subfamily of K_r — no cap 7 at 199..397; cap 8 at 293.
- W24-kcensus — Complete K_r census p = 101..397, K = 7, 8 — last cap-7 at 197; 6 new cap-8 sets.
- W25-Kr-theoremK — Theorem K: K_r family barrier — K_r-invariant cap → ∞ for r = o(log p).
- W25-kr1d-census — Exact 1-D search of kr:2, kr:3 — kr:3 cap 7 dies after 149; cap 8 after 397.
- W25-singer-S1-S4 — Singer-coset unions: Fourier facts — sieve does not transfer; needs Jacobi-phase cancellation.
- W25-cap8-401 — lsinv cap-8 search p = 401..509 (kr last) — cap 8 at 461 (singer:571:1, one orbit); 18 primes timeouts.
- W25b-singer-oneorbit — One/two-orbit Singer-subgroup sets, all p <= 2003 — no cap <= 9 past 631 (one orbit); cap-9 sets at 499, 631.
- W25-structure-recipes — μ4 / K_3 / all-K_r recipes beyond the data — every recipe thins out; cap-9 sets at 401..1229.
- W25-nondesarguesian — Small-cap sets in non-Desarguesian planes, orders 9..243 — c = 4 for GTF(27), GTF(243); Hall(16) etc. only cap 5; consistent with bounded c (data only).
- W26-ergodic-bands — Skew-product band sets, 1-D window reduction — cap 8 at p = 31; first moment and Weil kill the family.
- W26-topo-homology — Homology / index gap between cap-C and non-blocking complexes — degree version refuted at q = 3, 4; c(PG(2,3)) = 3.
- W26-topo-singerint — Singer discrete-log intervals — cap ≈ 1.85 ln q, worse than random.
- W26-arith-frobcoset — Frobenius coset / exceptional covers, μ4 lottery — L1 false as stated; covered by A01 + AGY.
- W26-alg-mixedtorus — Mixed torus F_{p²}^* invariant sets — uncertified INFEASIBLE; dead family.
- W26-construct-redei — Rédei-transversal decompositions — no N_B ≥ εp; B = 2 is Segre.
- W26-construct-segments — Singer segments × cosets — dominated by singer:d; cap 9 at p = 199.
- W26-meta-progressions — Additive-complement reformulation, Singer progressions — log growth, no better than random.
- W26-meta-spencer — Biased Spencer / constructive rounding — log factor tight for random bipartite graphs.
- W28-p5-torusK — Theorem K beyond K_r: H_{s,t}, conic stabilisers, Singer gap — K* at sketch level; Singer of order ≍ p conditional on Conjecture J.
- W30-yes-recursive — Constructions with p-growing description at fixed cap (ternary/binary linear sets, θ-powers, √p-degree monomials, digit-swap graphs, polar Schreier sets) — no YES family; Theorem PS: polar sets need cap ≥ (½−o(1)) log₂ q, field-agnostic.
- W31-elliptic-pencil — Coset unions on a pencil of cubics (Hesse), projected genus-1 quartics — coset family equal to or 1–2 worse than unrestricted search at q = 9..97; group law constrains one member only, with multiplicity; quartic unions cap ~ log p (W1-B05).
- W32-program-search — Uniform formula (program) search across primes — 16,379 formulas at the random level; bounded grammars (clauses on boundedly many bounded-degree curves) excluded by AGY via containment; formula #6 blocks at q = 3^r (char-3 effect); band/Bohr atoms open (item 22).
- W33-type1n-primepowers — Characteristic picture: type (1,n) sets, two-graph constructions, char-2 cap-5 deepening — c(PG(2,p^r)) ≤ p+1, c(PG(2,4^s)) ≤ 5, c(PG(2,2^r)) ≤ 6, c*(3) = 4 (probably classical: Boros, Bruen–Fisher, ISW); invisible for C < p; no type (1,4) set for q = 3^r, r ≥ 3; "no cap-5 in PG(2,2^r), r ≥ 3" refuted; only c*(2) ≥ 5 open; S_B-subset certificates at q = 16, 32, 64.
- W34-c4_structured_f_sat_absorber — Hybrid two-graph: fixed structured f (x², x³, x^{-1}, x^r, D3, D5) plus a local-search absorber g, C = 5, 6 — killed (search data): every f fails from p ≈ 23 at |S| ≤ 2p+C+1; capped unrestricted and free two-graph controls fail at the same level (size class, heuristic); cubic edge fades to 0% by p = 47; Prop. N (cap-2 f, odd q ≥ 47, C = 4) field-agnostic; Lemma M folklore.
- W34-c7_singer_conic_absorber_quickkill — One-orbit Singer set + conic absorber for the missed line orbits, p = 701..2003 — premise empty (min 10 missed orbits at K ≤ 7, reproduced); φ_max ≈ 0.58 like random lines; Deligne excludes φ = 1 only for d ≥ 5p+7; q = 81 Baer orbit has φ = 1 (proof must use q non-square).
- W35-pseudorandom — TCS lens (evasive sets, subspace designs, RS list recovery, linear hashing, Paley e.c. parabola pencils) — pencil barrier = known Paley domination (W9-C1 L5, W31 Prop 4) plus factor 2 (cap ≥ 2n_q); not "worse than random"; Bruen–Fisher {±x³} repeats W30/W32; zero-error list recovery = NO (Rédei with multiplicities, row 75).
- W42-twoabsorber-cubic-centre — Cubic Γ_{x³} plus two local-search absorbers at |S| ≈ 3p, C = 5, 6, 7 — killed (search data): three-graph shapes fail from p = 41 at C = 6; the load-≤3 pencil at V alone reproduces the failure (review control: vertical cap 3 fails, cap 4 solves at p = 41); no primality used; cap 6 at p = 59 open, shape reaches v = 45.
- W46-yes-outside-char3 — O(1)-curve YES constructions at q = 25, 49: additive threshold (Props A–C) and monomial two/three-graph scans — Props A–C folklore-level, additive structure only (equality only for Baer r = 2 and S_A with Q = p); with three distinct graphs q = 27 gives cap 6, not 4, and q = 25 cap 6 for 5/22 exponents; q = 25, 49 no better than neighbouring primes; q = 47 cap 6 conforms to c(47) ≤ 6.
- W47-cap6-p59-target — Cap-6 search at p = 59 (71, 73, 83..113): unrestricted LS and unswept group families — c(PG(2,59)) ≤ 6 SOLID (175 points, mu_12 mixed torus, independently verified; previous best 7); non-discriminating; no hit at 71, 73, 83..113 (no evidence); admissibility lemma = W15 Theorem T.
- W49-p103-partial-hesse — Dissection of the p = 103 cap-7 witness and Hesse coset partial covers + free remainder — 45/117 pieces forced by the order-36 stabiliser hesse_sub plus a birthday coincidence (P ≈ 0.30); Lemma M = W33 Closure Lemma / W38 Thm A / AGY (repeat, vacuous at p ≈ 100 for k ≥ 3); p ≈ 140 edge a 60 s budget artefact.
- W50-cap6-71-73 — Cap 6 at p = 71, 73 outside the gl2/mm catalogue (dg monomial, chi-twisted K_r, gl2t) — c(PG(2,71)) ≤ 6 SOLID record (213 points, Stab = F21 exactly, 4 checkers; novelty vs Illés–Pisinger NOT checked); nothing at 73, coverage holes (C8 at 71, Heisenberg and 16 DUP specs at 73); not a proof route.

### 2. Lower bounds and structure (NO direction)

- W1-A03-T1 — Defect-line lemma — |2s−4q−5| ≤ √(16q+17); trims window ends only.
- W1-A03-T2 — Single-point local-profile LP — feasible for every q ≥ 11; cannot prove c ≥ 5.
- W1-A03-T3T4 — Foliation dictionary, p-divisor multiplicity — Bézout counts give ≈ 2/3 of what is needed.
- W1-A11-dualcover — Dual covering polynomial / vanishing ideal — reformulation only; logic and compute flawed.
- W1-A02-green68 — Green Problem 68: curve structure of cap-4 sets — no oval for n ≥ 16; forward structure unproved.
- W1-A05-window — Mod-3 case analysis of cap-4 sets — f ≥ 3(p+1)/2 proved; ~3p needed.
- W1-A06-containers — Containers / supersaturation for (s,C)-arcs — tautological meta-claim; dropped.
- W1-A15-redeinear — Near-power Rédei polynomial, general C — reformulation; monoid curves of degree Θ(p).
- W1-E02-alon32 — Alon Conjecture 3.2 (random point deletion) — theorems hold; Er81 and the cap form later solved by Nie; Alon's size form (Nie: PRC-V Conj. 4.7) still open (W30-lit-typeset).
- W1-E01-affine — Affine ↔ projective transfer — c(PG)−1 ≤ c(AG) ≤ c(PG)+2; not a reduction.
- DS2-a03lp — A03 profile LP with pair rows, exact Farkas — feasible for every q; counting exhausted.
- W2-footprint — Rédei / lacunary fingerprint lemma — not proved; degree barrier (≈ p vs √p).
- W2-pclosed-proof — Noether identity on Ekedahl quotient — partial theorem; conjectures C1, C2 later refuted.
- W3-elliptic — Cap-C sets E(F_p) ∪ R — reduces to open F_p Green–Tao stability.
- W3-ratio12 — Rédei foliation eigen-data; dual-Hesse counterexample — C1, C2 refuted; generic p_g route dead.
- W3-supersat4 — Cap-4 supersaturation reduction — no supersaturation proved; O3 false for p ≡ 2 mod 3.
- W4-fp-greentao — F_p few-ordinary-lines Conjecture T — conditional theorem; Conjecture T open.
- W4-steiner — (0,1,4)-sets, Tallini Scafati, moment LP — LP min D/q ≤ 2 < 3; p = 11 SAT inconclusive.
- W5-sdp — Level-2 Lasserre / SA for c(PG(2,13)) ≥ 5 — R2/R2+ feasible; SDP blind to integrality.
- W5-medial — Mediality lemma ⇔ Conjecture T — Lemma 2 false; forward mediality unproved.
- W6-arith-P — Integer point-profile system at q = 13 — window [22,34]; point counting cannot reach c ≥ 5.
- W6-arith-B — Theorem B: counting witnesses, q ≡ 1 mod 3 — P-level counting never proves c ≥ 5 there.
- W6-014 — (0,1,4)-sets in small planes — none in orders 5, 7, 11; survivors listed.
- W7-type124 — Sets of type (1,2,4), size 2q+3 — PG(2,7) s = 17 UNSAT (DRAT); family too narrow.
- W7-014gen — Conjecture: (0,1,4)-sets need 2|q or 3|q — census corrected; p = 17, 23 open.
- W8-flag — Flag-level counting barrier for every prime p ≥ 5 — Φ+Q1+Q2 integer-feasible; off/off claim refuted.
- W8-redei — Rédei polynomial with multiplicities, T1–T5 — Δ vacuous for p ≥ 59; barrier.
- W9-triangle — Per-line equations kill q = 11, s = 19 witness — Theorem A solid; small-q only.
- W10-polymult — Polynomial method with multiplicities — equals Cantelli + O(1) for the stated class.
- W10-q17 — Cap-4 sets at q = 17, 19: stabiliser bound — stabiliser order ≤ 3 (444 DRAT); exhaustive out of reach.
- W11-alon664 — Alon #664 transfer, λ-fold pencil theorem — gap is the pencil loss; likely folklore.
- W11-green68 — Green P68: grid transfer, Jacobian–Bohr arcs — no method for #1159; tabu search weak.
- W12-kahn — Random flag deletion barrier (Theorem R) — solid but derivative; C_alg ≈ 2.07 ln p − 1.31.
- W12-alon32 — Alon Conj. 3.2 first moment over minimal sets — overclaims; pre-empted by Nie.
- W12-radon — Radon / dual weighting / p-adic lattice (A07) — nothing beyond line-local counting.
- W13-galois — Z/p² Galois-ring / p-adic polynomial method — weight-linear p-adic tools provably useless.
- W13-signedsat — Signed relaxation of cap 4: types A and B — q = 5, 7 settled; q ≥ 11 undecided.
- W13-rigid — Containers for C-arcs; Nie prior-art alert — pre-empted by Nie arXiv:2609.07736.
- W14-segre-glt — Weighted Menelaus–Wilson, generalised tangent lemma — weight-linear, blind; A14 closed.
- W14-tangents-identity — Tangent–defect identity, "dual two-character" claim — "iff" false; folded into A03.
- W14-tangents-M3 — Mod-3 congruences for t2, t3 — no type (1,2,4) when q ≡ 2 mod 3.
- W14-tangents-A22count — Moment relaxation scan for restricted types — no contradiction at any prime ≤ 400.
- W16-nearcube — Near-cube extraction G_m = U_m³V_m — 2/3–3/4 barrier; A03 not proved.
- W16-ratio — Ratio conjectures and p_g bound — p_g bounds miss by factor ≥ 4.5; route closed.
- W17-abc — Mason–Stothers / Davenport on near-cubes — weak Riemann–Hurwitz (s ≥ 5p/3); A12 closed.
- W17-halfwindow — Squarefreeness of G on s ∈ [2p−2√p, 2p] — core already Lemma Δ (ii); nothing closed.
- W17-affine-values — Exact c_aff(AG(2,q)) for q ≤ 9 — values 2,3,3,4,4,4,4; not a reduction.
- W17-affine-sat11 — c_aff(AG(2,11)), c_aff(AG(2,13)) ∈ {4,5} — undecided (budget).
- W18-nonrational — Non-rational part of Disc_T(G) — deg E is a function of rational counts; closed.
- W18-pseudoG — G-only (pseudo-Rédei) relaxation — equivalent to the original problem.
- W19-charfilter-barrier — Tarski–Seidenberg barrier for polynomial-in-q systems — all ≤ 6-point LP/SDP certificates impossible.
- W19-proofmining — Mining DRAT certificates for local lemmas — refutations are global; local lemmas extend.
- W20-bmy-B1B2 — Weighted orbifold BMY, r = 4 neutrality — every Chern inequality blind to 4-points.
- W20-bmy-liftA — Hirzebruch in char p for W_2-liftable sets — vacuous: gives a window, not contradiction.
- W20-gadgets-theory — Minimal char-p-only configurations k(p) — known (BFKM, Brylawski); separates nothing.
- W21-covers — Curve-augmented BMY, non-abelian covers — needs rich curves nothing forces; q = 27 artefact.
- W21-height — Characteristic set and height of M(S) — χ = {p} generic; height route empty.
- W24-lowerbound-judgement — Moments, spectral, discrepancy, field-agnostic — dead end for c ≥ 5.
- W26-coding-schur — Mod-p code, Schur powers, lattice Λ — C_p^{*2} = F_p^N; mod-p arguments blind beyond C = 2.
- W26-coding-R1 — Signed lattice relaxation R1 — single dual-vector certificates impossible; untested numerically.
- W26-ergodic-loeb — Loeb / ergodic limits — S = a line defeats them; folklore.
- W26-arith-momentLP — Factorial-moment LP to order C — feasible for C = 5..12; tautological.
- W26-alg-deltairr — δ_irr irreducible blocking curves — reduction loses the cap; D/√p ≈ 2.0–2.5 data.
- W28-p1-mod3stab — Mod-r load stability (P1), Szőnyi–Weiner interface — circular for C = 4; robust form false at p = 13; false for C ≥ 5 on witnesses.
- W28-p2-pplus1 — Mod-r invariants with r | p+1, Alon permanent — blind beyond Λ; capped at q = 3^k; B_5(19) true.
- W28-p3-char0 — Char-0 question Q and char-0 → char-p transfer — lifts blind to primality; real-lift cap < 1 only for q ≥ 32.
- W28-p6-cap4prime — Ball t-fold bound on the dual set U — only s ≤ 2p+1; removes 9 sizes for p ≤ 200; centre needs 3.3–4.7× Ball (later: W37-mine-blocking, valid on the whole window).
- W27-r1-signed-kr — Signed relaxation R1 on K_r — = 0/1 with side orbits 0; signed side orbits separate at p = 29..61 (C = 7).
- W30-sumproduct — Sum-product / Freiman / growth lens, Theorem F and Theorem T (with deepening) — Barrier F-energy: energy upper bounds lie above the random level at the window centre; no cap-4 set found at q = 25, 49, 121 in 54 invariant classes (38 infeasible, 16 unknown; solver verdicts, no certificates).
- W30-closure — Projective closure depth (quadrangle, relative closure, forcing configurations) — D(p) = Θ(log log p), D(p) ≥ 5 for p ≥ 1231; closure statistics characteristic-blind; CD reduction known (W20).
- W30-stepanov — Stepanov / auxiliary polynomials with the upper bound n_L ≤ C, complement curve e*(S) — upper Rédei empty in the window (Ball regime); e* = e0 on non-orbit prime witnesses.
- W30-incidence — Stevens–de Zeeuw / Vinh / Rudnev on derived configurations — Lemma G kills S-anchored ones; dense: field-agnostic; intermediate: no tool; Prop. 5 is data.
- W30-dichotomy — Structure vs randomness via higher-order collinear counts T_j — branch (a) vacuous (Lemma 2, field-agnostic); bounded-C inverse theorem has no mechanism.
- W31-directions — Direction theory over prime fields (Lovász–Schrijver, Szőnyi extension, special directions) — needed lemma ν ≥ (p−1)/2 is circular (≡ NO via Prop. 2.1); ν ≤ 3 on prime witnesses; instance of W30-lit-typeset.
- W31-bbm-arcs — Ball–Blokhuis–Mazzocca n-th powers / pure directions at prime p — heuristic barrier B-BBM: global mod-d structure killed by counting (= W28-p1 Prop 1); partial versions need ~Cp/(C+1) pure directions, 0–1 observed from p = 13.
- W31-ultra-approx — Ultraproducts, approximate stabilisers, Lie models — overlap moments up to order 4 random-like, dim X_δ ≤ 4; only prime-sensitive step is folklore unipotent exclusion (split/mixed/Singer torus allowed; Stab need not be abelian).
- W31-entropy-slicerank — Entropy (Shearer, F_p EPI, entropic Freiman) and slice/flattening rank — ignore blocking or primality; prime witnesses at random level; entropy form of Barrier F.
- W31-modcount — Counting (1..C)-sets modulo primes (Sylow/orbit congruences, Chevalley–Warning, transfer matrix) — p³ ∣ N(p,C) for p ≥ 7 (C = 4), p ≥ 11 (C = 5) = W14-tangents-A17p + orbit–stabiliser, characteristic not primality; gap N ∈ {0} ∪ [p³,∞) makes congruences existence-blind.
- W32-mobius-helfgott — Two-pencil (Möbius) coordinates; growth in SL2/PGL(2,p) — lines ↔ solvable Borel AGL(1,q) (sum-product territory); conics unconstrained beyond third moments; q = 9 obstruction additive, not a subgroup.
- W32-vosper-critical — Inverse sumset theorems (CD, Vosper, Freiman 2.4, Kneser) — bounded loads give expansion for sumsets realised in S; level sets at the random level; Kneser only on the q = 27 two-graph; restates Barrier F-energy.
- W32-polychromatic — Polychromatic / cover-decomposition / discrepancy (BPRS arXiv:1009.6144) — parameter-blind existence; lower side = second moment or vacuous LP; Blokhuis pc bound (W30) acts at 1.5p; cpart data q ≤ 9.
- W32-target-cap4 — General-p transfer of the q = 13 cap-4 proof; Lemma T*; Cor T* as LP cuts at q = 17, 19 (with deepening) — Core(p) = whole T1 window; T* prime-only, violated at q = 9 s = 19 (non-exact set); zero LP gain for s ≡ p+1; slack at the centre heuristic.
- W33-sdp-prime-axioms — Moment LP/SDP plus prime-only axioms (Blokhuis, Ball t-fold, Rédei, CD, SdZ) — S_{3^r} satisfies every counting-level axiom, so W19 Tarski persists (corollary of W19 Thm 1); applicable centre slack 0.10p² (C = 5), 0.07p² (C = 7); Thm 2 only asymptotic; zero gain at C = 4 over W1-A05.
- W33-nie-adapt — Nie containers + Janson in deterministic PG(2,p) — any leaf certificate ⇔ NO_C; injected randomness: P < 1 ⇔ NO_C; zero supersaturation only on the lower half of the C = 4 window (to 2p+2); upper half needs m_4(p) ≥ 2p+2.5+2.45√p (open).
- W33-synthesis — Cross-wave synthesis: NO-proof forms, inverse step S\*, Closure Lemma, YES requirements, ranked attacks — S\*(C) ⇔ NO_C at large p (reformulation); Closure Lemma = W1-A01-defin + E; "no extremal principle forces S\*" refuted for thinned subsets at p = 307.
- W34-c1_tangentfree_shapeB — Tangent-free off-S point (shape B0, Ble2, shape A), C = 4: CaDiCaL + LRAT/DRAT, exact bookkeeping — B0 and A UNSAT at p = 7 (first certified); exact ε = 0 case SAT at q = 5 (review witness) and q = 9; nothing decided at p ≥ 11; W33 identity + mod-3 residues, no obstruction; Rédei form = W16 barrier.
- W34-c2_linefree_ball_rich — Ball t-fold route on U plus richness of the dual lines P* (R0 and sec2 relaxations) — R0 feasible with excess ≪ E_max at p = 11, 13, 17 (dead for p ≤ 17); Lemma S elementary; line-free framing obsolete (W37 Result A); sec2 bites at p = 13 but is a (U, F) condition, not a Ball bound.
- W34-c3_direction_load_tradeoff — Direction–load tradeoff DLT(C) (bijective slopes of cap-C graphs) as input to c_B(p) → ∞ — vacuous reduction (TG family ⇔ c_B → ∞); prime witnesses have max |D_h| = 1; Lemma 2 holds at char = C, so it cannot prove DLT; Lemma 3(c) true only up to relabelling; partial repeat of W26-construct-redei.
- W34-c5_intergraph_perspectivity — Inter-graph perspectivity detector (centre (0:1:0), exact over splits) on 717 two-graph witnesses — random level (combined z = 0.65); W31-ultra-approx statistic restricted to one centre; one-function shape incl. non-involutory homologies exists at p = 13, 17, 19; Goursat δ ≥ 1/9 with no exception; exclusion needs degree-uniform Chebotarev (AGY).
- W35-statmech — Cluster expansion / lopsided LLL / Bethe / loop series — YES = ESS union bound (lopsided graph K_{N,N}); Bethe two-sided refuted (q_B(7) = 339, q_B(8) = 603); moment-Bethe beaten at 41, 43, 191, 197, 461, 797, 1229 (no p = 47 witness); loop series not absolutely convergent.
- W35-proofcomplexity — Nullstellensatz degrees, order-0 dual, Frobenius residue-class certificates — NS_Q degree 6–7 (C = 2), 10 at q = 5 and ≥ 11 at q = 7 (C = 3); F_p-NS ≥ 2C; C = 4 open classes {6, 10} mod 11, {0, 6, 10, 12} mod 13 (p = 13 not a test); class 5 mod 7 at C = 3 gives degree 10.
- W35-pfr-km — PFR/Marton, Kelley–Meka, Croot–Sisask, Bogolyubov–Ruzsa, regularity — KM-radius / torsion barrier (Barrier F-energy restated); h Fourier-uniform (projection–slice, known); Marton vacuous at torsion p; search-found prime witnesses random in all charts.
- W35-linearforms — Higher-order Fourier / linear forms / transference / dense models on F_p² — refinement of W30-dichotomy / W12-radon: fixed-t systems below the Conlon–Gowers/Schacht threshold; dense models line-flat (fractional model is YES); constructed witnesses p ≥ 31 not Fourier-random (energy z +9.5..+44).
- W37-recombine — Ball on U over the whole window, defect-tolerant Lemma T, Ball–Gács I(f), small-weight codewords — 70 new top-of-window sizes (p ≤ 1009); Theorem A2 needs > ≈ 2p/3 aligned defect directions; I(f) ≤ 4; no route.
- W38-pencil-uniform-c4 — Pencil-uniform (1..4)-sets: all lines through O of load 3 (U3), variants — characteristic-blind structure (O ∈ S, s = 2q+3, R(m) = 4q − 2e(m) = W33 identity); DRAT UNSAT at q = 7, 8 only; q = 11 undecided; SAT at q = 4, 5, 9; C = 5 false at p = 11 (repeat W33); direction spectrum only upper-bounds ν.
- W38-m4-upper-half — Upper half of the C = 4 window via (k,4)-arc bounds + blocking — m_4(p) ≥ 2p+3 (two conics + centre), Braun records at the top for 7 ≤ p ≤ 23; W1-A05 Thm 1+2 + Prop. U + full Lemma Q remove 561/6623 sizes (8.5%, p ≤ 1000), all in the top 8.
- W38-chebotarev-closure — Explicit / degree-uniform Closure Lemma (Entin + Cafure–Matera), escape criterion — p₁ astronomical (7.8·10¹⁰ for one cubic), θ_k = 3/(13J₀); k = 1 subsumed by Blokhuis / AGY23; Prop E necessary only (exact for transversal lines); AGY23 degree ≥ 4p^{3/4}+1 escapes; symmetric conic unions err ≈ p^{3/2}.
- W38-joint-uncertainty — Joint multi-pencil Tao/Chebotarev uncertainty via the slice theorem — refinement of Barrier LF: Theorem Z = W35-linearforms Prop 3.3; (Z3) and "1 + C" corrected (1 + τ(d)); Prop N (v_p(N_d) = first nonzero mod-p moment) falls back on the mod-p lens; Parseval gives C ≥ 4.
- W39-cuttingplanes — CG closures, symbolic floors, RoundingSat refutation sizes — PGL-invariant closures (standard), first-moment floors polynomial; Prop. D′ restates W19/W33 for CP floors (period divisible by 3 at C = 4; 1/(2q+1) multipliers also periodic); CG rank ≥ 2 at q = 5, 7 (C = 3, numerical); RoundingSat search-dominated, q = 13 no result, uncertified.
- W39-operator — Operator assignments / synchronous-game NPA — commutativity automatic in any linear space (folklore-level), so NC = commutative SoS; game NPA-1 exactly reducible (110 types, q ≥ 7), feasible at q = 13 (|S| = 57/2, lifted W5-sdp witness), Tarski-blind (corollary of W19 Thm 1).
- W39-hjelmslev — First-order lift obstruction ob(S) to PH(2, W_2(F_q)) — ob ≠ 0 generic (random and char-3 YES sets), ob = 0 for q11_cap4 and two 21-point cap-5 sets; Theorem B likely folklore (von Staudt / Brylawski); counting cannot see ob (Prop. N); c(PH(2,Z/4)) = 4 (solver).
- W39-mixed-order — Prop 4.1 → Ball → LS chain on U, conditional fold–Ball dichotomy (with deepening) — |U| pinned up to t3 (W37-recombine A1); k ≤ 1 elementary in every plane of order ≥ 8; "r = 2 ⇒ k = 0" open, not derivable; LS saturation on U generic; forced pencil gave no q = 13 speed-up.
- W40-topological — Equivariant topology (Dold, Smith, Z_p-index, Hom/box complexes, convex relaxations) for NO — barrier: C < p ⇒ free translation action, q² | χ(K_C); emptiness principle tautological (∅ satisfies every freeness invariant); full-line Hom complexes discrete, so obstructions = finite SAT certificates (≥ q+2 lines; sharpens W26-topo-homology (iii)); "free iff C < p" false (PG(2,3), C = 3); 5³ | χ(AG(2,5), C = 4) = 6000 unexplained.
- W40-defect-ilp — Defect-tolerant Lemma T at its limits (A2*, cofactors + exact alignment search, Props U/E/C3/F, Ball recount, Ball–Gács Conj 2.5) — reduction barrier: A2* needs > 5p/9 + O(d0) aligned directions (C = 4 centre); Prop U ceiling |A|/C ≈ p/2 (tangency weights, non-A sets not covered); alignment automatic only in char | C−1; prime maxima at null level except Klein (large d0); spectra recount adds no removal.
- W42-loweredge-2p — Lower-edge lemma |S| ≤ 2p+K(C) via Blokhuis + Szőnyi–Weiner stability — finite lemma FALSE (repo witnesses at 2p−7 for p = 19, 29, 41); Prop D / Cor D1 = uniform W1-A05 Prop V (SW vacuous at primes); counting stops at 1.5p.
- W42-coresecant-partial-blocking — Core K = {load 3, 4} as a partial multiple blocking set of the P* — demand = W37 Lemma W reweighted; R_K feasible at the p = 13 centre, R_K+ open there but satisfied at q = 27; T ≈ p beyond every prime-only bound.
- W42-szonyi-weiner-defect — SW stability on the defect-weighted 2/3-secant multiset; Theorem C3 (char 3, mod SW Thm 4.3) and deepening — prime side vacuous; char 3: three pencils, 2q ≤ |S| ≤ 2q+5 (h ≥ 4), 53 ≤ |S| ≤ 60 at q = 27; H_p killed at data level (random level).
- W42-tangency-bezout — Tangency-weighted Bezout count (W40 gap R1) — A2*-W, Prop UT, Cor H correct but routine; excess O(1) at or below chance; threshold 5p/9 + 2/9 − (5/9)t̄; literal kill criterion not met (kill in substance).
- W42-cofactor-fibres — Cofactor alignment as fibres of a rational function (W40 gap R2) — A2* sees only g, needs g ≥ 0.68 f̄; Klein = classical Rédei quotient (g = 0); overdetermination only in an entropy-overcounting model; char-3 B bug fixed (170/844).
- W43-pencil-variance-ladder — Pencil-variance ladder (SAT + DRAT per profile), q = 7, 8, 11, controls q = 5, 9 — V*(7) = 2 (3 LP-only exclusions uncertified); V*(5) = V*(9) = 0, V*(8) ∈ [14/9, 4] at solver level (not monotone); q = 7 exclusions not explained by aggregated mod-3/pair counting (126/126 LP ⇒ ILP); W38 §2.5 exact F₃ untested; U2 = W34-c1 B0.
- W43-structured-alignment — Symmetry-forced alignment for A2* (Lemma 0, Props S1/S2, Theorem SA), structured families p = 29..101 — symmetry forces ≤ (p−1)/2 < |A|/4 < 5p/9; whole-orbit coincidences only in degenerate sets (d0 ≥ p−2); torus/csd d0 ≥ 0.29p; biting d0 ≤ 0/2/3 at p = 29/61/101; 0 A2* violations.
- W43-p5-seed-lift — q = 5 tangent-free seed (one Stab(R)-class, μ₃ torus), character two-graph and μ_r torus lifts, p = 11..101 — two-graph lifts min cap ≈ p/2 (KILL); torus family = W15 Thm T / W26 mixed torus (cap 6 at p = 17, 19, weaker than known); Ble2 p = 7 UNSAT, DRAT-certified in review.
- W43-cp-certified-mining — VeriPB-certified C = 3 refutations at q = 5..9, core mining, protection lemma — local case analyses, moment rows never used, ÷3 generic; Theorem 3 gives P^(K) ≠ ∅ (rank bound only if P_I = ∅); C = 4 survivors cover 36–65% of the moment interval.
- W44-dual-gowers-nonclassical — Gowers U^d of the dense dual load (shear dictionary, reflection identity, two-graph rows) — T1 fails at d = 3 on the 3^r family (ρ₃ = 0.52 → 0.18; fixed d ≥ 4 untested, family U^{r+1}-structured); N₃ excess = chart-dependent V∞-homology count; T2 gap: AGY excludes containment, not Θ(p) incidences.
- W44-sg-core-bounded-kelly — Sylvester–Gallai core (A) plus bounded-rich Kelly over F_p (B) — (A) no mechanism, untestable at primes; (B) contains Urzúa Q3 (= W4-fp-greentao Prop A); 19-point non-Hesse C = 3 sporadic at p = 11 (KSzT 2024); (x, x^p) families known; 6/20 cores certified.
- W44-wigner-mub-tensor-magic — Wigner phase-space operator ρ_S, MUB marginals, magic (trace norm) — Theorem T: magic ≈ 0.53√q on the 3^r cap-4 family ((A) false); bounded magic at primes ⇔ NO_C given Corollary W (rate only √κ_C(p)); Theorem S folklore; 13 prime witnesses at semicircle level.
- W45-f3-incidence-test — Incidence-level F_3 model, load windows and two-point model on the q = 7 pencil profiles — KILL: F_3 layer implied by the pencil (Prop 2.1, known in substance: W38 §2.5, W28-p1, W34-c1; part (3) needs 3 ∤ q); 16 central profiles SAT under [0,4] and [1,5] (both bounds 1 and 4 needed); two-point aggregated model (O′ separately) feasible on all 64 central instances.
- W45-q7-core-extraction — VeriPB/LRAT/DRAT certificates and minimal unsat cores for q = 7 U2, U3, B0 — UNSAT certified; all 98 off-pencil rows necessary (symmetry consequence); "3 pencil lower bounds suffice" FALSE (normalisation artefact; ≥ 4 needed, 42/70 4-subsets UNSAT); "≤ 5" variant numerical only; no local core to lift.
- W45-vstar-arithmetic — Certified V*(q) by LRAT cube-and-conquer, Lemma P (U2 ≡ U3) — V*(7) = 2 certified (21 DRAT + 3 LRAT); V*(8) ≥ 2 certified, class (0,6,3,0) ↔ (0,0,6,3) open; q = 11 undecided; no visible correlation with q mod 3 or primality (heuristic); "char 3 ⇒ V* = 0" open.
- W45-b0-ble2-q9-q11 — Exhaustive B0 at q = 9, elation classification, Ble2 q = 9 partial, B0 p = 11 — 1200 models, 7 G-orbits, each with an order-3 elation fixing R; "existence explained by elations" FALSE as stated (Fact E folklore, B0 at q = 5 without unipotent symmetry); Ble2 q = 9 not exhaustive; p = 11 undecided.
- W46-exact-u4-u5 — Exact U⁴/U⁵ of the dual load on the 3^r two-graph family (R1 of W44), Theorem A; deepening: ramification criterion Theorem B and family table — field-agnostic fixed-d T1 false in every order (solid); "bounded algebraic degree ⇒ uniform" FALSE (additive M); N₄(243) = 5.8177 not re-checked; (R) only sufficient; all known uniform bounded-cap families have p ≤ C − 1 (not proved in general); prime-only T1 untestable at |G| ≤ 961.
- W46-prank-sg-invariant — p-rank of the S-restricted 3-rich incidence matrix M_3 — full p-rank on 446/446 witnesses, random and YES sets; p not special; variant of W31-entropy-slicerank §2.3, barred by SR4; Props 1–3 standard.
- W47-C3-deepen — Char-3 theorem C3: q = 9 sizes, q = 27 types, char-3 inputs; deepening: small-weight words of the ternary code of PG(2,9) — (1..4)-spectrum of PG(2,9) = {13, 18, …, 23, 28} (exhaustive computation, two methods, reviewer-reproduced, not certified); "only χ1–χ3" FALSE (χ4); prime-side Prop 3.1 elementary, partial repeat of W42 / BARRIERS 35, 121.
- W47-loweredge-decay — Group-invariant SAT at |S| ≤ 2p+K and exact minima at p = 17, 19 — "model beaten at p = 71" FALSE (W42 model log10 E = +0.2 / +2.2); witnesses (71, 7, 147), (43, 8, 81), (43, 7, 89), (53, 8, 105); part (a) superseded by BBW 2003 (m(19,6) = 31); excesses are upper bounds.
- W47-light-pencil-C6 — Light-pencil lemma at C = 6 — FALSE at q = 7..27 and p = 31, 37, 41; p = 41 witness is the known K3 index-2 cuspidal-cubic family (AGY-covered); only the existence reading of the W42 remark refuted.
- W48-multicentre-joint — Joint multi-centre moment relaxations of U2 at q = 7 — bounded-k obstruction REFUTED (tiers 0–1 SAT up to k = q+1 for arcs, exact only at k = q collinear centres); tier-3 k = 1 UNSAT is the exact problem (Lemma E, q ≤ 7); tier 2 at k = 2, 3 open; "SAT for all q = 3^r" FALSE (U2 known only at q = 4, 5, 9).
- W48-char3-q27 — Does char 3 force V* = 0? F_3-additive ansatz at q = 27, 81; elation model — additive ansatz 0 B0 sets at q = 27, 81 (min |M_F ∩ M_G| = 5, 8; reconfirmed); Prop W classical Hasse bound; elation model undecided at q = 27, V*(27) open; "no mechanism left" OVERSTATED.
- W48-b0-p11 — B0 at p = 11, 12 Lemma-P cubes by CaDiCaL + LRAT — cubes 0–6 UNSAT (385 LRAT-verified subcubes), cube 7 41/55, cubes 8–11 not run; p = 11 undecided; deficit identity = W34-c1; p = 13 already known (W45-vstar).
- W48-v8-close — Close V*(8) by finer LRAT cubes — V*(8) = 4 certified (44 profiles, 4970 cubes; (0,6,3,0) re-checked 126/126); V* positivity does not track primality.
- W49-proportion-AGY — Proportion lemma for (1..C)-sets on one cubic — NO-equivalent by union–averaging (headline repeats the W46 union barrier; averaging and property classes not found before); Cor. (e) corrected to k/(k+C); C = 4 moment-LP exclusion vacuous; char-3 two-graph minimal for all q = 3^r (Bruen–Fisher).
- W49-prime-T1-normalised — Prime-only N3 of the dual load vs a group-matched null, p = 59..193 — NULL LEVEL on 11/19 witnesses (|Δ| ≤ 0.013); +1 generic for even functions (repeat of W44); only δ ≳ 0.3 excluded; p = 97 unexplained.
- W50-heavy-pencil-lemma — Heavy-pencil lemma via Blokhuis–Brouwer (Theorems A, B), char-3 insufficiency family (Theorem C) — A, B correct but derived from Blokhuis–Brouwer and W14/W42; HPL_out false at p = 23, 41; essential-point HPL_in unrefuted (min 0.129p), reduces to the open W34-c3 near-U3 question; Theorem C (C ≥ 8, c ≤ 1/5) an instance of the char-3 counting barrier.
- W50-BBB27 — Triangle ABB/BBB classes of C3 at q = 27, (1..4)-spectrum of PG(2,27) — 54 ≤ |S| ≤ 59 (SOLID mod Szőnyi–Weiner Thm 3.6; 53, 60 excluded); no tBBB/tABB with automorphism group of order divisible by 9 (CERTIFIED); ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩, ⟨τ⟩ UNKNOWN; char 3 only.
- W51-b0-p11-finish — B0 at p = 11 finished, 12 Lemma-P cubes LRAT-UNSAT — B0 (C = 4) empty at p = 11 (660/660 subcubes LRAT, 11/11 cubes cross-checked independently); c_B(11) = 5, U2 = U3 = ∅ at q = 11, 5/3 ≤ V*(11) ≤ 57/4; rung 5/3 open (≈ 64–1285 CPU-h heuristic); no primality.
- W51-multicentre-SA2 — R(7, C, 2) at k = 2, 3: degree-2 product LP, profile cubes, VeriPB — LP (not SA level 2) feasible even for the exact q = 7 problem (no certificate in this cone); 1/16 cubes closed (VeriPB); slack grows with q; SAT at q = 9.
- W51-gap-audit — Strategic gap audit, 32-family map, briefs BR-1..BR-7 — BR-1 "char-3 detector" REFUTED (near-triangle of pencils); BR-2 repeats W30 deepen / W46; BR-3/4/5 closed (Prop Z wording, Olson corrected); no prime-only cell at the centre.
- W52-bounded-tangent-lemma — Pruning reduction for Ess (Prop O bijective centres, Prop F free sets, Cor BB) — reductions solid but only on classes no YES family occupies; smooth Ess false at q = 5^odd, C ≥ 9 (corollary of W33 S_A + Prop O); proofs assuming char > C not excluded; U1–U3 open.
- W52-N3-barrier-theorem — Exact N3 = 3Φ_E + Φ_H − Ω + R_gen and 8-point completion count Comp(S) — identity exact (exact form of W44 heuristic H, not found in the repo / literature read); Comp(S) reformulation = open ρ₃ → 0 renamed; not a barrier theorem.
- W53-direction-weights — Direction-dependent partition-of-unity weights (D_min) — NO SEPARATION: solvable ⇔ affine blocking, C plays no role, monotone, frame-dependent, tracks |S|; char 3 not lower than primes.
- W54-propO-char3 — Prop O_gen (any centre, conic repair), Fact B3, Lemma T3; deepen: char 3 at C = 4, 5, 6 and the prime-side test — smooth Ess FAILS in char 3 for C ≥ 7 (refutes W52 "no bijective centre in char 3"), open for C ∈ {4, 5, 6}; proof condition stays primality / no proper subfield / p > C − 4; Cor BB′ only for sets < 2q; p = 401 claim re-finds W52.
- W54-charC-corridor — Char > C lane: forced tangents / essential Fermat-cubic points at q = 169 with prime controls, p³ attempts — HIT at r = 2 (0.503q, 0.704q) identical to primes, kills nothing beyond prime data; p³ NOT decided (single-seed 60 s); F2 overclaimed, F6 SDP part heuristic.
- W55-D3-lemma — Corrected D3 lemma (Ball t = 3 completion of D) at the C = 4 centre — no true instance at primes (Ball; repeat of W51 Prop B / W37 Result A); q ≤ 9 verdicts forced by m₃(5, 7, 8, 9) = 20, 28, 31, 36 (Braun), m₃(9) = 36 so D3 fails at q = 9; D(S_A(3^h)) near-triangle, σ₃ ≥ q/2 − 5.5.
- W55-A2star-alignment — Alignment lemma for A2* at primes, census on 129 prime witnesses — C = 4 lemma a reformulation of non-existence; A2 vacuous at C ≥ 5 (W37/W40); corrected census ≤ 124/129, 39 W3 files omitted, A2* equality on two Hesse sets, no violation.
- W55-BR7-completion — Blokhuis / Szőnyi directions / Szőnyi–Weiner completion functionals vs NT and DM controls — BR-7 CLOSED: Prop 0 repeat, Prop D2 classical x³ Rédei example, Baer(9) −2 = Bruen, SW not prime-specific (vacuous at primes, W42 Cor D1), "NT minimal" false.
- W59-S1-torus — Split-torus-invariant (1..C)-sets, index or width unbounded: Theorem B, exact j0(C), Cor. C, Thm D, R*, Theorems E/F (includes deepening) — SOLID for the restricted class only (p prime, asymptotic; bounded e, t is AGY arXiv:2510.15332); "only H_{1,3} carries cap-4 sets at q = 27" REFUTED (H_{1,5}, H_{2,5}); not a route to proof.
- W59b-S1-torus-extend — Index loss e^{j−1} → e^{(j−2)/2}τ^j (B♭, C♭), Prop. L, Hypothesis SR — solid; a = 1/4 profiles give |H| ≥ p^{2/3}; sharp for the method on one-orbit profiles; SR heuristic.
- W59-S1-singer — Singer-invariant sets: Theorem A (size bound, known), Theorem B (no curve of degree < √d), window emptiness, exact table — separates the class from AGY, no bound on C; window needs Conjecture J; class empty for ~36% of primes and at q = 27.
- W59b-S1-singer-moments — Singer moment theorem SM, Lemma Z, Prop. E, Lemma P — SM unconditional only in the size regime; in the window J^full ⇒ MT ⇒ J^dist (corrected from an equivalence); no tool for J.
- W59-S1-robust — Almost-invariant sets: one-sided S1, two-sided S2, correlation barrier R3 — solid given torus Thm B; S2 repeats S2-conjecture Lemma R + R2, R3 the union barrier; bridge conjecture equivalent to NO_C; §8.2 data misstated (side orbits).
- W59-S2-conjecture — Structure conjecture S2-AI and chain CH — chain correct with constant tolerance η*(C); S2-AI equivalent to NO_C for p large (reformulation); q = 3^r failure only under the tame reading.
- W59-S2-bridge — Increment bridge: transfer identities, Theorem A barrier (p₀ ≥ e^{C/12}/2), RB(C) ⇔ X_C — reformulation + elementary barrier; Prop. P = W2-amplif; "bridge need not use primality" REFUTED (RB false at q = 3^r, d_1 ≈ 1.992q at q = 243).
- W59b-S2-bridge-weakest — Weakest inverse statement, ladder Q_C^{(g)}, F1, 1% split, Prop. T — every bridge with a proved partner is a nonexistence statement; weakest rung Q_C^{(1)} (corrected); 1% split an observation, both halves open.
- W60-monodromy-check — Independent verification of M1/M2/W/N and Theorem B, F_q extension — SOLID, third pass; char ∤ st(t−s) suffices and is sharp (incl. p | s); q = 3^r mechanism repeats W59 deepen §7; S1 layer only, no route.
- W60-torus-narrow — Root-product law ν, Theorems G, G′, G_rob, Lemma Z uniform in t (includes deepening) — SOLID restricted class; new content only e → ∞ (curves met ≫ log p), bounded e is AGY's class; memo §7 char claims REFUTED (pre-asymptotic).
- W60-torus-small — Planted-line Theorem P, completed sums, one-sided certificates for |H| ≤ p^{5/6} — barrier: cap-free two-sided moments fail for |H| ≲ p^{(j−2)/(j−1)} (witness of W59 deepen2 §4.1/4.5); one-sided reduction only for j ≤ j0; (U3)/(L4) no mechanism.
- W60-singer-J — Conjecture J / (A_C) in the window, stress test to p ≈ 10⁵ — not provable with current tools; J^dist vs J^full corrected; arc inverse theorem implies NO_C (repeat W30/W33); Singer track CLOSED.
- W60-inverse-algebraic — Algebraic inverse statements (interpolation degree, K-arcs, Question A) — Thm A = W33 Closure Lemma (known); Thm B collapse solid; "exactly one zone" FALSE (≥ 3 zones, all on Question A); char-3 claim one configuration.
- W60-inverse-spectral — Spectral inverse statements Q_J / MNO_J, P_C, j0*(C), σ table — Q_J = NO_C for J ≥ 2⌈C/2⌉, false below j0*, middle range untested nonexistence; "order 2 blind" overstated; "C = 5 open" a search failure.
- W60-torus-note — Restricted-class torus note over F_q, explicit constants, PDF (includes deepening) — SOLID after E1–E3 and R1 (Prop. 11.2 gap); κ floored, p ≥ 4.552·10^10 at C = 4; publishable ~40–45%; no route.
- W63-review-grid — adversarial review of the external grid_dispersion (o(n^4) grids for dispersed cap-C sets) — SKETCH correct, repairs R1–R6, ineffective; 'primality essential' FALSE (large characteristic suffices); char-3 example verified at q=27, 243; an upper bound only, no route to NO_C.
- W63-review-cubic — review of the external cubic_gap / cubic_joint — cubic_gap (1)–(4) PROVED (ineffective); cubic_joint Thms 1–2 SKETCH, FALSE in char 3 as required; §5 conditional on a thin band; cap-4 only (W49: cap-(C+3) versions imply NO_C).
- W63-review-conic — review of conic_mixing, defect_support, defect_deletion, cusp_modes — conic theorem SKETCH (no primality used); D >= 5q/3 for class B PROVED; defect_deletion FALSE for class C (q=8, D=10) if quoted generally; cusp_modes Thm 2 effective only around p ~ 1e13.
- W63-grid-truth — 'near-Steiner residual forces positive grid density' — EQUIV: <=> NoCubic4 given three external sketches; geometry-only form = 1% Conjecture T; all non-cubic data at the random rate (n*kappa ~ 1–1.7).
- W63-cb-closure — Cayley–Bacharach pencils for 3x3 grid closure — BARRIER: CB tautological, pencil counts blind to the 9th point; union sets T u cubic make whole-set forcing >= NO_{C-3}; char-3 dispersed half closes every grid.
- W63-collinear-energy — SdZ / Rudnev / Vinh / Bays–Breuillard / Tao ARL for grid closure at n ~ p — BARRIER: upper-bound tools, CS saturated identically on closed and unclosed systems; exponent gaps n^{1/2}, n^2, p^{3/4}; only an inverse theorem (Conjecture T) would do.
- W63-central-generic — central regime D ~ 3p, higher-degree defect polynomials, p-rank — BARRIER: identity stops at degree 2(q-1); Theorem R (hole-leaving covers => curves, char-free) PROVED; route needs (K_eps) = non-dispersion input; kappa = 2q-5..6 at q <= 11; p-rank partial repeat W26/W46.
- W63-qmodel-test — calibration of the external chain on S_A at q = 27, 81, 243 — every failing step fails through characteristic 3, none through non-primality; joint split frequency 0 vs 1/36 in char 3 (PROVED).
- W63-direct — reduction of both external obstacles to E_p(C) (dispersed cap-C sets with eps p^2 triples) — Lemma 1 (T3 bound for blocking sets) PROVED; Prop 2 conditional on unreviewed negative_concentration; E_p very probably FALSE (see W63-judge-ep).
- W63-judge-ep — annealing test of E_p(4), n = p, cap 4, p = 31..211 — NUMERICAL: T3/p^2 ~ 0.20 -> 0.17, max load 4 (p <= 151), no rich conic seen; E_p(4) very probably FALSE, so blocking must be used and the route returns to the NO_C-equivalent family.
- W63-deep-nocubic4-xprojection — exact projection pattern from the points of a full cubic (π_x*(1_R) = 1_split + 3·1_{A_x}) — BARRIER: identity family ≡ load pattern; relativisation theorem: S_A(3^r) satisfies every x-side input incl. order-k Weil sums (q = 27..729); untried: invertibility of 3 inside the Rédei cube.
- W64-recip-numerics — R_k of the external notes (central collineations with centres in S, reciprocal pairs) computed exactly over all q³ forms on stored prime blockers p = 7..103, random controls, S_A (q = 27), the external binary family (q = 32) — NUMERICAL: prime blockers at the random level (M1 = Poisson extreme value, R_1/n ≈ 1.6, upper bound ≈ ½M1·n); S_A has R_1 = 0.24n²; binary family at the random level; the 21-point set at p = 11 is the involution-centre orbit of Klein's group (R_1 ≥ 84). Partial repeat of W31-ultra-approx, W34-c5, W59-S2-data (overlap statistics), here with centres in S and reciprocity.
- W64-recip-equivalence — "blocking ⇒ R_k ≥ n²/L^D" — EQUIV to NO_C given reciprocal_axes; the external lower bound Ω(nk) uses no blocking (three parameters per map) and is sharp for all k, so only an amplified lower bound could help; random blockers with cap ≈ 5.7 log p have M1 = O(log² p), so any amplification loses exp(0.17·C) (PROVED).
- W64-recip-subfield — why R_k separates 3^r and not 2^r — PROVED: common-chart reciprocity ⇔ λ + μ = 1; closure under (1−λ)x + λy contains F_p(λ)-lines; F_3 via λ = −1 at 3^r (R_1 ≥ C(|H|,2) for subgroups H); blind to F_2-additive sets when F_4 ⊄ F_q.
- W64-additive-coincidence — unions of graphs with many additive coincidences at primes — REPEAT of W30 Theorem F / rich_maps translation case; clean statement B2 (BSG + Green–Ruzsa + subgroups of F_p²); monomial-graph data p = 31, 101, 211; blocking does not force the hypothesis.
- W64-two-success — Lemma 1 + "at most one successful entry per triple" — true and slack by ≈ p/log p on every random-like set (N_{≥2} ≤ ½ΣM1); violated only by S_A; one-sided versions false (conic ∪ T).
- W64-review-grids — adversarial review of the external sts_sign, hexagon, pencil_capacity, grid_barrier, open_rows, five_dense, ratio_cycles (research/alteration, bf806bc) — sts_sign Theorem (exact collinear STS in PG(2,p), p ≡ 3 mod 4, p ≥ 19, has ≤ (p−1)/2 points) CORRECT, sharp at p = 7, 11, 19, false over F_{3^r} (y = x³), uses q = p; cubic cosets are never exact beyond 9 points (tangent 2-secants); hexagon and pencil_capacity CORRECT given the wave-63 grid theorem (h ≥ 5 for odd dispersed residuals); grid_barrier (H) is W20-gadgets-theory + W7-014gen T3 (known); five_dense §1 proof has a circular choice of parameters (existence form = wicket theorem, Solymosi arXiv:2305.01193; count form unchecked); open_rows §3 depends only on the fixed-union pencil estimate of negative_concentration, not on its log p removal statement; all consistent with the wave-63 annealing.
- W64-review-frontier — adversarial review of the external rich_maps, reciprocal_axes, global_reciprocity, binary family — no proof error (modulo the Tao/Sanders citations); 'primality is exploited' FALSE: statements hold over F_{p^r} of large characteristic; binary (1..10)-family verified at q = 32..2048; effective only for log n > ~1e56 (heuristic); gap Ω(nk) vs n²/L^D is the whole problem.
- W64-review-central — adversarial review of the external double_defects, triple_defects, square_cost, deficit, upper_repair, mixed_packing, mesoscopic, pencil_removal, local_tail, strata — no false theorem; tested on 836 (1..4)-sets (q = 4..11) and S_A(27), S_A(81); all headline bounds asymptotic (informative for p ≳ 1300..1e4); strong statements need cap 4, class C, p ≡ 1 mod 3; true primality used at one step (X-degree < p polynomial dividing its derivative; fails over F_25, F_49 via Baer subplanes); five_dense-independent; strata, double_defects §4, mixed_packing §3 unchecked or fixable.
- W65-tangent-field — first-order dual Rédei data on tangents, general C — PROVED, field-independent: L ↦ c_L P_L 1_T(L) has degree ≤ s − q (order-m layer in general, Lemma 2.0); moment identity (2.2) for s ≤ 3q − 2 (exactly one full-support dependency; corank 1 on S_A(9), S_A(27) and on prime sets); sharp Reed–Muller bound: minimum-load lines number 0-or-≥ (m+2)q − s for (m+1)q − 1 ≤ s ≤ (m+2)q − 3, attained at q = 5..11; void for s ≥ (m+2)q − 1. Tangent instance of the W30-stepanov barrier. No route.
- W65-tangent-iteration — dual tangent set T* and S ↔ T iteration — NO-GO: T* uncapped, second moment fixed by (t1, Σ τ_P²); minimality gives only t1 ≥ s; pruned minimal bounded-cap sets have 2–3 tangents per point (binary family q = 32, 128; doubled prime witnesses p = 59, 103); prime witnesses have mean τ_P 1.4–9 and no tangent-free exterior point; binary family has t1 = 2.
- W65-deficit-profile-lp — moments + all NC_t of deficit Theorem A, C = 4..12 — BARRIER (refines W33-sdp-prime-axioms for the deficit-tolerant rows): feasible for every C ≥ 5 and α ∈ [3/2, α₊]; NC_t acts only when E_t < 1; on witnesses applicable only at t = 2 (3) with right side 0. f(p) = 4.
- W65-complement-interpolation — mirror of Theorem A on S^c and the norm-form product — SKETCH, weaker than the trivial arc bound; REPEAT in substance of W30-stepanov.
- W65-sign-lift — integer lift of balanced weights (generalised sts_sign) on (1..C)-sets — conditional statement PROVED; hypothesis (> (p−1)/2 centres without single-point lines) never met on witnesses; dead.
- W65-nocubic4-redei-cube — NoCubic4 via 3⁻¹ ∈ F_p in the Rédei factorisation, cuspidal cubic, pencils centred on the cuspidal tangent — PARTIAL + BARRIER: Theorem B (S_aff ⊇ {(u,u³)} blocking the slopes in M ⇒ |S_aff| ≥ p + (p−ε₃)/3 + 2⌈|M|/3⌉ − 2; sharp at p = 7, 11, 13), Corollary B (blocking sets ⊇ cuspidal cubic have ≥ 2p − 2 points; false over F_{3^r}), Corollary C (cuspidal NoCubic4 for |S| ≤ 2p − 3 − h); Theorem A/A′ (at most 3j₀/2 ≈ p/4 exact class − directions; S_A shape excluded at primes); closed form of the 3-secant polynomial Sq3_m(T). Stops at: defects (3p lines, W16 barrier) for the 1-secant alternative; cap forces no roots; non-cuspidal cubics are not isotrivial. Sign argument: needs > (p−1)/2 balanced points, cubic supplies no vertex bound. Cubic-character coherence not automatic (2/9).
- W65-theorem-G — general form of the interpolation / directional-resultant tool (weighted line multisets, fold t, deficit polynomial A, excess k < p), Cor G1 (external Theorem A sharpened by +t), A'_t for capped point sets, window principle (primality used in one step; window empty over F_{p0²}) — PROVED, tested on 94 multisets; for C ≥ 5 forbids only α < 3/2 (Blokhuis); C = 4 nothing in the window; reach = C = 4 or quasi-two-load sets.
- W65-golden-false — 's ≥ 1.618p' from Cor G2 applied outside the window (excess ≥ p) — FALSE: projective triangle violates it for p ≥ 11.
- W65-lemma-F — exact identity for pencil sums c_g(P): SS_within = q(q²+q+1)ρ², any plane — PROVED (116 exact checks); blocks the S → low-load lines → points bootstrap for any type with three loads of positive density.
- W65-capped-excess — conjectural cap-sensitive strengthening 'pencils ≤ C ⇒ excess ≥ p − c(C)' — HEURISTIC, untested by SAT/ILP; t = 1 would give s ≥ 2p − c(C) for cap-C blocking sets.
- W66-cap4-review — review of the external cap-4 chain (Lewko v3 Th. 1, mixing 1/17, selection Th. 1/4/5, thresholds 2/9, 149/576, 7/384, J₆ ≤ 0.003888) — correct except selection §7 eq. (18) (FALSE, off the critical path) and the status-file comparison first moment vs order-12 energy (FALSE, ≈ 30 orders apart); b ≥ 3/4 proof written. Memo 2026-12-19_cap4_chain §1.
- W66-central-21-8 — central class D ≥ (21/8 − o(1))p (3 reads) and mixed lemma 3 ⇒ D ≥ (8/3 − o(1))p (SKETCH, 1 read); non-central classes stay at 2.6103p; contradiction needs D > 3p + 1. §2.
- W66-random-model — independent uniform cubic patterns on 4-secants respect all chain constraints; J₆(E) ∈ [2.7e-13, 1.4e-7] strictly between the bounds — BARRIER for combinatorics + per-line Weil + universal identity. §4.
- W66-lp-ceiling — LP over limit type laws (types + moments + Theorem G without window + tangents) — BARRIER: min d = 2.70 < 3 (NUMERICAL, scripts/lp_types.py). Theorem G lemma 3 FALSE for j ≥ p (projective triangle, ratio → 1.19; same family as W65-golden-false). §4.
- W66-E-certificate — z = lim |E|/p² ≥ 0.27023 at d = 3 without Lewko (exact rational dual, scripts/cert_z.py); SDP optimum (9 − √33)/12 ≈ 0.27129. §5.
- W66-complement — r^{S^c}_P(x) = r^S_x(P) (PROVED, universal); complete-pencil identity Σ_{P∈M∖S} r_x(P) = χ(disc(S∩M))J(χ,χ) − 1 (NUMERICAL); all χ-algebra of the chain holds for every class-(p+1) set, any cap. §3.
- W66-trilinear-lock — central class excluded iff the box norm of χ(det) on defect families is < 19/3240 − 0.55/H; Conjecture IT; conditional theorem IT ⇒ no central class (SKETCH); restricted IT is EQUIVALENT to the theorem (circular). §6.
- W66-IT-status — IT FALSE over F_{q²} (Baer subplane); fixed-m version ⇒ bipartite Paley at √p; Veronese bracket identity (box phase = 1 ⇔ six points on a conic); first-moment point–conic counting BARRIER (diagonal); reduction to (ENERGY) FALSE as stated, corrected to (ENERGY*) (open); Prop. W ‖χ(det)‖⁸ ≤ 28J²/p for families on J lines. §7.
- W66-general-C-leads — Rédei/Ball, Kummer order ℓ > C, codes/Radon, stability, real Fourier relaxation — all dead as proofs; data conjecture R(K) ⇒ c(p) ≥ ln p − (1+o(1)) ln ln p, predictions no cap 5 for p ≥ 71, cap 6 for p ≥ 191, cap 7 for p ≥ 419 (HEURISTIC). §§4, 8.
- W67-line-support — W′: ‖ψ(det)‖⁸ ≤ 41J²/N + 54K/n for families on J lines, any field (SKETCH, self-audited 58 cases); J ≤ p^{1/3} unconditional, p^{1/2−ε} under a co-conic count bound; Baer optimal at J = √N. Memo 2026-12-19_trilinear_lock_step2 §2.
- W67-spread — IT reduces to the spread regime (< p^{1/2+ε} per line, concurrence < 3p^{1/2+ε}) (SKETCH); subgroup dichotomy FALSE, set dichotomy SKETCH; concentration forces conic-rich families. §§3–4.
- W67-stepA — step A: untwisted case excluded for |H| ≥ p^{4/7} modulo Stevens–de Zeeuw; gap p^{4/7}..p^{1−δ} ⇔ near-optimal F_p Szemerédi–Trotter or (DIR_H); twisted case open; Tao expanding polynomials and Rédei–Szőnyi do not apply. §4.
- W67-noncentral — Lemma Z P(N≥5) ≤ (d−2)²/2, min d 2.6180 in non-central classes (SKETCH); jets barrier at constant 1/2 (subgroup grids); solution-line incidences give ≤ j², circular beyond. §5.
- W68-zw-generic — jets of the double-cover quotient Q in every direction (PROVED) + Teissier-type bound in characteristic p ⇒ ZW Σ_{N≥5}(N−3)x_N ≤ ν² without squarefree hypothesis (SKETCH); non-central classes D ≥ (8/3 − o(1))p, 2.6684p with LEW1. Memo 2026-12-19_noncentral_zw §§2–4.
- W68-rh-quotient — Riemann–Hurwitz / discriminant on the non-cube part of Q_δ (degree D − 2p): second proof of 8/3; near-cube directions O(1) via the class of Y = V(Q) ∩ V(∂_δQ) in P²×P¹ (SKETCH). §5.
- W68-central-zw — central analogue ZWc (all defects) and triple-cover versions: no change to min d 2.6675 or to the range of b (NUMERICAL). §6.
- W69-mod3-inverse — A⁻¹ ≡ Aᵀ + J (mod 3) for p ≡ 1 mod 3 (PROVED, exact checks p = 7, 13, 19): "N ≡ 2 mod 3 off a small set" is EQUIVALENT to the original problem, not a relaxation; cap-4 ⇔ weights e_L whose pencil sums avoid one class + |S∩L| ≤ 4. Memo 2026-12-20_wave69_line_rigidity §1.
- W69-centre — s = 2p + 3 + i ⇒ D = 3p + 1 − i(i+1)/2, c ≡ i (mod 3) (PROVED); D = 3p + 1 attained at p = 7 (s = 16, 17, stored sets, NUMERICAL). Any d ≥ 3 − o(1) bound leaves the centre open. §2.
- W69-zw-local — at an N ≥ 5 base point the 1-jet of (A, B₁, C) is (av, −au + cv, −cu): Q_δ smooth with tangent L_δ(x), contact N − 2, so ZW's Teissier step is attained (PROVED); rational singular direction δ*(x) = (c : −a), Y singular at (x, δ*) (SKETCH); extra polar intersections spread over p + 1 slices, gain O(p) — NEGATIVE. §3.
- W69-discriminant — Δ = B₁² − 4AC: nonzero square at N = 2 points (automatic in any double cover), cusp-type cone (au + cv)² at base points; Δ locally a square at x iff δ*(x) is a blue direction (PROVED to order 4); if Δ is a global square the web splits and d ≥ 17/6 (d ≥ 3 without heavy pencils) by the 3j resultant count (SKETCH, conditional); splitting not decided. §4.
- W69-line-rigidity — on a blue line, h_M = A₁(x^p − x) − B₁ with triple roots ⇒ 3ω ≤ p + k − 1 and n(b)T′(b)² + ρ(b) = 0 on the N = 2 set T (deg n ≤ k − ω, deg ρ ≤ p + k − 1 − 3ω) (PROVED); generic count overdetermined iff ν < 1, but C(p,τ) ≈ e^{0.64p} sets ⇒ at best d ≥ 3 − O(1/log p) (HEURISTIC); exceptions = Pell–Abel solutions (cosets, Dickson (x²−4)D_m′² = −4m², elliptic, hyperelliptic torsion); only τ = (p−1)/3 (cubic residues) fits the size range, at d = 3 (NUMERICAL, scripts/stieltjes_rigidity.py). NEGATIVE as a stand-alone proof. §§5–6.
- W69-gap — multiplicity gap on blue lines: N_a ≤ k + 3 or N_a ≥ p + 2 − 2b (PROVED); superseded by external eq. (20) max N ≤ (1/2 + o(1))p. §7.
- W69-webs-wall — invariant lines of 2-webs in characteristic p: Jouanolou fails (Pereira math/0009019), Bonnet's bound dim Π ≤ Σ l(deg D_i) (math/0602338 Cor. 1.5) ≈ k²/2 ≫ 3p; singularity count and rational-slice Zeuthen–Segre give ν ≥ 1/2 only; Res_δ(Q, ∂_δQ) has no spare order at base points — BARRIER. §8.
- W70-central-phantom — exact weighted arrangement at d = 3, b = 1 (three cyclotomic pencils on a triangle + one full red pencil, Ceva ⇒ w ≡ 0 mod 3 off three lines, O(p) exceptions; PROVED, checked p = 13, 31, 61): every off-S defect constraint is consistent in the central class. Memo 2026-12-20_central_phantom §2.
- W70-correlation6 — re-reading of the forced correlation (6): Re Σ = (3/2)·#cubic positions; the opposite estimate of the external notes §8.3 is not expected in the central class (HEURISTIC). §3.
- W70-misc-central — tame-symbol / Segre-type / slope identities (tautological), exact orthogonality of Φ_x for simple points, cube lemma on the side of S (d + b ≥ 11/3 in the window, weaker than C4), Stepanov and triple-cover cohomology: all negative. p = 7 cap-4 sets exist for s = 12..20 (CP-SAT). §§4, 6.

### 3. Computations and data (diagnostics, datasets, heuristic models)

- W1-A03-pclosed — p-closedness of cap-4 foliations — all cap-4 sets p-closed; not cap-4-specific (W2).
- W2-pclosed-test — Stress test "cap-4 ⇒ p-closed" — Rédei-type sets and IP24 also p-closed.
- W14-tangents-A22sat — Typed cap-4 SAT in PG(2,5), (2,7), (2,11) — small uncertified UNSATs at p = 7.
- W15-growth-firstmoment — Moment-conditioned first moment for c(p) — numbers reproduce; interpretation unsound.
- W15-sq-cap4Q25 — Cap 4 in PG(2,25), symmetric exclusions — c(PG(2,25)) ∈ {4,5} still open.
- W16-cap5data — Dataset of 420 cap-5 sets, p = 11..43 — naive invariants refuted; dataset probably new.
- XR-crossratio — Cross-ratio bias on secants — symmetry artefact only; closed.
- W19-charfilter-data — Characteristic filter on char-2/3 sets — every lemma char-generic except exact (1,4)-sets.
- W20-gadgets-census — Census of non-C-realisable sub-configurations — tracks ambient k(p); no signal.
- W22A-p41-stabiliser — Full stabiliser of cap-5 set of PG(2,41) — Stab = G48; unique G48-invariant cap-5 set.
- W22A-p41-curves — Low-degree curves through the p = 41 set — only symmetry-forced degree-12 curve.
- W22A-cap7-structure — Orbit/curve structure of cap-7 witnesses — no hidden structure.
- W22B-growth-fit — Fits of smallest cap against ln p — cannot distinguish log growth from plateau.
- W22C-models — G-invariant first-moment models — model propositions proved; no second moment.
- W22C-calibration — Exact counts vs models, p ≤ 31 — 80 of 472 jobs done; mid fits well.
- W22C-sweep-AUC — Models scored on 387 sweep verdicts — AUC 0.75–1.00; biased sample.
- W22C-bigsweep — Model growth tables p = 41..211 — K = 5 negative from p ≈ 100 (heuristic).
- W24-kcensus-firstmoment — x1 / fixr moments per K_r instance — x1 useless; fixr ranks only.
- W25-kr3-iid-model — Independence model for kr:3 classes — predicts cap-8 cutoff ≈ 550 vs 397 exact.
- W25-structure-stabilisers — Full stabilisers of 600 verified cap-5..8 sets — no hidden symmetry; five orbit types.
- W26-phys-locked — Locked witnesses, locked first moment — locking is density; predictor goes the wrong way.
- W28-p4-violfloor — Violation-floor measurement (item 20), hard-cap e_K — soft floor is a one-heavy-line artefact; hard floor algorithmic.
- W29-violcost — Minimum cap-4 violation cost V(q), q = 13..31 — search floor algorithmic (same growth at q = 16, 27 where V = 0); counting relaxations 0; V(13) ∈ {3,6,9,12}.
- W29-pg64cap4 — Cap-4 sets in PG(2,64), group-invariant families — none in 110 + 103 symmetric models incl. order-19 Singer translations (no DRAT); c(PG(2,64)) ∈ {4,5}.
- W31-q17-route — q = 17 cap 4 by the q = 13 xcc route (refines W10-q17) — 30/44 cases open; 239,882,160 items, 3.2·10⁷ after type pruning; ≥ ~2·10⁵, plausibly ~10⁹ core-hours: not feasible within 10⁴.
- W32-classify-small — Small-q classification of minimal (1..C)-sets, search for a prime-only law — q = 7 exhaustive (2 classes); Hilbert defect and stabiliser separate q = 9 only at C = 4 (subfield/unital); nothing at C = 5; p = 11 cap-4 classification not obtained.
- W38-fixedchar-falsifier — Char-3 falsifier: group-invariant cap-4 search in PG(2,27), PG(2,81) + detectors — indecisive: no random-like set; 70 models (10/37/23); ≥ 130 sets = construction (class A), punctured same-chart variant (class B, T_max 208, PΓL-inequivalent) or construction + point; q = 81 hits punctured; C > p, nothing transfers.
- W38-thinning-extremal — Full and thinned curve unions vs hard-cap LS vs W15 first-moment model, K = 5..12, p = 307..503 — heuristic: R is one LS floor (≤ 1.6 s); thinned unions never win; W33 m₁₂ comparison void both ways; true minimisers at (307, 8), (401, 10) are structured sets missed by search.
- W46-curve-incidence-test — Richest conic/cubic/quartic on all stored prime witnesses vs controls and char 3 (T2 step of W44) — random level on unstructured witnesses; p = 103 is a PARTIAL Hesse cover (45/117 on each of two cubics; "only whole invariant cubics" false); CP-SAT certificates trivial (+2 conic, +3 cubic); H vacuous if the answer is NO; partial repeat of W33-synthesis, W32-classify-small, W21, W31, W44 §6.
- W49-exact-cubic-richness — Exact invariant-cubic richness on K7/K8 witnesses p = 59..193, quartics p ≥ 29, p = 23 quartic — matches random orbit unions among invariant cubics; 8/8 → 6/12 is flat maximum vs growing threshold; Lemma OB = Corrádi; Klein quartics whole at p = 37, 43; exact max 24 at p = 137.
- W50-heavy-pencil-census — Pre-registered census of min_V h_4(V) on 214 prime (1..C)-sets, C = 5..8 — H50 REFUTED literally at C ≥ 6 (m_4 = 0 at p = 23, 41), at C = 5 only operationally; large m_4 a size effect (corr 0.95, R1 level); Lemma F = C-general lem:std, not new.
- W52-asymmetric-witnesses — 26 trivial-stabiliser (1..C)-sets p = 59..139, curve richness and N3_rest vs controls — random or intermediate; seeded excess inherited; 0.2p–0.5p cubic band unexamined; Lemma CB known (Kaplan–Matei).
- W54-tangent-census — Pre-registered tangent-degree census on 265 stored prime sets, exact K-free sets, Lemma V — y_10 ~ 0.744√p; K-free ≤ 1 for K ≤ 8 at p ≥ 400 (no fixed-K Prop F_K); Lemma V classical (C = 4, 5 in W16/W28); Cor V+O large p only; "W52-U2 generic" false (15/52 primes k_max ≥ 0.1p).
- W59-S2-data — Strategy-2 conjecture shapes on witness classes, q ≤ 27 and p ≤ 83 — data only: no approximate symmetry at window sizes, S2-AI window empty for p < 65536 (C ≤ 7), S2-AI′ "contradiction" heuristic; no asymptotic content.

### 4. Literature and novelty

- W10-status — Status and novelty audit (2026-12-10) — #1159 open; C01 pre-empted.
- W22D-novelty — Novelty check of sweep bounds — none found in readable sources; Illés–Pisinger unread.
- W22D-recent-arXiv — Post-2026-11 papers — no plane-specific bound; semifield planes suggested.
- W25-lit — IP01 access, arXiv 2024–2026 sweep, bounds table — IP01 still unread; nothing new in readable sources.
- W29-conjJ-lit — Literature check for Conjecture J (Singer subgroups of order ≍ p) — no theorem in the m ≍ q^{1/3} regime; Singer family stays conditional.
- W30-lit-typeset — Deep literature lens (bounded-intersection transversals, prime-field tools, Lemma U) — no primality-using tool acts at |S| ≈ 2p..Cp; Nie leaves Alon Conj. 4.7 (size form) open.
- W36-cites-ip — Citation graph (depth 2) around Illés–Pisinger 2001 — IP01 unreadable, 2 citers; Boros 1988 confirmed (c(PG(2,p^e)) ≤ p+1); nothing status-changing.
- W36-keyword-sweep — Keyword sweep zbMATH / OpenAlex / Semantic Scholar for c(Π) — no c ≥ 5 anywhere; Tallini 1987 / Biliotti–Francot cover (1,n)-sets; nothing status-changing.
- W37-mine-blocking — Prime-only lemmas on large / multiple / weighted blocking sets — Ball t-fold has no line-free hypothesis (t ≥ 2); 19 new sizes for p ≤ 397 after W1-A05; Lemma W vacuous.
- W37-mine-polynomial — Polynomial-method tools over prime fields; root-of-unity Rédei (Proposition R) — every tool needs H1–H4; Prop R exact, scalar content top-of-window.
- W41-oa-hunt — Open-access hunt for IP01, SGW03, GS08, BST05, Kahn 1994 — no new full text (bot checks / unreachable hosts); CiteSeerX 10.1.1.11.6355 an IP01 pointer not in the repo before; Blokhuis 1998 Ghent notes silent on ESS; nothing status-changing.
- W41-forward-boros — Forward citations of Boros 1988, Abbott–Liu and other early c(Π) papers, plus keyword sweep — no indexed follow-up beyond works already in the repo; nothing status-changing.

### 5. Tooling

- DS2-con-ab — Counting window and mod-3 lemma as SAT constraints — implied, slower; do not adopt.
- W22B-solver-compare — Solver comparison, p = 41 tetra K = 5 — weighted ls2 fastest; group choice matters.
- W23-lsinv-tool — compute/lsinv tool for p = 199..997 — packaged; full dispatch not yet run.
- W24-kcensus-cpsat — CP-SAT cross-check of EXHAUSTED verdicts — full agreement; CP-SAT no faster.

### 6. PG(2,13) cap-4 pipeline (c(PG(2,13)) = 5)

- Q13-round1-direct — Direct CaDiCaL on all 37 (k,s) cases — 37/37 timeouts; superseded by splits.
- Q13-counting-certificates — Counting / level-2 certificates, Lemma T — window [24,34]; closed 6-24, 6-25, parts of 7-24.
- Q13-DRAT-splits — Case-specific SAT splits with drat-trim — closed 6-27/39, 8-25, 9-28, 10-31, 7-24/39, 8-26.
- Q13-exact-search — Exhaustive search programs (no DRAT) — 6-27 t4 = 40 closed by three programs.
- Q13-audit — Adversarial audit of the pipeline — no mathematical error; archiving gaps since fixed.
- Q13-round3 — Symmetry, Lemma V1, cost hot spots — symmetry and merging NO-GO; V1 sound but not implemented.
- Q13-xcc-route — xccl exact cover with LRAT — 24 of 24 cases closed (8-30 accepted 12 Dec); c(PG(2,13)) = 5.

## 1. Constructions and upper bounds (YES direction, and barriers to construction families)

### W1-A01-defin — No first-order definable bounded-cap blocking set
- **Wave / dir:** wave 1, 2026-12-09_wave1_A01_A16_E02
- **Direction:** NO (meta-obstruction to constructions)
- **Method & exact parameters:**
  - Ring-language formula φ with parameters, defining S ⊂ PG(2,q).
  - Compactness and pseudofinite fields (Chatzidakis–van den Dries–Macintyre), then Lemma C: bounded vertical load implies S ⊂ V(f) with deg f ≤ D(φ,C).
  - Split V(f) into rational lines, non-geometrically-irreducible parts (Bézout) and reflexive components.
  - Entin / AGY Thm 3.2 product-monodromy count of skew lines.
  - Numeric check of skew fractions at p = 31, 61, 101 for: conic, cubic, conic ∪ cubic, conic ∪ 2 cubics.
- **Outcome:** SOLID (logic holds, compute holds).
  - Theorem: for char > p0(φ,C), a definable cap-C set misses ≥ δq² lines.
  - Dichotomy: either some line has ≥ cq points, or ≥ δq² lines are skew.
  - Skew fractions tend to 1/2, 1/3, 1/6, 1/18.
  - Novelty unknown; folklore risk high (it is "AGY + compactness").
- **Why it stopped:** finished. It does not touch non-definable constructions.
- **Untried variants:**
  - Extend to (F_p, +, ·, <) or to a half-interval predicate. Mixed ring+order sets such as {x² mod p compared with y} are not covered by A01 or by W2-nondef.
  - Effective D(φ,C) and p0 via Galois stratification.
  - Definable quasifield planes.
  - Check whether the Boros / Bruen–Fisher fixed-characteristic examples are uniformly definable.
  - Expert novelty check.

### W1-A16-singer — Singer-subgroup-invariant blocking sets
- **Wave / dir:** wave 1, 2026-12-09_wave1_A01_A16_E02
- **Direction:** NO (attempted), plus data
- **Method & exact parameters:**
  - H = Singer subgroup of order h, M = N/h.
  - Gauss-period spectral facts (A).
  - Orbit-arc lemma (B) via Moore determinant, binomial curve x^a y^b = 1, Bézout and Minkowski: ν(h) ≤ ⌊√(4h/3)⌋.
  - Exclusion (C): h ≤ (C−1)(p+1).
  - MILP over all divisors h, p ≤ 107; extra check p = 283, h = 1101.
- **Outcome:** (A), (B), (C) SOLID. 25 exact MILP entries reproduced.
  - Minimum invariant cap is 6–8 for p ≤ 107; (67,31) gives cap 6, with ≤ 5 proved infeasible.
  - p = 283, h = 1101: cap 8 from one orbit.
  - PG(2,11) has a cap-4 set invariant under the order-7 subgroup.
  - Main conjecture (window p^ε ≤ h ≤ Cp) OPEN.
  - Refuted claim: "cap tracks 1+(h−1)/(p+1)". In fact (61,291) has cap 11; the cap tracks max μ.
- **Why it stopped:** closing the window needs Gauss/Jacobi-sum phases of order ~p^{1..2} over F_{p³}. Deprioritised. (Same obstruction as W12-flat and W25-singer-S1-S4.)
- **Untried variants:**
  - Read Szőnyi 1996 and Giulietti 2002.
  - Use (B) positively: seed annealing with unions of small-h orbits at p = 23–67.
  - Lower bounds for trinomial roots in μ_h (converse Kelley–Owen) at h ≈ p.
  - (B) for non-prime q.
  - MILP table for p > 107 restricted to unions of 2–3 different-h orbits.

### W1-B01-gggkkp — Port of the GGGKKP no-(k+1)-in-line machinery
- **Wave / dir:** wave 1, 2026-12-09_wave1_B01_B05_C01
- **Direction:** YES attempted → obstruction
- **Method & exact parameters:**
  - (A) Literal port: matching number 1.
  - (B) Faithful port with m fixed heavy pencils: Poisson(k) loads, so Θ(q²) empty and overloaded lines.
  - (C) Switching touches ≥ max(qt/D², t(q+2−t)) lines; 9000 random tests.
  - (D) Tight-line counts on 6 repo cap-4/5 sets.
  - Poisson match checked at p = 101 and 211.
- **Outcome:** logic holds; compute flawed (cosmetic: tolerance 0.008 at p = 101, not 0.003). (B) is plausibly new.
- **Why it stopped:** Poisson-load obstruction.
- **Untried variants:**
  - Generalise (B) to every bounded-uniformity encoding.
  - Structured skeleton (O(1) conics / Singer orbits leaving o(q²) empty lines), then random matching only on the rest. Predicted to fail unless the skeleton is near-blocking.

### W1-B05-nibble — Nibble / conflict-free matching + repair; e·ln q barrier
- **Wave / dir:** wave 1, 2026-12-09_wave1_B01_B05_C01
- **Direction:** NO (barrier for generic methods)
- **Method & exact parameters:**
  - Thm A: Alon-type random incidence subfamily with ρ ≤ ρ0. Any transversal has a load ≥ (e−ε) ln q.
  - κ(ρ) table: κ(1/2) = 1/ln 2, κ(0.1) = 2.482, κ(0.01) = 2.695.
  - Curve-union constants: cubics 2.41 (with deletion) / 2.731 (without); half-conics 2.68; conics 2.885.
  - alter.py caps 5/6/6 at p = 13/23/37; alter_alon caps 3/3/4.
- **Outcome:** SOLID. Generic methods are capped at e·ln q. Novelty probable (Alon's remark191 unread).
- **Why it stopped:** finished (barrier).
- **Untried variants:** rigorous deletion step for cubic-image unions, which would give c ≤ (2.41+o(1)) ln q for prime planes. W2-bulk and W2-pencil did related lower bounds, not this upper bound.

### W1-C01-agyq54 — AGY Question 5.4, unions of C_α: yz^{d−1} = x^d − αz^d
- **Wave / dir:** wave 1, 2026-12-09_wave1_B01_B05_C01
- **Direction:** NO (algebraic family has cap Θ(log q))
- **Method & exact parameters:**
  - Morse polynomial, S_d monodromy, Goursat, Weil on fibre products.
  - m(q,d) ≥ (1/(2 ln(2^d/D_d))) ln q (≈ 0.157 ln q for d = 3); upper bound (2/ln(1/D_d)) ln q.
  - Exact minima: d = 3, p = 5..89; d = 5, p = 7..73.
- **Outcome:** SOLID theorem: m(q,d) = Θ_d(log q) when gcd(d,q−1) = 1. Novelty: PREEMPTED (PRIOR_ART.md, 2026-12-10; published 2026-11-26, see W10-status; its effective extension of AGY Thm 1.3 is also pre-empted).
- **Why it stopped:** finished; irrelevant to bounded cap.
- **Untried variants:**
  - Case gcd(d,q−1) > 1.
  - S_d-character improvement of the constant (≈ 0.36 ln q).
  - SAT test of m ~ 2 ln q/ln(1/D_d) up to q ≈ 300.
  - Compare the explicit constants with solved-conjectures PROOF.md (W10-status).

### W1-A13-repair — e_C repair lemma and e_C data
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** YES (reduction) + data
- **Method & exact parameters:**
  - Thm 1 (any plane): e_C ≤ C+2 ⇒ c ≤ C+1; (e_C−1)(e_C−2)/2 ≤ q ⇒ c ≤ C+2; N·binom(e_C,k) < (q+1)^k ⇒ c ≤ C+k−1.
  - Thm 2: classical counting, giving e_3 ≥ (3q²−12q−4)/12 and e_2 = q(q−1)/2.
  - Curve-union upper bounds; e_3(5) by MILP; annealing (ec.c) for e_4, e_5.
- **Outcome:**
  - Thm 1 and Thm 2 sound.
  - Corollary "for fixed C, e_C ≥ 1 ⇔ e_C ≥ p^{1−o(1)}" FALSE (quantifier error).
  - e_5 ≈ cp² REFUTED: the verifier found Singer-orbit cap-5 sets, 56 points at p = 23 (fully verified) and 78 points at p = 29, so e_5(23) = e_5(29) = 0.
  - e_3(5) = 3. The annealer is weak; curves.py is missing.
- **Why it stopped:** superseded by W1-B03 (q^{1−δ}) and W2-amplif (q^{2−a}).
- **Untried variants:** push Thm 1(c) to Θ(q) external lines via nibble / power-of-choices (low priority).

### W1-B02-greedy — Random greedy capped process; coupon-collector barrier O13
- **Wave / dir:** wave 1, 2026-12-10_wave1_B02_B03_B20_E01
- **Direction:** NO (barrier) + data
- **Method & exact parameters:**
  - Lemma 1 identities.
  - Thm A: a K_t-spread process needs Σ K_t ≥ (1−ε)(q+1) ln q.
  - Prop B: martingale.
  - Thm D: efficiency budget.
  - proc.c, capped-random and greedy, p = 31…401.
- **Outcome:**
  - Theorems correct. Compute FLAWED: K_eff max ≈ 1.12, not ≤ 1.006; sweep.sh reads the wrong awk fields.
  - C* = 8–13 (≈ 2.2–2.3 ln p) random; greedy 1.75–2.04 ln p.
- **Why it stopped:** finished (barrier for spread processes only).
- **Untried variants:**
  - Prove K_eff ≤ 1+o(1) over the bulk for capped random.
  - Max-e_P greedy is NOT covered by Thm A.
  - Measure the efficiency profile ρ_t of optimal cap-5 sets at p = 13–29 in their best order (the W16-cap5data sets can be used).

### W1-B03-absorb — Absorption: repair phase is free
- **Wave / dir:** wave 1, 2026-12-10_wave1_B02_B03_B20_E01
- **Direction:** reduction (both directions)
- **Method & exact parameters:**
  - Thm 1: ≤ q^{1−1/k} lines are blockable with cap k (q ≥ 6, k ≥ 5) by a derandomised greedy with a pessimistic estimator.
  - Cor 2: #1159 ⇔ e_K ≤ q^{1−δ}.
  - Prop 3: √(2q) ≤ e*(2) ≤ 3q+1.
  - Prop 4: iterated pieces (KNOWN: Abbott–Liu, AGY).
  - e_4(p) heuristic bounds for p = 13–31 (5 to 127, unreliable).
- **Outcome:** SOLID (Thm 1, Cor 2, Prop 3). Prop 4 known. "Fixed-piece schemes cost Θ(log q)" not proved.
- **Why it stopped:** superseded by W2-amplif (q^{2−a}).
- **Untried variants:** SAT/MILP for small-q certificates: minimal line families not blockable with cap 3 or 4, q ≤ 31. Only e*(2)(PG(2,3)) = 9 and e*(3)(PG(2,5)) = 29 were done (W2-eK-sandwich-witnesses).

### W1-B20-kestenband — H-invariant sets in PG(2,q²) (order q²−q+1 Singer subgroup)
- **Wave / dir:** wave 1, 2026-12-10_wave1_B02_B03_B20_E01
- **Direction:** NO
- **Method & exact parameters:**
  - Thm A: orbits are Kestenband arcs, described by an orbit of conics.
  - Thm B: Weil along a pencil gives cap ≥ (1/2−o(1)) log₂ q.
  - Exact MILP for Q = 9, 16, 25, 49, 64, 81, 121.
- **Outcome:** SOLID, narrow scope.
  - Optimal invariant caps: 4, 4, 6, 7, 8, 8, 8.
  - Q = 16 sub-orbit unions reach 4 = c(PG(2,16)).
- **Why it stopped:** finished; Θ(log q). (Later: W12-otherfamily and W13-kestenband extend this class.)
- **Untried variants:**
  - MILP over all Singer subgroups of PG(2,p), p ≤ 200 (A16 only went to p ≤ 107).
  - Even q.
  - Novelty check (Ebert, Cossidente, Coykendall; Kestenband 1981, Ebert 1985, Fisher–Hirschfeld–Thas 1986 per W10-status).
  - Side remark 3 (bounded c forces Ω(q)-size (k,C)-arcs) unverified.

### W2-amplif — Amplification e_{K1+K2} ≤ e_{K1}e_{K2}/N; criterion q^{2−a}
- **Wave / dir:** wave 2, 2026-12-10_wave2_eK_bulk
- **Direction:** reduction
- **Method & exact parameters:**
  - Random collineation in a line-transitive plane, so c ≤ K(⌊ln N/ln(N/e_K)⌋+1).
  - #1159 (Desarguesian) ⇔ ∃K, a: e_K ≤ q^{2−a}. "No" needs e_K ≥ p^{2−o(1)} for all K.
- **Outcome:** logic triple-verified; probably folklore (cite W1-B03 Prop 4, AGY). Gács–Szőnyi 2008 unchecked.
- **Why it stopped:** finished.
- **Untried variants:** read Gács–Szőnyi DCC 2008. The same statement in non-line-transitive planes is untried.

### W2-eK-sandwich-witnesses — e* sandwich, e_K tables, new witnesses
- **Wave / dir:** wave 2, 2026-12-10_wave2_eK_bulk (lead W2-eK-growth)
- **Direction:** data + YES (upper bounds)
- **Method & exact parameters:**
  - (B) N/e_k ≤ e*(k) ≤ min(N−e_k+1, (N/e_k) ln A_k + 1).
  - Exact ILP: e_3(5) = 3, e_3(7) = 7; ranges for e_3(13), e_3(31), e_3(61); e_4/5/6 upper bounds p ≤ 61 by local search and symmetric SAT.
  - e*(2)(PG(2,3)) = 9; e*(3)(PG(2,5)) = 29 (PGL orbits of line triples + SAT).
- **Outcome:**
  - Witnesses verified by 4 checkers: c(37) ≤ 5 (77 points), c(53) ≤ 6 (168 points), c(61) ≤ 6 (195 points). e_5(31) ≤ 9 (72 points).
  - Compute FLAWED: log-log slope claims (D) withdrawn; the e_5(31) witness file was stale.
  - The ln(N/e_4)/ln p exponent decreases from 1.49 to 0.45 over p = 13..61 (upper bounds only).
- **Why it stopped:** data uninformative asymptotically.
- **Untried variants:**
  - Symmetric SAT at p = 31, K = 5 (later done in W3-sporadic: c(31) ≤ 5).
  - p = 41, 59, 67, 73, 79: W3/W4 and wave 22 partly done.
  - Test whether the smallest K with e_K = 0 tracks small factors of p²+p+1.
  - Structured-class proof of e_4 ≥ cq².

### W2-bulk — Independent-PGL-placement barrier
- **Wave / dir:** wave 2, 2026-12-10_wave2_eK_bulk
- **Direction:** NO (barrier for constructions)
- **Method & exact parameters:**
  - S = ∪g_i(A_i), g_i iid in PGL(3,q).
  - Second moment plus negative association (Joag-Dev–Proschan).
  - Simulations: conics and cubics at p = 31, 61, 101, 151; greedy best-of-32 placement.
- **Outcome:**
  - Thm 2 / Cor 3 correct: cap ≳ α(1+δ) ln q; conics 2/ln 2 per unit ln(N/M).
  - Compute FLAWED: the cubic bound is 0.91 ln N = 1.82 ln q; the dichotomy is overstated.
  - Greedy best-of-32 improves only 15–25%.
- **Why it stopped:** finished.
- **Untried variants:**
  - Singer-cyclic or k-wise independent placements.
  - Cramér-rate constants for cubics.
  - Correlated / joint placement (Abbott–Liu beats independent).

### W2-nondef — o-minimal / order-definable constructions
- **Wave / dir:** wave 2, 2026-12-10_wave2_footprint_nondefinable_pencil
- **Direction:** NO (barrier) + YES attempts
- **Method & exact parameters:**
  - Thm A: o-minimal family reduced mod p plus points at infinity forces C ≥ c p^{1/6}.
  - Band lemma (S_aff must equal the union of bands).
  - Order-based seeds vs greedy at p = 53, 101 (caps 8, 9); floor-parabola bands (load ~√p).
- **Outcome:**
  - Core judged correct. Logic flawed by the FALSE side claim "Bohr rank ≥ 3 fails trivially": counterexample p = 101, Γ = {(63,98),(57,61),(83,49)}, δ = 0.26 gives cap 30.
  - Compute holds.
- **Why it stopped:** finished (barrier).
- **Untried variants:**
  - Exponent 1/2 for convex/curved bands (Pick + lattice width).
  - Mixed ring+order sets (also the gap left by W1-A01).
  - Bohr rank ≥ 3 class: W3-bohr did it, with ln p/ln ln p left open.

### W2-pencil — Strongly Rayleigh random constructions barrier
- **Wave / dir:** wave 2, 2026-12-10_wave2_footprint_nondefinable_pencil
- **Direction:** NO (barrier, every plane)
- **Method & exact parameters:**
  - Thm 1: exact variance identity.
  - Thm 2: SR measures with uniform line means need cap ≥ (2e−δ) ln q.
  - Thm 3: with a patch (|D| ≤ q/(600√ln q), |T| ≤ q/12), ≥ (e−δ) ln q.
  - Checks: PG(2,p) for p = 5–13, two order-9 nearfield planes; DPP at q = 13, 31.
- **Outcome:** SOLID (the EZ/Jensen fix is needed). The sharpness of e in Thm 3 is only sketched.
- **Why it stopped:** finished.
- **Untried variants:**
  - Drop exact line-mean uniformity.
  - Unions of k iid collineation images of a fixed curve (not SR), which would make W1-B05's 2/ln 2 and 2.41 rigorous lower bounds.
  - Prove Thm 3 sharpness.

### W3-sporadic — Sporadic sets as exceptional-group configurations; tight-root principle; records
- **Wave / dir:** wave 3, 2026-12-10_wave3_sporadic_bohr
- **Direction:** YES (data / upper bounds) + NO (obstruction)
- **Method & exact parameters:**
  - A: identifications (I31 ⊂ PG(2,19) with A5; V12 and H21 from Hesse G216; Klein stabiliser 168).
  - B: K blocks iff q² − (m−1)q + (E−m+1) = 0, so at most two orders.
  - C2: pair-count bound (corrected factor |T|).
  - C3: primitive groups of order ≤ 360.
  - Group-invariant SAT/annealing with S4, A5, Hesse order-36 / G216, PSL(2,7) (cap/size):
    - p = 17: 5/33;
    - p = 19: 5/33 and 6/31;
    - p = 23: 5/57 and 6/48;
    - p = 29: 6/51;
    - p = 31: 5/77 (S4);
    - p = 37: 5/93 (G216);
    - p = 41: 6/105 (A5);
    - p = 43: 5/101 (PSL(2,7)).
  - UNSAT: A5 cap ≤ 6 at 59, 61; G216 cap ≤ 8 at 43 and ≤ 6 at 61–79; PSL(2,7) cap ≤ 6 at 71; S4 cap ≤ 5 at 29, 41, 47, 53 (monomial only); A4 cap ≤ 4 at 41.
- **Outcome:**
  - c(31), c(37), c(43) ≤ 5 verified.
  - Compute FLAWED: Klein-101 E = 3391 at a bad prime (char-0 ≈ 3727); stale p59/p61 files.
  - UNSATs uncertified.
- **Why it stopped:** fixed configurations block for at most 2 orders.
- **Untried variants:**
  - Read BBW 2003 §5 and Illés–Pisinger tables.
  - Cap 5 at p = 41, 47, 53 with non-monomial S4 / A4 embeddings or other small groups. (Later: p = 41 cap 5 found with tetra/G48 in SW-sweep-redispatch and W22A-p41-stabiliser; p = 47 cap 5 failed in W15-growth-search and W22B-ls2-sweep.)
  - Hirzebruch-type bounds for tight good-reduction families.

### W3-bohr — Bohr sets of rank r with points at infinity and εp repairs
- **Wave / dir:** wave 3, 2026-12-10_wave3_sporadic_bohr
- **Direction:** NO (barrier) + YES (numerics)
- **Method & exact parameters:**
  - Thm B (a)–(f): forcing by integer combinations, Dirichlet.
  - Corollaries: C ≥ p^{2/(r+1)}/2140 for fixed r; ≥ (2−o(1)) ln p/ln ln p for non-parallel frequencies; ≥ c ln p if δ ≥ δ0.
  - pure.c sweep: p = 31, 53, 101, 151, 199, 307, 499, r up to 16; greedy baseline; Bohr-seeded greedy.
- **Outcome:**
  - Logic and compute FLAWED: the headline "no sub-logarithmic regime" was withdrawn; the (f) gap was repaired.
  - Pure Bohr caps 9…24 vs greedy 7…11 (24 vs 11 at p = 499); Bohr seeds never beat greedy.
- **Why it stopped:** class dominated by greedy.
- **Untried variants:**
  - Sharpen to c ln p for all δ (|c|₁ = 2 forcing + direction-set bound).
  - Parallel-frequency case with m ≥ 3 directions (open).
  - Small-δ high-rank regime between ln p/ln ln p and observed values.

### W4-upper-sweep — Group-invariant SAT upper bounds; Singer coset lemma
- **Wave / dir:** wave 4, 2026-12-10_wave4_upper_sweep
- **Direction:** YES (upper bounds) + tooling
- **Method & exact parameters:**
  - gsweep.py, kissat (no DRAT), groups: C_d⋊C3, S4, A5, Klein PSL(2,7), Hesse.
  - Coset lemma for Singer index m | N.
  - Rescan of cosets p ≤ 151.
  - Prepared GHA sweep (41 ≤ p ≤ 151, 23 chunks, 120 s phase A / ≤ 6000 s phase B), NOT dispatched in wave 4 (later run as SW-sweep-main).
  - About 55 CPU-min.
- **Outcome:**
  - c(47) ≤ 6 (148 points C37⋊C3; 129 points S4) is locally NEW.
  - c(67) ≤ 6 (217) and c(79) ≤ 6 (301) and the coset lemma are KNOWN (plasma).
  - Coset rescan: only index 21 at 67 and 79; nearest (83,19) has cap 8.
  - UNSAT: cap 5 at 67 and 79; cap 6 for A5, Klein, Hesse, C_d⋊C3 at p ≥ 59. Uncertified.
- **Why it stopped:** "lucky divisor" values, no asymptotic content.
- **Untried variants:**
  - Primes with N prime or 3·prime (41, 59, 71, 73, 89) by orbit-level local search instead of SAT.
  - A6 (Valentiner) symmetry.
  - Check Illés–Pisinger for q = 47, 59, 71, 73.
  - (Later: the GHA sweep was dispatched as SW-sweep-main; waves 22/23 did large-p invariant searches.)

### W9-construct-C1 — Analysis of known cap-5/6 witnesses as group-orbit unions
- **Wave / dir:** wave 9, 2026-12-10_wave9_construct_triangle (lead W9-construct, `ref_W9-construct_1/`)
- **Direction:** YES (construction)
- **Method & exact parameters:** 15 witnesses of cap 5–6 for p ≤ 79 were classified. They are either SAT-chosen unions of orbits of bounded groups (order 7–168) or single cosets of an index-21 Singer subgroup (p = 67, 79). Barrier lemmas: L1 (fixed line); L2 (split torus: cap ≥ |K_i|, Jacobi-sum transform); L3 ((2,1)-torus: cap ≥ √d); L4 (elation: cap ≥ p); L5 (Weil: parabola unions need cap ≥ (1/2−o(1))log₂p); a height lemma; obstruction (O) on Gauss/Jacobi phases.
- **Outcome:** L1–L4 and the height lemma are correct and folklore-level. L5 is known (Szőnyi 1992, Ughi 1988, Asgarli–Ghioca–Yip 2025). Refuted: the claim "only Singer and K_r survive". It omits the regular-unipotent C_p (3×3 Jordan block) and diag(a^s, a^t, 1) with both gcds > 1. The C_p gap was later closed by W14-tangents-A17p. The conjecture that the cap grows like log p / log log p is a weak heuristic. NOT SOLID.
- **Why it stopped:** Overclaims; no uniform family found.
- **Untried variants:** an L5-type log bound for the unipotent C_p (additive characters + Weil); diagonal subgroups diag(a^s, a^t, 1) with both gcds > 1 as candidate families; a Frobenius-twisted or non-cyclic group search at prime p.

### W9-construct-C2 — Singer-coset family scan with CP-SAT (m ≤ 1500)
- **Wave / dir:** wave 9, 2026-12-10_wave9_construct_triangle
- **Direction:** YES (construction) / data
- **Method & exact parameters:** Unions of cosets of index-m Singer subgroups, m ≤ 1500, solved with CP-SAT under a short time limit. Timeouts were logged as "U".
- **Outcome:** Failed search, with false "exact" claims. At p = 37 the lead's own cap-5 witness (stabiliser C7⋊C3) is a union of index-201 cosets (an explicit T ⊂ Z_201 with loads in [1,5]), yet the table reports best cap 6. Similar errors: p = 53 gives cap 6 from T ⊂ Z_409 (7 reported); p = 61 gives cap 6 (7 reported). Reruns at 150 s still return UNKNOWN. All "no cap ≤ 7" claims are unreliable.
- **Why it stopped:** Timeouts were read as UNSAT.
- **Untried variants:** rerun the Singer scan with CP-SAT hints seeded from the known witnesses' T and longer limits, reporting only certified UNSAT; use a SAT solver with DRAT on the per-m coset instances; exhaustive enumeration of T for small m. Check W25-singer-S1-S4 (Singer barriers) before redoing.

### W9-construct-C3 — Split-torus family K_r = {diag(a, a^r, 1)}, p ≤ 227
- **Wave / dir:** wave 9, 2026-12-10_wave9_construct_triangle (`W9-construct/twit/`)
- **Direction:** YES (construction) / data
- **Method & exact parameters:** Unions of K_r-orbits plus triangle vertices, CP-SAT per (p, r). torus_scan.py skipped every r with gcd(r, p−1) > 2 or gcd(r−1, p−1) > 2. C4 baseline: random histograms (8 draws against 7 classes).
- **Outcome:** Best caps climb 6 → 7 → 8 over p ≤ 227. New verified witness c(PG(2,197)) ≤ 7 (787 points, `torus_p197_r19_C7.txt`, checked twice). Refuted: "exact over all K_r", since only gcd ≤ 2 was tested. The C4 random comparison is anecdotal. Novelty against Illés–Pisinger is unchecked. (W10-status regenerated the p = 149 (595 points) and p = 173 (691 points) cap-7 K_r witnesses.)
- **Why it stopped:** Non-exhaustive (gcd filter, timeouts).
- **Untried variants:** W24-kcensus later extended the census to p = 101..397 for caps 7 and 8 and showed the gcd filter is exact. Still untried: a proper statistical comparison with the random model (many draws per p); K_r combined with other tori, or two-parameter diag(a^s, a^t, 1); checking the Illés–Pisinger table for p = 149, 173, 197.

### W12-otherfamily — Reframing (open core = large characteristic) and Kestenband-arc unions in PG(2,q²)
- **Wave / dir:** wave 12, 2026-12-10_wave12_otherfamily_kahn_alon32 (lead W12-otherfamily, `ref_W12-otherfamily_1/`, `_2/`)
- **Direction:** NO (construction-class obstruction) / literature
- **Method & exact parameters:** (0) Literature reading: every known bounded-c family has bounded characteristic. (1) Prop. L: an F_{p^e}-linear set gives a (p^e+1)-secant. (2) Theorem A, q odd: the Singer subgroup of order q²−q+1 in PG(2,q²); for every line, the per-line pattern of Kestenband arcs is given by a conic C_V (1 on it, 0 external, 2 internal); Weil sums on a product of 4|J| linear forms show unions of t ≤ (½)log₂q − log₂log₂q − O(1) arcs miss a line. (3) Exact minima by CP-SAT for q = 3..13, plus an exhaustive search over 988,260 four-sets at q = 13. Heuristic at q = 101: t ≤ 10, and the referee found 9.
- **Outcome:** SOLID. Minimum (t, cap): q = 3 (3,4); 4 (3,4); 5 (4,6); 7 (4,7); 8 (4,8); 9 (4,8); 11 (4,8); 13 (5,8), with t = 5 optimal at q = 13. Cap Θ(log q) for the class. The (0,1,2) counts are in DGMP Prop. 5.14. Residual gap: the "z external ⇔ η(−F_z(ρ)) = 1" identity is only sketched.
- **Why it stopped:** Finished for the class; it does not touch PG(2,p).
- **Untried variants:** q even (additive characters); orbits of proper subgroups H′ < H (partly done in W13-kestenband Thm 3b); a full Cauchy–Binet write-up; c(PG(2,25)) exactly (W15-sq-witnesses got ≤ 5, still open) and c(Hall(25)) (not done); a priority check against Kestenband 1989, Bonisoli–Rinaldi and Baker–Wantz.

### W12-flat — Flat convolutions / Littlewood–BBMST analogy on cyclic PG(2,q) (B07, Singer pieces)
- **Wave / dir:** wave 12, 2026-12-10_wave12_radon_flat (lead W12-flat, `ref_W12-flat_1/`)
- **Direction:** YES (construction via discrepancy rounding) / NO-side obstruction
- **Method & exact parameters:** T1, L2 identity: flatness is automatic. T2, phase blindness: a cap below √q is uncertifiable from |Ŝ| alone. T3, the load-vector characterisation. T4, an expander-mixing heuristic. O-Spencer: Lovett–Meka with K binary pieces, λ ≈ 4√(ln q), leads back to Θ(log q). Computation: a variance-aware edge walk (walk.py) followed by a CP-SAT finish at p = 31, 61, 127 (about 40 CPU-min, over the 30-min budget).
- **Outcome:** Logic and compute flawed. T3 "equivalently" drops normalisation; K bound off by a factor 2; "16 ln q" should be 64 ln q; "stalls exactly" and "τ independent of p" are contradicted by the data; the dossier greedy values are misquoted. T1, T3 and T4 are known (Hughes–Piper, Vinh, Haemers). Caps 6, 8, 9 at p = 31, 61, 127 (p = 61 size 242), at greedy level. NOT SOLID; closes B07 and Singer-coset pieces (C06/D12).
- **Why it stopped:** Spencer rounding gets stuck at Θ(log q).
- **Untried variants:** measure pencil concentration Δ_E/(q+1) against |E|/N of the external-line sets for conic unions and Singer-quotient bases, p ≤ 211; compute the phase correlation Σ_ξ Ŝ(ξ)conj(D̂(ξ))e(tξ/N) on the cap-5/6 witnesses at p = 23, 29, 31, 67; Spencer with non-uniform λ_j (not ruled out); designing constructions with deficits concentrated on few pencils, or that exploit Gauss phases.

### W13-kestenband — Kestenband arcs in PG(2,q²): conic structure theorem and Θ(log q) cap for orbit unions
- **Wave / dir:** wave 13, 2026-12-10_wave13_rigid_kestenband (lead W13-kestenband, `ref_W13-kestenband_0..2/`)
- **Direction:** NO (construction-class obstruction)
- **Method & exact parameters:** Thm 1 (any q): the norm N: PG(2,q²) → PG(2,q) has the Kestenband arcs as fibres. Per line, tangent arcs form a conic C_l (q odd); for q even, a line plus a dual hyperoval. Proof via the elliptic quadric of 2×2 Hermitian forms. Thm 2 (q odd): Lemma W (Hasse–Weil on genus-(k−1) hyperelliptic curves) shows that t·2^t ≤ √q implies a union of t arcs misses an H-orbit of lines. Thm 3: robust to adding < (q²−q+1)/2 points; for K ≤ Singer with r = [H : K∩H], cap ≥ T(q)(q²+1)/(r(q²+q+1)). Thm 1 checked for q ≤ 32; Lemma W on 760 random instances; t_min table for q = 3..31; CP-SAT cap optima for q ≤ 9.
- **Outcome:** SOLID (q odd for Thms 2 and 3). t_min = 3, 3, 4, 4, 4, 4, 4, 5, … for q = 3..31. Minimum caps 4, 6, 7, 8 at q = 3, 5, 7, 9 (proven optimal). The minimum cap over Kestenband unions is Θ(log q), also after o(q²) patching and for bounded-index Singer subgroups. Novelty unknown (Storme–Van Maldeghem 1994 and Kestenband 1988/89 unread).
- **Why it stopped:** Finished for the class. Kestenband arcs do not exist in prime-order planes.
- **Untried variants:** q even for Thm 2 (Artin–Schreier characters on Tr(a0a2/a1²)); improve the constant ½ toward 1 (the data suggest t_min ≈ log₂q; Deligne-type surface bound or a second moment over γ); for PG(2,p), find a cyclic group (tori of order p²−1 or (p+1)²) whose "line misses orbit" event is a bounded-complexity algebraic condition; a Singer-subgroup obstruction using 3-point correlations (see W25-singer-S1-S4 before redoing).

### W14-tangents-A17p — p-part of the stabiliser of a cap-C set
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-tangents, verify_lemmas.py)
- **Direction:** NO (structure of YES-constructions): partial theorem
- **Method & exact parameters:** For C < p: (i) no elation stabilises S; (ii) no homology of order r > C stabilises S; (iii) no element of order p stabilises S once p ≥ ((C−1)2^{C−2})², via a Weil count. For C = 4 the threshold is p ≥ 144, hence p ≥ 149.
- **Outcome:** Correct. (i)–(ii) are folklore; (iii) is a special case of Szőnyi 1992 and Asgarli–Ghioca–Yip (arXiv 2510.15332, Thm 1.2); only the effective constant is possibly new. It closes the W9-construct-C1 "regular unipotent" gap.
- **Why it stopped:** Finished (restriction lemma).
- **Untried variants:** Combining with W10-q17 small-stabiliser data. Attacking split-torus elements of order ≤ C (suggested but not done here; W24-kcensus covers split-torus constructions, not this lemma). Lowering the constant (C−1)2^{C−2} squared via better character-sum bounds.

### W15-growth-witnesses — Re-derived small-cap witnesses at p = 31, 43
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-growth/wit)
- **Direction:** YES (construction)
- **Method & exact parameters:** Group-orbit catalogue (catalog.py, orb.py) plus SAT. p = 31: octa group (77 points) and singer:3:1 (75 points). p = 43: klein, octa and torus_2 (101 points each; the octa and torus_2 files are byte-identical). Checked with src/verify.py and two independent checkers.
- **Outcome:** All five have maximum line load exactly 5, giving c(PG(2,31)) ≤ 5 and c(PG(2,43)) ≤ 5. These bounds are already known (W3-sporadic); the only new object is the 75-point singer:3:1 set at p = 31.
- **Why it stopped:** Finished (known bounds).
- **Untried variants:** Same catalogue at other primes in the gap 47–83 for cap 6 (only 47/cap 5 and 83/cap 6 were run). Using these witnesses as seeds for local search at nearby primes.

### W15-growth-search — Group-invariant search: cap 5 at p = 47, cap 6 at p = 83
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-growth: log47_5.txt, cp47.txt, log83_6.txt, cp83.txt, params.txt)
- **Direction:** YES (construction): failed search
- **Method & exact parameters:** Unions of orbits of subgroups (diag:k:a:b split-torus classes, cnd:k, csd:k, singer:k:m, and the klein, hesse, icosa and hesse_sub groups). CaDiCaL first, then CP-SAT on timeouts. params.txt lists per-prime caps and time limits (e.g. 47 cap 5 with limits 400/900 s; 83 cap 6 with 400/600 s). Corrected bookkeeping:
  - p = 47, order 23: all 5 classes diag:23:* excluded. 1:2 and 1:4 timed out under CaDiCaL, then were INFEASIBLE under CP-SAT (13 s, 10 s).
  - p = 47: cnd:16 (order 32) and cnd:12 (24) are UNKNOWN. hesse, klein, icosa and hesse_sub crashed (ERROR), probably because they do not embed in PGL(3,47); this was not checked. There is no log for orders 4–12, although the lead claimed them.
  - p = 83: same 4 groups crashed. diag:82:0:1 and 1:3..1:23 UNSAT; 1:2 INFEASIBLE under CP-SAT. csd:41 timed out. All 7 diag:41 classes UNKNOWN. singer:19:1 INFEASIBLE.
  - Local search failed even where cap 5 exists (p = 23, 31). About 55 CPU-min used.
- **Outcome:** Nothing found. All exclusions are uncertified solver verdicts. The original report miscounted them (it called ERROR rows UNSAT and the order-82 result was inverted). Coverage is incomplete.
- **Why it stopped:** Budget. The exclusions are uncertified and the group catalogue is limited.
- **Untried variants:**
  - Proving or checking non-embedding of PSL(2,7), A5 and Hesse at p = 47 and 83, to retire the ERROR rows.
  - DRAT certification of the order ≥ 23 exclusions at p = 47.
  - Actually running orders 4–12 at p = 47.
  - Re-running the UNKNOWN classes (cnd:16, cnd:12, diag:41, csd:41) with longer limits or cube-and-conquer.
  - Cap 6 at p = 47 (W15-sq-witnesses found C6/C7 witnesses at 47 via Singer subgroups) and cap 5 at p = 53, 59.
  - Non-cyclic or twisted groups (Frobenius twists, PGL(2,p) on a conic).
  - The later W22/W23/W24 searches cover larger p, but not these exact classes.

### W15-sq-witnesses — Upper bounds at square orders Q = 25, 49 (plus Q = 47, 53 runs)
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-squareorder: orbsat.py, singer.py, D*.txt, wit_*.txt, verify.py)
- **Direction:** YES (construction)
- **Method & exact parameters:** Orbits of subgroups of the Singer group (difference sets D4..D53), with an optional multiplier m, solved by CP-SAT; verification in coordinate PG(2,Q) via an explicit affinity.
  - Q = 25, cap 5: 63 points, a union of 9 orbits of the order-7 subgroup of the Kestenband factor Z_21 (Z_651 = Z_31 × Z_21). Spectrum {1:231, 2:126, 3:147, 4:21, 5:126}.
  - Q = 49, cap 6: 152 points, a union of 8 orbits of the order-19 subgroup of the Baer factor Z_57 (Z_2451 = Z_57 × Z_43). Spectrum {1:608, 2:475, 3:285, 4:456, 5:399, 6:228}.
  - Also witnesses Q47 C6 (k = 37), Q47 C7 (k = 37, 61) and Q53 C7 (k = 7).
  - The full Z_21 at Q = 25 is infeasible at cap ≤ 5; the full Z_57 and Z_43 at Q = 49 are infeasible at cap ≤ 6.
- **Outcome:** Rigorous bounds c(PG(2,25)) ≤ 5 and c(PG(2,49)) ≤ 6, verified three times independently. Pattern: (23, 25, 29) → (5, 5, 5) and (47, 49, 53) → (6, 6, 7). Novelty against the Illés–Pisinger table is unknown (unread).
- **Why it stopped:** Finished.
- **Untried variants:** Read Illés–Pisinger (DIKU TR 97-13) for q = 25, 49. Square orders 121, 169 and prime powers 27, 81 with the same Singer-subgroup method. Cap 5 at Q = 49 by the same method (only cap 6 was reported found). c(Hall(25)) and other non-Desarguesian planes of order 25 (W25-nondesarguesian started non-Desarguesian work, not with this exact method).

### W15-sq-lemmaP-thmT — Perspectivity Lemma P and non-split-torus Theorem T
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-squareorder)
- **Direction:** NO (restriction on YES-constructions): partial theorem
- **Method & exact parameters:**
  - Lemma P (any plane of order n, C ≤ n−1): a group of perspectivities with common centre and axis preserving a cap-C blocking set has order ≤ C. It extends to C = n for homologies only.
  - Theorem T (PG(2,Q), any prime power, C ≤ Q): if H ≤ F_{Q²}^* (acting on AG(2,Q) ≅ F_{Q²}) preserves S, then |H| ≤ C². The proof uses the image of H in F_{Q²}^*/F_Q^* (regular on ℓ∞) and the kernel, which consists of homologies.
- **Outcome:** Both proofs are complete and correct (logic and compute hold), so SOLID. Very likely folklore. Unions of norm circles would need Q+1 ≤ C².
- **Why it stopped:** Finished. It does not touch proper Singer sub-orbits, where every working construction lives.
- **Untried variants:** A Weil-sum log lower bound for unions of t orbits of split-torus subgroups {diag(a, a^k, 1)} with fixed k, extending Asgarli–Ghioca–Yip beyond bounded degree. (Later: W25-Kr-theoremK proves this for K_r; the extension to general diag(a^s, a^t, 1) and to proper Singer subgroups of order ~ q is still untried.)

### SW-sweep-main — Group-invariant SAT sweep, p = 41..151 (run 48454282389)
- **Wave / dir:** sweep before wave 22, 2026-12-11_sweep_p41_151, tool `compute/sweep` (sweep.py, gsweep.py, groups3.py, verify_pairs.py, DISPATCH.md, params.txt)
- **Direction:** YES (construction), upper bounds only
- **Method & exact parameters:** Only G-invariant sets: one 0/1 variable per point orbit, and 1 <= weighted load <= K on each line-orbit representative. 23 chunks, one prime per chunk. The K list was `5` at p = 41, 47, 53, 61, 67, 79 and `7,6,5` (largest K first) at 59, 71, 73, 83..151. Budget 17000 s per prime, split evenly across the K values. Candidate groups, ordered by estimated orbit count and kept only with 15..2500 point orbits: Singer subgroups `singer:d:1` (with Frobenius) and `singer:d:0`, octa (S4), tetra (A4), hesse (G216) and hesse_sub (order 36) when p ≡ 1 mod 3, klein (PSL(2,7)) when p ≡ 1 mod 7, icosa (A5) when p ≡ ±1 mod 5. Phase A: every group for 120 s, stop at the first SAT. Phase B: groups that timed out get an equal share of the remaining budget, at most 6000 s each. Solver: kissat with no proofs. Witnesses checked by `src/verify.py` and `verify_pairs.py`, then re-extracted and re-checked locally. Chunks 0, 4, 15 were cancelled by the 24 h queue limit (re-run in SW-sweep-redispatch).
- **Outcome:** Solid: 12 verified cap-7 sets, at p = 59 (A5, 195 points), 71 (189), 73 (252), 83 (304), 89 (285), 97 (237), 101 (327), 103 (315), 107 (381), 113 (381), 137 (438), 139 (453). No cap 5 at the primes run, no cap 6 anywhere, no cap 7 at 127, 131, 149, 151. Every UNSAT or TIMEOUT is a solver verdict on invariant sets only, without proof, and is not evidence.
- **Why it stopped:** finished. The weakness: complete-solver timeouts on groups with many orbits.
- **Untried variants:** K tried in ascending order (5 first) or adaptively. Groups `toruscyc:m`, `torus:m`, `kr:r` (split torus), `csd`/`cnd` (conic stabilisers): gsweep supports toruscyc, but `candidates()` never calls it. Local search (`ls2`, see W22B-ls2-sweep) in place of kissat. DRAT proofs for the UNSATs. (Later: the 127/131/149/151 gaps were filled by W22B-ls2-sweep and W9-construct-C3/W10-status.)

### SW-sweep-redispatch — Re-dispatch of chunks p = 41, 61, 109 (run 48752251757)
- **Wave / dir:** sweep, 2026-12-11_sweep_p41_151
- **Direction:** YES (construction)
- **Method & exact parameters:** Same code and budget as SW-sweep-main, chunks 0 (p = 41, K = 5), 4 (p = 61, K = 5) and 15 (p = 109, K = 7,6,5).
- **Outcome:** Solid: c(PG(2,41)) <= 5, a 99-point set from spec tetra after 4436 s of kissat. icosa and octa gave UNSAT; the first tetra attempt and Singer gave TIMEOUT at 120 s. Line histogram {1:672, 2:387, 3:256, 4:96, 5:312}; checked by 3 verifiers. Solid: c(PG(2,109)) <= 7, 399 points, singer:21:1, 16 s. p = 61, K = 5: every spec UNSAT or TIMEOUT. p = 109: nothing at K = 6 or 5. Over the whole sweep: one cap-5 set and 13 cap-7 sets. Novelty: see W22D-novelty.
- **Why it stopped:** finished.
- **Untried variants:** p = 61 at K = 5 with toruscyc / hesse36 / ls2; p = 109 at K = 6 with ls2 and longer runs. (p = 61 cap 6 was already known, from W2-eK-sandwich-witnesses.)

### W22A-transplant — Same p = 41 recipe (same integer representatives) at other primes p ≡ 1 mod 4
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** YES (family attempt)
- **Method & exact parameters:** Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17) at every p ≡ 1 mod 4 with 13 <= p <= 397 (`transplant.py`).
- **Outcome:** Failed: it blocks only at p = 13, 17, 29, 41 (caps 6, 9, 9, 5). Unblocked lines: 48 at 37, 336 at 53, 656 at 61, 3296 at 97, 122752 at 397 (confirmed by review). Review correction: the size bound 99 < 3(p+1)/2 forces failure only from p >= 67.
- **Why it stopped:** dead as a family. A set of fixed size cannot block once p ≳ 66.
- **Untried variants:** choosing the orbit representatives depending on p (re-solving the 2–3 orbit choice inside G48 at each p ≡ 1 mod 4). This is partly covered by W22A-Gm-SAT with m = 4, which was UNSAT at K = 5 for 17, 29, 37, 53.

### W22A-curvefam — Unions of whole invariant-curve pullbacks (Fermat m-covers of conics and cubics)
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** YES (family attempt)
- **Method & exact parameters:** S = Δ ∪ (φ_m⁻¹(D) ∩ torus), with m = 2, 3, 4 and D a random cyclic conic or cubic. 60 samples per case, 13 <= p <= 113 (`curvefam.py`).
- **Outcome:** Failed. Zero unblocked lines only at p <= 37, in degenerate cases (cap ≈ p), at p = 61 (m = 4 cubic, cap 13), and at p = 41 with m = 4 (conic (1,16) and cubic (39,1,27,35), cap 9; the memo missed these, the review found them). For p >= 67 the best sample still leaves 32 lines unblocked (p = 73), and up to 2256 (p = 107). Heuristic (Chebotarev, not proved): bounded-degree curve unions miss about c·p² lines unless the joint monodromy is "intersective".
- **Why it stopped:** dead end. A positive fraction of lines is missed.
- **Untried variants:** degree >= 4 invariant curves. Unions of several pulled-back curves with different m. Curves chosen by optimisation rather than at random. A proof of the intersective-monodromy heuristic (compare W25-Kr-theoremK, which proves it for K_r).

### W22A-Gm-SAT — SAT search invariant under G_m = μm²⋊C3 (toruscyc:m), m = 2..7
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** YES (construction)
- **Method & exact parameters:** pysat glucose4, 40–60 s per instance, no proofs, p = 13..271 (`gs.py`, `fam.py`, `fam2.py`). Rows from p = 73 up were run at K = 7 only. Runs above 271 were stopped. Structural lemma (confirmed): if Δ ⊂ S, cap K forces m <= K−1.
- **Outcome:** Smallest SAT cap per prime: 5 at 13, 19, 37 (m = 3), 41 (m = 4), and at 17, 23, 29, 31 (m = 2); 6 at 17, 29, 31, 53; 7 at 43, 61..109. For p >= 113, every m timed out at K = 7. p = 127, m = 6, K = 7 is UNSAT (two encodings and solvers, no certificate). Review: the claim "p = 41 is the only cap-5 hit for p ≡ 1 mod 4" holds only within m = 4. No new repo bound.
- **Why it stopped:** solver timeouts at p ≳ 110.
- **Untried variants:** toruscyc:m with ls2 local search or lsinv dfs, in place of glucose4 at 40–60 s, for p >= 113. These groups are in lsinv but have not been run there at 113..271. m > 7 with Δ ⊄ S. Longer time limits.

### W22B-ls2-sweep — Weighted tabu local search plus CaDiCaL over many groups, p = 29..151, K = 5, 6, 7
- **Wave / dir:** wave 22, 2026-12-11_wave22_B_local_invariant_search
- **Direction:** YES (construction)
- **Method & exact parameters:** Groups: tetra, octa (= torus:2), icosa, hesse, hesse_sub, hesse36, klein, singer:d:{0,1}, torus:m, toruscyc:m, and conic stabilisers csd:m and cnd:m (dihedral subgroups of PGL(2,p) acting on a conic). Instances had 12–1500 orbits (2000 at K = 7). Per instance: CaDiCaL 1.9.5 for 20 s (only when there are <= 220 orbits), then ls2 (clause weights bumped at local minima) for 30 s. Focused runs: 150 s CaDiCaL and 300 s ls2 at p = 47 tetra, 53 singer:7:1 and 61 octa (K = 5). OR-tools CP-SAT was tried once. 4 instances in parallel, 38 min wall-time cap per sweep, stop at the first SAT per p. 861 runs in all (536 at K = 5, 290 at K = 6, 35 at K = 7).
- **Outcome:** 17 witnesses, verified by 4 checkers. New to the repo, per the review: only c(127) <= 7 (390 points, torus:3) and c(131) <= 7 (468 points, torus:5). Already in the repo (memo claimed them as new; review refuted): 31, 37, 43 <= 5; 47, 53, 61, 79 <= 6; 149 <= 7. These came with new smaller sets, e.g. 496 points at 149. Nothing found at K = 5 for 47..151, at K = 6 for 59, 71, 73, 83..151, or at K = 7 for 151. CaDiCaL invariant-only UNSAT, confirmed by the review with its own encoding: 53 octa K5, 59 octa K5, 83 singer:19:1 K6. A local-search near-miss (1 violated orbit) is not a usable proxy.
- **Why it stopped:** wall-time cap. Mostly local-search timeouts.
- **Untried variants:** cnd/csd conic-stabiliser groups at p > 151 (never used by later waves; not in lsinv). Local search budgets above 300 s. K = 6 at 59, 71, 73 with lsinv dfs or longer ls2. K = 7 at 151 with kr:r (not tried in this lead). Combining ls2 with the W22C-models ranking (W22C-predictions' top targets were never run with long budgets).

### W22C-fewcheck — Exhaustive check of unions of <= 3 orbits, 57 primes in 41..400
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** YES (construction)
- **Method & exact parameters:** `fewcheck.py`: all unions of <= 3 usable orbits (<= 2 when n_u > 160). Groups: singer C_d and C_d⋊Frob, hesse, hesse_sub, klein, icosa, octa, with 8 <= n <= 300.
- **Outcome:** Solid: new c(163) <= 7 (singer:57:1, orbits 171×3, 513 points) and c(191) <= 7 (singer:91:1, orbits 273+273+91, 637 points), both verified by 4 checkers. Exact counts (confirmed by CP-SAT): 2 singer:127:1 sets at 107, 1 hesse set at 97, 1 klein set at 71; 0 icosa and 0 octa cap-5 sets at 41. No few-orbit cap 5 at 47..397, no cap 6 at p >= 83, no cap 7 at 193..397 (the review confirmed this only by spot checks). Review: "the lottery runs out after 191" is an artefact of the group list, because torus/kr gives cap 7 at 197.
- **Why it stopped:** finished within its scope.
- **Untried variants:** <= 4 orbits. Specifically recommended and not done: p = 163 singer:399:0 (67 orbits) and p = 191 singer:403:0 (91 orbits). Adding torus:m, toruscyc:m and the conic groups to the few-orbit scan. (kr:r is covered exactly by W24-kcensus/W25-kr1d-census instead.)

### W22C-predictions — Ranked K = 5 targets from the mid/fixr models
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** YES (search planning)
- **Method & exact parameters:** Instances ranked by mid (W22C-models), excluding those already UNSAT in the sweep.
- **Outcome:** Top targets: p = 47 singer:1:1 (753 orbits, mid +6.1), 53 singer:7:0 (409, −8.9), 47 tetra (201, −11.0), 53 singer:1:1 (955), 61 singer:13:0 (291), 53 tetra (253), 67 singer:21:0 (217). Reference point: 41 tetra (SAT) has mid −5.5.
- **Why it stopped:** handed off. W22B-ls2-sweep ran K = 5 with 30 s ls2 (300 s focused only at 47 tetra, 53 singer:7:1, 61 octa), with nothing found.
- **Untried variants:** long runs (>= 1 h, ls2 multi-seed plus lsinv dfs) on exactly these instances. Notably 47 singer:1:1 and 53 singer:7:0, for which no long dedicated run is recorded.

### W23-largep-K7 — Search for cap-7 sets, p = 199..397
- **Wave / dir:** wave 23, 2026-12-12_wave23_largep (memo_local.md and review)
- **Direction:** YES (construction)
- **Method & exact parameters:** Two local runs (00:43–01:57 and 02:02–02:43 UTC), 4 processes. Group priority: singer:d:1 → kr:r → torus:m, toruscyc:m → hesse, hesse36, hesse_sub, klein, icosa → singer:d:0, with 20..700 estimated orbits. CaDiCaL 20 s when there are <= 220 orbits, then ls2 for 25–45 s. About 840 instances: about 340 trivially infeasible, about 30 CaDiCaL-UNSAT (group-only), the rest local-search timeouts.
- **Outcome:** Nothing found at any of the 33 primes. Closest misses: 2 violated line orbits (199 hesse, 211 singer:93:1, 227 singer:73:1, 229 singer:97:1). The largest prime with a cap-7 set stays 197. Not evidence. Review: the memo's "exact K_r scan" was in fact the ls2 local search (`NOTFOUND_LS`); "cutoff about 200" is an overclaim.
- **Why it stopped:** budget; weak, incomplete search.
- **Untried variants:** lsinv dfs with long slices (planned dispatch, see W23-lsinv-tool). Groups outside kr: hesse, singer:93:1 and similar with complete search for >= 600 s. The 2-violation near-misses with longer runs. Non-group or partially symmetric searches (e.g. a small group plus free points). The kr family is now settled exactly: W24-kcensus, W25-kr1d-census.

### W23-largep-K8 — Cap-8 sets, p = 199..397
- **Wave / dir:** wave 23, 2026-12-12_wave23_largep
- **Direction:** YES (construction)
- **Method & exact parameters:** Same pipeline at K = 8: 283 instances in 11 min (second run), orbit windows 20..400 or 8..2500.
- **Outcome:** Solid: 34 witnesses at 27 primes (199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 353, 359, 397), checked by 5 checkers, mostly found in < 25 s, sizes about 4p. kr:3 gave 11 of them; others came from singer:d:1, toruscyc:6/7, torus:6, kr:22, krmu (m = 4, r = 9 at 293). Nothing at 349, 367, 373, 379, 383, 389 (not evidence; few usable groups at 383, 389). Literature novelty unchecked.
- **Why it stopped:** finished (budget).
- **Untried variants:** K = 8 at 349, 367..389 with non-kr groups and long complete runs (kr:3 is proved dead there by W25-kr1d-census). Cap 8 at p = 401..1000 with singer:d:1 / torus / toruscyc. kr:3 is dead on 401..997 by W25-kr1d-census, so those other families are what remains (later: W25-cap8-401 ran 401..509 with 8–30 s slices, cap 8 found only at 461; long runs remain untried). Cap 8 for non-K_r cyclic diagonal groups.

### W23-krmu — Exact scan of the μm-coset sub-family of K_r
- **Wave / dir:** wave 23, 2026-12-12_wave23_largep
- **Direction:** YES (construction)
- **Method & exact parameters:** `krmu`: K_r orbit sets whose B is a coset of μm; exact enumeration, p = 199..397, K = 7 and 8.
- **Outcome:** Exact within the sub-family: no cap-7 set at 199..397. Cap 8 at p = 293 (m = 4, r = 9, 1171 points).
- **Why it stopped:** finished.
- **Untried variants:** superseded by W24/W25 for the whole kr family. Coset sub-families of other tori (torus:m, toruscyc:m) are not scanned exactly.

### W24-kcensus — Complete census of the split-torus family K_r, p = 101..397, K = 7 and 8
- **Wave / dir:** wave 24, 2026-12-12_wave24_kcensus
- **Direction:** YES (construction) / family-only NO verdicts
- **Method & exact parameters:** Every class of `kr_classes(p,K)` at all 53 primes 101..397; 3017 instances at K = 7, 3114 at K = 8. lsinv `dfs 0` (complete). T = 60 s at K = 7. At K = 8: T = 5 s for p <= 251 and T = 3 s for p >= 257. Pilot runs at T = 60 s for 211 and 307. kr:3 timeouts re-run at 120 s. 4 cores, about 75 min. Deviation: the judgement called for T = 600 s.
- **Outcome:** K = 7: 44 SOL, 2949 EXHAUSTED, 4 TRIVIAL, 20 timeouts (kr:2 at every p >= 307; kr:3 at 347, 353, 383, 389). Last SOL at p = 197 (kr:19, kr:68, 786 points); SOL primes 101, 103, 107, 109, 113, 127, 139, 149, 173, 197. K = 8: 838 SOL, 254 EXHAUSTED, 2022 timeouts; SOL at every prime 101..353 except 349, and at 397. kr:3 at K = 8: SOL, size 4p−2 (6 orbits as found by dfs, not proven minimal), except EXHAUSTED at 313, 349, 359..389 (single solver; CP-SAT UNKNOWN at 300 s on 313). Solid: 6 new-to-repo cap-8 sets at p = 151, 157, 167, 179, 181, 193 (kr:3; 602..770 points; 4 checkers). The gcd filter and canonicalisation are proved exact (confirmed by brute force at p = 31, 37, 43). Review corrections were applied (33 primes, not 28; ranges; table cells).
- **Why it stopped:** budget. The K = 8 timeouts are mostly unresolved at 3–5 s. Later resolved for kr:2 and kr:3 by W25-kr1d-census.
- **Untried variants:** K = 8 classes other than kr:2/kr:3 at T >= 120–600 s (2022 timeouts, mostly r >= 4); a review rerun showed (251,8,kr:73) resolves in 22 s. src/verify.py on the 50 unstored SOLs. The "minimum k" (orbit count) question. Cyclic diagonal groups diag(t^a, t^b, 1) with none of a, b, a−b a unit mod p−1 (explicitly outside the census). K_r at p = 401..997 for r ≠ 2, 3 (later: W25-structure-recipes R3, all K_r classes, K = 8, k <= 5, none at 401..433; k >= 6 and p > 433 untried).

### W25-Kr-theoremK — Family barrier for K_r: pencil lemma, 1-D reduction, monodromy, sieve (Theorem K)
- **Wave / dir:** wave 25, 2026-12-12_wave25_singer_barrier (side lead "singerbarrier"; no review.md present)
- **Direction:** NO (family-only lower bound)
- **Method & exact parameters:** (K0) side orbits are too large, so S ∩ sides ⊂ vertices and S = V ∪ ⋃_{c∈T} Γ_c with Γ_c = {(x, c x^r, 1)}. (K1) Pencil lemma: k = |T| <= C. (K2) Lines y = αx+βz meet Γ_c in N_r(cγ) points, γ = β^{r−1}α^{−r}; checked on all 17 kr:3 witnesses of waves 23/24. (K3) Gal of w u^r − u − 1 is S_r; Goursat gives S_r^k. (K4) Inclusion–exclusion sieve plus Hasse–Weil on the curves X_J. Literature checked first: AGY arXiv:2510.15332 Thm 3.1/1.2/1.3; REFLEXIVE.md (unrefereed); Drudge EJC 2002; arXiv:0909.5669.
- **Outcome:** Proved in the memo; adversarial review GO (proofs checked line by line, effective threshold corrected to p ≈ 1.7·10^24 for κ₃ >= 9): if S is K_r-invariant and blocking with cap C, then C >= (p−1)/r or C >= κ_r(p) ~ ln p / (2 ln(3·2^r)). The cap therefore tends to infinity for r = o(log p), via the smallest available coordinate-permutation representative of r. Known in substance for fixed r (AGY). The effective constant is useless at census scale (κ_3 >= 9 only for p ≳ 10^27). Empirically the uncovered fraction is d_r^k (p = 10007: 121.5 against 123.5 predicted).
- **Why it stopped:** finished. The effective constants are too weak to matter computationally.
- **Untried variants:** an adversarial review of (K3)/(K4). Better constants (large sieve, explicit Chebotarev). Extension to r ≍ log p or general r. Extension to non-K_r cyclic diagonal groups and to torus:m / toruscyc:m (does a pencil lemma hold?). (W25-structure-recipes §4 gives an independent heuristic sketch of the same conclusion for r = 3.)

### W25-kr1d-census — Exact 1-D search of kr:2 and kr:3 (closes the census timeouts)
- **Wave / dir:** wave 25, 2026-12-12_wave25_singer_barrier (tools/kr1d_search.c, vcheck.py, runall.sh; results/tab_*.txt)
- **Direction:** YES (construction) / family-only NO
- **Method & exact parameters:** Enumerate T ∋ 1 (scaling symmetry) with load pruning for every k <= C, then test the 8 vertex choices. kr:3 at K = 7, 8 over p = 101..997 (143 primes). kr:2 at K = 7 over 101..397; kr:2 at K = 8 over 101..337 (stopped there, CPU budget, about 5 min per prime).
- **Outcome:** Solver verdicts, exhaustive within the family, no certificate. kr:3 K = 7: solutions only at 101, 103, 107, 109, 113, 127, 139 (k = 3) and 149 (k = 4); none at 151..997. kr:3 K = 8: every prime 101..397 except 313, 349, 359, 367, 373, 379, 383, 389; none at 401..997 (solution counts fall from 2872 at 101 to 4 at 397). kr:2 K = 7: none at 101..397. kr:2 K = 8: only p = 103 (20, k = 4); none at the other 101..337. Agreement with W24-kcensus: 140/140; 61 census timeouts resolved, all "none". Hygiene: `results/tab_101_397.txt` contains a Python traceback with an absolute scratch path; the files are uncommitted. Review GO: an independent solver agrees on all 339 shared cases and closes kr:2 K = 8 as none at 347..397 (only solution in 101..397 at p = 103).
- **Why it stopped:** finished, except kr:2 K = 8 at p = 347..397 (CPU budget).
- **Untried variants:** kr:2 K = 8 at p = 347..397. kr:r for r >= 4 with the 1-D solver at 101..997 (the solver generalises; only r = 2, 3 were run). kr:3 or kr:2 at K = 9 for p up to 2000 (measure where cap 9 dies in the family). (Later: W25-structure-recipes did the μ4 sub-family at cap 9 up to 1600 and K_3 with any C, k <= 5, at K = 8 up to 997; full kr:3 at K = 9 is still untried.)

### W25-singer-S1-S4 — Singer-coset unions: Fourier facts and why the K_r sieve does not transfer
- **Wave / dir:** wave 25, 2026-12-12_wave25_singer_barrier
- **Direction:** NO (lower-bound attempt for a family)
- **Method & exact parameters:** Λ = L ∗ 1_T on Z_m with L the image of the Singer difference set; Gauss-sum magnitudes; Bhatia–Davis; numerical third central moments at p = 283 (m = 73) and p = 211 (m = 403).
- **Outcome:** Solid: (S1) |L̂(χ)|² = q for χ ≠ 1 (checked: 283.000 and 211.000). (S2) Magnitudes give exactly the second moment, hence only C >= 4. (S3) No pencil lemma, since H is semiregular; only k <= Cm/(q+1); data: 211 singer:111:1 is cap 8 with 7 orbits. (S4) The sieve analogue has degree d ≥ (q+√q+1)/k, so the error 2^{dk}√q is vacuous. Third central moment 198 against the trivial bound 4567 (p = 283), 241 against 3042 (211). The needed cancellation among about m² Jacobi sums is unproved (Obstruction (O) of W9-construct-C1 in exact form).
- **Why it stopped:** barrier: needs Gauss/Jacobi phase cancellation that no known theorem supplies.
- **Untried variants:** third or fourth moment with phase information for specific m. Restriction to small d (d ≪ q) where a degree-d sieve could work. Combining S3 data with lsinv counts to test an independence heuristic for Singer cosets.

### W25-cap8-401 — lsinv driver at cap 8 on the 19 primes 401..509 (kr specs last)
- **Wave / dir:** wave 25, 2026-12-12_wave25_cap8_401 (memo.md, review.md, witnesses/)
- **Direction:** YES (construction)
- **Method & exact parameters:** Copy of `compute/lsinv/driver.py` with one change, the sort key: with LSINV_KRLAST=1 all `kr:r` specs run after every other group (singer, torus, toruscyc, hesse, hesse_sub, klein, icosa, octa, tetra); each part is ordered by point-orbit count. LSINV_SLICE0 = 8 s (round-0 dfs, default 60), LSINV_SLICE1 = 30 s (default 60); LSINV_MAXORB 20000 and LSINV_MAXNZ 1.2e7 at default. Per prime: `driver p 8 360 out 4` (cap 8 only, 360 s including instance build, 4 workers), in increasing p. Cap 7 for 180 s only if cap 8 was found in < 180 s (triggered only at 461). Revisit: `lsinv ls 25` for 120 s (seed 7) on 10 timed-out non-kr instances. Skipped (> 20000 orbits): singer:3:*, singer:7:0, and tetra at p >= 491. 4 cores, about 2 h.
- **Outcome:** Solid (review CONFIRMED: SHA, independent numpy line checker, group-invariance check, second exact solver, plus the repo checkers): a cap-8 set at p = 461 with 1713 points, one regular orbit of singer:571:1 (C_571 ⋊ Frobenius; 461²+461+1 = 212983 = 373·571), found in 2 dfs nodes. So c(PG(2,461)) <= 8; status "not found in the repo" (IP01 unread). Cap 7 at 461: singer:571:1, four other singer specs and 16 kr classes EXHAUSTED/TRIVIAL_UNSAT (group-only verdicts); everything else timed out. The other 18 primes: NOT_FOUND, timeouts only (not evidence); the per-prime group-only EXH lists are in the memo. kr:3 timed out at 8 s at every prime (no new kr:3 verdict; the 401 verdict is W24/W25). At 499, 24 of 163 kr classes never ran. Review corrections: "no kr spec got past round 0" is false (kr specs reached round 1 at 401, 419, 443, 467, 503, with up to 60 s dfs at 419 and 443); "needs a divisor d of p²+p+1 with 3d near 3.5p–4p" holds only for the one-orbit version (multi-orbit Singer sets exist, e.g. 283 singer:73:1); the "lottery" reading is heuristic.
- **Why it stopped:** budget (6 min per prime, very short slices).
- **Untried variants:** the one-orbit Singer shape tried directly at p = 571, 829, 919, 941, 991, 997, where p²+p+1 has a divisor d with 3d in [3.4p, 4.2p] (review suggestion). The same 19 primes with the default 60 s slices, or complete runs of >= 600 s per group (torus, icosa, octa, tetra have 1000–20000 orbits there). Cap 7 at 461 with long runs on the timed-out groups. Specs above 20000 orbits (raise LSINV_MAXORB). Cap 8 at 349, 367..389 and above 509 with this driver. A controlled comparison of kr-first against kr-last ordering.

### W25b-singer-oneorbit — One- and two-orbit Singer-subgroup sets, all p <= 2003 (family census)
- **Wave / dir:** wave 25b, 2026-12-12_wave25b_singer_oneorbit (memo.md, table.txt, data/, scripts/, witnesses/)
- **Direction:** NO for the family (data, heuristic), plus two cap-9 upper bounds
- **Method & exact parameters:**
  - Singer difference set D from groups.py's Singer polynomial (point i = x^i, D = {i : [x^2] x^i = 0}).
  - The loads of coset unions of the order-d subgroup are convolutions of L = image of D in Z_m, m = N/d; the
    Frobenius is i -> p i.
  - All primes 3..2003 and all d | p^2+p+1. Single orbits of singer:d:0 (size d) and singer:d:1 (size 3d or d) with
    size in [2.5p, 6p]. All pairs of orbits: (a) both in the window, (b) union in the window (4.7 M + 23.8 M f = 1
    pairs, and 41,877 f = 0 translation classes). Variant (b) corrected after review (f = 0 pairs with d in
    [2.5p, 3p] now also counted under (b)).
  - Random models: Poisson with m/3 independent classes, and Monte Carlo with 40 random Frobenius-invariant
    (p+1)-subsets per subgroup. 55 s on 3 cores.
- **Outcome:**
  - Solid (exact for the family): the largest p with one-orbit cap <= 7 / 8 / 9 / 10 is 107 / 461 / 631 / 1823;
    the two-orbit (b) values are 137 / 269 / 499 / 1231 (largest p <= 2003). Every p in 701..2003 has family
    minimum >= 10, and the minimum is flat at 10 there.
  - Fractions over 303 primes, one-orbit cap <= 7 / 8 / 9: 2.3% / 5.3% / 7.9%. Only 117 primes are eligible at all.
  - Decay consistent with the random-line model; the Singer data are somewhat below the model (10 vs 21.6 hits at
    cap <= 10 for p > 400, about 3.6 sigma under independent Bernoulli; suggestive only).
  - Every cap <= 8 hit is already covered in the repo. Not found elsewhere in the repo (not claimed new):
    c(PG(2,631)) <= 9 (one orbit of singer:921:1, 2763 points) and
    c(PG(2,499)) <= 9 (two orbits of singer:327:1, 1962 points), each checked by 3-4 checkers.
- **Why it stopped:** finished; family-only answer: no cap <= 9 member for 632 <= p <= 2003 (one orbit) or
  500 <= p <= 2003 (two orbits); unboundedness is heuristic (Poisson model).
- **Untried variants:** 3-orbit unions with the union size in the window; orbit sizes outside 2.5p..6p; explaining
  the deficit against the random model; the scan beyond 2003.

### W25-structure-recipes — Recipes extracted from the witnesses, tested beyond the data; cap-9 sets up to p = 1229
- **Wave / dir:** wave 25, 2026-12-12_wave25_structure (memo.md, witnesses/ with SHA256SUMS; no review.md)
- **Direction:** YES (construction) / family-only NO
- **Method & exact parameters:** New exact enumerator `krenum.c` for the 1-D K_r model (S = V ∪ ⋃_{c∈C} Γ_c; load Σ_c f_r(s/c)); it agrees with the wave-24 census on all 124 resolved classes at p = 101 and 151, K = 7, 8, and reproduces every K_r witness in the repo. R1: C = μ4, all r, best vertex set, every prime p ≡ 1 mod 4 up to 1600; also C = μm for m = 3, 5, 6, 8 (all r, p <= 1600). R2: K_3 with arbitrary C, k = 3, 4, 5, every prime 101..997. R3: all K_r classes, K = 8, k <= 5, at p = 349, 359, 367, 373, 401, 409, 419, 421, 431, 433 (r = 2 at k = 5 timed out at 30 s). One core.
- **Outcome:** R1 (exact minimum cap of the μ4 recipe): <= 7 only at 149, 173, 197; 8 also at 101, 157, 293; 9 at 113, 137, 181, 233, 257, 269, 277, 317, 389, 401, 461, 677, 733, 797, 1229; otherwise 10–29 or no blocking r with both gcd(r, p−1), gcd(r−1, p−1) <= 8, hence no cap <= 9 (including 33 of the 39 primes ≡ 1 mod 4 in 1001..1600); review GO. μ3 blocks at only 5 of 69 primes in 101..1000 (cap 7 at 103, cap 8 at 157); μ5 min cap 11–16; μ6 9–19; μ8 12–17. R2: cap-8 classes of K_3 (k = 4, up to scaling) fall from about 716 (101), 236 (149), 38 (199), 14 (251), 3 (293) to 0 (313), 1 (347), 0 (349..389), 1 (397, the wave-23 set, unique), 0 (401..997); decay about e^{−0.022p}. This confirms the W24-kcensus / W25-kr1d-census kr:3 verdicts within k <= 5 with an independent solver. R3: no solution at the listed primes. Six cap-9 witnesses from the μ4 recipe with all 3 vertices: p = 401 (r = 3, 1603 points), 461 (r = 7, 1843), 677 (r = 23, 2707), 733 (r = 14, 2931), 797 (r = 93, 3187), 1229 (r = 18, 4915); verify_lines.py and verify_pairs.py OK, src/verify.py only at 401. (At 461 the bound is superseded by W25-cap8-401's cap 8.) §4 sketch, heuristic grade: for fixed r and k the monodromy is S3^k (Goursat) and Chebotarev gives #{s : load 0} = (p−1)/3^k + O_k(√p), so every fixed algebraic recipe dies; same in substance as W25-Kr-theoremK and AGY. Not adversarially reviewed.
- **Why it stopped:** finished within its scope. Verdict: "no family".
- **Untried variants:** an adversarial review of the memo. src/verify.py on the five cap-9 sets above 401. R3 at 379, 383, 389 and r = 2 at k = 5; K_r with k >= 6. Recipes for the non-K_r types (Singer cosets, exceptional groups, monomial (μm × μm) ⋊ C3/S3) tested at p > 397 the same way. μm-coset recipes at cap 9 for m = 3 and 6 beyond 1600.

### W25-nondesarguesian — Small-cap blocking sets in non-Desarguesian planes, orders 9..243
- **Wave / dir:** wave 25, 2026-12-12_wave25_nondesarguesian (memo.md in French/English, review.md, witnesses/, plane_checks.txt, check_witness.out)
- **Direction:** YES (construction) in other planes / data
- **Method & exact parameters:** planes.py builds 22 planes: PG(2,n) for n = 9, 16, 25, 27, 32, 64, 81, 243 and 14 non-Desarguesian planes: HALL9/16/25 (regulus switched), DHALL9/16/25 (duals), HUGHES9 (regular nearfield of order 9), SF16/SFB16 (presemifields 2-dimensional over GF(4); isomorphism not tested), KNUTH32 (Knuth binary semifield), GTF27/64/81/243 (generalized twisted fields x∘y = xy − c x^a y^b, (a,b) = (3,9) in char 3, (4,16) for 64). Checks: exact axioms for N <= 7000, spread check for 81 and 243; 3000 random Desargues configurations (300 affine for 81, 243); sampled translation lines/points (60 configurations per line). Searches: lsearch.c (plain focused LS); symsearch.py (random groups of order <= 64 from translations, semilinear maps (x,y) → (a x^s, b y^s) and shears; wsearch.c weighted LS or one-worker CP-SAT, 20–45 s); cyclic_scan.py (all semilinear cyclic groups of order 4: 225 in PG16, 45 in Hall16); singer16.py (unions of Singer-subgroup cosets in PG(2,16)); twograph.py (Bruen–Fisher-style S = graph(ℓ) ∪ graph(−ℓ) ∪ {P}, ℓ additive; all 27³−1 ℓ at q = 27, monomials and a few binomials at 81, 243, 3000 random ℓ in GTF81); sat_cap.py (plain SAT, totalizer at-most-4, CaDiCaL 1.5.3, calibrated on PG16). check_witness.py independently re-checks all 21 witnesses.
- **Outcome:** Solid (review: all 22 planes satisfy the axioms, 14/14 non-Desarguesian by an exhaustive ternary-ring test, 21/21 witnesses valid, GTF27 and GTF243 rebuilt independently): c(GTF27) = c(GTF243) = 4 (54 and 486 points; lower bound from moments), via the two-additive-graphs construction; not found in the sources read (literature search not done beyond them). The order-9 values (c = 4 for all four planes) were known (quantavane) and only recomputed. Order 16: PG16 has cap-4 sets (each of the 7 cosets of the order-39 Singer subgroup; all 225 semilinear groups); Hall16, DHALL16, SF16, SFB16 only cap 5 found, so c ∈ {4,5}; all 45 Hall16 semilinear-group orbit models INFEASIBLE at cap 4 (CP-SAT, then DRAT-certified 45/45 in review.md §3; excludes only sets invariant under those groups); Hall16 has no collineation of order 13. Order 25: Hall(25), DHALL25 <= 5 (64 / 62 points), so c(Hall(25)) ∈ {4,5} (wave 15 item 4). Order 32: KNUTH32 <= 5. Order 64: GTF64 <= 6 (cap 5 not found in 1300 s; not evidence), PG64 <= 5. GTF81: not determined; the two-graph ansatz fails for r = 4 (monomial ℓ and their multiples). Plain SAT found nothing on PG16 cap 4 in about 930 s, so no plain run on Hall16; no plane has a proof of c >= 5. Review corrections applied: GTF27/GTF64 translation lines/points are 1 / 1 (the sampled test gave false-positive 2 / 2); the Singer "exactly" and "GTF matches PG exactly in char 3" overclaims restricted (to "each coset is cap 4" and to r = 3, 5).
- **Why it stopped:** done: no non-Desarguesian plane shows growth of c (at most +1 at a single order, from a missing symmetry group); recommendation not to pursue non-Desarguesian planes as a route to NO.
- **Untried variants:** decide cap 4 in Hall(16) by cube-and-conquer with isomorph rejection under Aut(Hall(16)) and DRAT per cube; prove the GTF statement (dim ker(R_m − ℓ) + dim ker(R_m + ℓ) <= 1 for all m ≠ 0) for all odd r, which would give an infinite non-Desarguesian family with c = 4; read Bruen–Fisher Thm 12 for even r and transfer to GTF81; cap 5 in GTF64 with longer runs; SF16 vs SFB16 isomorphism; a literature search for c of non-Desarguesian planes.

### W26-ergodic-bands — Skew-product band sets and k-graph sets (1-D window reduction)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.1; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction)
- **Method & exact parameters:** S = {(x, φ(x)+t) : 0 ≤ t < w} ∪ {(0:1:0)}, φ: Z/p → Z/p arbitrary; cap C ⇔ for every slope m the shears φ(x) − mx put 1..C points in every cyclic window of length w. Variant: k graphs (k = 2, 3), w = 1. Simulated annealing (C code), 3–6 M moves per run, cost = total line violations; p = 7..53; independent full line check of solutions.
- **Outcome:** Bands: cap 5 at p = 7 (w = 3); nothing at cap 5 for 13 ≤ p ≤ 31; cap 8 at p = 31 (w = 3, 4; 94 and 125 points; screen re-ran the checker); C = 6 at p = 53 left with cost 207. k-graphs: cap 5 at p = 7, 11 (k = 2, 3), 13 (k = 3 only); none for 17..31. Repo has c(31) ≤ 5, so about 3 caps lost. Screen: KILLED. Heuristic: only p^p choices of φ against p² window constraints, so the first moment forces w ≳ log p. Rigorous for quadratic / bounded-degree φ: Weil gives runs of non-values of length ≈ ½·log₂ p, hence empty windows.
- **Why it stopped:** refuted as a family (first-moment / Weil).
- **Untried variants:** none worth running; any φ with structure falls under Weil, unstructured φ under the first-moment barrier.

### W26-topo-homology — Homology / Fadell–Husseini index gap between cap-C sets and non-blocking sets
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.3; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (existence criterion)
- **Method & exact parameters:** Δ_C = simplicial complex of sets with cap ≤ C; N = complex of non-blocking sets. Criterion: ℓ(Δ_C) (lowest nonzero reduced homology degree) > hdim(Δ_C ∩ N) ⇒ a blocking set with cap ≤ C exists. Exact F_2 homology at (q, C) = (3, 2), (3, 3), (4, 2), (4, 3), (5, 2), each ≤ 10 s. Equivariant variant with a free Z_r ⊂ Singer action, not computed.
- **Outcome:** Degree version REFUTED: it fails in both YES cases (q = 3, C = 3: ℓ = 5 = hdim; q = 4, C = 3: ℓ = 6, hdim = 8). Equivariant version killed by the screen: (i) by Bruen every face with ≤ q+√q points is non-blocking, so Δ_C ∩ N contains the ≈ (q+√q)-skeleton and the index would have to come from top-dimensional classes (solid); (ii) freeness needs a prime r | q²+q+1 with r > (C−1)(q+1)+1, fails at q = 16, and non-Desarguesian planes have no Singer group; (iii) only finite-q certificates. By-product: c(PG(2,3)) = 3 (468 blocking sets with cap ≤ 3), so c(PG(2,3^r)) = 4 holds for r ≥ 2 only.
- **Why it stopped:** refuted (degree version); structural obstructions (equivariant version).
- **Untried variants:** Z_13 index at q = 3 and Z_31 index at q = 5 (curiosity only, cannot reach all q).

### W26-topo-singerint — Singer discrete-log intervals α⁻¹·[0, L) (topology lens)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.3; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction)
- **Method & exact parameters:** Z_N model, lines D + t. For every unit α of Z_N: S = α⁻¹·[0, L) with L = largest gap of αD; cap = max number of points of αD in a window of length L. All α, all primes 5 ≤ q ≤ 127; best sets checked by direct line loads at q = 13, 31, 59, 71, 101, 127; random (q+1)-subsets of Z_N with the same number of trials as baseline.
- **Outcome:** Best cap 4 (q = 5), 5 (7, 11, 13), 6 (17–29), 7 (31–59), 8 (61–109; 71 gives 7), 9 (113, 127): ≈ 1.85·ln q. Random baseline gives 7 at q = 127, so Singer intervals are worse than random. Screen re-checked q = 5, 7, 13, 31 independently. KILLED: log growth. Same family as W26-meta-progressions and the e = n case of W26-construct-segments (separate runs).
- **Why it stopped:** refuted (log growth, first-moment barrier for polynomial-size families).
- **Untried variants:** none (rank-2 progressions fall under the same barrier, see W26-meta-progressions).

### W26-arith-frobcoset — Frobenius coset / exceptional-cover recipes; μ4–K_r lottery test
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.4; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction) / barrier
- **Method & exact parameters:** Lemma L1: a fixed recipe of cap ≤ C over infinitely many p needs a coset σG_g ⊂ G_a ≠ G_g of the incidence cover whose elements all fix 1..C points; claimed G_a = G_g for unions of plane curves (∏S_{d_i} self-normalising). Test mu4.py: μ4–K_r family, generic lines, cap 9, all r, the 48 primes p ≡ 1 mod 4 in 101..677, loads via discrete logs; compared with an independent-phase model Σ_r exp(−n·P(bad)), n = (p−1)/4.
- **Outcome:** 1840 good r observed vs 1888 predicted; for p ≥ 400, 572 vs 471; per prime both ways (397: 6 vs 34; 461: 78 vs 36; 677: 14 vs 9.2); per-s failure rate 0.016–0.036, stable, so the family dies like e^{−≈0.006p}. Screen: KILLED. L1 is false as stated (∏S_{d_i} is not self-normalising with two components of equal degree); the conclusion holds only via AGY (row 33) and A01; the remaining object (joint Katz equidistribution of J(χ^r, χ̄)) is already listed open in row 33 and concerns only K_r/μ_m.
- **Why it stopped:** covered by A01 + AGY (row 33).
- **Untried variants:** correct the normaliser argument for the equal-degree wreath case (bookkeeping only).

### W26-alg-mixedtorus — Mixed torus F_{p²}^* ⊂ PGL(3,p): invariant cap-C sets
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.5; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction)
- **Method & exact parameters:** Subgroups μ_d, d | p²−1, gcd(d, p−1) ≤ K, acting by spiral similarities. CP-SAT, 1 core, loads re-verified. All orbits of size d ≥ p/4, K = 6, 7, at p = 41, 53, 61, 73, 83, 101; p = 61 up to K = 10; small groups d = 12, 24.
- **Outcome:** INFEASIBLE everywhere with d ≥ p/4 (< 0.1 s each; solver verdicts, no certificates). Small groups: cap 6 at p = 41 (124 points) and p = 53 (151 points), no better than known. Screen: dead family (few-orbit row). No structural infeasibility lemma proved.
- **Why it stopped:** dead family.
- **Untried variants:** a pencil lemma explaining the infeasibility (analogue of K1 for K_r); certify the INFEASIBLE verdicts.

### W26-construct-redei — Rédei-transversal decompositions (pencil-exceptional pieces)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.7; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction) / barrier
- **Method & exact parameters:** S = ∪A_i, each A_i the graph of f_i, exactly a transversal of the pencils at its undetermined directions Π_i, all loads ≤ B; needs N_B(p) = max #undetermined directions with loads ≤ B to be ≥ εp. CP-SAT, 1 worker, 60 s per case, p = 11..29, B = 2, 3, 4. Screen: simulated annealing, 3 restarts × 20k swaps, p = 11..37, B = 4 (and B = 5, 6, 8 at p = 31).
- **Outcome:** N_3 = 1, N_4 = 2 at p = 11; N_3 = N_4 = 2 at p = 13 (OPTIMAL); p = 17: N = 3 found (timeout); p = 19, 23: N = 1 (B = 3), 2 (B = 4), timeouts; p = 29 UNKNOWN; B = 2 INFEASIBLE at 11..23. Annealing: N = 2 at 11, 13, 17; N = 1 at 19..37; N = 1 at p = 31 even for B = 5, 6, 8. Screen: KILLED. The reduction is only "⇒"; B = 2 is Segre (N_2 = 1); no example with N_B ≥ εp; the lemma N_B = O(log p) would only block this self-made mechanism.
- **Why it stopped:** refuted as a construction; barrier lemma judged low value.
- **Untried variants:** a direction–load tradeoff for orthomorphisms with bounded fibres (literature not checked beyond Lovász–Schrijver, Gács, Evans–Greene–Niederreiter); low priority.

### W26-construct-segments — Singer segments × cosets (Bohr sets in the Singer group)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.7; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (construction)
- **Method & exact parameters:** S = θ⁻¹(eZ_n + [0, L)), e | n = p²+p+1, θ a unit; loads = window counts of θD mod e. Exhaustive over θ and every divisor e ≥ p/8, L = max gap. Segments (e = n) at p = 7..199; segment × coset at p = 67..191. Screen re-checked p = 7, 13, 17 with independent F_{p³} code.
- **Outcome:** Segments, minimum cap: 5, 5, 6, 7, 7, 8, 8, 8, 9 at p = 7, 13, 17, 31, 41, 61, 101, 151, 199 (median 13 at 151, 199; L/p from 2.3 to 4.0). Cosets: cap 6 at 67, 79 (e = 21, L = 1, known singer:d sets); 8 at 101; 9 at 163, 191. Screen: KILLED, dominated by known singer:d witnesses (cap 5 at 41, 7 at 163, 191); lottery behaviour.
- **Why it stopped:** dominated by known witnesses; first-moment barrier.
- **Untried variants:** none.

### W26-meta-progressions — Additive-complement reformulation in Z_N; Singer progressions λ⁻¹[0, L)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.8; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** reduction / YES (construction)
- **Method & exact parameters:** Reformulation: c(PG(2,q)) ≤ C ⇔ the Singer difference set D has an additive complement S with r_{S−D}(x) ∈ [1, C] for all x. Test: all λ mod {±p^i}, S = λ⁻¹[0, L), L = largest gap; p = 5..197; direct geometric check at p = 11 (31 points, cap 5) and p = 13 (34 points, cap 5); random (q+1)-subsets with the same number of trials. Screen re-checked p = 13 with another Singer generator.
- **Outcome:** Minimum cap 4, 5, 5, 5 at 5, 7, 11, 13; 6 at 17–29; 7 at 31–59; 8 at 61–101 (7 at 71); 9 at 127; 8 at 151; 9 at 197. Random: 29 → 5, 53 → 6, 97 → 7, 151 → 8, 197 → 8. No literature theorem on bounded-multiplicity complements of a perfect difference set found (Chen's finite Erdős–Turán has both summands free). Screen: KILLED; polynomial-size families (q^{O(1)} members) fall under the first-moment barrier (wave-15 row); the cap-5 set at p = 13 adds nothing (c(13) = 5 already settled).
- **Why it stopped:** first-moment barrier for polynomial-size families.
- **Untried variants:** rank-2 generalised progressions (same barrier predicted); progression as seed for SAT repair (covered by repair rows).

### W26-meta-spencer — Biased Spencer / constructive rounding (discrepancy reformulation)
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.8; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** YES (method) / barrier
- **Method & exact parameters:** Seek x ∈ {0,1}^P with |(Ax)_L − t| ≤ K√t on every line (t > (K+1)² gives a constant cap). Hand first-moment argument on a random d-regular bipartite graph with n + n vertices, d = √n: a cap-C set has ≤ Cn/d points, P(all counts in [1, C]) ≤ exp(−n·e^{−O(C)}), union bound gives cap ≳ log d w.h.p. Not run: Lovett–Meka walk on PG(2,p) vs random bipartite at p = 53..197.
- **Outcome:** Heuristic: a "parametric" biased Spencer (only n, degrees, sizes) is false. Screen: KILLED; this is the known tightness of the log factor (Spencer, Banaszczyk, Lovett–Meka partial colouring); the stated consequence "must use λ = 1 non-spectrally" is muddled since λ = 1 is AAᵀ = qI+J; the proposed experiment cannot separate PG(2,p) from random.
- **Why it stopped:** known log-factor tightness; same Θ(log q) wall as random/nibble/LLL.
- **Untried variants:** none useful (see W12-flat).

### W28-p5-torusK — Theorem K beyond K_r: diagonal groups H_{s,t}, conic stabilisers, and the exact Singer gap
- **Wave / dir:** wave 28 (program P5), 2026-12-12_wave28_p5_torusK
- **Direction:** NO (family-only lower bounds) + data
- **Method & exact parameters:** (1) Subgroups of T in Goursat form {(g^{ea}, g^{ja+(n/f)b})}; Lemma P bounds the three homology parts by C, so torus:m/toruscyc:m need m ≤ C (bounded order, no orbit-count barrier possible). The original power-map form H(e,f,r) is false as stated (counterexample at p = 17); it holds up to a coordinate permutation numerically only (n = 16, 36, 48, 72), no proof. (2) Theorem K* for H_{s,t} = {diag(a^s,a^t,1)}, gcd(s,t) = 1: sides (K*0), orbit count k ≤ C from |S| ≤ C(p+1) (K*1), 1-D reduction with c = y^s x^{−t}, γ = β^{t−s}α^{−t} (K*2), monodromy S_t via indecomposability of Z^t + Z^{t−s} and Goursat (K*3), W25 sieve (K*4). Corollary K*e for index-e subgroups by saturation (side condition C < (p−1)/(et)). (3) Conic stabilisers (cs:m/cn:m = cyclic parts of csd:m/cnd:m): split = K_2-type (K*e, cap ≥ min(m/2, κ_2(p)/e)); non-split ⊂ mixed torus ⇒ m ≤ 2C by W15 Theorem T. (4) Singer: C_3 identified with cyclotomic numbers of order m of F_{p³}; Proposition S (Bonferroni) conditional on J-point correlation bounds; moment LP for how many moments suffice. Computations: kstar_check.py (9.93·10⁶ reduction tests; N(w) vs S_t, t ≤ 7, p ≤ 4001), width.py, hst1d_search.c census of H_{2,5} (p = 151..541, 8 primes), H_{2,7} (71..421, 4), H_{3,7} (43..463, 7) at C = 7, 8; singer_corr.py on 24 (p,m), p ≤ 373; cyclo_check.py at (67,31), (79,43); moment_lp.py for C = 4..12.
- **Outcome:** Proved: K* (sketch level; reviewed in this wave's adversarial review: no gap found in K*0–K*4 at sketch level): cap ≥ min((p−1)/t, κ_t(p)), κ_t ~ ln p/(2 ln(3·2^t)), so the W9 "both gcds > 1" diagonal groups are dead at bounded width. Known in substance: K*0 + K*1 + AGY Thm 3.1 give K* for bounded t (ineffective); the content not found in the repo is the explicit κ_t, uniformity for t = o(log p), and coverage of the non-K_r groups. K*e: cap ≥ κ_t(p)/e when C < (p−1)/(et). cn:m needs m ≤ 2C. Mixed torus |H| ≤ C² (W15 Theorem T) settles the W26-alg-mixedtorus cases with d > C² only; the W26 runs with p/4 ≤ d ≤ C² remain uncertified solver verdicts. C_3 = cyclotomic numbers (checked, 0 mismatches; independently re-checked in review). Conditional: Singer subgroups of order ≍ p excluded at cap C if J_j holds for j ≤ J0(C). Numerical (grid scan, not a certificate): exact Poisson moments up to j0 = 4 (C ≤ 7), 6 (C ≤ 11) suffice; the C = 11, j0 = 6 entry has relative margin only ≈ 3·10⁻⁵ and needs an exact certificate. Singer J = 3, 4 fluctuations equal random-phase size (std/√mean 0.92–0.99), with max deviations up to 2× random-phase. Data (sets not found in the repo): non-K_r families have cap-8 sets only at 43, 71, 127, 151, 181 (e.g. p = 127, 380 points, 3 orbits of H_{3,7}); none at 211..541; no cap 7. The 1-D census is not exhaustive at p = 43 (H_{3,7}: the x = 0 side orbit has 6 ≤ C points; p = 43 is outside the K* regime C < (p−1)/t); independent orbit-level recount including side orbits: still no cap 7 at 43; cap 8 has 7,624 additional solutions containing a 6-point side orbit. Effective constants useless (κ_t ≥ 9 only from p ≈ 3·10^19, 1.8·10^24, 10^34, 10^44 for t = 2, 3, 5, 7). ROUTE TO PROOF: no (family-only).
- **Why it stopped:** finished. Remaining gap: equidistribution of joint Gauss/Jacobi phases (cyclotomic numbers of order m ≍ p in F_{p³}, beyond the Weil range m ≲ p^{3/4}); the same obstruction applies to split-torus groups of width ≫ log p.
- **Untried variants:** a proof (or refutation) that every H ≤ T is H(e,f,r) up to a coordinate permutation. Rigorous LP certificates (exact rational) for the j0 table, first for C = 11, j0 = 6. A literature search for cyclotomic numbers of large order m | p²+p+1 in F_{p³}, or sum-product bounds for subgroups containing F_p^*. J = 3 statistics for p up to 2000 and for high-width split-torus profiles (Jacobi-sum phases J(χ^{−t}, χ^s) with t ~ √p). The census of H_{s,t} with t = 8..11 and cap 8 at p ≤ 1000, including side orbits whenever some side orbit has ≤ C points. Non-cyclic part of the §5 classification (Jordan's theorem step, unverified). Singer subgroups with λ → 0.

### W30-yes-recursive — Constructions with p-growing description (ternary/binary linear sets, θ-powers, √p-degree monomials, digit-swap graphs, conic-polar Schreier sets) at fixed cap
- **Wave / dir:** wave 30, 2026-12-12_wave30_yes_recursive
- **Direction:** YES (constructions) + family barrier
- **Method & exact parameters:**
  - Families: tern / terntheta r = round(log_3 6p); digit 2, 2^r ≈ 3p; mono k = ⌊√p⌋, 3 curves; dgraph 3 digit-swap graphs (b = ⌈√p⌉); polar k = 3, 4 (S_T = poles of the secants {x, gx}, g ∈ T ⊂ PGL(2,p) \ involutions).
  - Measure: truncate to cap K, then random capped fill (`repair.c` FILL mode); uncovered fraction f_K(p), K = 6, 8, p = 113, 211, 331, 503, 701, 997, 3 fill seeds; baseline = random capped fill.
  - Also: greedy+tabu repair to the smallest K (p = 113, 211; repair-dominated); pure loads of ternary sets against Bernoulli sets of the same size (p = 113, 331, 997); exact GF(q) checks of the polar family and of the ternary family at q = 7..83, including 9, 25, 27, 81.
- **Outcome:**
  - SOLID-std (Theorem PS, polar Schreier; new object, counting is the W13-kestenband Lemma W / AGY Thm 3.1 Weil template with the same ½ log₂ q − log₂ log₂ q threshold; cf. TRIED_LOG untried items "PGL(2,p) on a conic", which concern invariant sets): cap(S_T) ≤ 2|T|. S_T blocks ⟺ every involution ι has some g ∈ T with g^{-1}ι non-elliptic. Δ_g = disc(g^{-1}ι) is a nondegenerate conic ⟺ g is not an involution (det Hess = −32 tr(g)² det(g)²). Lemma R2: Δ_h ∝ Δ_g ⟺ h ∈ {g, g⁻¹}, with a square factor; k' = number of classes {g, g⁻¹} in T (identity excluded). E(T) = q²/2^{k'} + O(k' q^{3/2}). Hence cap ≥ (½ − o(1)) log₂ q for every blocking S_T, for every odd q (field-agnostic). Single input taken as standard: the 2-D character-sum bound for products of distinct conics.
  - DATA: f_K(p) increases over 113 ≤ p ≤ 997 for every family (log-log slopes +0.36..+0.62; local slopes decreasing; f ≤ 1, so saturation is expected) except polar (flat at 2^{-K/2}: 0.125, 0.0625). A bounded-cap family needs ≤ −2. tern, terntheta, mono and dgraph match the random fill within noise after truncation. The repo's upper-bound records fit K ≈ 1.26 + 1.09 ln p.
  - DATA: the ternary set is an F_3-linear set at q = 9, 27, 81 and blocks there (loads {1,4,10} / {1,4,13}; rank-(m+1) F_3-linear sets block every line, random ones have cap 10–13, the cap-4 sets of PG(2,3^r) are special ones). At q = 11, 25, 29, 31, 83 it leaves 12–18% of lines uncovered. At primes 113–997 it covers 1.6–3.5× better than random at equal size, but with cap 19–40, and the gain shrinks with p.
  - SOLID: fibred/product sets (multiplicative-subgroup grids, {x ∈ A, y − λx ∈ B}) have cap ≥ max(|A|,|B|) ≥ √|S|; a single-pencil fibration has cap ≥ max fibre ≥ |S|/(p+1).
  - Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** each of the six families tested is either erased by cap truncation (random-like) or definable with Weil-fixed statistics (Theorem PS). None uses primality.
- **Untried variants:** Schreier sets for non-Möbius permutations π of P¹ (load = number of agreements of π with the involutions; this is the general problem in a different language); the polar family combined with SAT completion at p ≥ 200 (polar:3 seeds cap 6 with 1/8 of lines missing); the anti-concentration behind the ternary coverage gain, made quantitative (inverse Littlewood–Offord over the 3-dimensional space of hyperplane coefficient vectors).

### W31-elliptic-pencil — Coset unions on a pencil of cubics (Hesse) and projected genus-1 curves
- **Wave / dir:** wave 31, `2026-12-12_wave31_elliptic_pencil/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** YES (construction) + family dichotomy
- **Method & exact parameters:**
  - Hesse pencil x³+y³+z³ = 3t·xyz (p = 31, 37, 41, 43, 61, 97); random pencils at q = 9, 27. Group law
    via third-point formula.
  - Family: S = base points ∪ unions of cosets of cyclic H_t ≤ E_t(F_p), with |H_t| ≤ m, m ∈ {1 (control),
    3, 6}.
  - CP-SAT 1 worker (q ≤ 31) and min-conflicts LS (15–30 s per K) for the minimum cap.
  - Random-coset dispersion model (p = 27, 31, 61).
  - 2-torsion locus check.
  - Projected space quartics Q₁∩Q₂ ⊂ P³ (p = 31, 47, k ≤ 6). About 45 CPU-min.
- **Outcome:**
  - SOLID: partition lemma; coset load rule with multiplicity (closed coset ⇒ loads {0,1,3}, else {0,1,2}; in distinct points a closed coset also gives 2 on tangent lines, e.g. 180 cases at p = 31); for p ≡ 1 mod 3,
    order-3 cosets are H₉ orbits (a uniform choice is only ⟨g⟩-invariant, order 3, so not a reduction to the hesse sweeps); Prop. 4, ⋃_t E_t[2] \ {O} = line x = y minus its points on singular members (σ = swap acts as −1; quintic factors as
    z(x−y)((x+y)³+z³)). Lemma checks at q = 9, 27, 31, 37, 41: 0 violations.
  - DATA (same LS; NOT_FOUND is not evidence):
    - unrestricted / |H| ≤ 3 / |H| ≤ 6 minimum caps: 31: 6/6/6; 43: 7/8/9; 61: 7/9/9; 97: 8/10/–;
      q = 9: 4/5; q = 27: 6/7 (m = 1 in mode `free`, cosets in `off`; H_t one random draw; one seed; gap
      reproduced in review with mode switch and extra seeds);
    - CP-SAT INFEASIBLE for q = 9, m = 3, K = 4, for one random pencil (seed 1) and one fixed H_t per member
      only.
  - Random cosets: var/mean 0.92–0.93 (0.84 at q = 27, 31) and P0 ≈ e^{−mean}, as for random points.
  - Related: W3-elliptic, W26-arith-frobcoset, W22A-curvefam, W1-B05.
  - Projected quartics: per-curve miss 0.26–0.45; unions track 0.375^k.
- **Why it stopped:** dichotomy (heuristic framing, not exhaustive). Coherent-in-t choices are bounded-degree curves (AGY, heuristic sketch). Incoherent choices
  are Poisson (heuristic: monodromy independence across members). The group law only clumps inside a
  member. Solutions use about p members with 1–2 cosets each. No bounded-cap mechanism, and it does not
  beat the ~log p trend.
- **Untried variants:**
  - an exact solver for m = 3 at p = 43, 61 (to make the +1/+2 gap solid);
  - non-cyclic H_t, and A_t chosen as differences of two members' torsion;
  - the rigorous independence lemma (Weil on the fibre-product over pairs of members) to turn the Poisson
    heuristic into a theorem for coset families of bounded index;
  - the Hesse pencil at p ≡ 2 mod 3 in the SAT/LS sweep.

### W32-program-search — Uniform formula (program) search across primes (YES side)
- **Wave / dir:** wave 32, `2026-12-12_wave32_program_search/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/engine.py, search.py, randbase.py, validate.py, analyze.py; data/)
- **Direction:** YES (construction) by search; barrier for bounded grammars
- **Method & exact parameters:**
  - Grammar: S_F(q) = A ∪ I, A a union of ≤ 4 clauses, each a sparse ring atom (`int`: rep(P) ∈ [lo, lo+K), lo ∈ {0, ⌊q/2⌋, ⌊q/3⌋, ⌊q/4⌋}, K ≤ 7; `geo`: discrete-log interval; `sq`: P ∈ {i² : i < K}) AND 0–4 filters (`res`: power residue mod m ∈ {2,3,4,6}; `frac`: rep(P) < (a/b)q; `cmp`: rep(P) < rep(Q)); polynomials of degree ≤ 3, coefficients in [−2, 2]; points at infinity rep(t) < k, optional (0:1:0).
  - Score: greedy-repaired cap; fitness = sum at p = 31, 53, 79, 101. GA: population 60, 120 generations, elitism 1/4, 3 seeds; 16,379 distinct formulas. Held-out validation at p = 127..499 and q = 9, 27 (review: also q = 81, 243).
  - Baselines: i.i.d. random sets (K = 2..4, 3–5 seeds) with the same repair; greedy from empty; known witnesses.
  - About 17 CPU-minutes, one core, nice 19.
- **Outcome:**
  - Best screen fitness 33 against 34 for random; order atoms gave the same fitness as order-free formulas.
  - Held-out repaired caps 10, 11, 13 at p = 127, 211, 499: equal to random plus the same repair (10–12), well above the known 7–8. Nine verified blocking witnesses (cap 10/11/13, independently re-checked), no records.
  - Pure top formulas #0 and #4 miss a stable 4–7 % of lines up to p = 499 ("= AGY δ" is a heuristic reading); #6 goes 0.018 → 0.047, matching the independence product ≈ 0.33³.
  - Formula #6 (three curves y²(1+2x) = 1 − c, c ∈ {g², g³, g⁴}, plus two points at infinity) is a pure blocking set with caps 5, 7, 7, 7 at q = 9, 27, 81, 243 (0 missed lines; r ≤ 5) and misses 2–6 % at every prime 29..499: a characteristic-3 effect (the single-curve skew sets are disjoint, not independent), consistent with AGY (char > p0) and Bruen–Fisher-type char-3 families; not a prime-using NO step. Data for the W1-A01-defin untried variant: a uniformly definable cap-7 family in char 3 is observed for r = 2..5, not proved for all r.
  - SOLID modulo W1-A01-defin: Lemma D (order-free bounded formulas are ring-definable with parameters, so AGY applies for char > p0) and Prop. O (with order filters: every clause lies in its sparse atom set, so S ⊂ T definable of bounded complexity and bounded cap; containment argument from the review, replacing a heuristic Weil/Erdős–Turán sketch). Corollary of AGY / the wave-25 bounded-union-of-curves row.
  - Scope: covers grammars whose clauses lie in a bounded union of bounded-degree curves; settles open item 22 only for clauses with a sparse ring atom. Band / Bohr order-sparse atoms are not covered.
  - Novelty: none for the method (formula search is prior art, e.g. FunSearch, Romera-Paredes et al., Nature 2024). ROUTE TO PROOF: no.
- **Why it stopped:** finished; no formula beats the log p trend, and grammars whose clauses lie on boundedly many bounded-degree curves are covered by AGY (containment).
- **Untried variants:**
  - Grammars whose size grows with p (degree or K ≈ log p): the W30-yes-recursive regime.
  - Order-sparse atoms (bands |rep(y) − rep(f(x))| < K, Bohr sets) and mixed ring+order clauses with no sparse ring atom (open item 22).
  - Formula sets as seeds for lsinv instead of greedy repair.
  - Whether formula #6 blocks with bounded cap at all q = 3^r (observed r = 2..5).

### W33-type1n-primepowers — Characteristic picture: type (1,n) sets, two-graph constructions, c bounded per characteristic; char-2 cap-5 deepening
- **Wave / dir:** wave 33 (with deepening), `2026-12-12_wave33_type1n_primepowers/` (memo.md, review.md, deepen.md, review_deepen.md; adversarially reviewed twice, required edits R1–R9 and D1–D3 applied; scripts/, deepen_scripts/, deepen_certs/, constructions_output.txt, sat_output.txt, deepen_e3ext_q32.txt)
- **Direction:** YES in fixed characteristic (constructions) / NO-lens (inverse step "cap C ⇒ char ≤ F(C)", smallest case p = 2)
- **Method & exact parameters:**
  - Explicit constructions with proofs: (A) S_A = {(x,x^Q)} ∪ {(x,νx^Q)} ∪ {(0:1:0)}, Q = p^e, e | r, e < r, Q ≥ 3, ν ∉ (F_q^*)^{Q−1}; (B) q = 2^r: three graphs c_i x² with c1+c2+c3 = 0, plus (0:1:0). Verified by a load counter at q = 9..729 (A) and q = 4..512 (B); review rebuilt both with independent GF code.
  - Type (1,n) discriminant D = m²((m−3)(m+1)t² + 2(m+1)t + 1); enumeration for p ≤ 47, r ≤ 14 (review: p ≤ 101, r ≤ 20).
  - Char-2 additive two-graph lemma (|D_f ∩ D_g| ≤ cap, plus De Beule–Van de Voorde); direction sets at q = 32 (200k samples; review: all 2^25 F_2-linear maps).
  - CaDiCaL SAT for the two-graph ("Boros") shape at p = 7, 11, 13, 17 and for cap-≤5 subsets of S_B at q = 8, 16, 32 (review: q = 8 exhaustive over 2^23 subsets).
  - Deepening: independent re-check of the W25 witnesses PG16_c4, PG32_c5, PG64_c5, PG64_c6 with own GF(2^r) code; parity lemma for q ≡ 0 (mod 4); structure of PG32_c5 (stabiliser search over semilinear maps, normalisation); CaDiCaL on the Frobenius-invariant span(1,x)-fibre shape at q = 32, 64, 128; DRAT/LRAT certificates (drat-trim, lrat-check) for "no cap ≤ 5 subset of S_B" at q = 16, 32, 64 and "no cap ≤ 4" at q = 16; E3 extension at q = 32 (f additive, g arbitrary; 231 orbits, 200 with weights ≤ 2). About 25 + 55 CPU-min, one core, nice 19.
- **Outcome:**
  - SOLID: S_A is blocking of size 2q with loads {1,2,3,Q,Q+1}, so c(PG(2,p^r)) ≤ p+1 (p odd, r ≥ 2) and c(PG(2,4^s)) ≤ 5. For p = 3 the mechanism (witnesses PG27_c4, PG243_c4) was already in W25-nondesarguesian §3; for p ≥ 5 and Q = 4 no proof or witness was found in the repo or the literature read. At q = 81 (Q = 3, ν a non-square) it explains why W25's ±ℓ ansatz failed at r = 4 (−1 is a square in F_81).
  - SOLID: S_B is blocking of size 3q−1 with loads {1,2,3,4,6}, so c(PG(2,2^r)) ≤ 6 for all r ≥ 2: a proof and witnesses for the Illés–Szőnyi–Wettl value, previously only reported. W1-B02's "14" was its PBD bound 2·6+2 resting on ISW, never a bound c ≤ 14.
  - c*(3) = 4, 4 ≤ c*(2) ≤ 6, 4 ≤ c*(p) ≤ p+1. These characteristic-level bounds are probably classical (Boros 1988, Bruen–Fisher 1974, Illés–Szőnyi–Wettl 1991; none read); AGY arXiv:2510.15332 states them as k ≤ p+2, 5, 6/7 in the "fewer than k points" convention, i.e. caps p+1, 4, 5, 6 here. Not claimed as new.
  - SOLID: no type (1,4) set in PG(2,3^r) for r ≥ 3 (a(a+1) = 2·3^{r−1}), no type (1,3) set for q ≥ 8; type (1,p^e+1) only at Baer and unital sizes for p ≤ 101, r ≤ 20. So fixed-characteristic caps need intermediate loads (the p = 3 cap-4 sets use some load in {2,3}).
  - SOLID (known, W12 Prop. L): linear blocking sets have a load ≥ p+1; additive two-graph sets too (step from p to p+1 added in review).
  - SOLID (exhaustive computation, review): at q = 32 the minimum |D_f| with all weights ≤ 2 is exactly 19 (2,152,640 maps; 17 only with max weight 3 or 4), so no additive two-graph set at q = 32 has cap 5. Scope: f, g F_2-linear, graphs meeting only at the origin, rest on ℓ∞; affine shifts and larger graph intersections not covered.
  - DATA: the two-graph shape at primes is SAT at (7,4), (11,5), (13,5) (29 points, attaining c(PG(2,13)) = 5; Q13 pipeline, human-review audit items pending) and (13,6); timeouts at (11,4), (17,5).
  - Deepening, SOLID (refutation): the char-2 target "no cap-5 blocking set in PG(2,2^r), r ≥ 3" is REFUTED: for every even r ≥ 4 by Theorem A with Q = 4, and by explicit sets at r = 3 (cap-4 sets, and a 19-point set with maximum load exactly 5, reviewer SAT), r = 4 (PG16_c4; the Baer subplane PG(2,4) is a 21-point cap-5 set) and r = 5 (PG32_c5, 61 points). "Cap C forbids a characteristic" fails at (5,2) and at (4,3).
  - Deepening, SOLID: count-level char-2 parity is implied by the moments (t_odd ≡ s² mod 4 for 4 | q; "every point on ≡ s (mod 2) odd lines" holds for every point set), so parity adds nothing beyond the moments; the cap-5 windows [21,65], [43,123], [88,238] at q = 16, 32, 64 are nonempty.
  - Deepening, SOLID (computation): PG32_c5 = {(0:1:0)} ∪ {(x, a_x + ε + δx) : x ∈ X, ε, δ ∈ F_2} in normalised coordinates, X three Frobenius orbits, odd type {1,3,5}; stabiliser contains the order-4 elations y ↦ y + ε + δx and Frobenius (x,y) ↦ (x², y²).
  - Deepening, DATA: Frobenius-invariant span(1,x)-fibre shape SAT at q = 32 (also an 81-point odd-type set), UNSAT at q = 64 (62 s) and 128 (14 s), uncertified; q = 128 with extra fibres: no verdict in 600 s. c(PG(2,128)) ≤ 5 is open.
  - Deepening, SOLID (certified): S_B-subset certificates: no blocking subset of S_B with cap ≤ 5 at q = 16, 32, 64 and none with cap ≤ 4 at q = 16 (DRAT verified by drat-trim at all four; LRAT by lrat-check at q = 16, 32); q = 8 exhaustive (review). Reviewer solver verdicts extend this to every triple {c1, c2, c1+c2} at q = 16, 32. An unconstrained cap-5 certificate at q = 16 cannot exist (the instance is SAT).
  - Deepening: E3 extension at q = 32 gave no verdict (CaDiCaL ignored the per-instance interrupt).
  - Only c*(2) ≥ 5 (no cap-4 set at q = 32, 64; c(PG(2,32)), c(PG(2,64)) ∈ {4,5}) stays open: a single-prime question that does not scale with C.
  - ROUTE TO PROOF: no.
- **Why it stopped:** c is bounded in each fixed characteristic only because additive F_p-structure forces lines with ≥ p+1 points; this is invisible for cap-C sets once p > C, in PG(2,p) and PG(2,p^r) alike (the "PG(2,p²) looks like PG(2,p)" reading is heuristic and repeats W12-otherfamily (0)). The needed inverse step "cap C ⇒ char ≤ F(C)" (with F(C) ≥ C−1) is the missing step of waves 30–32; in char 2 cap 5 forbids nothing. The examples sit at |S| = 2q (A) or 3q−1 (B), near the lower end of the window for C = p+1 (for p = 3, 2q is the cap-4 window centre).
- **Untried variants:**
  - Exhaustive minimum of |D_f| (weights ≤ 2) at q = 128 via the minimum-size linear set classifications (arXiv:2005.10931, 2201.02003) (later: q = 32 done exhaustively in review).
  - Unconstrained cap 4 at q = 32 and 64 (cube-and-conquer with DRAT): the only remaining char-2 question c*(2) ≥ 5.
  - Cap 5 at q = 128 by orbit local search with the elation group E only (no Frobenius).
  - E3 extension rerun with an outer per-instance timeout; q = 128 has about 4·10^7 orbits.
  - Classification of odd-type (1,3,5) sets of size 2q−3 in PG(2,2^r); three-graph mixes of x² and x⁴ type.
  - Is c*(5) ≤ 5 (cap-5 family in PG(2,5^r) via F_5-linear sets plus deletions)?
  - Two-graph shape at p = 11 (C = 4) and p = 17..23 (C = 5) with longer runs and DRAT.
  - Read Boros 1988 and Illés–Szőnyi–Wettl 1991 (odd-r construction) to compare the constructions.

### W34-c4_structured_f_sat_absorber — Hybrid two-graph: fixed structured f, absorber g by SAT / local search
- **Wave / dir:** wave 34, `2026-12-12_wave34_c4_structured_f_sat_absorber/` (memo.md, review.md; adversarially reviewed, required edits R1–R10 applied; scripts/fixedf.py, sat_shape.py, ls_fixedf.c (compile with `cc -O2`), run_ls.py, feasibility.py, conic_count.py, analyze_g.py; data/)
- **Direction:** YES (construction) → kill + shape theorem
- **Method & exact parameters:**
  - Shape (a sub-case of the W33 two-graph shape): S = graph(f) ∪ graph(g) ∪ I, g one point per column or ⊥, I ⊆ ℓ∞; f ∈ {x², x³, x^{-1}, x^r (r | p−1, r ≤ 6), D_3, D_5}; controls: random f of the same cap (min-conflicts; "rand5" = rand4 at p = 17, 23) and unrestricted search.
  - SAT (CaDiCaL 1.9.5, 10 s): every p = 17 instance timed out, including unrestricted; 1-h SAT per instance not affordable.
  - Local search (tabu/WalkSAT, 5 s, 1 seed): p = 17..47 at C = 5 and C = 6; q = 9, 27 at C = 4, 5. Every solution re-verified.
  - Counting feasibility for every f; structure tests on g (degree, νf∘affine, low-degree fit, μ_r cosets).
  - Review controls (independent LS, 30 s, 1 seed, C = 6): unrestricted with |S| ≤ 2p+7, and free two-graph.
- **Outcome:**
  - DATA (kill; search data, not SAT verdicts): at C = 6 structured f solve only at p ≤ 19; from p = 23 every f fails, the minimum number of violated lines growing by about 1 per unit of p (cube: 2 → 30 from p = 23 to 47). Unrestricted search solves through p = 43 but at |S| ≈ 2.5–3.1p, while the shape forces |S| ≤ 2p+C+1.
  - The cubic edge over random f is small-p only: 43% fewer violations at p = 23, 29, ≈ 20% at 31, 37, 8% at 41, 0% at 47; rand3 also solved at p = 19 ("20–30% advantage" and "random controls never solve" were false). At C = 5 the unrestricted baseline also fails from p = 23, so C = 5 does not discriminate.
  - Review controls: unrestricted |S| ≤ 2p+7 solves at p = 23, fails at 29 (best 8) and 31 (best 14); free two-graph best 2/8/11/17 at p = 23/29/31/37. Same level as the hybrid, so the obstruction is the size class |S| ≈ 2p (heuristic), not f.
  - q = 9: x³ gives the 13-point Baer subplane (cap 4); q = 27: additive x³ is closest to cap 4 (9 violations against 23). Characteristic-3 effect, already in W25/W33.
  - SOLID (Prop. N, field-agnostic): for every cap-2 f and odd q (graph(f) ∪ {(0:1:0)} is a conic by Segre), the C = 4 hybrid is impossible for q ≥ 47; for C = 5 it forces an approximate secant-triple packing, a near-version of the dual of Giulietti's exact-once theorem (arXiv math/0607118). Not found in the repo / literature read.
  - SOLID (Lemma M, folklore): |M_f| ≥ q(q−1)/cap + 1 (91.7 at p = 17, 547.7 at p = 41 for cap 3). That it explains the small-p edge of cubics is heuristic only (counter-evidence: pow4 vs rand3 at p = 17, slack ordering).
  - DATA: the g found have generic degree; one μ_4-invariant hyperbola-coset union at p = 17 (f = x^{-1}), a torus-invariant instance of W1/W25 `torus:m` and W31-elliptic-pencil, not persisting.
  - ROUTE TO PROOF: no.
- **Why it stopped:** with a single absorber the shape sits at |S| ≈ 2p, the lower edge of the window, where the covering of M_f is an O(p)-slack near-packing; capped unrestricted and free two-graph searches fail at the same level. No primality is used anywhere (Prop. N and Lemma M are characteristic-free).
- **Untried variants:**
  - Exact SAT/DRAT for the size-capped unrestricted instance |S| ≤ 2p+C+1 at p = 29, C = 6 (would turn the size-class heuristic into data).
  - Two absorbers g_1, g_2 with f cubic (|S| ≈ 3p, centre of the window), against free three-graph and unrestricted controls of the same size. (later: W42-twoabsorber-cubic-centre; killed by search data, fails from p = 41 at C = 6)
  - A stability version of Giulietti's theorem (would extend Prop. N to C = 5, 6; characteristic-free).

### W34-c7_singer_conic_absorber_quickkill — One-orbit Singer set + conic absorber for the missed line orbits
- **Wave / dir:** wave 34, `2026-12-12_wave34_c7_singer_conic_absorber_quickkill/` (memo.md, review.md; adversarially reviewed, required edits R1–R5 applied; scripts/census.py, zsummary.py, conic_lib.py, phi_search.py, run_phi.sh, structured.py, fourier_const.py, gfq_demo.py, dset.c (compile with `gcc -O2`); data/)
- **Direction:** YES (construction), quick kill
- **Method & exact parameters:**
  - W25b one-orbit model recomputed: all primes 701..2003, all d | p²+p+1; f = 0 cosets and f = 1 Frobenius orbits with size in [2.5p, 6p] (24,004 orbits, 11,006 with d in [p, 1.5p]); recorded K and z = number of missed line classes.
  - φ = fraction of missed lines non-external to a conic Γ (φ = 1 needed for cap K + 2): 10⁴–10⁶ random normalised dual conics plus coordinate ascent, random-line controls of the same size; instances: one orbit at p = 829 (d = 1087), 823 (903), 1543 (1651), two orbits at 829, real near-instances 811 (K = 8, z = 3) and 809 (K = 7, z = 10).
  - Frobenius-invariant conics and all their Singer translates mod H (1.57 M conics at p = 829).
  - Fourier constant c0 of u_j = χ(Q*(r_j)) at p = 31, 101, 829 (40 random conics); q = 9, 27, 81 subgeometry control.
  - About 20 min on one core. Review: independent census (different primitive cubic, trace-zero hyperplane), brute-force φ, exhaustive c0 at p ≤ 13, 4th-moment test at p = 13.
- **Outcome:**
  - SOLID: the premise is empty. No K ≤ 7 one-orbit set has z ≤ 9 missed orbits; best z = 10 at p = 809, d = 2653; in the band d in [p, 1.5p], min z = 30 / 16 / 6 at K ≤ 7 / 8 / 9. Reproduced exactly by the review.
  - DATA: φ_max = 0.515–0.581 on the instances (0.597 in the structured family, explained by Frobenius-triple clumping), equal to random-line controls; exact mean (p+1)(p+2)/(2(p²+p+1)); no rise toward 1 from 10⁴ to 10⁶ conics; P(φ = 1) ≈ 2^{−n} (heuristic).
  - SOLID: no conic is invariant under a Singer subgroup of order > 3 (Lemma 1); moments 1–3 of #non-external depend only on n and concurrent triples (Lemma 2); the 4th moment already depends on equianharmonic concurrent quadruples (review, p = 13), so a proof needs joint statistics of ≥ 4 lines.
  - CONDITIONAL (Deligne, c0 ≤ 4; sampled ≤ 3.64; exhaustive ≤ 3.02 at p ≤ 13): φ = 1 impossible for d ≥ 5p + 7 (corrected from d > 5p + 2); this covers none of the needed instances (d ≈ 1.2p or 3.3–3.7p). Bounds uniform in k ≠ 0 stop at d ≈ 2p; below that it is Conjecture J (W28-p5-torusK; W29-conjJ-lit).
  - Control: at q = 81 the Baer line orbit (d = 91 ≈ 1.12q) has φ = 1 for a conic over F_9 (any odd square q), so a proof must use that q is not a square; q = 27 is vacuous (N = 757 prime).
  - Nearest earlier ideas: W1-B01 untried "structured skeleton" variant (realised here; the skeleton is not near-blocking), W22A-curvefam, W13-kestenband, W25b.
  - ROUTE TO PROOF: no.
- **Why it stopped:** killed at two independent levels: the required instances do not exist on 701..2003, and even idealised one- or two-orbit misses need a conic event of probability about 2^{−d}. The repo's cap-9 range (p ≤ 1229) is not extended.
- **Untried variants:**
  - Higher-degree absorbers (a cubic adds 3, so K ≤ 6 would be needed; the census has no K ≤ 6 hit here); absorbers not confined to one curve (two conics: cap K + 4).
  - The census outside [2.5p, 6p], and p > 2003.
  - A rigorous c0 for degenerate positions (conic tangent to the conjugate triangle or through its vertices).

### W35-pseudorandom — Pseudorandomness / TCS lens: evasive sets, subspace designs, extractors, RS list recovery, linear hashing, Paley e.c. (parabola pencils)
- **Wave / dir:** wave 35, `2026-12-12_wave35_pseudorandom/` (memo.md, review.md; adversarially reviewed, required edits 1–9 applied; scripts/gf.py, pencil.py, exact_pencil.py, subspace_pencil.py, bf_list.py; data/)
- **Direction:** both (YES families from explicit pseudorandom objects; NO via TCS lower-bound tools)
- **Method & exact parameters:**
  - Dictionary: (1..C)-set = hitting + C-evasive = zero-error covering list recovery of RS_q[q,2] with input lists ≤ C = perfect balancing by every linear hash y − mx = hitting weak (2,C) subspace design; C-resolutions as line dispersers.
  - Parabola pencils S(A) = ∪_{a∈A}{y = x² + a} ∪ S∞: exact 1-D reduction L(β) = Σ_{a∈4A}(1 + χ(β − a)) (brute-force checked q = 9, 13, 27, 31); Paley e.c. (Weil) barrier.
  - Exhaustive family optimum q = 9, 13 (K ≤ 6) and 27, 31 (K ≤ 7); min-conflicts search p = 61..499 (20–25 s per C).
  - Bruen–Fisher read as the subspace-polynomial received word {±x³}; same lists at p = 31..499.
  - arXiv reading: 1110.5696, 2207.13077, 2611.14909, 2604.13431, 2611.07607, 2610.15815, 2609.05870, 2609.08005, 2610.08610, 2511.05176, 2105.14754, 2211.14497.
  - About 14 CPU-min, nice 19.
- **Outcome:**
  - KNOWN + factor-2 sharpening: Thm 2.3, parabola-pencil cap ≥ 2n_q, n_q = max{n : n2ⁿ ≤ √q} ~ (1/2)log₂q, so cap ≥ log₂q − 2log₂log₂q − O(1) for every A (bands and intervals included). The K-part (K ≥ n_q + 1) is W9-construct-C1 L5 (Szőnyi 1992, Ughi 1988, AGY) = W31-ultra-approx Prop. 4 (Paley domination) = W26-ergodic-bands (quadratic bands); new is only ε ≡ +1, giving cap ≥ 2n_q instead of n_q + 1, and the explicit bounded-degree half of Cor. 2.2. Item 22 for quadratic f was already settled by those entries (Thm 2.3 sharpens the constant).
  - "Asymptotically worse than random" REMOVED in review: 1.44 ln q exceeds only the fitted first-moment slope 1.05 ln p, not its local slopes (up to 1.6), and lies below the caps random/greedy constructions reach (1.75–2.3 ln p, W1-B02-greedy).
  - Data: exact family optimum 4 / 6 / 8 / 8 at q = 9 / 13 / 27 / 31 (q = 9 optimum is an F₃-line, cap 4 = c(PG(2,9))); search upper bounds 8 / 10 / 10 / 10 / 10 / 12 / 12 at p = 61 / 101 / 199 / 307 / 401 / 461 / 499: equal to the repo witness at p = 61 (8 = 8), above it at p ≥ 101. S∞ = {(∞)} is optimal within the family (review).
  - REPEAT (W30-sumproduct, W30-incidence review, W32-vosper-critical Prop. K): Prop. 3.1, Bruen–Fisher {±x³} at q = 3^r, r odd, x³ − mx F₃-linear; agreements in {1, 2, 3, 4}, never 0 (proof corrected: b = 0 gives 3, m = 0 gives 2 or 1); only the coding-theory name is new; the low-vs-prime characteristic dichotomy matches BKR and arXiv 2610.15815 (binary, BCH/quadratic forms), 2611.07607. At primes the same lists give P(agreement 0) = 0.100–0.146 ≈ 1/9 (p = 31..499).
  - SOLID: Prop. 4.1 regime barrier: ≥ s(s−1)/(C(C−1)) > q²/C² lines of load ≥ 2 (≥ 4q²/C² only when s ≥ 2q, known at C = 4), so list-decoding bounds (Johnson, BCPZZ capacity, agreement ≥ √q or γq, error q^{−ε}) are vacuous at the window centre. Heuristic 4.2: Weil/sum-product certified constructions need |S| ≳ q^{3/2}.
  - Interval bands match the Abbott–Liu bound 2h(p)+3 (identification heuristic, AL unread); the Graham–Ringrose remark holds for p ≡ 3 mod 4.
  - ROUTE TO PROOF: no.
- **Why it stopped:** finished. No TCS tool acts at agreement O(1) with zero error; the primality-sensitive ones (BCPZZ, Bourgain, Burgess) control only scales ≥ √q or relative errors, and the field-agnostic ones hold at 3^r. Zero-error two-sided list recovery for RS_p[p,2] is NO itself, and a hidden-derivative / multiplicity attack at agreement O(1) is the Rédei-with-multiplicities machinery (Lemma Δ, BARRIERS row 75).
- **Untried variants:**
  - Double-line conic pencils ⟨Q, ℓ²⟩ (sketch in memo §2.2) and general conic pencils.
  - Higher-degree bands with a product-monodromy proof for K ≍ log q shifts.
  - Exact Paley bounded-degree domination numbers for q ≤ 100.
  - (Not recommended: zero-error list recovery via hidden derivatives at O(1) agreement; compare first with Lemma Δ and BARRIERS row 75, likely a repeat.)

### W42-twoabsorber-cubic-centre — Cubic plus two local-search absorbers at |S| ≈ 3p (window centre)
- **Wave / dir:** wave 42, `2026-12-13_wave42_twoabsorber_cubic_centre/` (memo.md, review.md; adversarially reviewed, required edits R1–R6 applied; scripts/ls3.c (compile with `cc -O2`, not built in place), sweep.sh, extra.sh, verify.py, table.py, pencil.py, analyze27.py, fit27.py, poisson_model.py; data/)
- **Direction:** YES (construction) → kill (search data)
- **Method & exact parameters:**
  - Shape S = Γ_{x³} ∪ Γ_{g1} ∪ Γ_{g2} ∪ I (g_i ∈ F_q ∪ {⊥}, I ⊆ ℓ∞), the first untried variant of W34-c4. Controls: free three-graph (FREE3), a fixed random f plus two absorbers (RANDF), unrestricted with |S| ≤ 3p+C+1 (UNRES, also capped at 3p and 3p−3). At q = 27 also f = 2x³ + x.
  - Min-conflicts search (noise 0.01, no tabu, quadratic overload penalty), 3 seeds × 8 s with early stop: C = 5 at p = 17..37, C = 6 at p = 17..61, C = 7 at p = 31..61, q = 9 (C = 4, 5), q = 27 (C = 4..6). 60 s spot checks at p = 41, 53 (C = 6); 8 seeds at p = 47. 207 solutions re-verified independently. About 31 CPU-min (the brief's 5 × 60 s protocol was scaled down).
  - Review: own verifier (72/72 q = 9, 27, 17, 19 solutions), own line-type brute force p = 5..53, and a new control (UNRES moves plus only "vertical lines load ≤ k, V ∉ S", C = 6, 8 s).
- **Outcome:** reviewed (review.md): GO as a KILL record, NO-GO as a route.
  - DATA: at C = 6 all three-graph shapes solve up to p = 37 and fail from p = 41 (CUBIC best 1 violated line at p = 41 in 60 s; 8, 23, 45, 49 at p = 47, 53, 59, 61). C = 7 is solved by every variant up to 61 (uninformative). C = 5 fails from p = 23 for every variant. The search is weak: it misses cap-5 sets known at every prime 23..43 and cap-6 sets known at 47, 53, 61.
  - CUBIC beats FREE3 by about 10–25% in residual violations (p = 47: 8–11 vs 11–15 over 8 seeds) and beats random f by more; the random-absorber model predicts 5% at C = 6. The edge does not move the threshold. KILL criterion not triggered literally; dominated by UNRES.
  - Size class is NOT the obstruction at 3p: UNRES capped at 3p − 3 (120 / 126 points) solves C = 6 at p = 41, 43 in 12/12 runs (≤ 8 s), where every three-graph shape fails in 60 s.
  - SOLID (trivial): the column shapes force a point V with ≤ 3 points on every line but ℓ∞ (ν ≤ 1; if V ∈ S, ≤ 1 line of load ≥ 5 through V). DATA (corrected in review): all 51 UNRES solutions have min ν = 6..16 (≈ 0.2–0.27p; the per-point mean ≈ 0.35p is the random level). Reviewer control: UNRES moves with vertical cap 3 fail at p = 41 (0/9, v = 2–4) and p = 43 (0/6, v = 5–8); vertical cap 4 solves 3/3 at p = 41. So the load-≤3 pencil alone reproduces the failure (heuristic, search data). Repo witnesses W2 p = 53, 61 and the p = 37 cap-5 set have ν = 16, 20, 3.
  - SOLID (folklore): line types of Γ_{x³} at p > 3: T_3 = (p−1)(p−2)/6, T_2 = p−1, T_1 = (p²−p+2)/2, T_0 = (p²−1)/3; 3p is the (asymptotic) moment-window centre only for C = 6.
  - q = 27: CUBIC solves C = 4 in 3/3 runs (54 points = 27 + 26 + 1, the two graphs sharing one point), the known W33 two-graph; FREE3 and UNRES fail. q = 9: 18-point Γ_{x³} ∪ Γ_{a x³+7} ∪ {pt} (W33 construction; not W34's 13-point Baer subplane).
  - No primality used anywhere. ROUTE TO PROOF: no.
- **Why it stopped:** two absorbers lift the W34 size-class obstruction but replace it with the column (pencil-uniform) constraint, which unrestricted search avoids at the same size. No new cap: c(53), c(61) ≤ 6 are known; cap 6 at p = 59 is open, so a C = 6 solve there would have counted, but CUBIC reaches only v = 45.
- **Untried variants:**
  - Cubic plus absorbers without column structure (absorbers as free point sets of size about 2p), isolating the cubic's contribution from the pencil constraint.
  - Exact SAT on the three-graph shape at p = 41, C = 6 (best 1 violated line), to turn "fails" into an UNSAT statement about pencil-uniform (1..6)-sets; cf. the light-pencil lemma (a point V ∉ S with all but ≤ 1 lines of load ≤ 3) at C = 6, |S| ≈ 3p, p = 11..23. (later: W47-light-pencil-C6; a CUBIC-shape C = 6 set exists at p = 41)
  - Targeted cap-6 search at p = 59 (then 71, 73), where no cap-6 set is known. (later: W47-cap6-p59-target, c(PG(2,59)) ≤ 6; no hit at 71, 73)

### W46-yes-outside-char3 — O(1)-curve YES constructions at q = p^r, p ≥ 5 (q = 25, 49): additive threshold and monomial-union scans
- **Wave / dir:** wave 46, `2026-12-13_wave46_yes_outside_char3/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/gf.py, plane.py, twograph.c, threegraph.c, twograph_check.py, check_union.py, sat_support.py, sat_partial_anchor.py, run_support.py, run_three_big.sh; out/)
- **Direction:** YES (constructions in fixed characteristic p ≥ 5) plus structural lemmas for the witness-trap dichotomy; executes W31-directions' untried "Ball's s-divisibility version for p^h".
- **Method & exact parameters:**
  - Lemma 0 / Prop A (additive density bound), Prop B (full additive coset ⇒ cap ≥ p+1), Prop C (BBBSS 1999 / Ball 2003 at p^r: transversals determine ≥ (q+3)/2 directions when C < p), Corollary D.
  - Exhaustive two-graph search x^k ∪ (a x^l + b x + c) ∪ optimal ℓ∞ part, all exponents, q = 9, 23, 25, 27, 29 (prune cap 6) and 47, 49, 53 (prune 7).
  - Exhaustive three-graph search x^k ∪ (a2 x^k + c2) ∪ (a3 x^k + c3): all exponents for q ≤ 29; 17–18 exponents for q = 47, 49, 53. The run admitted coincident graphs; distinct-graph values at q = 25, 27 from the review's independent search.
  - Field convention: first monic polynomial (lexicographic tail, constant first) with x primitive (x² + x + 2 at q = 25, x² + x + 3 at q = 49).
  - Independent rebuild of 4 sets; anchored SAT "S ⊇ graph(x^p)" at (25, 5/6) and (49, 7/8); thinned-support SAT, C = 5, K = 4, 6, 8 graphs, q = 23, 25, 29, Glucose 4, about 10 s per instance. About 45 CPU-min; review about 25 CPU-min (own GF tables, exhaustive two- and distinct three-graph searches, brute-force Prop B check).
- **Outcome:** reviewed (review.md): GO as a barrier note after corrections, NO-GO as a route.
  - SOLID, folklore-level: |S ∩ (P0 + A)| ≤ C|A|/p for any additive coset, so θ|S| points on K curve-sized additive cosets force p ≤ KC/θ (Prop A). No (1..p)-set contains an additive coset of order q that is not a line (Prop B; brute-force checked over all F_p-subspaces at q = 4, 8, 9, 25, 27, 49, 0 violations). CORRECTED: equality C = p+1 only for the Baer subplane with r = 2 (cap p^{r/2}+1 for r ≥ 4) and for S_A with Q = p (cap Q+1). Prop C: at C < p every q-point graph in S determines ≥ (q+3)/2 directions (C = p not covered; immediate corollary). Overlaps W12 Prop. L and W33.
  - HEURISTIC (relabelled): reading c(PG(2,3^r)) = 4 as "exactly Prop B"; Prop B covers only sets containing a full additive coset, and c ≥ 4 is an independent known bound (Boros).
  - DATA, two graphs (reproduced at q = 9..29): minimum cap 4 at q = 9, 27; 6 (= p+1, additive only) at q = 25; > 6 at 23, 29; > 7 at 47, 49, 53 (not independently confirmed).
  - DATA, three distinct graphs (CORRECTED): minimum cap 6 at q = 23, 25 (5 of 22 exponents: 2, 3, 11, 14, 22), 27 (not 4; x³ itself 7), 29 and 47; 7 at 49, 53. Genuine three-graph unions do not reproduce cap 4 at q = 27; all cap-4 hits of the original run were two-graph sets with a duplicated graph. q = 47: x³·{1, 4, 43}, 140 points, (1..6)-set, conforming to c(47) ≤ 6 (adds nothing beyond the known bound).
  - DATA: anchored SAT UNSAT at (25, 5), (49, 7), SAT at (25, 6), (49, 8) (Baer subplanes), as Prop B predicts; thinned-support SAT inconclusive (K = 4 UNSAT, controls too; K = 6, 8 UNKNOWN).
  - Novelty: Props A–C folklore-level; only the general (1..C)-set formulation was not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** Props A–C bite only on additive (subgroup) structure; in the monomial shapes searched, q = 25, 49 show no advantage over the neighbouring primes, so moving from char 3 to p ≥ 5 gives no YES mechanism below p+1. The step "bounded loads ⇒ intermediate-scale structure" for non-additive S at prime p is untouched.
- **Untried variants:**
  - Rerun with genuinely distinct graphs enforced in the code and non-monomial curves at q = p² (Hermitian graph y = x^{p+1}, trace/norm mixtures, Frobenius-conjugate conics); independent exponents k1, k2, k3 with linear terms ("lin" mode of threegraph.c).
  - An explicit collineation between the q = 27 non-additive and additive cap-4 two-graphs.
  - Largest |S ∩ graph(x^p)| in a (1..p)-set at q = 25 (symmetric encoding; plain SAT UNKNOWN at t = 12 in 30 s).
  - Cap ≤ p at q = 125 from O(1) non-additive curves.

### W47-cap6-p59-target — Cap-6 search at p = 59 (then 71, 73, 83..113): unrestricted local search and unswept group families
- **Wave / dir:** wave 47, `2026-12-13_wave47_cap6_p59_target/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/lsfull.c, mygroups.py, ginst.py, nearmiss.py, check_dual.py, verify_all.sh, describe.py, admissible_check.py, run_extension.sh, run_calib_gl2.sh; witnesses/; out/)
- **Direction:** YES (construction), upper bounds only; executes the W42-twoabsorber-cubic-centre untried variant "targeted cap-6 search at p = 59".
- **Method & exact parameters:**
  - Calibration at 37..61: unrestricted `lsfull.c` (clause-weighted flip + swap, |S| in [3.0p, 3.3p], smoothing every 10^4 bumps, tenure 3) at 37, 41, 43, 47, 53, 61; repo groups via `ginst.py` (orbinc/lsinv) at 47, 53, 61.
  - Unrestricted at 59: 300 s random start, plus 100 s from the A5 cap-7 set.
  - Families not swept before: mm:m (C_m × C_m monomial), mm2:m (plus a transposition), aff:k (C_p : C_k on the conic), gl2:d:f (mixed torus mu_d < F_{p²}^*, f = 1 adds the Frobenius), singer:1:1 (C_3 alone; N prime at 59 and 71).
  - lsinv ls / dfs and CP-SAT (1 worker): 15/15/20 s at 59 (72 specs), 10/10/15 s at 71, 73 on the admissible list; extension: admissible gl2:d:f with d ≥ 8 at 83, 89, 101, 103, 107, 109, 113 (2 × 20 s); gl2:12:0 with 10 more seeds at 71, 83, 107.
  - About 2.1 core-hours (two cores, nice 19; over the 90-min budget, disclosed).
- **Outcome:** reviewed (review.md): GO for the result, NO-GO for any reading of hits or misses as evidence on bounded vs unbounded C.
  - SOLID: c(PG(2,59)) ≤ 6 (previous best known cap at 59: 7). 175 points, invariant under mu_12 of the mixed torus (spec gl2:12:0): O, one 6-point orbit on l_inf, 14 affine orbits of size 12; line histogram {1: 882, 2: 804, 3: 600, 4: 396, 5: 528, 6: 331}; sha256 5a4fda18…47ce7b. Checked by the three checkers of verify_all.sh (src/verify.py, verify_pairs.py, check_dual.py), by verify_lines.py separately, and by the reviewer's independent brute force; the reviewer also confirmed the stabiliser (cyclic of order 12; no Frobenius, mu_24, mu_60).
  - Found by lsinv ls seed 1 in 10.8 s; 6 other seeds failed (HEURISTIC: may be rare inside the group).
  - Non-discriminating: predicted by every growth model in the repo (first-moment p_6 ≈ 79; fit 1.07 ln p + 1.4 ≈ 5.8), so it says nothing on bounded vs logarithmic C.
  - Calibration: unrestricted LS finds cap 6 up to p = 43 and fails at 47, 53, 61 (where cap-6 sets exist); at 59 it reached 31 violated lines (no information). The group pipeline recovers the known 47/53/61 sets in < 1 s; the mixed torus misses at 61, 67, 79 under the same budget.
  - 71, 73, 83..113: no SOL (UNKNOWN/NOSOL = no evidence; gl2:6:1 at 73 INFEASIBLE by CP-SAT, uncertified).
  - Admissibility lemma (SOLID restatement of W15 Theorem T's proof): gcd(d, p−1) ≤ C and d/gcd(d, p−1) ≤ C; 268 gl2/mm verdicts in the three family logs consistent (0 contradictions; the draft's 254 was not reproducible); necessary, not sufficient (reviewer SAT test at small p).
  - Corrections in review: "holes at 59/71/73 = N prime or 3·prime" holds only on 47..80 (41, 43 also qualify but have cap 5); trend line fixed (cap 5 also at 23, 29; cap 7 also at 163, 173, 191, 197; cap 8 not known at 349, 367..389, 401..457); checker count; gl2:d:1 ≅ cnd labelled UNCHECKED.
  - Novelty: not found in the repo / literature read (Illés–Pisinger unread); cf. W43-p5-seed-lift (mu_r torus with ε = 0, a different constraint). ROUTE TO PROOF: no.
- **Why it stopped:** budget; the hit answers the lens question at 59.
- **Untried variants:**
  - gl2:12:0-type groups (h = 2, e = 6) with many seeds or longer runs at 71, 83, 107, 131, …; gl2:12:1 at 59 (181 orbits, UNKNOWN).
  - The χ-twisted K3 index-2 cubic family and mixed torus ⋊ Frobenius at 43..73 for cap 6 at 71, 73 (cf. W47-light-pencil-C6); test the p = 59 set's family at other primes. (later: W50-cap6-71-73 — c(PG(2,71)) ≤ 6 via monomial F21; nothing at 73.)
  - Mixed-torus groups at prime powers (needs an orbinc for F_q); unions with a second, conjugate mixed torus; certificates for the 73 INFEASIBLE / EXHAUSTED verdicts; cap 5 at 59 with the same family.

### W49-p103-partial-hesse — Dissection of the p = 103 cap-7 witness (45/117 points on two Hesse cubics) and coset partial covers on Hesse members + free remainder
- **Wave / dir:** wave 49, `2026-12-13_wave49_p103_partial_hesse/` (memo.md, review.md; scripts/pg.py, stabiliser.py, ecgroup.py, dissect.py, stab_all.py, pairstats.py, lemma_check.py, hybrid.py, lscore.c, run_sweep.sh, run_slack.sh; out/)
- **Direction:** structure analysis of a witness, plus a YES-construction test (coset partial covers + bounded remainder); executes the W46-curve-incidence-test untried variant "dissect the p = 103 partial Hesse cover"
- **Method & exact parameters:**
  - Complete stabiliser computation of `2026-12-11_sweep_p41_151/witnesses/p103_K7.txt`: point-load-histogram classes, frame enumeration, projectivity test; stabilisers of the other sweep witnesses (run timed out after p = 103, so 9 witnesses).
  - Hesse group law with origin (1:−1:0); [3]-image in 3E ≅ Z/13.
  - Birthday Monte Carlo (20,000 draws) for two G36 orbits on one member pair.
  - Lemma M: Chebotarev with monodromy S_3^k; numerical check at p = 103 (Hesse members, k ≤ 5); the p = 61 row (members drawn with replacement) is invalid and was deleted; q = 9, 27 rows are outside the hypotheses.
  - G36 core: tabu local search 60 s, one seed, then a CP-SAT minimum free remainder (60–90 s, 1 worker) at p ≡ 1 mod 3, 61..211, K = 8 (and K = 7 to 151); slack variant (core cap K−1).
  - Review: independent stabiliser enumeration (3024 flex frames), orbit/birthday recount, Lemma M re-derivation and distinct-member check at p = 31, 61, 103.
  - About 55 CPU-min (plus about 15 in review), ≤ 2 processes, nice 19.
- **Outcome:**
  - SOLID (two complete methods): Stab = hesse_sub G36 (order 36, element orders 1/2/3/4 with counts 1/9/8/18) ⊂ G216; S = 11 G36-orbits (9, 18³, 36⁷). The 45-point pieces on t = 84, 72 are E[3] ∪ two ±a + E[3] coset pairs, i.e. 5 of the 13 E[3]-cosets (index sets {0,±2,±6} and {0,±3,±4} in 3E ≅ Z/13, the same set up to the generator), forced by H9 and −1 invariance (F² is −1 about the flex (0:1:−1)); not subgroup cosets.
  - DATA: the doubling on {84, 72} is a birthday event (P ≈ 0.30, reproduced at 0.301). A new G36 cap-7 set at 103 has no doubling. None of the 9 witnesses analysed (p ≤ 103) has a trivial stabiliser.
  - SOLID but REPEAT: Lemma M, N_0 = 3^{-k}p² + O_k(p^{3/2}), so a remainder ≥ (3^{-k} − o(1))p is needed for any bounded number of smooth cubics. It is the W33-synthesis Closure Lemma = W38 Thm A / Cor. A.2 (D = 3, σ = 3^{-k}); E = ∅ case in AGY 2510.15332. Asymptotic only (W38 p₁ ≈ 7.8·10¹⁰ for k = 1), vacuous at p ≈ 100 for k ≥ 3. Singular members (triangles) are not covered; the cap puts ≤ 3K points per triangle into R. New: only the short Goursat/dual-curve proof for cubics and the application.
  - Classical: only E[3]-translations are projective. HEURISTIC (repeat of W31-elliptic-pencil): "H9 is the only pencil-uniform coset structure" (E_t[m] is canonical, W31 Prop. 4).
  - DATA: pure G36 cap-8 sets at 61..139; none at 151..211 within the 60 s single-seed budget, a tool artefact (time to solution 52 s at 139), not a frontier (long-budget lsinv hesse_sub timeouts at K = 7/8 for p ≥ 199 are the real DATA). Remainder repair INFEASIBLE (CP-SAT, for the one returned core) at 157, 163, 181 (cap 8) and 109, 127 (cap 7), UNKNOWN at 151. "Near-miss cores are saturated" is HEURISTIC (not computed; cores not saved).
  - 4 sets verified by 2 checkers (out/witnesses/: p97_K7, p103_K7, p127_K8, p139_K8).
  - NOT SUPPORTED: "the p = 103 partial cover signals a YES-type coset mechanism outside AGY". Dissection not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** the partial cover is symmetry plus coincidence. Bounded members need a remainder Θ(p) (known Closure Lemma). HEURISTIC: unbounded members reduce to the group-invariant lottery (W22/W23/W25) only for collineation-induced coset choices. No bounded-cap mechanism.
- **Untried variants:** degree-uniform Lemma M; H9/H18 cores at 151..211; exact long-budget (≥ 1 h) G36/H9/H18 search at p = 151..163 cap 8 and 109, 127 cap 7 with saved cores and explicit saturation; non-invariant pieces on k ≍ log p members (AGY Thm 1.4 regime); exchange (non-additive) remainders.

### W50-cap6-71-73 — Cap 6 at p = 71, 73 outside the gl2/mm catalogue: monomial dg families, chi-twisted K_r, twisted Frobenius (gl2t)
- **Wave / dir:** wave 50, `2026-12-13_wave50_cap6_71_73/` (memo.md, review.md, STATUS_STOPPED.md; scripts/gfplane.py, families.py, run.py, orbcheck.py, twist_count.py, describe71.py, check_gfq.py, verify_all.sh; witnesses/q71_K6_dg_7_1_3_cy.txt; out/*.log, verify_all.txt). Wave 50 was stopped during deepen: `out/deepen/`, `scripts/deepen/`, `witnesses/deepen/` are partial and unreviewed, not cited.
- **Direction:** YES (construction), upper bounds only (records / DATA, not a proof route); executes the W47-cap6-p59-target untried variant "χ-twisted K3 index-2 family and mixed torus ⋊ Frobenius for cap 6 at 71, 73".
- **Method & exact parameters:**
  - Own orbit-incidence builder (gfplane.py, cross-checked against compute/lsinv/orbinc.c on 7 specs) and lsinv ls/dfs plus CP-SAT (1 worker).
  - Families: dg:m:s:t:X[:j] (cyclic diagonal groups up to S3, Lemma-P filter gcd(s,m), gcd(t,m), gcd(s−t,m) ≤ C, normalising transposition / 3-cycle, twisted transpositions); gl2t:d:e (mixed torus μ_d plus twisted Frobenius u ↦ ζu^p; Lemma TF: h·gcd(d,p+1)/d classes up to F_{p²}^*-conjugation).
  - Budgets: main 8/4/6 s at 71, 73; deep 3 seeds × 20 s at 71 (17 specs ≤ 450 orbits), 2 × 12 s at 73 (18 specs); specs > 1500 orbits skipped. Calibration 3/2/3 s at 47, 53, 61, 67; controls at q = 9, 27. About 3 core-hours (2 cores, nice 19, 95 min wall).
- **Outcome:** review verdict GO for the p = 71 record after edits 1–11 (applied); NO-GO as a route.
  - SOLID: c(PG(2,71)) ≤ 6. 213 = 3p points, sha256 dd78f519…0f37, line histogram {1: 1281, 2: 1116, 3: 742, 4: 861, 5: 525, 6: 588}; four repo checkers OK (re-run in review), negative control C = 5 FAIL. Stab(S) = F21 exactly (review: monomial enumeration): ⟨diag(w, w³, 1), 3-cycle⟩, w = 45, the monomial form of the Klein F21 (7 \| p − 1); S = triangle vertices + 10 regular orbits. Found by lsinv seed 3 (37 s); two short seeds failed, no abundance estimate. Improves the repo's best known cap 7 → 6 at 71; novelty vs the Illés–Pisinger tables not checked (not found in the repo / literature read).
  - Nothing at 73 (133 specs; EXHAUSTED / INFEASIBLE uncertified, the rest open). Coverage holes: C8 = gl2t:8:−1 never searched at 71 (the signature dedupe confused it with Q8 = gl2t:4:35); at 73 the only admissible cy group dg:3:1:2:cy (Heisenberg, order 9, about 600 orbits) was dropped by the orbit-estimate cap, and 16 dg DUP_OF gl2t specs were not re-run. PGL(3,73) has no element of order 7.
  - Calibration hits 47 (8 groups), 53 (13), 61 (10), 67 (0) are lower bounds (defective dedupe); calibration and q = 9, 27 witnesses were not kept (not re-checkable). q = 9, 27: the K_3 family reaches cap 4 (x³ additive in char 3).
  - Corrected in review: "|S| = 3p is the centre of the window" (the centre at C = 6 is 4p); "rare / not abundant"; "no C_m ⋊ C_3 at 73"; "all skipped specs re-run". Lemma TF SOLID, folklore-level (PGL(3,p)-conjugacy may merge classes).
  - ROUTE TO PROOF: no (an orbit-union lottery ticket with no scalable structure; uses nothing about primality beyond field arithmetic).
- **Why it stopped:** wave 50 stopped by decision during deepen (resources moved to the wave-59 plan); the hit answers the lens question at 71.
- **Untried variants:**
  - gl2t:8:−1 (C8) at 71; dg:3:1:2:cy at 73 with the orbit cap lifted; the 16 dg DUP_OF gl2t specs at 73; calibration at 67 with the dedupe fixed.
  - The monomial F21 ansatz at p ≡ 1 mod 7 up to 250 (29, 43, 113, 127, 197, 211, 239), ≥ 5 seeds per prime with hit rates (abundance estimate; does cap 6 persist past 71?); F21 inside the Singer normaliser where 7 \| p² + p + 1.
  - Non-cyclic diagonal C_a × C_b; longer seeds at 73 on dg:{12, 18, 24, 36}; read the Illés–Pisinger tables for q = 47, 59, 71, 73.

## 2. Lower bounds and structure (NO direction)

### W1-A03-T1 — Defect-line lemma, size window √(16q+17)
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** NO (lower bound for cap 4)
- **Method & exact parameters:** mod-3 pencil identity, 3 ∤ q. With D = t2+t3, D ≥ q−1, and the exact identity 8D = 24q+9−(2s−4q−5)².
- **Outcome:** SOLID individually: |2s−4q−5| ≤ √(16q+17), against Boros / Béres–Illés √(24q+9). Recomputed on PG(2,4) and PG(2,8) too.
- **Why it stopped:** finished. It only trims the window ends.
- **Untried variants:** second-order version (weight patterns at out-points). Same family as W1-A05-window; its case (C) is partly done.

### W1-A03-T2 — Single-point local-profile LP (dossier §1.4)
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** NO (attempted proof of c ≥ 5)
- **Method & exact parameters:** LP over one-point local profiles; explicit feasible point near the window centre; checked numerically for 18 q from 5 to 97, with 8–38 feasible s each.
- **Outcome:** SOLID obstruction: the LP is feasible for every q ≥ 11 and cannot prove c ≥ 5. The LP is strictly weaker than T1: it accepts s = 183, 225 at q = 101 and s = 26 at q = 16.
- **Why it stopped:** LP feasible. "Counting exhausted".
- **Untried variants:** see DS2-a03lp (pair rows), W4-steiner (O) and W5-sdp. (Later: the Tarski–Seidenberg barrier W19-charfilter-barrier covers polynomial-in-q LP/SDP on ≤ 6-point types.) Remaining: LP with integrality plus mod-p congruences beyond mod 3.

### W1-A03-T3T4 — Foliation dictionary (Rédei vector field) and p-divisor multiplicity
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** NO (new toolbox)
- **Method & exact parameters:**
  - Dual plane: ∏L_P = det(A, X, X^q) (Hilbert–Burch), deg A = s−q−1.
  - Invariant lines are duals of S; k ≥ 2 gives singular points, k ≥ 3 radial linear part, k ≥ 4 radial 2-jet.
  - T4: p-divisor Δ = v∧v^p vanishes to order ≥ p+2 at radial points with eigenvalue in F_p*.
  - Obstruction (O): every Bézout / degree count gives ≈ 2/3 of what is needed.
- **Outcome:**
  - T3 and T4 logic holds; compute flawed on secondary points.
  - Correct deg Δ' = p(s−p−3)+1, so the threshold is s < (3p+8)/2.
  - L_P can occur in Δ with multiplicity up to 4.
  - Multiplicities 11 and 24 occur at c = 0, which T4 does not cover.
  - The Bézout step is vacuous exactly in the p-closed case.
- **Why it stopped:** the 2/3 barrier.
- **Untried variants:**
  - Camacho–Sad / Baum–Bott index obstruction with integer content.
  - Minimal-degree rational first integral; the p = 5, s = 9 example has degree 11.
  - Pereira's literature on invariant curves in char p.

### W1-A11-dualcover — Dual covering polynomial / vanishing ideal of PG(2,p)
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** NO
- **Method & exact parameters:**
  - (A) companion-matrix polynomials in the ideal.
  - (B) splitting gives the load vector mod p, which is a codeword; integer signed-weight version.
  - (C) logarithmic vector field (same object as A03-T3).
  - (D) mod-3 pencil identity.
  - (E) half-p lacunary barrier.
  - SAT size data at p = 5, 7.
- **Outcome:**
  - Reformulation only; logic and compute FLAWED. 2t4+t3 ≤ k(k−1) is false globally (p = 5, s = 9: 10 > 6).
  - (D) gives t2+t3 ≥ p−2, which is dominated by W1-A03-T1.
  - The p = 7 sizes 11 and 12 are not open.
  - Conjecture "cap-4 ⇒ s ≥ 2p−1" was later REFUTED by the BBW 12-point set at p = 7 (W1-A05-window, DS2-a03lp).
- **Why it stopped:** demoted to "reformulation".
- **Untried variants:** lacunary identities σ_j = 0 for s ≤ 2p−2 (non-empty range) as a self-contained target.

### W1-A02-green68 — Green Problem 68: curve structure of cap-4 sets
- **Wave / dir:** wave 1, 2026-12-10_wave1_A02_A05_A06_A15
- **Direction:** NO (structure) + data
- **Method & exact parameters:**
  - T1 two-identity elimination: an arc in a cap-4 set has ≤ 2n/3 + O(√n) points, so no oval for n ≥ 16.
  - P2: |S \ curve| ≥ 2^{−d−1}p.
  - P3: conditional relative-blocking reduction.
  - Rédei barrier at s ≥ 2p−1.
  - IP24 decomposition at p = 13.
  - SAT "Weierstrass cubic + extras" cap 4 at p = 13 over 12 curve classes; no DRAT; 6 reproduced.
- **Outcome:**
  - T1 SOLID; the forward structure claim is NOT proved.
  - IP24 = E(F_13) (18 points) ∪ 6 off-curve points that partition the 36 external lines.
  - 12/12 UNSAT (uncertified).
- **Why it stopped:** Rédei barrier; no forward theorem.
- **Untried variants:**
  - Extend elimination to (0,1,2,3)-type subsets to get |S ∩ E| ≤ (1−c)p.
  - DRAT-certify the 12 UNSATs.
  - Cap-5 cubic-seeded search at p = 31, 37: W3-elliptic did p = 37, and p = 31 only for j = 0 with H-invariance.

### W1-A05-window — Mod-3 case analysis of cap-4 sets (stability)
- **Wave / dir:** wave 1, 2026-12-10_wave1_A02_A05_A06_A15
- **Direction:** NO
- **Method & exact parameters:**
  - Lemma 0, three residue cases (A)/(B)/(C).
  - Thm 1 bounds on f = t2+t3; Thm 2 (case A in PG(2,p)): f ≥ 3(p+1)/2.
  - Thm 3 (case B): conditional on Szőnyi–Weiner 2012.
  - Prop V: Szőnyi–Weiner is vacuous for cap-4 sets.
  - s = 22 impossible in PG(2,7) (Fano argument).
  - SAT at PG(2,5) and PG(2,7) sizes 12–20.
- **Outcome:**
  - SOLID: Thm 1 (A),(C), Thm 2 (sharp at p = 7 with the 12-point BBW set), Prop V, s = 22.
  - The corollary duplicates W1-A03-T1.
  - The BBW 12-set refutes "cap-4 ⇒ s ≥ 2p−1".
  - Gap: f ≈ 1.33–1.5p proved vs ~3p needed.
- **Why it stopped:** nothing at sizes near 2p.
- **Untried variants:**
  - Second-order counting in case (C).
  - Second-level stability above 3(p+1)/2.
  - Read Szőnyi–Weiner 2012, Boros 1992, Béres–Illés 1993.
  - Defect-line structure of witnesses at q = 11, 13.

### W1-A06-containers — Containers / supersaturation for (s,C)-arcs
- **Wave / dir:** wave 1, 2026-12-10_wave1_A02_A05_A06_A15
- **Direction:** NO (meta) + heuristic
- **Method & exact parameters:**
  - L1: container inputs depend only on (q,C).
  - T3: q-uniform arguments cannot prove c ≥ 5 because c(PG(2,3^r)) = 4 for r >= 2.
  - P4: random sets with cap ≈ e² ln(4/η).
  - H5: max-entropy/KL heuristic c_heur.
- **Outcome:**
  - NOT SOLID (logic and compute flawed).
  - H5 gives c_heur = 3 for q ≤ 4, 4 for 5–11, 5 for 13–31, and 6 for 37–71 (including q = 61). It refines dossier D19.
  - "Reproduces known values" is false: those values are open.
- **Why it stopped:** a tautological meta-claim. Dropped.
- **Untried variants:** prime-specific supersaturation input (mod-p) inside containers. Using H5 to target cap-5 searches was effectively done later in W15-growth-search and wave 22.

### W1-A15-redeinear — Near-power Rédei polynomial, foliation viewpoint, general C
- **Wave / dir:** wave 1, 2026-12-10_wave1_A02_A05_A06_A15
- **Direction:** NO
- **Method & exact parameters:**
  - T1: unique degree-d derivation (Yoshinaga freeness).
  - T2: local normal form / Milnor count.
  - T3: τ_P ≥ 2p+1−n (= Blokhuis–Brouwer 1986).
  - T4: saturated case; Homma–Kim bound.
  - T5: monoid curves C_Y.
  - Tested on Klein (p = 11), IP24, projective triangles p = 5–13, 12 random sets.
- **Outcome:**
  - Not SOLID (two wrong numbers: lacunary count ≈ 2.45√p, not 1.22√p; triangle tangency (p+1)/2).
  - T1 and T3 known; T2, T4, T5 plausible but of unknown novelty.
- **Why it stopped:** reformulation only; C_Y has degree Θ(p).
- **Untried variants:**
  - Prove saturation for n ≤ 2p.
  - Camacho–Sad mod p at radial load-4 points combined with T4 accounting.

### W1-E02-alon32 — Alon Conjecture 3.2 (random point-deleted PG(2,q))
- **Wave / dir:** wave 1, 2026-12-09_wave1_A01_A16_E02
- **Direction:** NO (design variant, not #1159) / theory + data
- **Method & exact parameters:**
  - P1: exact reduction to blocking sets inside R.
  - P2: the first moment fails.
  - P3: Park–Pham equivalence up to a log q factor.
  - P4: monotonicity in p.
  - Thm B: upper bound τ ≤ (p/ln(1/(1−p)))·q ln q ≈ 0.721 q ln q at p = 1/2.
  - Thm A: saturated-line unions need (1−o(1)) q log₂ q.
  - Numerics: exp.py exact optimisation for q = 11–29; lineunion.py with random lines for k* at q = 47, 97, 197.
- **Outcome:**
  - Theorems hold. Compute FLAWED: the τ/(q ln q) range is really 0.45–0.72, not 0.666–0.693; q = 11 was never run; k* ≈ 2log₂q + 4.2, not + 2.
  - Conj 3.2 not settled here. (Later: Nie, arXiv:2609.07736, solves Er81 and the cap form at ρ = 1/2 only; the size form τ(R_{1/2})/q → ∞, which Nie quotes as Alon's PRC-V Conj. 4.7, remains open per Nie §4; see W13-rigid, W30-lit-typeset.)
- **Why it stopped:** the patch-union-bound obstruction (patches > q·ln(1/p)/ln q). Not made moot by Nie: Nie proves only the cap form; this size form is still open.
- **Untried variants:**
  - Fingerprint lemma for minimal blocking sets of size ≤ Kp: even K < 2 would give τ ≥ (2−o(1))p. W2-footprint tried it and did not prove it.
  - Spread families of O(q)-size blocking sets.
  - Rerun k* with optimal (not random) line choice.
  - Do NOT redo Conj 3.2 itself (solved).

### W1-E01-affine — Affine ↔ projective transfer, deletion robustness
- **Wave / dir:** wave 1, 2026-12-10_wave1_B02_B03_B20_E01
- **Direction:** reduction + data
- **Method & exact parameters:**
  - Thm A: c(PG) − 1 ≤ c(AG) ≤ c(PG) + 2.
  - Thm B: flag-transitive deletion bounds B1–B3.
  - Cor C: PBD instances.
  - SAT: c(AG(2,q)) for q = 2, 3, 5, 7, 13.
- **Outcome:**
  - Theorems hold. Compute FLAWED: the counting discriminant gives c(AG) ≥ 4 only for q ≥ 6; the 2p+4 instance only for p odd.
  - c(AG) = 2, 3, 4, 4 for q = 2, 3, 5, 7; c(AG(2,13)) ≤ 5; AG(2,11) undecided.
  - (Later: W17-affine-values lists c_aff = 2,3,3,4,4,4,4 for q = 2..9 and says the affine version is not a reduction.)
- **Why it stopped:** finished.
- **Untried variants:**
  - c(Π∖ℓ) ≤ f(c(Π)) without symmetry.
  - Decide c(AG(2,11)) ∈ {4,5} (tried in W17-affine-sat11, undecided).
  - Shrikhande–Singhi embedding check.

### DS2-a03lp — A03 local-profile LP with pair-of-lines rows (LP2), exact Farkas
- **Wave / dir:** dossier step 2, 2026-12-10_dossier_step2_a03lp
- **Direction:** NO (attempted proof of c ≥ 5)
- **Method & exact parameters:**
  - Base LP over profiles x, y plus spectrum. LP2 adds ten pair rows, with t fixed per integer solution.
  - Exact rational arithmetic and Farkas certificates.
  - Base LP: q = 2..145 and primes ≤ 199. LP2: q = 2..60 and primes 61–157 (not 163–199).
  - SAT cross-checks at q = 4, 5, 7.
- **Outcome:**
  - Feasible for every q; it only trims 2–5 s at each window edge.
  - The q = 13 open cases s = 26–33 are all LP2-feasible; the excluded t4 = 43, 59, 83 are already outside the typeprune windows.
  - Answers dossier §5.4 negatively: the minimum cap-4 set at q = 7 has s = 12 with t2 = 12.
- **Why it stopped:** counting exhausted (later explained by W19-charfilter-barrier).
- **Untried variants:**
  - LP2 for primes 163–199.
  - SAT existence checks for the holes at q = 8 (s = 14, 25) and q = 9 (s = 14, 15, 27), which timed out.

### W2-footprint — Rédei / lacunary fingerprint lemma
- **Wave / dir:** wave 2, 2026-12-10_wave2_footprint_nondefinable_pencil
- **Direction:** NO (target: a C-capped set of size ≤ Kp is close to few lines/conics)
- **Method & exact parameters:**
  - T0: Blokhuis.
  - T1: excess curve G (= Szőnyi 1997).
  - T2: component degree > 0.618√p.
  - T3: foliation.
  - O1: lacunary extremal f = X(X^m−1)³, run with lac.c.
  - Annealing sa.c at p = 17, 19.
- **Outcome:**
  - Fingerprint lemma NOT proved; NOT SOLID; T1 and T2(a) known.
  - O1 "C = 6, p = 5" false: d = 0.
  - New sets: cap-5 37 points at p = 17; minimal cap-6 31 points at p = 19 (later identified as icosahedral I31, W3-sporadic); cap-6 34 points at p = 17.
- **Why it stopped:** degree barrier (excess curve degree ≈ p vs Weil control < √p).
- **Untried variants:**
  - Numerically test "a line-free set of size ≤ (3/2+ε)p has a line with ≥ η√p points" by annealing p ≤ 37.
  - Integral char-p index theorem for T3.

### W2-pclosed-proof — Noether identity on the Ekedahl quotient
- **Wave / dir:** wave 2, 2026-12-10_wave2_pclosed
- **Direction:** NO (conditional)
- **Method & exact parameters:**
  - (A) Σε(q_x) = 3(p−1)d(p−d)/p + 12(χ(O_Y)−1).
  - (B) ε(q) ≥ (p−3)/2.
  - (C) under H1–H3, cap 4 with s < 2p forces χ ≳ p³/36.
  - Conjectures C1 (v^p = v) and C2 (ratios in {1,2}) and the congruence t_{≥3} ≡ 7(s−1)²+s, checked on 68 sets.
  - (E) s = 2p+1 at p = 5: all 6 sets are non-p-closed.
- **Outcome:**
  - SOLID as a partial theorem.
  - C1, C2 and the congruence were later REFUTED by the dual-Hesse S12 (W3-ratio12); the congruence = Baum–Bott + C2.
  - BARRIERS_INDEX: dead end; any (p,d)-only p_g bound misses by a factor ≥ 4.5 (W16-ratio).
- **Why it stopped:** needs p_g ≤ (1/36−ε)p³ (impossible in general, W3-ratio12 Thm 4); s ≥ 2p is not covered.
- **Untried variants:**
  - Substitute object for s ≥ 2p: 1-D restrictions φ_P were multiplicative on lines for p = 5, s = 11, 12.
  - Rédei-structure-specific p_g bound. (Later: W16-ratio worked the p_g route and closed it.)

### W3-elliptic — Cap-C sets of the form E(F_p) ∪ R
- **Wave / dir:** wave 3, 2026-12-10_wave3_elliptic
- **Direction:** NO (conditional) + data
- **Method & exact parameters:**
  - T1: exact identity (m3 known, Padmanabhan–Shukla).
  - T2: budget identity.
  - T3: cap 4 ⇒ R is a near-STS of ~p points on 1-point lines of E.
  - (Cond): Green–Tao stability sketch.
  - SAT/ILP with satR.py, symsat.py, H-invariant R:
    - p = 11, C = 4: 8 classes at N = 12;
    - p = 13, C = 4: N ≥ 16 and N ≤ 15;
    - p = 13, C = 5: 50 cubic classes;
    - p = 19, C = 5: 42 classes;
    - p = 31, C = 5: j = 0;
    - p = 37, C = 5;
    - p = 41, 43: |H| ≥ 18.
  - lp4.py global LP for p ≤ 19.
- **Outcome:**
  - NOT SOLID (log counts wrong: p = 11 has 1 SAT / 3 UNSAT / 4 UNKNOWN; p = 13 has 30 UNKNOWN).
  - p = 11 cap-4 21-set ⊃ E(F_11) (likely Klein).
  - p = 37 cap-5 93 points (not new).
  - Cap 5 SAT for all classes at p = 13 and 41/42 at p = 19.
  - No H-invariant R at p = 31 j = 0; infeasible at p = 41, 43 for |H| ≥ 18. All uncertified.
- **Why it stopped:** reduces to an open F_p Green–Tao stability (→ W4-fp-greentao).
- **Untried variants:**
  - DRAT certificates; finish the 30 UNKNOWN at p = 13.
  - Klein isomorphism check; are the 9 extra points on a second cubic?
  - p = 31, C = 5 on j = 1728 and d ≠ 0 embeddings with H = E[3]. (c(31) ≤ 5 is now known via S4, W3-sporadic.)
  - Pappus closure for the near-quasigroup.
  - Singular cubics.

### W3-ratio12 — Local eigen-data of the Rédei foliation; dual-Hesse counterexample; p_g obstruction
- **Wave / dir:** wave 3, 2026-12-10_wave3_ratio12
- **Direction:** NO (obstruction)
- **Method & exact parameters:**
  - Thm 1: G|l_P = −φ_P; ρ_P + ρ_Q = 1 on 2-secants; radial at k ≥ 3. 8714 checks on 128 sets, p = 5, 7, 11.
  - Thm 2: S12 dual-Hesse at p = 7.
  - Prop 3: (A) mod p = Baum–Bott; 77 foliations, p = 7, 11.
  - Thm 4: nodal pencils of degree e give χ = 1+(p−1)(e−1)(e−2)/2 ≈ p³/8. Checked for (p,e) ∈ {(7,3),(7,4),(11,3..6),(13,4),(13,5)}.
- **Outcome:**
  - SOLID. C1, C2 and the congruence refuted (S12 ratio −1, v^p = fv with deg f = 18).
  - No general χ ≤ (1/36−ε)p³ bound (χ ≳ p³/32 even at d ~ p/2).
- **Why it stopped:** generic p_g route dead.
- **Untried variants:**
  - Prove C2' (ratio exactly 2 at non-rational singular points for cap 4; tested on Klein and p = 7, s = 13).
  - Test N (nondegenerate ⇒ p-closed) at p = 13.
  - χ for Rédei-type families vs pencil value 1/8 (also proposed in W16-ratio).

### W3-supersat4 — Cap-4 supersaturation reduction
- **Wave / dir:** wave 3, 2026-12-10_wave3_supersat4
- **Direction:** NO (reduction)
- **Method & exact parameters:**
  - T1: 6t0 = Φ + 2·bad; sandwich β4 − 3q − 9/8 ≤ 3e_4 ≤ 3β4.
  - T2: D3 identity.
  - T3: near-extremal sets are approximate S(2,4,~2q).
  - T4: K = 4 is the critical cap.
  - T5: amplification.
  - O1–O4 obstructions; F_3 rank of the incidence matrix at p = 5, 7, 11, 13.
  - e_4/N upper bounds for p = 13..61.
- **Outcome:**
  - Logic FLAWED: T2 window must be δ(ε)q; O3 is false for p ≡ 2 mod 3 (rank 30/31 and 132/133).
  - Compute holds. e_4/N rises from 0.022 to 0.15–0.19; no lower bound on e_4 is known for any prime.
- **Why it stopped:** no supersaturation proved.
- **Untried variants:**
  - D3 ≥ εp² via fourth-order F_p-specific counts (quadrangles, harmonic quadruples on 4-lines).
  - Two-good-point grid reduction with Weil bounds.
  - e_4 numerics for p = 67..127.

### W4-fp-greentao — F_p few-ordinary-lines (Conjecture T)
- **Wave / dir:** wave 4, 2026-12-10_wave4_fp_greentao
- **Direction:** NO (conditional)
- **Method & exact parameters:**
  - Thm 1 (conditional on T, m = p+O(√p)): no cap-4 set contains E(F_p). Uses S3×S3 monodromy + Chebotarev and covers singular Γ.
  - Prop D, Lemma R, Prop A (uniform T implies the Urzúa Q3 open problem).
  - Exhaustive check of the KSTTG STS(19) at p = 11 (≤ 11 points on a cubic).
  - Singer scan 5 ≤ p < 110.
  - sts_anneal.c at m ≈ p for p = 13, 17, 19, 23, 29, 31.
  - Chebotarev at p = 31, 37, 43, 101.
- **Outcome:**
  - Logic holds; compute FLAWED (best D at p = 31 is 109 = 3.41m, not 106).
  - Mediality: 1.0 on cubic sets vs 0.04–0.23 on non-cubic.
  - T open.
- **Why it stopped:** missing mediality input (→ W5-medial).
- **Untried variants:**
  - SAT/ILP for near-STS with D ≤ m and m ≥ 1.1p at p = 17–31.
  - Exact collinear STS as orbits of other cyclic groups (orders | p²−1), p ≤ 50.
  - Bounded-degree curve case d ≥ 4 via S_{d−2} monodromy.

### W4-steiner — (0,1,4)-sets, robust Tallini Scafati, profile-moment LP
- **Wave / dir:** wave 4, 2026-12-10_wave4_steiner
- **Direction:** NO
- **Method & exact parameters:**
  - T1: bad-line covering mod d.
  - T2(a): (1,4) ⇒ 3 | q.
  - T2(b): Hirzebruch in char 0.
  - T2(c): spreading-out for fixed v ≥ 13.
  - T2(d): SAT sat014b.py (frame + block symmetry breaking) at p = 5, 7 UNSAT; p = 11 timed out at 10 and 25 min; reproduced with Glucose4 / totalizer.
  - (O): HiGHS float LP with first and 10 second-moment identities, q = 5..37.
- **Outcome:**
  - Theorems known; compute FLAWED (range wrong at q = 5 (2.0q) and q = 7 (1.0q); q = 5–13 values not in files).
  - LP min D/q = 1.0–2.0, all below 3q.
  - Conjecture: no (0,1,4)-set with ≥ 2 blocks when gcd(q,6) = 1 (developed in W7-014gen).
- **Why it stopped:** counting falls short; p = 11 SAT inconclusive. (Later: W6-014 settled p = 11 with LRAT.)
- **Untried variants:**
  - (0,1,4) at p = 13 with stronger symmetry breaking (fixed O ∈ S + tangent, column form, branching v ∈ {13,16,25,28,37}); (p = 11 done in W6-014).
  - Exact rational LP certificate.
  - Ball–Blokhuis–Mazzocca formal roots on F_m(T) = A_m B_m⁴.
  - Pasch/quadrilateral counts in an approximate S(2,4,2q).

### W5-sdp — Level-2 Lasserre / SA relaxation for c(PG(2,13)) ≥ 5
- **Wave / dir:** wave 5, 2026-12-10_wave5_sdp_medial
- **Direction:** NO (attempted proof; obstruction)
- **Method & exact parameters:**
  - R2: moments on sets of size ≤ 2, line-local exactness, 5-collinear zeros, SA for |B| ≤ 4.
  - R2+: pair localizers.
  - Pseudo-(1,4) witness at irrational s± = (4q+5 ± √(24q+9))/2.
  - Exact certification in Q(√(24q+9)) via centralizer algebra LDL for q = 7, 11, 13, 17, 19.
  - Clarabel order-1 localizers at q = 11, 13; coupling with integer profile LP.
- **Outcome:**
  - R2 / R2+ feasible at those q (exact). The q ≥ 7 "theorem" is only a conjecture.
  - λ1 denominator typo (q³(q²−1)).
  - Coupled: q = 13 s ∈ [22,35], min D = 19 vs 40.1 needed. Cap 3 SDP-infeasible.
  - NOT SOLID. (W7-014gen T2 explains why the pseudo-(1,4) witnesses with t0 = 0 are not realisable.)
- **Why it stopped:** SDP blind to integrality / mod 3. (Later: W19-charfilter-barrier for polynomial-in-q certificates.)
- **Untried variants:**
  - Level-3 Lasserre at q = 7 (cheap test of "degree ~q needed").
  - Symbolic proof for all q.
  - SDP plus integrality cuts / mod-3 constraints.

### W5-medial — Mediality lemma ⇔ Conjecture T
- **Wave / dir:** wave 5, 2026-12-10_wave5_sdp_medial
- **Direction:** NO (conditional reduction) + data
- **Method & exact parameters:**
  - Lemma 1: Thomsen.
  - Lemma 2: coset ⇒ medial.
  - Prop C: 99% group model ⇒ cubic, p > 6859, via Green–Tao grid and Korchmáros–Nagy–Pace.
  - T ⇔ M99 modulo Levi's unpublished [L].
  - Grid-closure on 97 annealed near-STS, p = 11..31.
- **Outcome:**
  - Logic and compute FLAWED: Lemma 2 is false without 3x ∈ κ+H (exact counterexample on E/F_101, coset of 2E, m = 46).
  - Non-cubic near-STS close grids at the random rate ≈ 1/m.
- **Why it stopped:** forward mediality unproved; no partial mediality to bootstrap.
- **Untried variants:**
  - Anneal with objective D − λ·(#closed grids) at p = 19–31.
  - Remove [L].
  - Reconcile the mediality definitions with W4-fp-greentao (0.04–0.23 vs 1/m).
  - Forward direction in the elliptic setting only.

### W6-arith-P — Integer point-profile counting system at q = 13 (window [22,34])
- **Wave / dir:** wave 6, `notes/research/2026-12-10_wave6_arith_014/` (lead W6-arith, evidence `W6-arith/`, `ref_W6-arith_1/`, `ref_W6-arith_2/`)
- **Direction:** NO (lower bound by counting); its outcome is a method obstruction
- **Method & exact parameters:** Cap-4 blocking set S in PG(2,13), with D = t2 + t3. The model was built in layers in this order: P (integer point profiles a(Y), b(X); pencil identities; all first and second moments; mod-3 pencil identities), then L (line profiles), T (triangle counts), m (minimality) and B (Jamison / Blokhuis–Brouwer tangent bound). Solvers were HiGHS MILP and CP-SAT, run on every (s, t3) pair. A GHA bundle `W6-arith/gha/w6_arith_milp` was prepared but never dispatched.
- **Outcome:** Solid sub-result: at the P level, sizes s ∈ [22,34] are feasible and s = 20, 21, 35, 36, 37 are infeasible. HiGHS and CP-SAT agree on all 21 (s, t3) endpoint cases. The LP relaxation alone already gives [22,34], so the trimming comes from integer profile vectors. Refuted: "min D = 19 at s = 22 and 34" is wrong, because D(34) = 25. Refuted: the full-layer (PLTmB) claims and "no degree ≤ 3 counting argument proves c(PG(2,13)) ≥ 5". The L layer only ties aggregate sums, and the s = 29 witness uses 4-lines with profile (4,22,0,26), whereas its point profiles force b2 ≤ 16. Review verdict: NOT SOLID as submitted.
- **Why it stopped:** The L/T layers are not incidence-local, so they only reproduce the relaxation. Point-level counting cannot reach c ≥ 5.
- **Untried variants:** (1) a local L layer: for each line type, record the multiset of S-point profiles on the line, then rerun L+T at q = 13 for s = 28 and 29. A hand composition at s = 29 exists (m1 = 19, m2 = 9, m3 = 33). (2) The same P-system at q = 17 and 19 with the per-line identities of W9-triangle and the off/off pair identities of W8-flag added together. (3) The GHA MILP bundle, never run; run it only after (1). (q = 13 itself is now closed by the Q13 pipeline; the variants matter at q = 17, 19.)

### W6-arith-B — Theorem B: explicit integer counting witnesses for every q ≡ 1 (mod 3), q ≥ 13
- **Wave / dir:** wave 6, `2026-12-10_wave6_arith_014/`
- **Direction:** NO (barrier to counting)
- **Method & exact parameters:** q = 3r+1, r ≥ 4, s = 2q+3, D = 3q+1. Line types t = (6r²−3r−2, 9r+4, 0, 3r²+3r+1). Five explicit point-profile classes: on S, (r−2,4,0,2r)×(4r+1) and (r,1,0,2r+1)×(2r+4); off S, (2r−3,6,0,r−1)×(r+2+k), (2r−1,3,0,r)×r(6r+5) and (2r+1,0,0,r+1)×k, with k = (3r²−3r−4)/2. Checked symbolically (39 checks) and numerically for r = 4..39. P-level centre-window witnesses were found for all primes q ≤ 61 tested; full-layer witnesses (with the flawed L layer) for q = 17 and 19.
- **Outcome:** Solid, verified by three reviewers. The integer point-profile system, including mod 3, never proves c(PG(2,p)) ≥ 5 for primes p ≡ 1 (mod 3), p ≥ 13. Novelty: not found; modest.
- **Why it stopped:** Finished. Covers only p ≡ 1 (mod 3) and only the P level.
- **Untried variants:** The p ≡ 2 (mod 3) case was later done in W8-flag(b) as type (1,3,4). Untried: a Theorem-B-type family that satisfies the off/off profile-pair identities for all r (see W8-flag); a family with t3 = 1 for q ≡ 2 (mod 3).

### W6-014 — (0,1,4)-sets (embedded S(2,4,v)) in planes of small order
- **Wave / dir:** wave 6, `2026-12-10_wave6_arith_014/` (lead W6-014, `W6-014/`, `ref_W6-014_1/`)
- **Direction:** NO (kills the rigid exact-object YES route), plus theorem
- **Method & exact parameters:** (A) Standard equations with integrality, valid in any plane: v ≡ 1, 4 (mod 12); 13 ≤ v ≤ 3q+4; Φ(v) = v² − (4q+5)v + 4N = 4t0; z_X ≡ q (mod 3); box and second-moment bounds on a_X. (B) Characteristic-forcing Gröbner bases in Singular: v = 13 forces char 3; v = 16 forces char 2 (over ℤ the ideal contains 2; over ℚ it is ⟨1⟩). (C) A structure theorem for v = 3q+1 with q ≡ 1 (mod 4), q > 9, from tight second moments: H/L split, tangents form a dual (0,1,4)-set, 0-lines form a dual (0,(q−9)/4,(q+3)/4)-set. (D) CaDiCaL with LRAT (15 certificates) at p = 11 (v = 13, 16, 25) and p = 13 (v = 13, 16, 40).
- **Outcome:** SOLID (logic holds, compute holds). There is no such set in any plane of order 5, 7 or 11. Survivors by order: 13 → {13, 40}; 17 → {13, 16, 52}; 19 → {13, 16}; 23 → {13, 16, 25, 28}. Corollary D: none in PG(2,p) for p ∈ {5, 7, 11, 13, 19}. B(a) is known; B(b) is probably Korchmáros 1980.
- **Why it stopped:** Finished for small p. It does not touch c(PG(2,p)), because a stability version would be needed.
- **Untried variants:** p = 17, v = 52 (structured SAT renormalised at an H-point, or a classification of 34-point (0,2,5) sets in PG(2,17)); p = 23, v = 25 (Gröbner on the 18 S(2,4,25) designs) and v = 28; a Rédei argument for v = 3q+1 (perfect 4th power in the H-directions); feeding the near-tight a_X structure into the W3-supersat4 stability framework; reading Korchmáros 1980, Bichara–Korchmáros and the Italian two-character-set literature.

### W7-type124 — Sets of type (1,2,4) of size 2q+3
- **Wave / dir:** wave 7, `2026-12-10_wave7_type124_014gen/` (lead W7-type124, `ref_W7-type124_0/`, `ref_W7-type124_1/`)
- **Direction:** NO (kills one family of counting witnesses)
- **Method & exact parameters:** Lemmas L1–L6 from the standard equations, in any plane. They force q ≡ 1 (mod 3), t4 = N/3, t2 = 3q+1; give mod-3 point-profile congruences, a point P0 with a4 = 2r+1, and moment bounds; show that the L5 extremal profile equals W6-arith-B; and give a partial S(2,4,2q+3) whose leave graph has all degrees ≡ 1 (mod 3). SAT on PG(2,7) for every s, with a DRAT certificate at s = 17. PG(2,13), s = 29 was reduced to 57 items (19 AGL(1,13) orbits × 3 anharmonic classes), bundle `W7-type124/compute_t124_q13/`, never run.
- **Outcome:** SOLID for L1–L6, for PG(2,7) s = 17 UNSAT (drat-trim VERIFIED) and for non-closure statement III. In PG(2,7) only s = 12 exists (spectrum {1:36, 2:12, 4:9}); the other UNSATs are uncertified. L5 excludes q = 4, s = 11 (confirmed by brute force). Non-closure: at q = 13 the counting witnesses with t3 > 0 survive at s = 28, 31 and 34, so even non-existence of type (1,2,4) would not give c ≥ 5.
- **Why it stopped:** The q = 13, s = 29 bundle needs a CI dispatch (user approval). The family is too narrow for #1159.
- **Untried variants:** run the 57-item q = 13, s = 29 bundle, or only its non-minimal case (a4 = 7) on top of the closed case 9-29 (whether 9-29 covers the minimal case was not re-checked); PG(2,19); a Rédei attack using a tangent at P0 as the line at infinity; adding the L2/L4 local constraints to the W6 counting layer and testing the t3 > 0 witnesses at s = 28 and 31 (overlaps W6-arith-P variant 1); checking whether the PG(2,7) s = 12 set is the dual Hesse configuration. (W14-tangents-M3 later proved type (1,2,4) impossible for q ≡ 2 mod 3.)

### W7-014gen — Conjecture: (0,1,4)-sets exist in PG(2,q) only if 2|q or 3|q
- **Wave / dir:** wave 7, `2026-12-10_wave7_type124_014gen/` (lead W7-014gen, `ref_W7-014gen_1/cen.py`)
- **Direction:** NO (structural) plus data
- **Method & exact parameters:** T1, an exact second-moment identity. T2, a mod-3 covering for 3 ∤ q: z_X ≡ q (mod 3), so t0 > eps(q−3), plus a dual inequality, with an equality-case census for prime powers q < 1500 coprime to 6. T3, Hirzebruch's inequality rules out char 0, and the Nullstellensatz over ℤ gives a finite prime set P_v per v (P_13 = {3}, P_16 = {2}). T4, the Figueroa plane of order 125 contains PG(2,3), so the conjecture is false in general planes. Also an exhaustive DFS in C (dfs*.c) with positive controls: PG(2,3), AG(2,4), the 108 unitals, the Baer subplane in PG(2,9).
- **Outcome:** Logic holds, compute flawed: NOT SOLID as stated. The T2 equality census was wrong. Corrected census: (13,13), (13,40), (17,52) with a_X ∈ {12,13} and 0-lines forming a dual (0,2,5)-set of size 34, (23,28) with a_X ∈ {2,3}, and self-dual v = t0 at q ∈ {49, 61, 79, 181, 211, 439, 571, 919, 1291, 1369, 1429}. DFS (evidence, no certificates): none in PG(2,5) or PG(2,7); none in PG(2,11) for v ≤ 25; none in PG(2,13) for v ∈ {16, 25}. T2 explains why the W5-sdp pseudo-(1,4) witnesses (t0 = 0) are not realisable.
- **Why it stopped:** Proving the conjecture would not give c ≥ 5. The open cases p = 17 (v = 52) and p = 23 (v = 25, 28) were not settled.
- **Untried variants:** fix the census in tight.py; SAT/DFS at p = 17, v = 52 using the equality structure (a_X ∈ {12,13}, dual (0,2,5)-set of size 34); p = 23, v = 28 with incremental counters; a Rédei "almost 4th power" lemma for the tight families (self-dual, (17,52), (23,28)); an effective P_25 from the 18 S(2,4,25) designs; reading Caliskan–Petrak and Caliskan–Moorhouse in full.

### W8-flag — Flag-level counting barrier (Φ + Q1 + Q2) for every prime p ≥ 5
- **Wave / dir:** wave 8, `2026-12-10_wave8_flag_redei/` (lead W8-flag, `ref_W8-flag_0..2/`)
- **Direction:** NO (barrier to counting)
- **Method & exact parameters:** Variables x_a, z_b, w_{i,M}, u_{i,M,b}. Rows F1/F2, U1–U3, P2, SS, OS, Q1 (S/S pairs), Q2 (off/S pairs). Explicit families: (a) q = 3r+1, r ≥ 3, s = 2q+3; (b) type (1,3,4) with q = 3r+2, r odd ≥ 11, s = 2q−1; explicit witnesses at p = 17, 23, 29. Window at q = 13 by solver plus Farkas vectors. A star layer was run at q = 11, 13, 16, 17, 19, 22, 23, 29. Unique witness at q = 11, s = 19.
- **Outcome:** Solid restricted theorem: Φ + Q1 + Q2 has integer solutions for every prime p ≥ 5 (symbolic check). Refuted: "all pair-incidence identities". The off/off profile-pair identities fail for the explicit u-formulas at (a) r = 3, 5, 6, 7, 8 and (b) r = 11, 13, 15 (example: r = 11 needs Q = 19716 against a minimum of 20988). With u re-chosen, exact solutions exist only at (a) r = 4..7 and (b) r = 11, 13 (evidence). At q = 13 the window is [23,34]; s ≤ 22 is certified, s ≥ 35 is solver-only, and this duplicates NOTE §4. The q = 11, s = 19 "counting weaker than geometry" claim was later corrected by W9-triangle. Overall NOT SOLID (compute flawed).
- **Why it stopped:** Overclaim. Line-local counting is exhausted at the star level.
- **Untried variants:** u-families or line-histogram families that satisfy off/off for all r; "two lines through a common off point" or triangle layers, tested first on the q = 11, s = 19 witness; using the certified flag-level forbidden compositions plus Lemma Δ (s ≤ 28) as side constraints for SAT at q = 17 and 19 (q = 13 has since been closed by another route).

### W8-redei — Rédei polynomial with multiplicities: barrier theorems T1–T5
- **Wave / dir:** wave 8, `2026-12-10_wave8_flag_redei/` (lead W8-redei, `ref_W8-redei_1/`)
- **Direction:** NO (method barrier)
- **Method & exact parameters:** Minimal cap-4 set S, with l_∞ a w-secant, |A| = p+e, and G = R/(X^p − X). T1 extends Lemma Δ to all e ≥ 0 when s < 3p+3−2w. T2: an exact scan for p < 400 (a referee went to p < 2000) plus analysis shows Δ is vacuous for p ≥ 59; the last bite is at p = 53, s = 91, w ∈ {2,3,4}. T3: the Szőnyi–Weiner resultant is vacuous for s ≥ 2p+1. T4: no lacunary information once e ≥ p−w. T5: the pseudo-object "Weierstrass cubic ∪ line x = 0" satisfies every slope-wise condition.
- **Outcome:** Conclusions hold but compute was flagged flawed. (1) R = (X^p−X)G + (Y^p−Y)H is false for w ≥ 2; the correct factor is ∏_{m∈M}(Y−m). (2) T5 sizes are 2p+1−t−k with k ∈ {0,1,2}, and the p = 7 exception is wrong; the window claim holds for p ≳ 61. T4 duplicates wave 1 "O", W3-supersat4 O4 and paper.tex l. 475. NOT SOLID as stated; the corrected T1, T2, T3 and T5 are proved.
- **Why it stopped:** Barrier: at cap 4, e = p + O(√p), so Bezout and resultant counts balance at leading order. No tool couples the vertical-pencil multiplicities with G.
- **Untried variants:** run T1 (Δ for e ≥ p−1) through the exact-case pipelines at q = 17 and 19 on upper-window cases (Δ can still bite for p ≤ 53); a two-point Rédei normalisation at P, P′ ∈ S whose compatibility E ∪ l_0 violates; a √p-precision bound on t2 + t3 via G(X,m) = U_m³V_m (tried in W16-nearcube, 2/3 barrier). Do not try more discriminant or resultant refinements for p ≥ 59.

### W9-triangle — Per-line standard equations kill the q = 11, s = 19 flag witness (Theorem A, Prop. B)
- **Wave / dir:** wave 9, `2026-12-10_wave9_construct_triangle/` (lead W9-triangle, `ref_W9-triangle_1/`)
- **Direction:** NO (lower bound, small q)
- **Method & exact parameters:** Per-line identity Σ_{X∈L}(b_j(X) − [|L∩S| = j]) = t_j − [|L∩S| = j], valid in any plane. Theorem A applies it to the W8 witness profile A = (4,3,0,5)×6, B = (5,1,1,5)×12, C = (6,0,0,6)×1, t = (90,15,4,24). The off distribution is forced, and a parity contradiction 2n = 17 follows. Prop. B: a typed linear space on 19 points with 43 blocks realises all S-internal data. C: CP-SAT and HiGHS, LP included, with flag + per-line rows at q = 11 (s = 18, 19, 20), q = 7 (s = 20) and q = 13.
- **Outcome:** SOLID for Theorem A (valid in every plane of order 11) and Prop. B: S-internal (triangle) invariants cannot exclude the witness. This corrects W8-flag's "counting weaker than geometry". C is solver-only: q = 11, s = 18 and 19 infeasible for all t3 (LP-infeasible); s = 20 survives at t3 ∈ {5, 14, 17, 20}; weak at q = 13. For PG(2,11) the result is subsumed by known bounds.
- **Why it stopped:** Small-q integrality only; no route to c ≥ 5.
- **Untried variants:** extract and check (with Fractions) the exact Farkas certificate of the LP at q = 11, s = 18 and 19; add the per-line rows to the level-2 verifier and to q = 17 and 19 SAT side constraints; S + tangent coupling layers (partial parallel classes) on the surviving `W9-triangle/sol_q11_s20_t5_p1.json`; the per-line layer combined with W8 off/off identities at q = 17 and 19.

### W10-polymult — Polynomial method with multiplicities equals Cantelli + O(1)
- **Wave / dir:** wave 10, `2026-12-10_wave10_status_polymult_q17/` (lead W10-polymult, `ref_W10-polymult_1/`)
- **Direction:** NO (method barrier)
- **Method & exact parameters:** Theorem A: two-valued S-measurable weights μ = b + c·1_S with single-shot line vanishing. A form of degree D−1 that vanishes to order μ must contain the line family 𝓛 = {V_L ≥ D}, and this succeeds only if 𝓛 is a threshold family with X − 1 − q(q+1)/(2X) < D ≤ |𝓛| ≤ X (X is Cantelli's bound). Corollary B: smallq_exact.py exhaustive for 11 ≤ q ≤ 31; corB.py for 25 ≤ q < 400 with 3 ∤ q. Prop. C: the DKSS top-degree/directions variant has multiplicity index J = 0. Prop. D: ℓ ∪ (·, C−1)-arc constructions; the p-adic relaxation is solvable at C = 1.
- **Outcome:** SOLID as an obstruction for the stated class (two-valued, single-shot, line-vanishing). Best margin on 11 real witness sets is 0. Gaps: the degenerate case (mean μ > q) for 32 ≤ q < 400 is not written out, and degen2.py did not finish; q ≥ 400 is only sketched.
- **Why it stopped:** Barrier proved for the class.
- **Untried variants:** multi-class μ via Σ_L V_L² = qΣμ² + M²; iterated line-removal; nonlinear dual weights, tested against the W8-flag pseudo-profiles. These are the only untested refinements. Also read Ball's 2015 book and Kiss–Szőnyi 2019 for novelty.

### W10-q17 — Cap-4 sets at q = 17 and 19: stabiliser bound, counting layer, cost estimate
- **Wave / dir:** wave 10, `2026-12-10_wave10_status_polymult_q17/` (lead W10-q17, `ref_W10-q17_1/`)
- **Direction:** NO (computer-assisted partial) / data
- **Method & exact parameters:** (A) Group-invariant SAT (gsat.py, calibrated on Klein q = 11) over conjugacy classes of PGL(3,q). New instances: 6 S3 at q = 17; 18 S3 and 426 C3×C3 at q = 19. All UNSAT with drat-trim VERIFIED, on top of earlier repo runs (prime ≥ 5, composite cyclic, C4, V4; run 47364859531). (B) The W8 flag model plus per-line realisability at q = 17 and 19. (C) Cost model for porting the q = 13 exhaustive pipeline.
- **Outcome:** SOLID for (A): every cap-4 blocking set of PG(2,17) or PG(2,19) has stabiliser of order ≤ 3. The 444 new DRAT proofs are not archived (hashes only; 9 re-verified). (B) is evidence: integer solutions at q = 17 for s = 30, 31, 43 and at q = 19 for s = 34, 47, so the windows [30,43] and [34,47] do not shrink. The dominant case 8-33 has pseudo-solutions with t4 ∈ {65, 66}. (C): about 2.4·10⁸ items and about 10¹⁰ CPU-h at q = 17; about 1.6·10⁹ items at q = 19.
- **Why it stopped:** Exhaustive q = 17 is out of reach. Six order-2/3 classes remain; job `compute/sym1719` was prepared but not dispatched (user approval needed).
- **Untried variants:** dispatch `compute/sym1719` (or a fixed-point split) to get a trivial stabiliser at q = 17 and 19; a counting/hand or targeted-SAT kill of 8-33 (t4 = 65, 66) and 9-36; a stronger normal form before re-estimating cost; 10-31 or 11-34 at q = 17 as a pipeline engineering test (about 1e3–1e4 CPU-h); archive the 444 DRAT proofs.

### W11-alon664 — Alon's #664 random-deletion mechanism transferred to planes; λ-fold pencil theorem
- **Wave / dir:** wave 11, `2026-12-10_wave11_alon664_green68/` (lead W11-alon664, `ref_W11-alon664_1/chk.py`)
- **Direction:** NO (relaxations) / barrier
- **Method & exact parameters:** (A) Reconstruction of #664: keep incidences with probability p and take a union bound. (B) The line-subfamily relaxation is trivial (C = 1). (C) Point deletion: first moment Σ_s N_C 2^{−s}. (D) Pencil lemma: P(uniform s-set blocks) ≤ 2(q+1)exp(−(q+1)e^{−C′}). (E) λ independently relabelled planes (a 2-design): cap ≥ (1−o(1))min{ln(λ/ln q), ln q}. bounds.py at q = 1009 gives thresholds λ = 106, 465, 2265 for caps 3, 4, 5. CP-SAT on λ-fold PG(2,5) (λ = 1, 6, 8) and PG(2,7) (λ = 2).
- **Outcome:** Logic flawed by three one-line gaps: (A) needs ln(pq); (E) needs ⌊C⌋; (E) needs C capped for large λ. Compute holds. After the fixes, (D)+(E) would be SOLID; likely folklore. Obstruction: one plane gives no per-candidate gain, so every route needs an entropy bound on N_C(Π,s). Does not reach λ = 1.
- **Why it stopped:** The gap is exactly the pencil loss: exp(−Θ(q)) against q^{Θ(q)} candidates.
- **Untried variants:** multi-pencil independence for a uniform Kq-set of AG(2,p) with r ≥ 3 parallel classes (Conjecture F, giving (E) for every λ → ∞); a literature check on common blocking sets of several planes; aligning (A) with remark191 (not yet fetched). Er81 itself was settled by Nie (see W13-rigid).

### W11-green68 — Green's Problem 68: grid transfer, Jacobian–Bohr arcs, tabu search
- **Wave / dir:** wave 11, `2026-12-10_wave11_alon664_green68/` (lead W11-green68, `ref_W11-green68_1/ec.py`)
- **Direction:** literature / NO-side barrier / data
- **Method & exact parameters:** Theorem A: reduction mod p of the grid [0,n−1]² with (n−1)² < p preserves collinearity, so the Grebennikov–Kwan / GGGKKP / KNS constructions transfer only at size k√p. Theorem B: a character of maximal order on J(F_p) of a smooth degree-D curve gives A ⊂ X(F_p) with ≤ D−1 points per line and density δ < 1/D (Weil + Erdős–Turán). Computation: tabu search (karc2.c) for large cap-C sets, C = 3 and 4, at p = 23..61; RANSAC curve fitting on cap-5 witnesses at p = 23 and 29.
- **Outcome:** Theorems A and B hold. A is folklore; B is classical for D = 3 and possibly new for D ≥ 4; such sets are never blocking (AGY). Compute flawed. The tabu search is below the elliptic-cubic baseline for C = 3 at every p tested (for example 23: 32 vs 33; 61: 58 vs 77), and below two conics for C = 4 from p = 29. The "crossover near p ≈ 31" was an artefact. The curve-fit numbers are not reproducible (no witness files; best_p29 is cap 6 with 91 points). Green's text was unread; PRIOR_ART marks it "[read]", an inconsistency.
- **Why it stopped:** No method for #1159. Counting/containers, Bonferroni and grid transfer are dead.
- **Untried variants:** obtain Green's manuscript; test conjecture C3 against "full conic + positive-density arc on a second conic" and the m_3(2,p) tables (23 at p = 13); rerun the curve-fitting with archived cap-5 witnesses (W16-cap5data has witnesses); a stronger large-arc search (exact or ILP) instead of tabu.

### W12-kahn — Random flag deletion barrier (Theorem R), Prop. U, Lemma N, weighted local search
- **Wave / dir:** wave 12, `2026-12-10_wave12_otherfamily_kahn_alon32/` (lead W12-kahn, `ref_W12-kahn_1/chk.py`)
- **Direction:** NO (barrier to plane-independent methods) / data
- **Method & exact parameters:** Theorem R: delete each flag with probability δ, keep ρ = 1−δ ≥ q^{−ε/3}; every transversal then has load > (1−ε)²ρ ln q / ln(1/δ). With δ = q^{−a}, a < 1/C, this gives c > C. Prop. U: m disjoint (1,C₀)-sets give c(H_δ) ≤ mC₀. Lemma N: nibble from a uniform layer. Computation: weighted local search ls2.c on PG(2,p) for p = 31, 61, 101, 151, 211 at ρ = 1, 0.9, 0.5; 120-s cap-5 runs.
- **Outcome:** SOLID but derivative (Alon's #664 argument with ρ → 1). C_alg = 6, 7, 8, 9, 10 at p = 31, 61, 101, 151, 211 (fit 2.07 ln p − 1.31). The cap-5 penalty plateaus at about 0.65p–0.98p; the search is non-monotone in the cap, so the floor is algorithmic. Lemma N constants are sloppy (needs K ≳ 54) and controls means only.
- **Why it stopped:** Known in substance; no positive lever.
- **Untried variants:** (1−q^{−a})-approximate planes that keep the exact pencil identities and have c ≥ f(a) ln q (closes the loophole); longer cap-5/6 local search for p ≤ 400, checking whether the violation floor stays ≤ αp with α < 1 (W2-amplif signal). W23 `lsinv` did invariant search at cap 7/8, not this violation-floor measurement. Also: a nibble/conflict-free matching theorem that uses the pencil identity.

### W12-alon32 — Alon Conjecture 3.2 (random half of PG(2,q)): first moment over minimal blocking sets
- **Wave / dir:** wave 12, `2026-12-10_wave12_otherfamily_kahn_alon32/` (lead W12-alon32, `ref_W12-alon32_1/`, `_2/`)
- **Direction:** NO (random-subset relaxation) / data
- **Method & exact parameters:** Lemma 1: line-trace concentration. Theorem A: counts of minimal blocking sets (ℓ∖O) ∪ T (≥ q^q − q·q!) and (ℓ∖{O1,O2}) ∪ T. Theorem B: a union bound on R ⊇ blocking set of size ≤ q+t. Prop. C: P(c(Π|R) ≤ C) ≤ o(1) + Σ M_C ρ^s. Data: CP-SAT counts of M̂_4 at q = 7, 8, 9 (capR.py, countR.py) and a run at q = 11.
- **Outcome:** Logic flawed; NOT SOLID as stated. Two claims withdrawn. (1) "Fails only because of cores" is false at the q log q scale, since spread minimal sets of size ≤ 3q ln q already blow up the first moment. (2) "Theorem B is the best bound" is false for prime q, where Blokhuis gives 3(p+1)/2. Theorem B is known (arXiv 2502.00549). Data: ΣM̂_4/|PΓL| ≈ 5.8, 4.6, 0.6 at q = 7, 8, 9. About 20% of small-q halves miss a line (capR.py silently drops these). Later superseded: Nie 2609.07736 proves the cap version at ρ = 1/2 without rigidity (W13-rigid).
- **Why it stopped:** Overclaims, then pre-empted by Nie.
- **Untried variants:** the rigidity conjecture M_C ≤ |PΓL|·2^{o(q)} for C = 4 (no longer needed for Alon, but still of interest for the q = 13 structure); CP-SAT counts at q = 11, 13 with more CPU (exact enumeration exists only for q = 5, 7, 8 in W13-rigid; q = 9 did not finish).

### W12-radon — Radon / dual line-weighting / p-adic lattice (A07)
- **Wave / dir:** wave 12, `2026-12-10_wave12_radon_flat/` (lead W12-radon, `ref_W12-radon_1/t.py`)
- **Direction:** NO (method obstruction)
- **Method & exact parameters:** P1: A invertible, so the two-valued Radon "rigidity" is tautological. P2: moment identities. P3: SNF of the incidence matrix for p ≤ 13 (lattice exponent p(p+1)); shift invariant t mod (p+1); mod p vacuous (line ∪ conic). P4: variance inequality for signed integer weights: cap 3 is impossible for q ≥ 5; at C = 4, E ≤ 6 + 9/(4q), so at most 3 defects. P5: the BBM Frobenius step fails at prime p. Scripts snf.py, verify_props.py (p = 7..17), relax.py, r2sat.py.
- **Outcome:** Logic and compute both flawed; NOT SOLID. The claim "mod-p² bivaluation equals the integer problem" is false: counterexamples f = Aδ_x + 1 and, at C = p, f = (p−1)Aδ_x + 1. Corrected statement: both values occur, Σf ≡ |T| mod (p+1), and C ≤ p−1. P1, P2, P4 and the P3 lattice part hold. rank_p A = (p²+p+2)/2 holds for every plane of prime order. Mostly known (Black–List, Chandler–Sin–Xiang, Béres–Illés).
- **Why it stopped:** A07 carries nothing beyond line-local counting.
- **Untried variants:** the genuine Z/p² method was tried in W13-galois and closed for weight-linear methods. Still open: SAT at p = 13 for signed cap-4 weightings with ≤ 3 defects (superseded by W13-signedsat's types A/B, still undecided at q = 13); a nonlinear mod-r identity (r | p+1) that sees the shift.

### W13-galois — Z/p² Galois-ring / p-adic polynomial method
- **Wave / dir:** wave 13, `2026-12-10_wave13_galois_signedsat/` (lead W13-galois, `ref_W13-galois_0/`, `_1/`)
- **Direction:** NO (method obstruction)
- **Method & exact parameters:** Th. 1: A^{-1}n is p-integral iff A^T n is constant mod p; w0 = (p+1)^{-1}·1 makes 1_K + w0 mimic a cap-C set, so weight-linear p-adic methods cannot prove even c ≥ 2. Th. 2: S is cap-C blocking (C ≤ p−1) iff |S∩ℓ| mod p ∈ {1..C} and S contains no line. Th. 3: Teichmüller lift of the Rédei polynomial mod p² with Witt carries. Checks on q11_cap4 and q13_cap5, 3000 random vectors per p for p = 3, 5, 7, and ranks for p ≤ 13.
- **Outcome:** Logic flawed, compute holds, novelty known (SNF: Lander, Black–List, Chandler–Sin–Xiang). NOT SOLID. Refuted lemma "|S| ≥ 2p": q11_cap4 has 21 < 22 points. Th. 3(iii) was only computed for p ≤ 13 (a general proof was supplied by a verifier). affrank.py exits silently. Correction to the dossier: only linearised F_p methods are blind; the exact F_p multiplicity Rédei form is not.
- **Why it stopped:** Weight-linear p-adic tools are proved useless; the direction is closed.
- **Untried variants:** a direct attack on Th. 2 ("type [1..C] mod p with no full line is impossible") with Szőnyi–Weiner stability for 1-mod-p sets extended to residues {1..C}, keeping in mind sets as small as about 1.9p; nonlinear mod-p² use of the 0/1 structure; a nonlinear mod-r identity with r | p+1 that sees Σn mod (p+1). Do not run q = 13 type-[1..4]-mod-p SAT: it is the original problem.

### W13-signedsat — Signed/integer relaxation of cap 4: terminal types A and B
- **Wave / dir:** wave 13, `2026-12-10_wave13_galois_signedsat/` (lead W13-signedsat, `ref_W13-signedsat_0..2/`)
- **Direction:** NO (lower bound via relaxation) / data
- **Method & exact parameters:** Integer weights m with all line sums in [1,4], in any plane. N23 = [q(6−E) + (a−1)(4−a)]/2. Lemma 1 (3 ∤ q, q ≥ 5): E ∈ {0,2,4}. Lemma 2: reduction moves lead to a true cap-4 set or to terminal type A (1_T − δ_x, |T| = 2q+1+a, 4 ≤ a ≤ (5+√(9+16q))/2) or type B (two holes, 4 ≤ a ≤ (5+√(9+8q))/2). Windows: A [31,36] and B [32,35] at q = 13; A [39,45] and B [40,44] at q = 17. CNF (cnfsig.py) with symmetry breaking (PGL(2,q) on the pencil at x; AGL(1,q) for B and C), CaDiCaL 1.9.5, Glucose, independent CP-SAT without symmetry breaking. Hole check on the known cap-5 sets.
- **Outcome:** SOLID (minor slip M−3 → M−4). q = 5: type A exists (a 15-point example, profile {1:10, 3:10, 4:11}); types B and C UNSAT. q = 7: types A, B, C UNSAT (CaDiCaL ×2, Glucose; no DRAT; the non-symmetry-broken runs timed out). q = 11, 13, 17 undecided. Hole check: at least 14/21 violated lines at q = 13 and 52/53 at q = 17, weak evidence since the cap-5 sets lie below the window.
- **Why it stopped:** Budget. At q = 13, type A is about as hard as the main campaign.
- **Untried variants:** DRAT-certify q = 7 types A and B; q = 11 cube-and-conquer on the pencil profile at x and on a; at q = 13 type A, a ∈ [4,9] with a = 4 profile forced to (5,2,…,2); an analytic attack on type A with a = 4 via Rédei (5-line at infinity, 2q affine points, 2 per vertical); implied constraints (each T-point lies on ≥ a−1 sum-4 lines; 3τ4 + τ3 = q²+3q+3 for a = 4) before any q = 13/17 run; classification of the E = 6 objects for 3 | q (order 9, non-Desarguesian planes).

### W13-rigid — Containers for C-arcs and random point deletion; prior-art alert (Nie 2026)
- **Wave / dir:** wave 13, `2026-12-10_wave13_rigid_kestenband/` (lead W13-rigid, `ref_W13-rigid_1/`); BARRIERS_INDEX row "Random-deletion design version"
- **Direction:** literature / NO (random relaxation) / data
- **Method & exact parameters:** Read Nie arXiv:2609.07736 Thm 1.2 (containers + Janson; random half; transversal meets a block in ≥ log n/(100 log log n) points). Thm A: C-arc containers in any plane, |𝒞| ≤ exp(A q^{1−1/C} log² q), each container of size ≤ C(1+ε)²q. Thm B: point deletion with q^{−a} ≤ η, a < 1/C, gives c(Π|R) > C. Prop. R: the rigidity threshold. Obstruction V: container counting reaches only ρ < 1/4 (K = 4), or ρ < 0.385 with K = 3. Exact enumeration of minimal cap-4 sets M_4 (enum.c, enumR.c) at q = 5, 7, 8; q = 9 did not finish.
- **Outcome:** Er81 (design version of #664) and the cap form of Alon Conj. 3.2 at ρ = 1/2 are solved by Nie; the W12-alon32 rigidity step is moot. Thms A and B hold (the q^{1−1/C} exponent is a small genuine sharpening over Nie's q^{1−1/(C+1)}). Cor. B′ "√n + O(1) blocks per point" is false (should be √n + Θ(n^{(1−a)/2})). Expected minimal cap-4 sets in a random half: 70.6 (q = 5), 1010 (q = 7), 598 (q = 8), reproduced to every digit. NOT SOLID as stated; novelty known.
- **Why it stopped:** Pre-empted. It concerns random subsets only, where c(Π|R) ≥ c(Π) is trivial.
- **Untried variants:** Nie's Conj. 4.1 (Θ(log n)) via containers that also encode tangent and pencil information; the q = 9 M_4 enumeration (low priority); the dossier and PRIOR_ART corrections for Nie (repo edit; check whether already done).

### W14-segre-glt — Weighted Menelaus–Wilson identity / generalised tangent lemma GLT_{n0} (Segre route, dossier A14)
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-segre)
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:** T1 is a weighted Menelaus–Wilson identity for any integer weight on PG(2,q), q odd. T2 is GLT_{n0}: for a triangle in S whose sides are n0-lines, F_A(C)F_B(A)F_C(B) = (−1)^{s+1}F_A(B)F_B(C)F_C(A), with the side correction E/λ. For n0 = 2 this is the D-form; for arcs it is Segre's lemma. T3 shows both sides are homomorphisms Z^{points} → F_q^*, so the identity is linear in the weight mod q−1. T4 is a degree barrier: (a) n0 = 2, Σ_A h_A = s(s−q−2)+2N_1, with average h_A ≥ (q−1)/2 for prime q (Blokhuis) and q−O(√q) for C = 4; (b) any n0, average h_A ≥ (q−2C)/C³; (c) vertex interpolation needs N2(A) ≥ h_A+2. Checked with random representatives at q = 5, 7, 11, 13 (1152 / 694 / 294 / 122 triangles), on the repo witnesses, best_p11/17/19, and line∪conic and conic∪tangent at p = 7, 11, 13. Scripts: glt.py, gltn0.py, ref t.py / chk.py.
- **Outcome:** The mathematics holds (T1–T4(a,b)), with 0 failures. Compute was flawed in two minor places: the T4(b) minimum is m·q·(q−m) − 1/4 with m = n0−1 (the stated bound is weaker but still valid), and "h_A ≥ 14 on witnesses" is false at q = 7 (min 9). SOLID after these two corrections. Novelty: the n0 = 2 form is Ball–Csajbók (arXiv 1711.10876, Lemmas 2 and 4). The n0 ≥ 3 form, T3 and T4 are elementary.
- **Why it stopped:** Barrier. F_q^*-valued multiplicative identities are weight-linear (the same class as W13-galois), so they are blind to integer relaxations. The only non-linear lever is interpolation, and the envelope degree is Θ(q) for cap-C sets. A14 is closed.
- **Untried variants:** An upper bound on N2(A) (2-secants through a point) for cap-C sets; even this would only rule out an interpolation proof. Segre-type identities valued in non-linear invariants at primes dividing p+1 (the suggestion carried over from W13-galois). A rigorous n0 ≥ 3 version of T4(c). Combining GLT with W14-tangents-M3 congruences, i.e. identities taken mod 3 instead of mod q−1.

### W14-tangents-identity — Tangent–defect identity and "dual two-character" claim (A22/A08)
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-tangents)
- **Direction:** NO (lower bound): reduction
- **Method & exact parameters:** (R) every cap-C blocking set contains a minimal one. (T) (C−1)·#tangents(X) = C(q+1) − s − q·1_S(X) − Σ_{j=2}^{C−1}(C−j)b_j(X). For C = 4: a1 = (3q+4−s−δ)/3 and b1 = (4q+4−s−δ)/3. Claimed: the dual tangent set T is dense (~2/3) and is two-character iff S has type (1,4), with gap q/3. Translation via Blokhuis–Brouwer/Jamison. Brute-force check in PG(2,4) by the reviewer (ref t.py).
- **Outcome:** (R) and (T) hold; (T) holds at every point tested. The "iff" is FALSE: the Baer subplane (s = 7) and the Hermitian unital (s = 9) in PG(2,4) are counterexamples (type (1,3), gap 2). Only type (1,4) ⇒ two-character holds. The Jamison step is valid only in Desarguesian planes. Logic and compute were both flawed, so NOT SOLID.
- **Why it stopped:** Tangent data is an affine image of the defect data (2- and 3-secants), so a "self-similar / induction on the tangent set" route does not exist. The lead was folded into A03 (defect configurations).
- **Untried variants:** None that are useful by themselves. If revisited, use tangent data only together with defect-configuration routes (W16-nearcube, W17-halfwindow).

### W14-tangents-M3 — Mod-3 congruences for cap-4 sets (t2, t3) and non-existence of type (1,2,4) for q ≡ 2 mod 3
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-tangents)
- **Direction:** NO (lower bound): partial theorem
- **Method & exact parameters:** From the standard equations, for cap 4: t2 ≡ C(s,2) and t3 ≡ 2(s(q+1) − N − C(s,2)) (mod 3). Consequences: t3 ≥ 1 when q ≡ 2 (mod 3), and no set of type (1,2,4) exists in any plane of order q ≡ 2 (mod 3). Checked against the Klein set (t3 = 28 ≡ 1), the unital, and counting_scan.txt.
- **Outcome:** Correct, with complete proofs (M3a–d); the exact statements were not found in the literature. (M3b) is a two-line, folklore-level consequence. It explains why the W8-flag family for p ≡ 2 needed type (1,3,4).
- **Why it stopped:** Finished (small lemma). It gives congruences only and bounds nothing.
- **Untried variants:** Congruences mod other small primes (mod 2 or mod 5 analogues for cap 5 via (C−1)). Combining with W19 "global arithmetic ingredient" targets, e.g. a mod-3 load stability (see W16-nearcube untried variants). Using (M3) as extra constraints in SAT/LP (W14-tangents-A22count / W14-tangents-A22sat).

### W14-tangents-A22count — Moment (counting) relaxation feasibility scan for restricted types
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-tangents, scan.py, counting_scan.txt)
- **Direction:** NO (lower bound): data
- **Method & exact parameters:** Moment relaxation (the standard equations) for cap-4 sets of type (1,3,4) and type (1,2,4) at all primes in [5, 400]. Output is the feasible s-ranges per prime.
- **Outcome:** Type (1,3,4) is feasible at all primes tested. Type (1,2,4) is feasible exactly when q ≡ 1 (mod 3), consistent with (M3b). No contradiction.
- **Why it stopped:** Counting relaxations cannot exclude; this was later explained by W19-charfilter-barrier.
- **Untried variants:** Adding (M3) congruences plus integrality jointly in an integer program per prime. The same scan for cap-5 types (1,j,k,5). A positive-characteristic Hirzebruch-type inequality for (1,3,4) sets, which are Sylvester–Gallai-free blocking sets (suggested; partly addressed by W20-bmy-B1B2 but not for (1,3,4) specifically).

### W16-nearcube — Near-cube extraction G_m = U_m³V_m for cap-4 Rédei polynomials (A03)
- **Wave / dir:** wave 16, 2026-12-10_wave16_nearcube_ratio_cap5data (W16-nearcube)
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:** Rédei polynomial R = (T^q−T)G + (M^q−M)H, with d = s−1−q, 3 ∤ q, and ℓ∞ tangent at P0.
  - Lemma 0: the defect lines of a cap-4 set are not all concurrent (mod-3 argument).
  - Lemma A: exact cube extraction (r_k(m) = 0 ⇔ cube; more than d cube fibres ⇒ G = U³).
  - Corollary B: on a tangent, at most s−q−1 clean points.
  - Prop C: ord_m Res_T(G, G_T) = t3(m) + 2t4(m) exactly. This excludes only s ≲ 1.69p; that figure is a ceiling on the method.
  - Prop D: the Wronskian gives Res(G, G')², nothing new.
  - Prop E: the subresultant family is vacuous for p ≥ 67 in the cap-4 window (threshold at 61/67, checked numerically up to 2000).
  - Data: 501 cap-4 sets (p = 5, 7, 11; really 200/300/1) and 8414 (set, tangent) pairs.
- **Outcome:** SOLID obstruction (logic and compute hold). A03 is not proved. The Prop C inequality is in paper.tex Lemma Δ (Weiner; Szőnyi–Weiner); Prop E is the Szőnyi–Weiner gcd lemma. Corollary B, Lemma 0, Prop D and the vacuity threshold appear new. Later correction (W17): the Prop C "exactness" fails at d = p−1 (12 vs 7 at p = 5; 22 vs 19 at p = 7).
- **Why it stopped:** The 2/3–3/4 barrier. All resultant / Wronskian / subresultant / inflection counts on G = 0 are stuck. The difficulty is robust extraction despite Θ(p) defective directions.
- **Untried variants:**
  - A stability theorem "loads in {0,3} mod 3 except on ≤ 3p lines", à la Ball–Blokhuis–Mazzocca or Szőnyi–Weiner stability (Adv. Math. 2014), with O(p) exceptional lines.
  - A proof that a global G = U³V with deg V = O(1) is impossible ("probably easy", still missing).
  - Data at p = 13–31 (p = 11 had a single set).
  - Robust extraction combined with W14-tangents-M3.

### W16-ratio — Rédei-foliation ratio conjectures C1/C2 and p_g bound on the Ekedahl quotient
- **Wave / dir:** wave 16, 2026-12-10_wave16_nearcube_ratio_cap5data (W16-ratio); also 2026-12-10_wave2_pclosed
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:**
  - (0) Test C1/C2 on the dual-Hesse set S12 of PG(2,7) (cap 4, s = 12, d = 4). Result: the 10 affine 2-secant duals have ratio −1; the foliation is p-closed with v^p = f·v and deg f = 18. Recomputed with sympy in 3 normalisations.
  - (1) Prop U: for a p-closed foliation of degree d with an invariant line, p_g ≤ Σ_{j≤N}(⌊j/p⌋+1) = N²/(2p) + O(N), with N = (p−1)(d−1)−3. Sanity check on Hesse: bound 27, actual 6.
  - (2) Sandwich against nodal pencils (W3-ratio12 Thm 4, conditional): p_g = (p−1)d(d−2)/8.
  - (3) Zariski models z^p = A^σ(B^σ)^{p−1} are non-normal.
  - (4) Coverage: the method covers only s ≤ 2p.
- **Outcome:** SOLID. C1 and C2 are false (this duplicates W3-ratio12). Any (p,d)-only p_g bound misses the cap-4 threshold ≈ p³/36 by a factor ≥ 4.5 (Prop U is a factor 18 above). The method misses s ≥ 2p+1, about half the window. Prop U novelty unknown (Blass–Lang 1987 and Ekedahl 1987 not accessed).
- **Why it stopped:** Barrier; the route was deprioritised and the p_g/Ekedahl/Zariski route closed.
- **Untried variants:** Compute χ(O_Y)/(p·d²) on Rédei-type families for p = 11..23, and drop the route unless the ratio is well below 1/36. Rédei-specific input (the s invariant F_p-lines, the vector field W = (T^p−T)∂_T + (m^p−m)∂_m) to cut p_g. Normalisation of the Zariski models before applying the Blass/Lang/Ganong formulas.

### W17-abc — Mason–Stothers / Davenport / Brownawell–Masser on near-cube Rédei factors (A12)
- **Wave / dir:** wave 17, 2026-12-10_wave17_abc_halfwindow_affine (W17-abc: a1, a2, a3, run3, run4.py)
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:**
  - (P1) The pencil identity λ^{p−1} − μ^{p−1} = ∏(λ − tμ) is the equality case of char-p Mason.
  - (P2) Three-term coprime relations among the G_m force Σ e_{m_i} ≥ 6, with e = 2t2 + t3; the average e is ≤ ~6 and dependent triples are rare.
  - (P3) Lemma D_k (Davenport-type): data sit at the generic upper end. 0 violations of D₃; D₄ slack up to 25 at p = 29.
  - (P4) Brownawell–Masser and Voloch bounds with n ≥ 4 terms are vacuous.
  - (P5) Full Riemann–Hurwitz over p fibres gives only s ≥ 5p/3 − O(1).
  - Data: cap-4 sets at p = 5/7/11 (200/300/1).
- **Outcome:** The obstruction is reliable but compute was flawed on cosmetics (the p = 5 share is 75–77 %, not ~67 %; the "p triangular" reason is wrong; p = 11 coverage is a single set). NOT SOLID strictly. A12 is closed.
- **Why it stopped:** The 2/3 barrier (the same as W16-nearcube): abc on the Rédei curve is a weakened Riemann–Hurwitz.
- **Untried variants:** A rational function on Γ (or on Γ_α: G + αH = 0) with three fibres all dominated by triple contacts. This is the only abc idea not excluded; test numerically whether one exists (the heuristic says none).

### W17-halfwindow — Closing A03 on s ∈ [2p − 2√p, 2p] (squarefreeness of G, discriminant accounting)
- **Wave / dir:** wave 17, 2026-12-10_wave17_abc_halfwindow_affine (W17-halfwindow: dich, disc, corb.py)
- **Direction:** NO (lower bound): partial theorem plus obstruction
- **Method & exact parameters:**
  - Thm 1: (a) s ≤ 2p ⇒ G squarefree for every choice of (P0, ℓ∞); (b) s ≤ 3p ⇒ G = A·B², with B a product of parallel F_p-lines, and B ≠ 1 ⇒ s ≥ 2p+2 (corrected). Proof via Homma–Kim plus a pencil count.
  - Cor 2: "graded Lemma A" refuted.
  - Prop 3: (2dp − 2t2′ − t3′)/3 ≤ Σ ord_m Disc_T G ≤ d(d−1). This works only for s ≲ 5p/3, with slack ≈ p²/3 in the half window; Stöhr–Voloch is weaker (a 1/2 barrier).
  - Prop 4: Corollary B is nearly vacuous (≤ 3 clean points at p = 11, d = 9).
  - Checked on ~8,400 (set, tangent) pairs; Klein: Σ ord Disc = 58 against 72.
- **Outcome:** Logic and compute hold, but the core is already paper.tex Lemma Δ (ii) (for e ≤ p−2, under minimality). New: the edge case s = 2p, no minimality assumption, and the B ≠ 1 description. For s > 2p, G is not unique (2 cases with a (T+2)² factor). No part of the window is closed.
- **Why it stopped:** The 2/3 barrier. The global cube part of G is trivial; near-cubeness is fibre-wise only.
- **Untried variants:** Bound the non-rational part E(M) of Disc_T(G) (degree ~p²/3) via the p-closed foliation or H. W18-nonrational showed this is equivalent to rational counts, so the variant is now closed. Excluding the smooth Rédei-curve case (see W18-nonrational).

### W17-affine-values — c_aff(AG(2,q)) exact values, counting window and correspondence lemma (E03)
- **Wave / dir:** wave 17, 2026-12-10_wave17_abc_halfwindow_affine (W17-affine: ag.py, sat_aff.py, verify.py, profile.py, wit)
- **Direction:** NO and YES (both): partial theorem plus data
- **Method & exact parameters:**
  - (A) Exact values c_aff = 2, 3, 3, 4, 4, 4, 4 for q = 2, 3, 4, 5, 7, 8, 9, with human proofs of the lower bounds (parity at q = 5) and witnesses over GF(4), GF(8), GF(9). Brute force over all 2^{p²} subsets for small cases (2,522,200 cap-4 sets in AG(2,5)).
  - (B) Counting: Σ(i−1)(C−i)t_i = −s² + (Cq+C+1)s − C(q²+q). C = 3 is impossible for q ≥ 6. For C = 4: 2(t2+t3) = 6q + 25/4 − (s − 2q − 5/2)².
  - (C) Correspondence: projective cap C is the affine problem with one relaxed parallel class, so c ≤ c_aff + 1 in every plane.
  - (D) Cap-4 affine sets of Jamison size 2p−1 exist at p = 5, 7.
  - Heuristic witnesses: ≤ 5 for p = 17, 19 and ≤ 6 for p = 23, 29, 31.
- **Outcome:** Compute holds; logic flawed but repairable:
  - "type (1,4) never occurs" was justified only for q = 3^1..3^4 (the review supplies a general proof: m² = 24q + 25 gives 3 ∤ m, contradicting s ≡ 1 mod 3);
  - Jamison's bound is Desarguesian only;
  - c_aff ≤ c+2 holds only in PG(2,q).

  The core is SOLID after the repairs. Partly overlaps W1-E01-affine (same values at q = 2, 3, 5, 7).
- **Why it stopped:** Not a reduction. Closing affine cap 4 gives only c(PG) ≥ 3. Jamison stability is false for small q and circular for large p.
- **Untried variants:** Treat affine cap 4 and projective cap 4 (one relaxed class) as one family, via a bivariate lift W(T,M) of degree ~p/3 that is not a factor of G. Affine values at q = 16, 25, 27. A non-Desarguesian affine comparison.

### W17-affine-sat11 — Deciding c_aff(AG(2,11)), c_aff(AG(2,13)) ∈ {4,5}
- **Wave / dir:** wave 17, 2026-12-10_wave17_abc_halfwindow_affine (W17-affine: cases.py, cases11.txt, cases13.txt, cp.py, cp11.txt, run11/run13.txt, ls.c)
- **Direction:** NO (lower bound): failed search (undecided)
- **Method & exact parameters:** Split on the orbit of an initial 4-point configuration on a 4-line (p = 11: 4 orbits ((0,1,2,3):55, (0,1,2,4):110, (0,1,2,5):110, (0,1,3,4):55), total 330). SAT plus CP-SAT at 300 s per case; case (0,1,2,3) was UNKNOWN at 300 s. About 12 + 10 CPU-min of SAT, 60–70 CPU-min overall against a 40-min budget. Local search ls.c found cap-5 witnesses.
- **Outcome:** Both remain in {4,5}; cap-5 witnesses exist; cap 4 is undecided.
- **Why it stopped:** Budget.
- **Untried variants:** Split each orbit case further on s ∈ [21, 33] and on a second 4-line; DRAT-check with drat-trim. Use a different first split (by size s first, then orbit). Kissat or CaDiCaL with cube-and-conquer (march_cu). Exploit the (B) window of W17-affine-values to fix t2 + t3 ≤ 3q+3 as a constraint.

### W18-nonrational — Exact accounting for the non-rational part of Disc_T(G)
- **Wave / dir:** wave 18, 2026-12-10_wave18_nonrational_pseudoG (W18-nonrational: base, an1..an4.py)
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:**
  - Theorem 1: deg E = N − d(p+1−d) − Δ∞ − ε, where Δ∞ = d(d−1) − deg D ≥ 0 and ε = Σk_m − Σ(x−2) ≥ 0 (Newton polygons).
  - Cor 2: cap-4 closed forms 2(t2′+t3′) = 2p + δ + V − δ² and 3·slack = p² + (4δ−1)p + 2δ² − 2δ + V − t3′.
  - Thm 3: the Γ·H dual-lines identity is Bézout-tautological; Frobenius gives no degree information; Stöhr–Voloch, Homma–Kim and Weil are implied by Riemann–Hurwitz, with margin ~2p²/3.
  - Obstruction 4: on Klein at p = 11 (84 tangents), Γ is smooth of degree 9, genus 28, with E squarefree of degree 14 = 41 − 27.
  - Checked on 8414 pairs.
- **Outcome:** The core identity is verified, but the result is NOT SOLID (logic and compute flawed):
  - the hypothesis D ≢ 0 is unstated;
  - the top-form characterisation is wrong at d = p−1 (use the quotient by T^p);
  - Thm 3(d) needs Γ smooth and absolutely irreducible;
  - the claim "ε = Δ∞ = 0 ⇒ E squarefree at p = 5, 7" is false: at p = 5, S = {1,4,5,6,8,13,16,20,24,30} gives E = (x²+4x+1)² with Γ smooth (6 pairs affected);
  - Obstruction 4 is heuristic.

  Folklore-level novelty.
- **Why it stopped:** Barrier. deg E is a disguised function of rational counts; the W17-halfwindow route is closed.
- **Untried variants:** Non-existence of a smooth or mildly singular Rédei-type curve whose p rational vertical fibres are near-cubes with Σ deg V_m = O(p). Measure how often Γ is smooth for random blocking sets of size ~2p at p = 13..31 (cheap, not done). Proving D ≢ 0 (repeated higher-degree factors).

### W18-pseudoG — G-only (pseudo-Rédei) relaxation of A03: exactness Theorem A and relaxations B1/B2/L0/L1
- **Wave / dir:** wave 18, 2026-12-10_wave18_nonrational_pseudoG (W18-pseudoG: core, pipeline, level0, level1_sat, verify_level1, codedim.py; level1_*.json)
- **Direction:** NO (lower bound): theorem / reduction
- **Method & exact parameters:**
  - Theorem A: (R) Rédei type, (S) fibres split with multiplicities ≤ C−1, (V) vertical condition with integer y_a, and (ii) the second standard equation together hold iff G comes from a unique S, with w = (π − s)/p.
  - B1: (R)+(S) ⇔ e+1 is a mod-p codeword of the non-vertical Radon image (dimension p(p+1)/2).
  - B2: (R)+(S)+(V) ⇔ an integer signed weighting with excess E < 7 at C = 4.
  - L0: the infinite family G_p = ∏_{x≠0}(T + xM − x²) satisfies (R)+(S) and fails integer (V).
  - L1: (R)+(S)+(V) without (ii) is realised at p = 5 and 7 by SAT.
  - Theorem A checked on q7_cap4 (23 tangents), q11_cap4 (84), q13_cap5 (71), two q7 test sets and 1033 random cases.
- **Outcome:** Theorem A is confirmed (near-tautological, since AAᵀ = pI + J). B1 "⇐" is FALSE without the integer row sums Σ_c e_{m,c} = d. Counterexample w = 1_{x=0} + 1_{y=0} at p = 5, 7, 11. NOT SOLID strictly; Thm A + B2 + L0/L1 are sound. No G-only barrier exists.
- **Why it stopped:** Equivalent to the original problem.
- **Untried variants:**
  - The "multiplicity patterns only" relaxation (fibre multisets without root positions), testing L0 and random codewords against the W16/W17 inequalities.
  - The W13-signedsat holes-only signed weightings (types A/B) at p = 11, s = 2p+1+a with a ≥ 4, by cube-and-conquer with DRAT.
  - The p = 7 holes-only CP-SAT run with a longer limit (it was UNKNOWN at 120 s).

### W19-charfilter-barrier — Specialisation barrier for polynomial-in-q LP/SDP/Positivstellensatz systems
- **Wave / dir:** wave 19, 2026-12-10_wave19_charfilter_proofmining (W19-charfilter: matroids.py, counts_456.json, counts_7.json, count.c)
- **Direction:** NO (lower bound): barrier theorem
- **Method & exact parameters:**
  - Theorem 1 (Tarski–Seidenberg): any finite system with coefficients polynomial in q that is satisfied by the counts of a real cap-4 set in PG(2,3^r) for infinitely many r is feasible for all large real q. Input: cap-4 sets exist in PG(2,3^r), r ≥ 2 (Bruen–Fisher 1974).
  - Prop 2: for simple rank ≤ 3 matroids on ≤ 6 points, the realisation counts are integer polynomials in q.
  - Cor 1: the barrier applies to type-aggregated SA/Lasserre/flag systems on ≤ 6-point types and to real-type profile LPs (W5-sdp, W6-arith, W8-flag, A03-LP). It does not apply to orbit-level or integer-type systems.
- **Outcome:** SOLID (logic, compute and novelty-not-found all hold; probably folklore).
- **Why it stopped:** Finished (barrier). It explains why all earlier LP/SDP attempts were feasible.
- **Untried variants:** Prove 7-point polynomiality for odd q, extending the barrier to k = 7. Escape routes still untried: integer-type profile LPs, orbit-level (cross-ratio) systems, and k = 8 flag-SDP restricted to the MacLane/AG(2,3) family, exploiting its 2-vs-1 count at q = 7, 13.

### W19-proofmining — Mining DRAT certificates for local characteristic-sensitive lemmas
- **Wave / dir:** wave 19, 2026-12-10_wave19_charfilter_proofmining (W19-proofmining: localext.py, triv13.py, mine7b.py, *.short, controls.json)
- **Direction:** NO (lower bound): obstruction plus tooling
- **Method & exact parameters:**
  - Theorem LE: any ≤ 6-literal configuration (no 5 collinear points of A) extends to a partial cap-4 set in any plane of order q ≥ 11 (q ≥ 10 suffices).
  - Theorem G: every refutation uses the upper-bound constraint of every line. The size clause holds only in PG(2,q), or planes with an oval and an external line.
  - Mining of short DRAT-learned clauses:
    - PG(2,13) case 11-34: 103,151 clauses; frame-aware top-10 share 3.7 %; frame-free top-10 share 52.8 %, all characteristic-generic.
    - PG(2,7), s = 17 (partial run): 60.6 % concentration from single-line artefacts.
    - PG(2,11): no verdict. q = 16: no control set.
  - Adversarial test: 3000 trials at each of q = 11 and 13. About 50 CPU-min.
- **Outcome:** LE and G-main are SOLID in any plane, G-size only in PG(2,q). Logic was flawed as stated. Trivial or folklore-level. Mining statistics are evidence only (no drat-trim). The only characteristic signal came from cross-ratio symmetry-breaking artefacts.
- **Why it stopped:** Barrier: refutations are global; bounded local queries cannot be UNSAT at p = 17 or 19.
- **Untried variants:** Mining LRAT/UNSAT cores over line groups for GLOBAL objects (which pencils or parallel classes are used; implicit power-sum identities). Local queries including frame units or symmetry-breaking clauses, or configurations of more than 6 literals. The p-uniform idea: for an LI-secant with |A| = p+9, test whether the triple-direction identities f_k(m) = 3·p_k(r1,r2,r3), k ≤ p−2, derive T3 (≤ 2 triple points), by elimination at p = 13, 17, 19.

### W20-bmy-B1B2 — Weighted orbifold BMY identity and the "r = 4 neutrality" barrier
- **Wave / dir:** wave 20, 2026-12-10_wave20_bmy_gadgets (W20-bmy: orb.py, orb2.py, verify_identity.py, barrier.py)
- **Direction:** NO (lower bound): barrier
- **Method & exact parameters:**
  - B1: on the blow-up of P² at points of multiplicity ≥ 3, with arbitrary real weights a_i on lines and b_p on exceptional curves, G = 3e_orb − (K+D)² is written exactly. Quadruple points enter only through squares.
  - The uniform optimum is t2 + (3/4)t3 ≥ n + Σ(k²/4−k)t_k, with t4 coefficient 0 (Hirzebruch / Bojanowski / Langer; known).
  - B2: for non-uniform weights with n > 4Δ2 + 4, the bound D_H ≥ |w|²/(n − 4Δ2 − 4) implies every inequality in the family. The family covers Kummer covers, Langer local numbers, Bojanowski–Pokora, Pokora's curve inequality and log-Bogomolov.
  - Instance: the PG(2,27) cap-4 set with n = 54 and (t2, t3, t4) = (27, 52, 208) has D_H = 12 > 6.03 (exact non-uniform minimum 8.40). Checked to ~1e-13.
- **Outcome:** SOLID. Every Chern-number inequality of this family is blind to 4-points and passes the char-3 set.
- **Why it stopped:** Barrier.
- **Untried variants:** Effective multiplicity above lc 1/2 at 4-points via auxiliary branch curves (done in W21-covers) or non-abelian covers (W21-covers, reduced to the base). Open question Q: is there no complex arrangement with n → ∞, multiplicity ≤ 4 and t2 + t3 = O(n)? Melchior settles it over R; no Chern inequality touches it; not attacked. Testing whether any inequality has a positive t4 coefficient on the Klein/Hesse/q = 27 data.

### W20-bmy-liftA — Theorem A (Hirzebruch in char p for W_2-liftable arrangements) and liftability census
- **Wave / dir:** wave 20, 2026-12-10_wave20_bmy_gadgets (W20-bmy: hensel.py, run1.out, out_ann_*.json.txt)
- **Direction:** NO (lower bound): partial theorem plus data
- **Method & exact parameters:** Theorem A: for p ≥ 5, |S| ≥ 10 and S cap-4, if the dual arrangement lifts to W_2(F̄_p) then t2 + (3/4)t3 ≥ n (via Langer Thm 6.2). The W_2-smoothness of the tame Kummer cover is only sketched. First-order liftability was tested on 721 sets (501 stored cap-4 sets and 220 annealed, p = 5..17) with Hensel lifting to Z/p⁷ along one path.
- **Outcome:** Vacuous for A03: it gives only the window s ∈ 2p + 1.5 ± √(2p−1.75). Every Hirzebruch violator is non-liftable. At p ≥ 11 the only liftable set is the Klein profile (0, 28, 21). The incidence Jacobian always has full rank 2n−8. Caveats: Klein violates log-Bogomolov t2+t3 ≥ 1.5(n−1) (needs semistability); "W_2-liftable ⇒ char 0" is empirical (one Hensel path).
- **Why it stopped:** Vacuous (a window, not a contradiction; only char-0 reductions lift).
- **Untried variants:** Prove "infinitesimally rigid + lifts to all Z/p^k ⇒ Q_p-realisable". Explore multiple Hensel branches. Run the liftability census at p = 19..43 (only up to 17 here). Write out W_2-smoothness rigorously.

### W20-gadgets-theory — Minimal char-p-only configurations k(p); local genericity G2
- **Wave / dir:** wave 20, 2026-12-10_wave20_bmy_gadgets (W20-gadgets: real.py, realabs.py, zint.py, decode.py)
- **Direction:** NO (lower bound): barrier (known)
- **Method & exact parameters:**
  - (A) A k-point configuration realisable over F̄_p but not over C has p | N_K with log|N_K| ≤ exp(Ck log k) (Krick–Pardo–Sombra Nullstellensatz). Hence k(p) ≥ c·loglog p / logloglog p.
  - (B) #{p : k(p) ≤ k} ≤ exp(C′k² log k).
  - (C) Every sub-configuration of fewer than k(p) points is C-realisable, so G2 holds trivially.
  - (D) Decoding of the 11-point char-7 gadget in the 16-point cap-4 set of PG(2,7): a = −1/2, Res = 7.
- **Outcome:** Logic holds. (A) is Bell–Funk–Kim–Mayhew (arXiv 1802.10262 Thm 2.2); the upper bound k(p) ≤ 2log₂p + 6 is Brylawski 1982. (B) and (C) are easy corollaries. Known. G1 (k(p) ≥ c log p / loglog p) remains unproven.
- **Why it stopped:** Known barrier: local genericity separates nothing.
- **Untried variants:** Restricting to configurations whose lines carry ≤ 4 points (the only genuinely open variant; data tiny, k ≤ 10–12 for p ≤ 19). Closing the loglog p vs log p gap. Global invariants only (done in W21-height). Checking whether the q = 27 set contains Reid R9 (optional, not done).

### W21-covers — Curve-augmented orbifold BMY (rich conics/cubics) and non-abelian covers
- **Wave / dir:** wave 21, 2026-12-10_wave21_covers_height (W21-covers: ident.py, conicq.c, formalG.py, nefcheck.py, kfull.py, klein_conics.json, q27_rich.txt)
- **Direction:** NO (lower bound): obstruction
- **Method & exact parameters:**
  - (I) Exact identity for G with a boundary of weighted smooth curves; checked in exact arithmetic on 300 random configurations.
  - (II) Richness criterion: ρ_j = 3d(d−1) + a(dn − 1.5 I_j) < 0. For conics this means passing through more than ~n/3 + 1 quadruple points.
  - (III) Klein: 21 rich conics through 8 quadruple points; 695,422 smooth conics, max I = 32. Hesse: pencil members.
  - (IV) At q = 27: 14,348,178 rank-3 conics (mean 38.54, max 85); 26 conics of weight 85 give a formal G = −29.5.
  - (V) Conditional inequality with a positive t4 coefficient.
  - (VI) Non-abelian covers.
  - (VII) Reduction lemma.
- **Outcome:** NOT SOLID (logic and compute flawed). Errors:
  - the Hesse closed form is wrong at v = 0 (G ≥ 0 survives);
  - Klein neutrality is only formal (tangent conic pairs, not SNC);
  - (VII) is false (x² − p·yz);
  - (V) lacks nefness and the 3-point squares, and needs m ≥ (1/3+ε)n;
  - the q = 27 "violation" is an artefact: all 26 conics are tangent to line L0 at p0 and pairwise tangent there (modelling this gives −60.7 at non-nef weights).

  (I) and (VI) are solid; (I)/(II) specialise Langer.
- **Why it stopped:** Escape from r = 4 neutrality needs rich low-degree curves with I_j > (2/3)dn + 2d(d−1). Nothing forces them to exist.
- **Untried variants:** A combinatorial mechanism (Pascal / Cayley–Bacharach) forcing rich smooth conics with transversal residual intersections in every lift of a near-(1,4) set. Rich cubics (only conics were computed). Properly modelling tangencies (non-SNC log resolution) at q = 27 with nef weights. Rich-conic counts on cap-4 sets at primes p = 13..31.

### W21-height — Characteristic set χ and height N_S of the whole matroid M(S); transfer lemma
- **Wave / dir:** wave 21, 2026-12-10_wave21_covers_height (W21-height: drv_base.jsonl, drv_cap5.jsonl, transfer.py, modcheck.py, gensat.py, allq.log)
- **Direction:** NO (lower bound): data plus elementary lemmas
- **Method & exact parameters:**
  - Computed χ(M(S)) and N_S (generator of I ∩ Z) for 158 near-critical sets.
  - Lemma 1 (transfer): U_m = U_n + (m−n)(m+n+1−s), so the matroid is blocking in order m iff m ∈ {n, s−1−n}.
  - Lemma 2 (Melchior): no real realisation of a cap-4 blocking set with n ≥ 10.
  - Cor 3 (parameter-free M(S) ⇒ 0 ∉ χ for p ≥ 11).
  - Cor 4: either infinitely many finite-χ matroids, or infinitely many non-real complex cap-4 configurations with t2 + t3 ≤ (3s−3)/2.
  - Transfers: Klein to PG(2,9/11/23/25/7), a 21-point cap-4 blocking set in PG(2,9); Hesse-type to PG(2,7); Wiman to PG(2,19/25).
  - Obstruction: Brylawski forces any general height bound ≥ 2^{(s−6)/2}.
- **Outcome:** Lemmas are correct (logic holds); compute flawed on the data:
  - the p = 5 cap-4 9-point set has N = 0 (0 ∈ χ, integer realisation), a 5th case omitted;
  - 158 sets, not 157.

  χ = {p} is generic and non-discriminating; the height route is empty. Lemma 1, Lemma 2 and Cor 4 are solid, probably folklore.
- **Why it stopped:** Dead end: matroid arithmetic does not separate blocking sets from random sets.
- **Untried variants:**
  - The char-0 branch (question Q from W20-bmy-B1B2): construct or exclude infinite families of non-real complex configurations with ≤ 4 points per line and t2 + t3 ≤ 1.5s.
  - Literature check on whether the 21-point cap-4 blocking set in PG(2,9) is published; add it to the q = 9 data.
  - Verifying the parameter-free hypothesis of Cor 3 on actual cap-4 sets.
  - Recomputing N_S for the nc4/rnd sets.

### W24-lowerbound-judgement — Lower-bound methods: moments, spectral, discrepancy, rich lines, field-agnostic
- **Wave / dir:** wave 24 planning judgement (BARRIERS_INDEX row only, not a memo)
- **Direction:** NO (lower bound)
- **Method & exact parameters:** Moment identities Σx_L = s(q+1) and Σx_L² = s(q+s); spectral AAᵀ = qI+J; Szemerédi–Trotter over F_p and Vinh applied to S; field-agnostic covering arguments.
- **Outcome:** Dead end for c >= 5. The moments give only c >= 4. Spectral and Fourier data add nothing (proved). Rich-line bounds cannot force a long secant (heuristic). Any field-agnostic argument is capped by c(PG(2,3^r)) = 4 for r >= 2.
- **Why it stopped:** barrier.
- **Untried variants:** third or higher moments with arithmetic input (see W25-singer-S1-S4: the cancellation needed is identified, unproved). Arguments that use the prime field (not field-agnostic).

### W26-coding-schur — Mod-p line code, Schur powers and the integer lattice Λ = A·Z^N
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §0, §1.2; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** C_p = F_p-code of PG(2,p) indexed by lines (spanned by pencils). Ranks mod p of C_p and C_p^{*2}, C_p^{*3} from random word products at p = 5, 7, 11, 13; Smith normal form of A from AAᵀ = pI + J. Re-check committed: scripts/w26_checks.py (ranks at p = 3..13, Smith forms at p = 3, 5, 7).
- **Outcome:** SOLID. rank C_p = (p²+p+2)/2; C_p^{*2} = F_p^N, with a one-line proof pencil_P * pencil_Q = e_PQ (any projective plane); 1 ∈ C_p, so the mod-p box is met at C = 1. No purely mod-p argument (p-rank, weights, MacWilliams, polynomial functions of the loads) sees anything beyond C = 2. Smith factors for p prime: 1, p, p(p+1) (once), so Λ = {y : y mod p ∈ C_p, (p+1) | Σy}; for q = p^h, h > 1, higher p-powers appear (Chandler–Sin–Xiang). Not found in the repo; a barrier, not a route.
- **Why it stopped:** barrier (proved).
- **Untried variants:** none on the mod-p side; integer side continues as W26-coding-R1.

### W26-coding-R1 — Signed lattice relaxation R1: y ∈ Λ ∩ [1,C]^N
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §0, §1.2, §3; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** NO (lower bound) / relaxation
- **Method & exact parameters:** Integer multiplicities m of any sign with every line sum in [1, C] (|m_P| < C). CP-SAT, 1 core, nice 19: full R1, m ∈ [−1, 2], C = 4, 330 s at p = 11, 13; C ≤ 3 at p = 5, 7, 11. Singer subclasses of index 61, 127, 331 at p = 13, 19, 31, 0/1 and signed, C = 4, 5, 60 s each. Screen: hand proof on certificates.
- **Outcome:** Full R1 at C = 4: UNKNOWN at p = 11 (where c(11) = 4 is known) and 13; C ≤ 3 INFEASIBLE (as moments predict). Subclasses: C = 4 UNKNOWN everywhere; C = 5 OPTIMAL at p = 13 (signed solution has no negative entries), 0/1 OPTIMAL and signed UNKNOWN at p = 19; p = 31 C = 5 stopped. Screen: single dual-vector flatness/Poisson certificates are impossible for C ≥ 2 (every nonzero class of Λ*/Z^N has fractional ℓ1-norm > 1: u/p classes ≥ 2 via min distance 2p of C_p^⊥, a/(p+1) classes ≥ N/(p(p+1)) > 1; proved). Geometry-of-numbers tools prove only existence (YES direction). R1 is feasible with C = 4 at q = 3^r.
- **Why it stopped:** certificates impossible; numerical test inconclusive within budget.
- **Untried variants:** compute/lsinv dfs on K_r/Singer subclasses with weight −1 orbits allowed, compared with the wave-24 census (p = 199..397, C = 7): R1 solutions where 0/1 is EXHAUSTED would kill R1; probability of reaching #1159 ≤ 1 %.

### W26-ergodic-loeb — Loeb / ultraproduct / ergodic limits
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.1; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** Pen-and-paper: take S = a line (or a line plus any set of size ≤ Kp with loads < C on other lines); at the Loeb scale the pencil condition Σ_{L∋P} x_L ∈ {s, s+p} becomes "pencil mean = σ a.e.". Candidate "C-nuclei" conjecture (o(p²) outside points from which S projects with fibres in [1, C]).
- **Outcome:** Any argument insensitive to a Loeb-null set of lines or o(p²) incidences cannot prove c ≥ 2 (correct). C-nuclei conjecture refuted by the lens (S = a line makes every outside point a 1-nucleus). Screen: KILLED as folklore; contained in the wave-24 moments row and the waves 16–20 conclusion; the proposed hybrid (μ₂ ∝ x_L(x_L−1) plus Cauchy–Davenport / Rédei–Megyesi) is the Rédei rows again.
- **Why it stopped:** folklore; no new barrier.
- **Untried variants:** none.

### W26-arith-momentLP — Factorial-moment LP up to order C with Poisson-type lower bounds
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.4; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** NO (lower bound)
- **Method & exact parameters:** LP on support {1..C}: m₁ = σ, m₂ = σ² (factorial moments of line loads, σ = |S|/p) and m_r ≥ (1−ε)σ^r for 3 ≤ r ≤ C, ε ∈ {0, 0.1, 0.3}, C = 5..12. Witness moments (loads.py) on 18 verified witnesses, p = 41..677.
- **Outcome:** Feasible for every C = 5..12; first infeasible order is C+1. σ windows: [1.41, 3.58] (C = 5), [1.31, 5.78] (C = 7), [1.24, 6.81] (C = 8); Blokhuis (σ ≥ 3/2) empties none. Witnesses: m₃/σ³ ∈ [0.912, 1.096], m₄/σ⁴ ∈ [0.680, 1.207], m₅/σ⁵ ∈ [0.265, 1.145]; the (1,4)-law of PG(2,3^r) has m₃/σ³ = 1. Screen: KILLED, tautological (m_{C+1} = 0 by definition; a truncated Poisson law satisfies every constraint of order ≤ C); one sentence for row 29.
- **Why it stopped:** tautology; covered by row 29.
- **Untried variants:** none.

### W26-alg-deltairr — δ_irr: least degree of an absolutely irreducible blocking curve
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.5, §3; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** reduction (NO via contrapositive) / data
- **Method & exact parameters:** (a) a blocking set S with cap C and s ≤ Cp lies on a curve of degree D ≈ √(2s) avoiding F_p-lines; (b) unproved "Bertini with base points": a generic member is absolutely irreducible. Hence YES ⇒ δ_irr = O(√p). Test interp.py: null space mod p of degree-D monomials through repo witnesses at p = 41 (s = 99, D = 13, dim 9, 3 trials), 101 (s = 327, D = 24), 139 (s = 453, D = 29); loads of Γ(F_p) on all lines; F_p-irreducibility certificate from factor degrees on random lines; absolute irreducibility from |Γ(F_p)| ≥ s > D²/2.
- **Outcome:** 5/5 curves absolutely irreducible and blocking: |Γ(F_p)| = 133–139, 416, 597; loads in [1, 10], [1, 11], [1, 12]; D/√p = 2.03, 2.39, 2.46 (AGY's construction gives ≈ 65 at p = 41). Screen: KILLED as a route. The curve loses the cap (up to ≈ √(2Cp) by Bézout), so δ_irr = ω(√p) is strictly stronger than NO and is contradicted up to √(log p) by random constructions plus (b); it is the AGY heuristic (arXiv:2208.13299); Stöhr–Voloch gives ≈ Dp/2 points, compatible with blocking. Curve certificates accepted by the screen, not recomputed independently.
- **Why it stopped:** reduction loses the cap; off-topic data.
- **Untried variants:** min D/√p over all witnesses 41..461 (curve geometry only, not #1159).

### W28-p1-mod3stab — Mod-r load stability for cap-C sets (P1), Szőnyi–Weiner interface, 2/3 barrier on witnesses
- **Wave / dir:** wave 28, 2026-12-12_wave28_p1_mod3stab
- **Direction:** NO (lower bound): obstruction + data
- **Method & exact parameters:**
  - Prop 1: mod-r layer for any prime r ∤ q (q·1_S = Aᵀy − s): loads mod r ⇔ S mod r (given s mod r when r | q+1); A invertible mod r iff r ∤ q+1, else the extra congruence Σe ≡ −c is implied by Σy = s(q+1). Generalises W1-A05 Lemma 0; a consequence of the SNF of A (W12-radon P3, W26 lattice Λ, W13-galois Th. 1; Black–List).
  - I1: E(S) := #{y ≢ 1 mod 3} = f(s) + Σ_L g(y_L), g = [y≢1] + (y−1)(y−4)/2 ≥ 0, zero exactly on {1..4}, g ≡ 0 (mod 3). f(s) is the W1-A03-T1 count; moment-penalty form as in W3-supersat4 T1/T4.
  - Cor 1: relative-slack P1 (E ≤ f(s) + K) with constant K ≥ 12 false at p = 13 (results/q13_nearmiss, excess 12 and 15). Absolute form E ≤ c·p (untried #11, W16-nearcube) not refuted at p = 13 (E = 52, 55 > 40; review annealing min E = 51) but stronger than A03 and false at q = 7, 8, 11, 16.
  - Prop 2: f(2p+δ) = 3p − 2 + (5δ−δ²)/2, about 2× the Blokhuis/Szőnyi–Weiner threshold 3(p+1)/2 mid-window, p − 1 at the window ends. Restatement of W1-A05 (no structure theory for dual blocking sets of size 1.5p–3p).
  - Prop 3: field-agnostic within q mod 3 (cap 4 at q = 5, 7, 8, 11, 16). Restatement of W3-supersat4 O1 and W1-A03 memo §2.
  - I2: the first-order Rédei discriminant count (assuming Disc_T G ≢ 0) ⇔ t1′(P0) ≤ d(d−1) + p(p−d); per-P0 restatement of W17-abc P5 and the W16 identity (2/3 barrier).
  - Data: 553 witness files pinned in data/inputs.txt (475 invariant-distinct; caps 4..9; p = 5..1229): residue-class exceptions mod r = 2..5, φ_r, ρ vs random baseline seeded per file. Compute: about 1 CPU-minute per run, one core, nice 19.
- **Outcome:**
  - Prop 1, I1, I2 SOLID (elementary; I1 and I2 checked on 14 sets, Prop 1 identity on all 553); none of them new to the repo (see citations above).
  - For C = 4, mod-3 stability is automatic and P1 with slack K ⇔ violation cost ≥ K+1 (a quantitative A03, not an intermediate step); K ∈ {1, 2} ⇔ K = 0.
  - For C ≥ 5: Θ(p²) exceptions to every residue pattern (0.30–0.47 p² for one class, 0.14–0.32 p² for the best pair), ρ = 0.21–0.38 for s ≥ 2.4p (empirically equal to random sets); ρ = 1 only for s ≤ 1.7p, p ≤ 13.
  - Reviewed (adversarial, review.md): mathematics confirmed; novelty claims for Prop 1 and I2 withdrawn; Prop 2 window-end size corrected; Cor 1 restricted to the relative form. SURVIVES AS ROUTE TO PROOF: no.
- **Why it stopped:** P1 is circular for C = 4; its relative-slack form with constant K ≥ 12 is refuted at p = 13 and its absolute form (≤ c·p exceptional lines) is strictly stronger than A03 and false at q = 7, 8, 11, 16; it is false for C ≥ 5 on witnesses; and the SW step needs defect sets of half the forced size (as in W1-A05). ROUTE TO PROOF: no.
- **Untried variants:** lower bound on min violation cost Σg growing with p (already logged: W2-eK, W3-supersat4 T5, W28-p4-violfloor); window-end (1,C)-stability for prime p (stability version of the (1,n)-set classification); c(PG(2,4^k)), k ≥ 3, as a test of mod-3 + counting (follows from W3-supersat4 O1); mod-r layer for r | p−1 combined with multiplicative characters (not tried).

### W28-p2-pplus1 — Nonlinear / mod-r invariants with r | p+1 (Rédei in F_{p²}, μ_{p+1} products, mod-r blocking B_r)
- **Wave / dir:** wave 28, 2026-12-12_wave28_p2_pplus1 (program P2; untried item 12 combined with W26-coding-schur/R1)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:**
  - Formula F: R(u)^{p−1} = ∏_{L∋P} ζ_t(L)^{y_L} for imaginary u through P ∉ S, with ζ_t a bijection PG(1,p) → μ_{p+1}. Checked by `redei_fp2.py` (p = 5, 7, 11, 13; 205 random cases).
  - Prop A: every homomorphic (weight-linear) invariant, any group, is a function of y on Λ and holds on R1.
  - Prop B (r | p+1): AᵀA ≡ J − I, ker = ⟨1⟩, image {Σ ≡ 0}; T ↦ loads mod r injective for r ≥ 3 except that ∅ and the full plane share the zero load vector; B_r closed under complement. Checked by `check_modr.py` (p ≤ 19, all r | p+1).
  - Lemma M3′: p ≡ 2 mod 3 ⇒ some load ≡ 0 mod 3.
  - Barrier (a): q = 3^k cap-4 sets satisfy B_r for a prime r ≥ 5 dividing 3^k+1 (`unital9.py`).
  - Barrier (b): Alon permanent lemma (r prime), B_r false ⇒ per(A) ≡ 0 mod r. Ryser `permmod.c` at q = 2, 3, 5 (per = 24, 3852, 4598378639550).
  - SA `sa_modr.c` for B_r and cap-c, p = 7..199, 20–60 s each.
- **Outcome:**
  - Solid: Formula F; Prop A; Prop B (partly known: W3-supersat4 O3, W12-radon P3, W13-galois, W26-coding-schur); M3′ (B_3(p) false for p ≡ 2 mod 3, c ≥ 3 only); per(A_{PG(2,p)}) ≡ 0 mod 3 for p ≡ 2 mod 3 (checked q = 2, 5; necessary but not sufficient: per ≡ 0 mod 3 at q = 3 although 209 sets have no load ≡ 0 mod 3); Fermat congruences mod prime r > C tautological on boxes (the "no contradiction beyond two moments" part is heuristic; same as W26-arith-momentLP).
  - Barrier (a) = W24 field-agnostic barrier (W1-A06 T3, W3-supersat4 O1) specialised to mod r. Barrier (c) is heuristic (no method known).
  - Verified witnesses: B_4(7), B_4(11), **B_5(19)**, so no mod-5 argument proves c(19) ≥ 5; B_5(19) refutes only the uniform version (B_5(p) false for all p ≡ 4 mod 5), not (T).
  - SA failures at p ≥ 23 are not evidence (weak SA); an independent tabu search also fails on B_4(23) (best 14) and B_5(29) (best 13). The r ≥ 5 evidence is p = 19 only. B_5(29) is open; if false, c(29) = 5.
  - Novelty: Formula F, Prop A for μ_{p+1}, the mod-3 permanent corollary, the B_5(19) witness and the explicit mod-r injectivity/complement statements are not found in the repo; the rest of Prop B is in the repo (above); the permanent lemma is Alon 1999; M3′ is folklore level.
  - Reviewed (adversarial, review.md); all required edits applied. ROUTE TO PROOF: no.
- **Why it stopped:** barrier (judgement backed by three obstructions, not a refutation of (T)). Weight-linear μ_{p+1} invariants are blind beyond Λ. Mod-r data are complete, but identities stop at r = 3. Field-agnostic forms are capped at q = 3^k (existing barrier). B_5 is true at p = 19, killing the uniform r = 5 version.
- **Untried variants:** mod-r with several forbidden residues per line combined with C_p (no method known); per(A_{PG(2,p)}) mod r for r | p+1 at p = 7 (57×57, out of reach by Ryser; can only kill, never support); B_5(29) with a stronger search (if false, c(29) = 5); B_r SA restricted to density ≤ 4/p (blocking regime) at p = 23..59, to see whether B_r is weaker than cap-(r−1) also in that regime. Probability of reaching #1159 via this line: ≤ 1 %.

### W28-p3-char0 — Char-0 question Q (≤ 4 per line, t2+t3 = O(n)) and the char-0 → char-p transfer
- **Wave / dir:** wave 28, 2026-12-12_wave28_p3_char0 (memo.md; scripts/common.py, identity_check.py, nearblock_identity.py, lifts.py)
- **Direction:** NO (lower bound): reduction analysis plus partial theorem
- **Method & exact parameters:** Identity 2(t2+t3) − 4t0 = 5s − 4q − 4 − (s−2q)² for any cap-4 set (known in repo: W3-supersat4 T1; also W4-steiner), re-checked on 62 stored cap-4 blocking sets (q = 5, 7, 8, 9, 11, 16, 27) and 80 random greedy cap-4 sets (q = 7, 11, 13, 16). Theorem 5: sets on a degree-≤d curve with ≤ 4 per line have t4 = O_d(n^{11/6}); known (Raz–Sharir–de Zeeuw arXiv:1504.05012 Cor 6.3, via Thm 6.1, statement checked), recorded because the repo did not have it. Prop 6: any real s-set with ≤ 4 per line (so any real lift of a cap-4 blocking set) keeps ≤ (6/7)(C(s,2)−3)/(C(s,2)−3(t2+t3)) of its 4-lines (Melchior; quantitative form of W21-height Lemma 2); this is < 1 for all cap-4 blocking sizes only for q ≥ 32 (tends to 6/7) and is vacuous on all stored profiles except the q = 9 unital (q = 27: 1.025). Real lifts exist for q = 8, 9, 16, 27 via totally real number fields (general q plausible, not proved). Exact lift tests: Teichmüller lift (cyclotomic remainder) and real centred lift (Z[x]/(f), best of 30 projectivities) on the 17 distinct profiles. Lefschetz transfer analysed. Literature: Elkies math/0612749 (Erdős Conj. 12 open even over R; only the abstract re-verified); one web search for complex 4-orchard bounds, nothing found.
- **Outcome:** Q for C = 4 not settled; solid: real case (Melchior), bounded-degree-curve case (Thm 5 = RSdZ Cor 6.3, known), Prop 6 (asymptotic). Kept fraction of 4-lines: Teichmüller 1.00 (q=5) down to 0.11 (q=27), real 1.00 down to 0.08; Klein set (liftable) keeps only 6/21 under Teichmüller. Transfer verdict: route "Q* over C + lift" fails at the lift: Teichmüller/Witt/Hensel are uniform in q (cannot use primality), real lifts are capped below 1 for q ≥ 32 (asymptotically 6/7; no cap for small q), Lefschetz separates p from 3^r but needs p0(n) ≤ (1/2−ε)n, which implies A03 and is at least as strong (no converse). Klein reduces to cap-4 blocking sets in both PG(2,9) and PG(2,11) (W21-height): char-0 realisation does not see primality. No new barrier beyond the W20/W21 rows; the only addition is the asymptotic quantitative cap on real lifts. Reviewed (adversarial, review.md); all required edits applied. ROUTE TO PROOF: no.
- **Why it stopped:** Barrier at the transfer step; Q itself is an open Erdős-orchard-type question over C.
- **Untried variants:** Special-orbit unions of Hessian / Klein / Valentiner groups as complex Q-candidates with n > 21 (distinct from the W21-height Klein/Wiman/Valentiner reductions); robust Thm 5 (most points on a bounded-degree curve); best (non-canonical) partial lifts of cap-4 sets at p = 7..17; a complex 4-orchard bound t4 ≤ (1/12 − δ)n² (would settle Q-NO but not A03).

### W28-p6-cap4prime — Prime-plane blocking bounds on derived dual objects (lines of load ≥ 2) of cap-4 sets
- **Wave / dir:** wave 28, 2026-12-12_wave28_p6_cap4prime
- **Direction:** NO (lower bound): partial theorem (lower half of the window only) + barrier
- **Method & exact parameters:**
  - Dual set U = {lines of load ≥ 2} is a ⌈(s−p−1)/3⌉-fold blocking set, line-free if S is minimal and s ≤ 2p+1.
  - Identity 3|U| = T(p+1) + p + 2t2 + t3 (algebraic consequence of the moment equations).
  - Ball's t-fold prime bound (J. London Math. Soc. (2) 54 (1996) 581–593; primary unread, statement confirmed by arXiv 2512.24689 §1; needs p > 3, t < p/2) gives, for s ≤ 2p+1 only, 2t2 + t3 ≥ (p+3)/2, (3p+5)/2, (5p+7)/2 for T ≡ 0, 2, 1 (mod 3).
  - Prior repo use of Ball's bound was on the complement of S (dossier O10, A21 / v3 L07, `results/counting/NOTE.md`, PRIOR_ART), which fails since t ≥ p/2; U has t ≈ p/3 < p/2. (`results/counting/NOTE.md` cited the paper wrongly as JCTA; corrected on 2026-12-12 from the reference list of Blokhuis's ICM 2002 survey, arXiv:math/0304463.)
  - All load-defined dual sets W ⊆ {2,3,4} screened (only D and U have positive fold in the window; D covers every point only in case A).
  - Tests on SAT/annealing/repo sets at p = 5, 7, 11, q = 9 and repo sets at q = 8, 16, 27.
  - CP-SAT minimal line-free t-fold sets at p = 5, 7, 9, 13; U-only relaxation at p = 13.
- **Outcome:**
  - SOLID modulo the primary citation: Prop. 3 (s ≤ 2p+1 only) and the case-B gain f ≥ (5p+7)/4 for p ≡ 2 (mod 3). Checked against W1-A05 Thm 1(A), (B), (C) and Thm 2 (Thm 1(B) re-checked here), this removes one size at 9 primes ≤ 200 (p = 53, 59, 83, 107, 113, 149, 179, 191, 197) and nothing else. Not found in the repo: the identity, Prop. 3, the case-B gain.
  - Prop. 3 cannot touch s ≥ 2p+2 (window centre and upper half): Lemma 2 fails there (U contains a dual line at q = 9, s = 22).
  - Prime inequalities hold on all p = 5, 7, 11 sets. They fail at q = 9 exactly on the Baer subplane and the unital (f = 0).
  - The U-only relaxation is satisfiable at p = 13 for s = 23..27, the lower-middle of the window (verified sets, excess 13 vs E_U 15..29); s = 20..22 not reached.
  - The q = 27 54-set has E_U = 35 ≈ 1.3q.
  - Reviewed (adversarial, review.md); all required edits applied. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Prop. 3 is structurally restricted to s ≤ 2p+1, so it cannot reach the centre at all. Below the centre, derived load sets plus Blokhuis/Ball act as stability near (1,4)-type (f = 0); the moments put the middle of the window at f ≈ 3p, and closing it would need an excess bound about 3.3 to 4.7 times Ball's (depending on T mod 3), which is false for general t-fold sets at p = 13 (s = 23..27).
- **Untried variants:** Read Ball 1996 to confirm the exact hypotheses, and whether it covers sets containing a line (that would extend Prop. 3 to s ≥ 2p+2). A weighted (multiset) version of Ball's bound for Σ(x_L−1)L; its excess is p, so it needs a bound of type T(p+1) + c·p with c > 1, for T ≈ p. Combine Prop. 3 with the q = 13 / 17 exact pipelines as a t3-upper-bound side constraint (lower end only, bites only for a ≲ 5/2 − √p).

### W27-r1-signed-kr — Signed relaxation R1 on the K_r family (r = 2, 3)
- **Wave / dir:** wave 27, 2026-12-12_wave27_r1_signed
- **Direction:** NO (relaxation test) / data
- **Method & exact parameters:** K_r-invariant integer weights in the exact 1-D reduction; main class: curve orbits in {-1,0,1,2}, vertex weights in {0,1} (an assumption, not forced: the side lines also allow e.g. (-1,2,2), (2,0,1)), side orbits 0. Exact identity sum L^2 = p sum w^2 + s^2(p-2) - g sum S3^2 - g' sum S4^2 (Jacobi sums |N^(chi)|^2 = p), giving Lemma W: sum w^2 <= s(C+1-s) - C + (C + 2s(s-1))/p, so k <= (C-1)^2/4 + O(C^2/p); exact moment filter (n <= 2 negative orbits at C = 7; at C = 8, n <= 4 for r = 3, n <= 3 for r = 2). Thresholds: C = 7 needs p > 31, C = 8 needs p > 32; the 0/1 bounds k <= 5 (C = 7) and k <= 6 (C = 8) need p > 67 and p > 92. New exhaustive solver kr_branch.c (exact-cover branching, budgets from the filter), cross-checked with two other solvers (cross-check counts not recorded). 0/1 census reproduced (392/392 verdicts, 16/16 counts). Signed runs: n = 0 with weight 2 and n = 1, on every 0/1-infeasible (p, r, C) in 101..397 (kr:2 n = 1 with a 30 s cap). Search at p = 23..61, C = 6, 7 complete within the class. Local search (weak, not evidence) on 56 instances, 53 with output. Independent all-lines checker. Adversarial review (review.md, full-plane CP-SAT model with side orbits) found the side-orbit separation below.
- **Outcome:** Restricted class (side orbits 0, vertices {0,1}, curve weights -1..2): signed verdict = 0/1 verdict everywhere tested; equality at 40 small-p instances (24 infeasible in both; at C = 7, p <= 31 Lemma W admits one weight -2 or 3, so this covers weights -1..2 only); exhaustive for <= 1 negative orbit at 91 0/1-infeasible instances (nonnegative part only at 67 more), e.g. kr:3 cap 7 at 131, 137, 151..397 and kr:3 cap 8 at 313, 349, 359..389. Weight-2 orbits never occur; negative curve orbits occur only where 0/1 already succeeds (two verified K_3 witnesses, p = 29 C = 7, p = 41 C = 8). Solid: C <= 5 (p > 17) makes signed = 0/1 in the class. **But K_r-invariant R1 with signed side orbits DOES separate at small p:** stored witness K_2, p = 29, C = 7 (vertices (0:1:0), (1:0:0) weight 1, (0:0:1) weight 0; curve orbits c in {4, 18, 19} weight 1; side x = 0 with (0,y,1) weight +1 for y a square, -1 for a non-square; 114 points, 14 at -1, mass 86, all 871 lines in [1,7]; K_2 0/1 infeasible there); separation also at p = 31, 37, 41, 43, 47, 53, 61 (r = 2, C = 7, reviewer runs); not found at 59, 67..101 (r = 2, C = 7), (101,2,8), (131,3,7), (151,3,7), r = 3 C = 6 at 31, 37, 43 (restricted, time-capped runs). Signed side orbits do not break the 1-D reduction (extra term depends only on the class of b). So R1 restricted to K_r is strictly weaker than 0/1, and a NO proof via R1 would have to exclude these. Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** finished (budget); n >= 2 at p >= 101 too slow (about p/2 n = 1 runs).
- **Untried variants:** signed side orbits at p >= 101 through kr_branch.c with the extra coset term (the actual open question); vertex weights in [-1,2] together with signed side orbits; n = 2 (C = 7) and n = 2..4 (C = 8) at p >= 101; kr:2 n = 1 beyond 30 s; signed runs at 401..997; weights -2/3; R1 on Singer subgroups or other families (no Jacobi identity there, so Lemma W has no analogue yet).

### W30-sumproduct — Sum-product / Freiman / growth lens on (1..C)-sets
- **Wave / dir:** wave 30, 2026-12-12_wave30_sumproduct (memo.md, review.md; deepening in deepen.md, review_deepen.md, scripts/dq_*.py, out/deepen_*)
- **Direction:** NO (attempted) + barrier
- **Method & exact parameters:**
  - Chart/pencil reformulation (Lemma 1); exact identity E₊(S∖ℓ) = (1/q)Σ_m E(r_m) − N⁴/q (Lemma 2), checked at q = 13, 27.
  - Theorem F: Green–Ruzsa + proper symmetric coset progressions (Tao–Vu math/0701005 Thm 1.17/Cor 1.18) + "≤ C per line" ⇒ in char ℓ > C f(K), |A+A| ≤ K|A| forces |A| ≤ Φ(C,K); energy form via BSG: e(ℓ) = E₊(S∖ℓ)/|A|³ → 0 for (1..C)-sets in PG(2,p).
  - Theorem T: Tao's arbitrary-ring sum-product holds in F_{3^r} (r prime) on [q^ε, q^{1−ε}], so any "structure + sum-product" proof needs a structure step false in char 3.
  - Numerics: e(ℓ) over all lines for Baer/Hermitian (q = 9), two-graph 54-set (q = 27), witnesses p = 7, 11, 13, 17, 19, 41, 59 vs one random set each; cross-ratios of 4-sections for the same sets.
  - Deepening (deepen.md): Theorem F made explicit with Sanders 1011.0107 + Ruzsa covering + Tao–Vu properness; Prop Q (generic projections of {0..C−1}^d into F_p² have ≤ C per line and E₊ = N^{3−δ*_C}, δ*_C = 0.415/0.320/0.270/0.240 for C = 2..5, exact at p = 10⁹+7, N ≤ 256); Prop K (window-centre energy bounds); Rudnev point–plane route examined; char-3 step test at q = 27; CP-SAT cap-4 searches under 54 collineation classes at q = 25 (21), 49 (19), 121 (14), 25–150 s each, control q = 25 C = 5 Singer-7 found in 1 s; energies over all lines of a q = 25 cap-5 (63 pts) and a q = 49 cap-6 (152 pts, p = 7 > C) set against 10/5 random sets.
- **Outcome:** Theorem F SOLID (modulo cited Freiman/properness/BSG; Tao–Vu math/0701005 Thm 1.17/Cor 1.18 constants to check). Fails in char 3: H = graph of x³ in F₂₇² is a subgroup with ≤ 3 per line; two-graph sets have e ≥ 1/4 for all 3^r with r odd (they are (1..4)-sets only for r odd; measured 0.292 at q = 27). Witnesses at or slightly below random level (max-e ratio 0.86–0.97 for p ≤ 19 with 20 random samples; below all 20 samples for p = 7..19). Theorem T SOLID modulo Tao 2009. "Char-3 sections are F₃-sublines" REFUTED for the two-graph set (0/208 harmonic; true for Baer/Hermitian at q = 9). Deepening: Theorem F-explicit SOLID modulo recalled constants, κ_C(p) ≥ exp(c(log p)^{1/b}) (not tower-slow; Green–Ruzsa alone gives (log p)^c). F-quant (power saving) NOT PROVED; δ(C) ≤ δ*_C SOLID (Prop Q). Prop K SOLID: E₊ ≥ max(2N²−N, N⁴/q²+N²(1−N/q²)²/(1−q⁻²)) ≈ (1+K²)N² holds for every N-set (Parseval); any bound N^{3−δ}, δ < 1, exceeds the random level (2+K²)N² by N^{1−δ}/(2+K²) (8 at p = 101, 6600 at p ≈ 10⁶ for C = 4). So Theorem F is filed as "Barrier F-energy": an energy upper bound proved from "≤ C per line" alone is satisfied by actual sets; only an upper bound using the blocking condition, or a super-random lower bound, could contradict. Char-3 test: H breaks exactly step (i) (ℓ ≤ C f(K) becomes 3 ≤ 3). Cap-4 at q = 25/49/121: 38 INFEASIBLE (3 trivially, perspectivity of order > 4), 16 UNKNOWN, none found; "char > C" vs "q prime" undecided. q = 25 and 49 sets are below all random energy samples (reproduced independently). Reviewed (adversarial, review.md and review_deepen.md); required edits and errata E1–E5 applied. The lens constrains only structured sets; the inverse step "bounded loads ⇒ large energy or small doubling" is unsupported (Parseval/Cauchy–Schwarz give only max(2N²−N, N²+N⁴/q²)) and contrary to the data.
- **Why it stopped:** barrier: sum-product/Freiman results are expansion statements and push in the same direction as the hypothetical quasi-random (1..C)-set; the needed inverse step is the whole problem.
- **Untried variants:** multiplicative-energy profile of witnesses in triangle charts (torus), the analogue of the e(ℓ) table; a power-saving (incidence-based, Rudnev point–plane) version of Theorem F (later: deepen.md, not proved, δ ≤ δ*_C, and useless for a contradiction by Prop K); checking whether c(PG(2,p^k)) for p > C behaves like the prime case (Theorem F uses only large characteristic; later: deepen.md cap-4 searches at q = 25, 49, 121, none found, 16 classes UNKNOWN: longer runs on q = 25 singer3/diag3a2/baer, q = 49 singer3/diag8a3, q = 121 singer37/singer19, and cap 5 at q = 49, 121 remain untried); higher-moment (6th, 8th) Fourier statistics of the excess multisets g_m on the witnesses.

### W30-closure — Projective closure depth (quadrangle closure, relative closure, forcing configurations)
- **Wave / dir:** wave 30, 2026-12-12_wave30_closure (scripts: pg.py, depth.py, depth_bound.py, relclose.py, sublines.py, frob.py)
- **Direction:** NO (lower bound): reduction attempt + data
- **Method & exact parameters:** (1) Round depth D(q) of join–meet closure of a quadrangle, q = 9, 25, 27, 49 and primes 3..61; ring-round depth R(p) of F_p from {0,1}, p < 3000; proof D(p) = Θ(log log p) (counting + von Staudt + Thue). (2) Classification of closed sets (classical). (3) Reduction CD(C,m) ⇒ c(PG(2,p)) > C off a finite prime set (Nullstellensatz). (4) Relative S-internal closure cl_S(Q), diagonal-point statistic, PG(2,3)-subplane quadrangles, harmonically closed 4-lines, Frobenius invariance: on the Baer subplane and 5 non-Baer W19 cap-4 sets at q = 9, the W19 cap-4 set at q = 27 (s = 54), and the cap-4/5/6 witnesses at p = 7, 11, 13, 17, 19, 37, 47, 53, 79, with same-size random controls (150–300 quadrangles each, exhaustive for s ≤ 22).
- **Outcome:** D(3^r) = 2 (closure PG(2,3)), D(5) = D(7) = 3, D(p) = 4 for 11 ≤ p ≤ 61 (depth-3 closure = 97 points), D(p) ≥ 5 for p ≥ 1231 (specialisation lemma: Q_k^{(p)} ⊆ red_p(Q_k^{(0)}), exact char-0 join count 1741); R(p) ≤ 6 for p < 3000. So round depth is log log p, not log p ("c ~ round depth" refuted as a rate). Only the Baer subplane contains PG(2,3) subplanes; the 23 non-Baer q = 9 sets and the q = 27 set contain none (exhaustive; 0 of 271,791 quadrangles at q = 27); the q = 27 set has zero harmonic triples on its 208 4-lines and is Frobenius-invariant (Galois descent: heuristic, one search-biased set; the non-Baer q = 9 sets are not invariant under the standard Frobenius). Relative closure of witnesses = random controls (percolates to all of S for small p in both). Diagonal-point excess (e.g. p = 11: 0.458 vs random controls 0.342 ± 0.039, ~3σ) is equally present at q = 9, 27: characteristic-blind. CD reduction (Theorem C) solid but known (W20-gadgets-theory (A)+(C); Bell–Funk–Kim–Mayhew 1802.10262 Thm 2.2) and tautological at primes (equivalent to non-existence). A (with specialisation lemma), B: solid; C: solid, known (W20); H1-descent: heuristic; sum-product version: heuristic. Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** bounded-depth closure is local (Lemma LE covers ≤ 6-literal configurations at cap 4, Tarski ≤ 6-point types; the extension to general bounded local arguments is heuristic) and does not even describe the 3^r examples; unbounded version is equivalent to the problem.
- **Untried variants:** (carried over from W20's untried list) Gröbner test whether the q = 27 set (and q = 81 sets) contain a bounded non-ℂ-realisable sub-configuration (R9 etc.): if none, CD fails uniformly; closing the loglog p vs log p gap for k(p). Reidemeister/Thomsen closure in the group 3-web picture (two outside points at infinity, one at the origin). A sum-product statement forcing multiplicative structure (not found). Sequential (straight-line) depth of S-coordinates in an S-frame.

### W30-stepanov — Stepanov / auxiliary polynomials with the UPPER multiplicity bound: upper Rédei, Frobenius–Euler, complement curves and flag interpolation e*(S)
- **Wave / dir:** wave 30, 2026-12-12_wave30_stepanov
- **Direction:** NO (lower bound): method barrier + invariant e*(S) (novelty not claimed)
- **Method & exact parameters:**
  - Three algebraic forms of n_L ≤ C:
    - fibre complement Q_m = (X^p−X)^C/H(X,m) (upper Rédei);
    - Frobenius–Euler identity Σ X_i^p ∂_iR = R·Σ_P ℓ_P^{p−1}, with g(L) ≡ s − n_L;
    - complement curve A with RA ∈ (f)^C, f = X × X^{(p)}.
  - Prop 2: the upper lacunary range h_n(c(Y)) ≡ 0 (Cp−s′ < n ≤ p−2) is empty on the whole counting window for
    p > p_C = largest prime ≤ C² − 4C + 5 (closed form, all C ≥ 4; 5, 7, 17, 23, 37, 47, 61, 79, 101 for C = 4..12,
    matching an exact scan of primes < 2000). The non-vacuous regime is that of Ball's (k,n)-arc bound.
  - Lemma 4: pencil excess ∈ F_q[X^p] ⇔ all n_L ≡ 1 (mod p), so in prime planes this never holds for s > p+C.
  - Theorem 5 (e < p): complement curves of degree C(p+1)−s+e ≅ bidegree-(C,e) forms mod (P·X) vanishing on the
    S-fibres of the flag variety. Proof via f|ℓ_P = M_P·P and linear type of (f). Define e*(S).
  - Prop 6: e* ≤ e0 = min{e : (C+1)(C+e+2) > 2s} ≈ Cp/(C+1) at the centre.
  - Lemma 6′: each line with n ≥ C+2 forces n−C−1 dependencies.
  - Theorem 7: V ≠ 0 ⇒ s ≤ (C+e)²+C or S ⊆ (curve of degree ≤ C+e) ∪ (≤ (C+e)²+C points).
  - Corollary 8 (conditional on a line-section monodromy lemma for non-strange curves with separable Gauss map):
    e* ≤ c·log p with c·ln 3 < 1/2 is impossible; bounded degree already via AGY Thm 1.3/3.1 (BARRIERS_INDEX).
  - Exact ranks over GF(q) on 73 sets: q = 9 (26 sets incl. Baer and Hermitian unital), q = 27 (54-set),
    p = 7..37 (repo results/, W3-sporadic sets); random controls; rich-line controls at p = 13, 17; I^{(C)} against
    (f)^C at p = 3, 5, 7.
- **Outcome:**
  - Solid: Prop 1, Prop 2 (closed form), Lemmas 3–5, Theorem 5 (the linear-type step is a citation, checked
    numerically on 12 cases; novelty not claimed until compared with Segre/Ball-type deficiency curves), Prop 6,
    Lemma 6′ (one line only; its "cap pushes e* up" reading is heuristic), Theorem 7 (coprime pair via a generic
    combination).
  - Verified: e* = e0 for all 15 non-orbit prime witnesses except p17_C5_s33 (e0−1; exact tie h0(5,4) = s·e0, dim V_4 = 4). Orbit/algebraic
    sets are special (hesse_p19_C7: 4 vs 13; hesse_p37_C5: 20 vs 25; klein_p29: 9 vs 13; e* = 0 for Hesse/icosa31
    configurations on degree-C invariant curves). q = 9 unital 0 vs 6; q = 27 54-set 10 vs 16.
  - Heuristic: derivative uses of the upper bound detect char ≥ C, not primality, so the q = 9 / 27 test cannot
    certify "uses primality".
  - Weight-linear blindness of rational-point evaluations of R, g, Frobenius twists, Hasse derivatives of order
    < n_L and the fibre power-sum form restates W13-galois / W18-pseudoG B1. REFUTED for order-n_L Hasse derivatives
    (their tangent cone recovers S ∩ L).
  - ROUTE TO PROOF: no.
  - Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** Barrier. The upper bound is either weight-linear (rational evaluations), vacuous (complement
  degree ≥ p−2 throughout the window), or, in the curve-level form, it removes exactly the interpolation dependencies
  (Lemma 6′, heuristic). That pushes e* to the generic e0 ≈ Cp/(C+1), while Bezout needs e* ≲ √(Cp/2) and Chebotarev needs
  O(log p). This is the p vs √p degree barrier, now on the upper side.
- **Untried variants:**
  - I^{(C)} instead of (f)^C (strictly larger for e > 0).
  - e* as a search filter for algebraic cap sets at p ≥ 41.
  - Identify the dependencies of p17_C5_s33.
  - Run derivative lemmas at q = 25/49 to separate "char ≥ C" from primality.

### W30-incidence — Prime-field incidence bounds (Stevens–de Zeeuw, Vinh, Rudnev) on derived configurations
- **Wave / dir:** wave 30, 2026-12-12_wave30_incidence (memo.md; scripts/plane.py, classes.py, checks.py, profile_sizes.py, anneal.py; out/)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** Derived configurations of a (1..C)-set S at sizes p^α where SdZ is nontrivial: sub-samples of S, points of S on j-lines, tangent pencils, two- and three-pencil grids, and load-level classes (coarse ν_j = v, fine full pencil profile ν, line classes (x_L, Σ_{Q∈S∩L} τ(Q))). Identities: Lemma 1 (pencil), Lemma 2 (line sum Σ_{P∈L} ν_j(P) = t_j + q[x_L = j]). Lemma G: an SdZ violation (I ≥ K(mn)^{11/15}, m^{7/8} < n < m^{8/7}) needs average line richness ≥ 2^{−8/7}K^{15/7}m^{3/7} and average point richness ≥ 2^{−8/7}K^{15/7}n^{3/7} (Cauchy–Schwarz). Prop. 4: Vinh = expander mixing, valid in every plane of order q. For every class with 8 ≤ m ≤ q^{15/11} (SdZ balanced case; true SdZ condition m^{−2}n^{13} ≪ p^{15}, m^{7/8} < n < m^{8/7}): kmax, collinear triples, n_rich (lines with ≥ max(3, ⌈m^{3/7}⌉) points), SdZ ratio, against 4 random m-subsets. Sets: Baer and Hermitian (q = 9), two-graph (q = 27, 243), repo witnesses p = 23..149 (mostly group-invariant), non-symmetric local-search sets (31,6), (47,7), (61,7), (101,8), (151,9). Cauchy–Davenport doubling of pencil load classes. 1 core, nice 19, under 3 CPU-min.
- **Outcome:** Solid: Lemmas 1–2 (exact on 9 sets), Prop. 4 (max ratio 0.66), Lemma G with Cor. G1 (X ⊆ S, or any C-bounded line side, never violates SdZ for K ≥ C: covers all sub-samples and subsets of S) and Cor. G2 (tangent pencils, boundedly many pencils); 0/1358 violations in tests. Dense configurations are governed by mixing (field-agnostic). Grids reduce to additive counts; primality there is Cauchy–Davenport (char-3 sets fail the F_p bound, doubling 0.6 at q = 9, 27: A+A a subgroup), which is the additive/Rédei lens. Intermediate unanchored configurations (between the SdZ range and ≍ p²): no prime-field incidence tool (closed for lack of a tool, not by Vinh). Sparse load-level classes: no identity constrains them (heuristic). Data: non-symmetric sets at random level (median kmax/rand 1.00, max 2.18; max n_rich/m^{7/8} falls from 1.02 at p = 31 to 0.32 at p = 151); group-invariant witnesses show only small orbit configurations (e.g. 21 points/21 lines, 4 per line; m ≤ 65, k₀ ≤ C). Prop. 5 (DATA, finite and constant-free): the field-agnostic structure step "a load-level class with > m^{7/8} rich lines" fails for the two-graph (1..4)-sets at q = 27 (max n_rich/m^{7/8} = 0.066; review extended to m ≤ q^{8/5}, max SdZ ratio 0.62 vs 0.90 random) and q = 243 (0.009); their rich classes are collinear; the same statistic exceeds 1 (up to 1.755) on prime witnesses p = 29..139 via small orbit configurations. Heuristic inference: the structure step must itself be prime- or characteristic-sensitive; incidence theory cannot be the only place primality enters (cf. W30-sumproduct Theorem T). The q = 9 Baer configuration is S-anchored, covered by Cor. G1 (K = 1.21 < 4). (MI) restated: necessary (Lemma G) for any argument whose prime-sensitive input is SdZ; sufficient when also m^{−2}n^{13} ≤ p^{15−δ} (not "iff"). Novelty: the regime split repeats W30-sumproduct §5 for incidences; the additions are Lemma G with Cor. G1/G2 (upgrading the BARRIERS rich-line row from heuristic to proved for all subsets of S; elementary, not found in the literature read) and Prop. 5 as a data substitute for the missing char-3 SdZ transfer. ROUTE TO PROOF: no. Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** barrier. One-sided configurations die by Lemma G; dense ones have only field-agnostic mixing; intermediate ones have no prime-field tool; sparse load-level classes are constrained by no identity, and the needed concentration fails in char 3 (Prop. 5, data).
- **Untried variants:** derived families beyond load-level classes (e.g. classes defined by second-order data such as loads of the lines PQ for Q in a fixed tangent set, or intersection patterns of two classes), run through the same Prop. 5 test at q = 27, 243 first; checking whether the BKT incidence theorem holds in F_{3^r}, r prime, in a primary source (if it does, the qualitative ε-gain version is refuted by the two-graph family); point–plane (Rudnev) configurations in F_p³ built from triples of pencils, which reduce to additive energy (W30-sumproduct) and were not computed separately.

### W30-dichotomy — Structure vs randomness via higher-order collinear counts T_j
- **Wave / dir:** wave 30, 2026-12-12_wave30_dichotomy (memo.md, scripts/, out/)
- **Direction:** NO (lower bound), attempted; data
- **Method & exact parameters:**
  - Lemma 1: inclusion–exclusion, h_m = Σ(−1)^{j−m}C(j,m)t_j.
  - Lemma 2: LP over load laws on {1..C} with the two fixed moments (q → ∞), giving min/max of
    t_j/(μ^j/j!) and the least worst deviation ε*(C,μ) for C = 4..9 at 5 interior μ each.
  - Lemma 3: Bonferroni order k(μ) needed to certify a skew line from Poisson-close moments.
  - Lemma 4: pinned pencil densities.
  - Lemma 5: E₊ as an average of 1-D energies of pencil load vectors (checked at p = 13, 31, 101).
  - Theorem F of W30-sumproduct re-derived (not claimed).
  - corr.py on 11 verified witnesses (p = 13, 17, 19, 47, 79, 101, 151, 197, 211, 233, 461; caps 5–9),
    2 random conics at p = 101, and the Baer subplane and Hermitian unital of PG(2,9) and the
    Bruen–Fisher set of PG(2,27), each against 3 random sets of the same size. Detectors:
    - t_j/E_rand for j ≤ C+1;
    - triple concentration τ;
    - E₊ maximised over all charts for N ≤ 1200, else 1200 sampled;
    - E_× in the coordinate triangle and 29 random triangles;
    - Singer-cycle energy (one Singer group);
    - curve richness for degrees 2/3/4/6;
    - Hilbert function to degree 12;
    - harmonic 4-tuples (q = 9, 27).
  - Max-entropy fit h_k ∝ e^{ak+bk²}/k! of witness load laws.
- **Outcome:**
  - Lemma 2 SOLID: ε* ∈ [0.31, 0.99] (quantitative two-sided refinement of W26-arith-momentLP and the W28-p5-torusK
    moment LP; not new in substance). For C = 4, t_3 is exactly Poisson and t_4 is exactly Poisson/2 (already in
    W26); for μ ≥ C/2 the deviation sits at orders C−2..C, at the lower end of the window at middle orders.
    Field-agnostic: the table is the q → ∞ limit; at finite q the constraints depend only on (q, s).
  - Lemma 3: Bonferroni truncation ignoring t_j = 0 (j > C) needs k(μ) = 7, 9, 13, 17 for μ = 2, 3, 4, 5 (the W28
    Proposition S computation, not new). With the vanishing, h_0 = Σ_{j≤C}(−1)^j t_j exactly and ε-Poisson closeness
    at orders ≤ C forces |h_0 − P_C(μ)| ≤ εe^μ with |P_C(C/2)| ≥ 0.16, a contradiction (Lemma 2 again). Branch (a)
    is empty because its hypothesis never holds; stated with order C+1 it is trivially true. All content is in (b).
  - Data: witnesses have t_3/E_rand ∈ [0.90, 1.13], decreasing to t_C/E_rand ∈ [0.02, 0.71]. τ and E₊ are
    at or below unconstrained random sets (capping mechanically lowers both, so not evidence of absence of
    structure; the right null is independent (1..C)-sets); there are no rich curves; no curve of degree ≤ 12
    contains a witness with s ≥ 91 (p = 13, 17, 19 tested only to D ≤ 6, 6, 8, and they lie on curves of degree
    7, 8, 9 by dimension count).
  - Data: the symmetry-free witnesses (p = 101 cap 8, p = 151 cap 9) match the 2-moment max-entropy law
    to TV 0.0095 and 0.0049.
  - REFUTED at C ≍ log p only, "structure ⇒ subfield/subgeometry" in PG(2,p): the torus p = 197 cap-7 witness
    has E_× = |A|³ exactly (A the 784 chart points) and kr:3 p = 233 cap 8 has E_× ≈ 0.44|A|³ (A the 928 chart
    points); both are built constructions at C ≈ 1.3–1.5 ln p, consistent with Theorem K*; for bounded C,
    bounded-index torus structure is excluded (K, K*, AGY).
  - q = 9, 27 examples are additive/algebraic (E₊ 2.3–2.9× random; unital on a quartic, Bruen–Fisher on
    a sextic).
  - Reviewed (adversarial, review.md); required edits applied.
- **Why it stopped:** barrier. The forced deviation is a moment fact valid at q = 3^r. The structured
  alternatives killed by primality (additive, Theorem F; algebraic, AGY) are not what the witnesses have.
  The surviving structure (torus/Singer subgroups) exists for every p at C ≍ log p, but is excluded at
  bounded index for bounded C (Theorem K / K*). The needed bounded-C inverse theorem ("deficient order-C
  collinear correlation at density 1/p ⇒ structure") has no mechanism; the witness data concern C ≍ log p
  and neither support nor refute it.
- **Untried variants:**
  - Chart-free multiplicative detector: maximise E_× over all triangles, or over Singer conjugates via the
    stabiliser.
  - Max-entropy fit on more symmetry-free witnesses at p ≥ 200, to test whether TV → 0.
  - A local Gibbs model with h_k ∝ e^{ak+bk²}/k! per line as a first-moment count (compare W22C models).
  - The joint law of loads on pairs of concurrent lines (second-order line correlations) against the
    max-ent product law.
  - An inverse theorem for (k,C)-arcs of size ≥ εp in PG(2,p) for bounded C: "ε-close to a union of
    bounded-degree curves or torus orbits". Unknown, and false at q = 3^r.

### W31-directions — Direction theory over prime fields (transversals, Szőnyi extension, special directions)
- **Wave / dir:** wave 31, `2026-12-12_wave31_directions/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** NO (attempted) → barrier + data
- **Method & exact parameters:** Mechanism: inside a (1..C)-set S find a transversal U of the pencil at an external point P (graph of f) with ≥ (p−1)/2 undetermined finite directions on a line l ∋ P; LS/BBBSS then force U onto a line. Measured ν_ε(S;P,l) = max #directions m with U ⊂ S\l, |U| ≥ p−ε, ≤ 1 point per line through P and through each chosen m (CP-SAT, 1 worker, 8–15 s, all OPTIMAL at ε = 0). Sets: results q7_cap4, q13_cap5, q17_cap5, q19_cap5; local-search cap sets at q = 11 (C = 4, 5), 23, 29, 31 (C = 6), 9 (C = 4), 27 (C = 6); Baer subplane and Hermitian unital at q = 9; cap-6 completion of graph(x³) at q = 27. ε ∈ {0,1,2,3,5,8} (Szőnyi extension range ε ≤ √p/2). Special-direction counts of S on every flag. Literature: Kiss–Somlai 2109.13992, Ghidelli–Kiss–Somlai 2609.21779, Wang 2609.20495, Adriaensen–Szőnyi–Weiner 2411.19201.
- **Outcome:** Prop. 2.1 (solid): every transversal in S determines ≥ (p+3)/2 directions (≥ (p+5)/2 if C ≤ (p−1)/2); fails at q = 9 and 27, as it should. Prop. 2.2 (classical lacunary bounds) is independent of C. The target lemma "blocking ⇒ ν ≥ (p−1)/2" is circular (equivalent to NO via Prop. 2.1). Data: ν ≤ 3 on ~3,300 prime-order flags (p ≤ 31), needed (p−1)/2; no graded intermediate; Baer ν = 5 (q = 9), x³-completion ν = 14 ≥ 13 (q = 27); non-subfield sets at q = 9, 27 have ν ≤ 2. ν_ε ≈ ε + O(1) (√p/2 vs p/2 in Szőnyi's range; cells reaching "needed" are outside it). S has 0 non-special flags among eligible flags (p | |S\l|) at p = 7, 13 and q = 27; vacuous at p = 17, 19 (0 eligible flags); the multiset version is non-rigid (GKS). The F_p-weighted version falls under the mod-p code barrier.
- **Why it stopped:** wrong-sided. Prime rigidity gives upper bounds on undetermined/uniform directions; the cap lowers them further; blocking yields exact transversal equalities only when |S\l| = p, a regime empty for p ≥ 2C−2 (|S\l| ≥ 3(p+1)/2 − C > p, Blokhuis 1994). The route only detects subfield structure. Concrete instance of W30-lit-typeset (see also W26-construct-redei); measurements new, conclusion not.
- **Untried variants:** a direction–load tradeoff N_C(p) = O_C(1) for graphs with all line loads ≤ C (would be a theorem, but only a barrier for this route and for W26-construct-redei); two-pencil perfect-matching structure (ν ≥ 1 is not even forced: ν = 0 is common); Ball's s-divisibility version for p^h (not relevant at prime p).

### W31-bbm-arcs — Ball–Blokhuis–Mazzocca formal roots / n-th powers for (1..C)-sets
- **Wave / dir:** wave 31, `2026-12-12_wave31_bbm_arcs/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** NO (method obstruction)
- **Method & exact parameters:**
  - L1 (counting; repeat of W28-p1-mod3stab Prop 1 / W1-A05 Lemma 0 / W12-radon P3, classical Tallini Scafati): for gcd(d,q) = 1, weighted loads constant mod d force constant weights. So no load set with gcd(L−L) ≥ 2 exists at prime p. The same holds for weighted multisets and for derived dual line-sets (self-duality). Checked by rank mod d for q = 5, 7, 9, 11, 13, 25, 27 and d = 2, 3, 5, 7: dim 1 when d ∤ q; 55, 426, 541 when d | q.
  - L2: BBM formal-root propagation with n coprime to p. On a (d,r)-pure direction set D, e_j(X) ≡ 0 for M < j < min(|D|, p−1), M = (N−rp)/d. Verified at p = 11 (e_3 ≡ 0 at 12/12 points of ℓ∞, 11/11 off S∞) and on Rédei graphs at p = 13, 17.
  - Thm P (char p > C): if more than q−1−q/C directions are constant-load, then all are. (The Baer subplanes at q = 9, 25 have p ≤ C and are not tests; the degree step was checked on graphs of x^e at p = 11..19.)
  - Thm Q (prime p): Q_m = AΨ − dΨ'(T^p−T) has deg ≤ p+M−J−1 (bound attained at p = 11) and Q = −gΨ on F_p, which gives near-constancy only when J ≳ Cp/(C+1) + M.
  - Lemma R (Fourier ridge, gcd(d,q) = 1): at most p+1−Θ(log(p/C)) pure directions. Random-K test p = 11..17: 0/1260. Fails at q = 9 and 25 for d | q, as it must.
  - Purity census of cap-C sets: p = 11, 13, 17, 19, 29, 31, 37, 41 and q = 9, 25, 27, including dual sets.
- **Outcome:**
  - L1, L2, P, Q and R are solid (L1 not new).
  - Max pure directions: 4 at p = 11, ≤ 1 at p = 13..19, 0 at p = 29..41. BBM needs M+2 ≈ p/d (L2) or ≈ Cp/(C+1) (P, Q; ≥ 2p/3, 4p/5 to 6p/7 for the census sets).
  - The Baer subplanes at q = 9, 25 reach 9/10 and 25/26 directions through the Frobenius.
  - The W6-arith variant F_m = A B⁴ reduces exactly to L2 with d = 3, r = 1 (directions on no external line).
  - ROUTE: no.
- **Why it stopped:** heuristic barrier B-BBM (components solid). At prime p the n-th-power structure is either global, and killed by counting, or partial, and then needs order-p pure directions, which are neither forced nor observed (≤ 5 at primes, incl. dual sets). The Frobenius is the only mechanism known to force purity of the original set, and it needs d | q (purity at prime powers also occurs otherwise: q = 27 dual set, d = 2, 26 directions).
- **Untried variants:**
  - A Rédei-lacunary sharpening of Thm P for sets of size rp (analogue of Lovász–Schrijver (p+3)/2).
  - Padé (signed-weight) version of L2.
  - A sharp minimum support for k-ridge sums under a line-cap C (the data suggest a threshold near |D| ≈ C).

### W31-ultra-approx — Ultraproducts, approximate stabilisers, Lie models, field-scale Elekes–Szabó
- **Wave / dir:** wave 31, `2026-12-12_wave31_ultra_approx/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:**
  - Ultraproduct F = Π F_p/U with internal cap-C set S. Primality is recast as "no internal
    subfield/subgroup/subplane", or "approximate subrings have coarse dim 0 or 1" (BKT transferred).
    Q-subplanes exist but are non-internal.
  - Approximate stabiliser X_δ = {g ∈ PGL(3,q): |gS∩S| ≥ δ|S|}. Exact perspectivity identity
    (Lemma 2). Exact overlap factorial moments k ≤ 4 by G-orbits (Lemma 3), giving
    |X_δ| ≤ (1+o(1))|S|⁴/δ⁴ (dim ≤ 4, so no Borel/parabolic). The 3-rich-line identity
    Σ(x−1)(x−2) = (|S|−q)² + q² − 3|S| + 2q + 2 (Lemma 5).
  - Tool-by-tool screen: stabiliser theorem/BGT, Larsen–Pink, algebraic regularity lemma,
    Elekes–Szabó/Bays–Breuillard, Jing–Zou group-action ST.
  - Numerics on unsymmetric `src/ls.c` witnesses against random controls: q = 9 (C=4), 13, 17
    (C=5), 19, 23, 27, 29, 31 (C=6), and the p = 41 K_r witness. Statistics:
    - all perspectivity overlaps;
    - 2·10⁴ random g;
    - exhaustive frame-anchored stabiliser scan (|S|⁴ ≤ 2.2·10⁶);
    - cross-ratio sets;
    - conic/cubic richness (4000 samples);
    - exact-vs-MC moments (10⁵ samples).
    About 13 CPU-min.
- **Outcome:**
  - Lemmas 2, 3 and 5 are SOLID and verified exactly (Lemma 2 is the approximate version of
    W15-sq-lemmaP-thmT Lemma P; Lemma 3 and dim X_δ ≤ 4 are the new, elementary content). Corollary: translation/homology sets along a
    pencil have ≤ 2C/δ elements for **every** q, so they do not detect primality.
  - Unipotent-symmetry exclusion at primes plus Larsen–Pink: Stab(S) is a p′-group with an abelian
    normal subgroup of bounded index in a split, mixed (order p²−1) or Singer torus. SOLID but
    folklore (= W9-construct-C1 L4/L5, W14-tangents-A17p; mixed case bounded by W15 Theorem T,
    W26-alg-mixedtorus). Stab(S) need not be abelian: the p = 41 K_r witness has a non-abelian
    stabiliser of order 48.
  - Data:
    - Primes q ≤ 31 at the window centre: |Stab| = 1 and every overlap statistic equals the random
      controls'.
    - Cross-ratio sets are all of F_q \ {0,1}.
    - No rich conics/cubics.
    - q = 9: stabilisers 8, 168 (R = {−1} ⊂ F_3), 1; Baer 5616.
  - Barrier: overlap moments up to order 4 of any cap-C set equal a random set's up to a relative
    error O(C/q) (absolute O(C⁹/q); main term F(S)²/|G|).
    Loads constrain only collinear configurations, which are O(1/q) in every overlap moment. So the
    approximate-group input (doubling/incidence defect) is never supplied.
  - Field-scale saturation: Elekes–Szabó-type and Szemerédi–Trotter inputs fail when dim S = dim F
    (restates the wave-24 rich-line row and W30-incidence Lemma G).
  - "char 0" of the ultraproduct adds only p → ∞, and does not separate p from p² (= W30-sumproduct
    Theorem T point).
  - Overlaps with prior entries: W15-sq-lemmaP-thmT, W30-sumproduct, W30-incidence, wave-24
    rich-line row, XR-crossratio, W26-ergodic-loeb, W1-A01, W9-construct-C1, W14-tangents-A17p.
- **Why it stopped:** the structure step (bounded loads ⇒ large X_δ, or ⇒ additive approximate
  symmetry) has no mechanism, and finite-scale data contradict it. The rigidity step is folklore
  and forbids only unipotent structure, while prime witnesses use split/mixed/Singer torus structure.
- **Untried variants:**
  - Order-5 overlap statistics, i.e. the distribution of projective types of 5-tuples (S in its own
    frame coordinates). Measure whether cap-C sets differ from random there.
  - An approximate Paley-domination lemma for sets ≥ δ-invariant under many regular-unipotent u_t
    (parabola unions plus bounded repairs). It meets wave 30's recursive-YES question.
  - An exhaustive rich-cubic search (not sampling) at q ≤ 31.
  - Field-scale orchard question (S3 in the memo) for bounded loads.
  - Probability of reaching #1159: < 1%.

### W31-entropy-slicerank — Entropy (Shearer/Kahn, saturation, F_p EPI, entropic Ruzsa) and slice-rank / polynomial-rank methods
- **Wave / dir:** wave 31, `2026-12-12_wave31_entropy_slicerank/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** NO (barrier analysis + data)
- **Method & exact parameters:**
  - Prop E1 (saturation): pencil, secant and projection variables of a (1..C)-set have deficit ≤ log C + O(1) or ≤ C atoms (solid for items 1–5; the "every incidence-derived variable" dichotomy is heuristic).
  - Prop E2: the line-cover Shearer bound is a product of local counts ≥ 1 (class statement heuristic; cf. W11-alon664).
  - Prop E3: incidence-only entropy inequalities are field-agnostic (restatement of BARRIERS rows 15/29).
  - Tools checked for applicability and direction: GGK arXiv:2604.20233v3 Thm 1.1 (F_p EPI) and Thm 1.3 (sum-product, needs H_∞ ≤ (2/3)log p − K_1); Tao 0906.4387.
  - Lemma SR1: restricted ranks are monotone; ρ(X) ≤ |X| for slice, partition and flattening rank (not tensor rank).
  - Prop SR2: the diagonal/CLP form is hereditary; if diagonality on S comes from the cap alone, the bound covers two-conic (2q+1, 4)-arcs, which lie inside the blocking size window (unconditional only for incidence-pattern tensors).
  - Lemma SR3 (tangent lemma).
  - Prop SR4 (monotone separation).
  - Data on 9 prime witnesses (p = 11..37, C = 4..6), Baer q = 9, 25, unital q = 9, cap-4 sets q = 9 (18 points) and q = 27 (54), cap-6 set q = 27 (77), plus random controls:
    - entropy deficits;
    - Ruzsa distance (all charts for q = 9, 27, p = 13, 29; 300 sampled charts otherwise);
    - pair-load mutual information;
    - Hilbert function to saturation + 2;
    - flattening ranks of A[·,S], T1 = [collinear], T2 = [distinct collinear] over F_2, F_3, F_char, F_1000003;
    - F_2 kernel structure.
  - About 1 CPU-minute in total.
- **Outcome:**
  - SOLID: E1 items 1–5, E2 for the line-cover Shearer bound, E3 (tautological), SR1 (without tensor rank), SR2 as a conditional, SR3, SR4. The ambient T1 flattening rank is N over Q, (p²+p+2)/2 over F_p, 6^r+1 over F_3 at q = 3^r (Θ(q²) or q^{1.63}, ≫ Cq).
  - SOLID: the union of x² = yz and x² = yz + uz² is a (2q+1, 4)-arc, above the cap-4 window lower end 2q + 2.5 − √(6q+2.25). Checked q = 5..37.
  - DATA: every prime witness is at the random level:
    - pencil deficit 0.23–0.27 (bound 0.69–0.83);
    - min-chart Ruzsa d within 0.2 of random;
    - pair MI at the random level except cap_q11_C4, O ∈ S: 0.094 vs random 0.065 ± 0.010 (20 controls), ~3σ above;
    - Hilbert deficits 0;
    - all flattening ranks full (= s) over all 4 fields (p = 37 recomputed in review: full rank 110).
  - DATA: deficits occur only for subfield/additive sets:
    - Baer T1 ranks 7 (F_3) and 16 (F_5) = the subplane's own code rank;
    - unital F_2 rank 21/28; T2 over F_2: baer_q9 12/13, baer_q25 30/31, unital 27/28;
    - cap-4 q = 9, 27 sets have F_2 rank s−1, kernel = S minus a 2-secant pair, all 3-secants through those two points;
    - q = 27 cap-4: d = 1.914 in one chart (random min 2.427), pair MI 0.70 (random 0.02), on a sextic.
  - REFUTED (data): "(1..C) ⇒ small entropic doubling", "(1..C) ⇒ special Hilbert function" and "(1..4) ⇒ F_2 deficit". cap_q9_C4, cap_q27_C6 and p = 11 are counterexamples, so even in char 3 (1..C)-sets can be unstructured.
  - Overlap: the Hilbert-function and energy data duplicate W30-dichotomy and W30-sumproduct in substance.
  - Novelty: not found in the repo / literature read; elementary. E3 restates BARRIERS rows 15/29; E2 overlaps W11-alon664; ambient p-rank overlaps the W26-crossdomain mod-p code row.
- **Why it stopped:** barrier. Entropy and rank arguments either ignore blocking (hereditary or counting) or ignore primality (incidence-only). The prime-sensitive tools (GGK Thm 1.1 F_p EPI, entropic Freiman, p-rank) give growth lower bounds, which random-like witnesses satisfy. ROUTE TO PROOF: no.
- **Untried variants:**
  - Actual slice-rank lower bounds (not flattenings) for T2 on witnesses against lines, via Tao–Sawin LP bounds for free supports.
  - S-dependent tensors (Rédei-type) with partition rank.
  - The F_2-kernel structure of the 3^r cap-4 sets as a characterisation question ("special 2-secant through which all 3-secants pass").
  - Pair MI on symmetry-free witnesses at p ≥ 100.

### W31-modcount — Counting (1..C)-sets modulo primes via group actions and character sums
- **Wave / dir:** wave 31, `2026-12-12_wave31_modcount/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** both (YES via N ≢ 0 mod r; NO via an exact formula N = 0); attempted, data
- **Method & exact parameters:**
  - Exhaustive DFS counts N(q,C) for q = 2, 3, 4, 5, all C, and q = 7 for C ≤ 3 (`count.c`).
  - Conjugacy classes of PGL(3,q), q ≤ 5, with Fix(g) per class; checked Burnside integrality and
    N ≡ Fix(⟨g⟩) mod r for every class of r-power order.
  - Lemma 1 (Sylow U fixes nothing, any q, C < q).
  - Lemma 3: exact parametrisation of J3-invariant sets by shift sets A ⊆ F_p with
    1 ≤ Σ_A(1+χ(w−a)) ≤ C. Checked against direct DFS at 8 (p,C) pairs. Weil thresholds
    p ≥ 67 / 409 / 2713 for |A| ≤ 3 / 4 / 5. Exhaustive scans: C = 4 to 257, C = 5 to 418,
    C = 6 to 139 (review scan extends C = 6 to 1427).
  - q = 7 and q = 9 checks of Fix(elation) and Fix(J3) at C = 4.
  - Exact exponential-sum formula (F), checked at q = 2.
  - Cut-width of Singer and greedy orders, q ≤ 13.
  - Polynomial-method (Chevalley–Warning / Brink / Alon on {0,1}^n) degree budget.
- **Outcome:**
  - Values: N(2,3) = 64; N(3,3) = 468; N(3,4) = 4330; N(4,3) = 640 (= 360 Baer + 280 unitals);
    N(4,4) = 370880; N(5,3) = 0; N(5,4) = 14 611 075 = 5²·17·31·1109 (73 PGL-orbits);
    N(5,5) = 708 297 300; N(7,3) = 0.
  - Congruence checks: 0 failures.
  - SOLID Theorem D: p > C and no J3-invariant set ⇒ p³ | N(p,C). Not a new theorem: orbit–stabiliser
    applied to W14-tangents-A17p (iii) (Szőnyi 1992 / AGY Thm 1.2); new are the exact Fix(J3) formula
    and the thresholds. This holds for C = 4, p ≥ 7 and C = 5, p ≥ 11 (W14 gave p ≥ 149 for C = 4); for
    C = 6 on 23..1427 (140..1427 by the review scan) and p ≥ 2713, with 1429..2711 open. Fix(J3) = 10 at
    (5,4), giving v₅(N(5,4)) = 2.
  - The only step that fails at q = 9 is orbit size p ≤ C, a characteristic statement; the extension
    to q = p^h with p > C is conditional on an F_q-analogue of Lemma 3 (not proved). At q = 9, C = 4 the elation fixes 7398 sets (Baer, unitals, …) and J3 fixes 279.
  - Meta (solid): (M1) all group congruences are N ≡ N^R, so YES is equivalent to invariant-set
    existence. (M2) gap N ∈ {0} ∪ [p³,∞), so a mod-p^k congruence can never separate 0 from
    positive, and NO needs N < p³ ⇔ N = 0. (M3) Chevalley–Warning / Brink / Schauz need Σ(r−1)d_L < n, which fails since
    #lines = #points; Alon's CN allows Σd_L = n, but the borderline parity encoding has coefficient
    per(H) ≡ det H ≡ 0 mod 2; exact encodings over F_r, r > q+1, need d_L ≥ q+2−C; the mod-p part
    repeats the wave-26 mod-p-codes barrier. (M4) any DP order has a cut with ≥ n−q−1 open lines
    (state bound 2^{n−q−1} only for naive DP). Gap c·p⁶ refinement: sketch, not re-checked against
    Mitchell's list. (M5) formula (F) has the first moment as its main term.
  - ROUTE TO PROOF: no.
- **Why it stopped:** Every exact congruence is satisfied by N = 0 and is field-agnostic beyond the
  characteristic. Upgrading to existence or non-existence reduces to invariant-set search or to the
  bound N < p³ (equivalent to the problem).
- **Untried variants:**
  - C = 6 J3 scan for 1429 ≤ p ≤ 2711.
  - Exact N(7,4) via orbit enumeration (independent test of 7³ | N).
  - Weighted counts with weights not polynomial in the loads (e.g. depending on the pair-load
    profile), evaluated through the Sylow congruence. Likely blocked by M1/M2 as well.

### W32-mobius-helfgott — Two-pencil (Möbius) coordinates; growth in SL2(F_p)/PGL(2,p)
- **Wave / dir:** wave 32, `2026-12-12_wave32_mobius_helfgott/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/dictionary_test.py, moments.py, growth.py, baer_frame.py; data/*.out)
- **Direction:** NO (lens: product theorems / Dickson in PGL(2,p))
- **Method & exact parameters:** Exact dictionary S ↦ M on pencils(A) × pencils(B), lines through neither A nor B ↦ φ_L. Steiner extension to PGL(2,q) via conics through A, B. Factorial moments F₁..F₄ of conic loads N(g). Product-set growth of rich sets {N ≥ t} (|HH⁻¹|, |H³|, ⟨HH⁻¹⟩) against random subsets of PGL(2,q) and random point sets. Baer frame at q = 9. Witnesses: p = 7, 11 (cap 4), 13, 17, 19, 37 (cap 5), 47 (cap 6, 129 points), q = 9 (Baer, an 18-set, a 28-set), q = 27 (54-set, cap 4); 2 random frames each. Under 2 CPU-min.
- **Outcome:**
  - SOLID: the φ_L fill exactly one Borel B ≅ AGL(1,q) (solvable, order q(q−1)); the dictionary is AG(2,q) with A, B at infinity. Verified on all lines of all 7 test sets (e.g. 702/702 at q = 27).
  - SOLID: PGL(2,q) ∖ B ↔ nondegenerate conics through A, B, with N(g) = |S ∩ C_g|. Cap C constrains N only on B.
  - SOLID: F₁ = m(q−1)², F₂ = (q−2)P₂, F₃ = T₃ − Σ_B n(n−1)(n−2) (sharp 3-transitivity); identities for every S, verified independently in review. Moments ≤ 3 carry only line data, for all q.
  - SOLID (a, c); (b) solid per coset, tail statement heuristic: growth barrier. Load classes Φ_j are dense in the solvable B: small tripling, and SL₂ product theorems do not apply; growth in B is governed by sum-product-type estimates (Rudnev–Shkredov arXiv:1812.01671, verified). A threshold set whose intersection with a coset gPSL has relative density ≥ p^{−1/3} triples to the full coset by quasirandomness (Gowers / Nikolov–Pyber); that lower-density sets arise only from t(p) → ∞ is heuristic (Poisson model). Dickson excludes only subfield subgroups, and those are not the q = 9 mechanism.
  - SOLID + DATA: at q = 9, with A, B on a Baer line, M is a permutation matrix of an F₃-additive, non-F₉-affine σ; graph loads are {0, 1, 3}. Subfield structure appears as additive structure, not as PGL(2,3).
  - DATA: rich sets have |HH⁻¹|/|H| equal to random within 4 % (p = 47: 85.9 vs 86.5 at |H| = 92), ⟨HH⁻¹⟩ = PGL(2,q) always, and conic-load maxima are as for random sets. F₄ z-scores against row/column shuffles lie in [−3, +4.3] with no prime/composite pattern (deviations: the Baer and unital-type sets at q = 9, and also the prime p = 19, frame 0, z = +3.0).
  - ROUTE TO PROOF: no.
- **Why it stopped:** no object of intermediate size: the hypothesis lives on a solvable subgroup (dense there, sum-product territory, W30-sumproduct), and its PGL(2,p) extension (conics) is unconstrained beyond third moments.
- **Untried variants:** F₄ (6-point conics through A, B) as a target statistic with a proof that cap C forces an excess or deficit (needs a 4th-moment input not given by lines); three-centre compositions φ_{CA}φ_{BC}φ_{AB}; row-only approximate stabilisers computed numerically; the multi-valued-σ (centre-window) version of the Baer-frame proposition combined with W31-directions.

### W32-vosper-critical — Inverse sumset theorems in Z_p (CD, Vosper, Freiman 2.4, Kneser) on (1..C)-sets
- **Wave / dir:** wave 32, `2026-12-12_wave32_vosper_critical/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/plane.py, sets.py, find_sets.py, find_more.py, levelsets.py, run_levelsets.py, q27_check.py; out/)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** affine tomography of S on parallel classes and pencils, and the search for near-critical pairs. Lemma F: Fourier slice decoupling, so projections are independent over R; the third-class convolution appears for product grids (the converse fails). Lemma R: representation ≤ R ⇒ |A+λB| ≥ |A||B|/R, and near-critical (excess k) ⇒ (|A|−R)(|B|−R) ≤ R(R+k−1). Lemma N: c concurrent lines, c exceptional lines, every q. Prop. K: the q = 27 two-graph {(x, ±x³)} (53 affine points plus one added ideal point; loads {1,2,3,4}). Census of all affine level sets of pencil loads over all (Q, L0): 17 sets over 11 orders (local search at q = 7..31 including 9, 27; Baer, Hermitian, two-graph; repo witnesses p41_K5, p59_K7), each against one random set of equal size; subgroup-coset count at q = 27. 1 core, nice 19, < 6 CPU-min.
- **Outcome:**
  - SOLID: Lemmas F, R, N (standard / folklore). Lemma R applies only to sumsets realised point by point in S: near-critical pairs there have min ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2 (≈ 2C for bounded k, ≈ 2.4C for Freiman-2.4 excess). That this bounded scale is characteristic-blind is HEURISTIC (W19 Lemma LE proves it only up to 6 literals at cap 4). That level sets of pencil loads cannot be near-critical ("(V) cannot come from the loads") is HEURISTIC.
  - SOLID: Prop. K, a per-class refinement of W30-sumproduct (which already has H + H = H and the two-graph (1..4)-set): the {load ≥ 3} level sets are the index-3 subgroups H_m = Im(x³ ∓ mx), and {load = 4} = H_m ∖ {0} (|U+U| = 9 < 15). At primes the exact mechanism is impossible (additive maps are linear).
  - DATA: at primes the all-size AP (Vosper-critical) level-set counts are at the random level (set/random 0.82–1.10 for local-search sets, 0.47 and 0.75 for the repo witnesses); #crit ≥ 5 sits above random for q = 13, 19 and p = 41 (228/141, 138/122, 10/2), with one control per set and no significance claimed. At q = 27 the two-graph has exactly 26 order-9 coset level sets; generic local-search (1..7)-sets at q = 27 and random sets have 0.
  - The premise "third class = convolution" is refuted as stated; "bounded loads force criticality" is not observed above the random level at finite p and is equivalent to NO asymptotically. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Bounded loads imply expansion for sumsets realised in S, and blocking implies covering; neither produces small sumsets except at scale O(C), so Vosper, 2.4, Serra–Zémor, Grynkiewicz and Candela–Serra–Spiegel get no input. The Kneser structure at 3^r belongs to the algebraic construction. This is the additive-combinatorics restatement of W30-sumproduct's barrier (Theorem F / Barrier F-energy).
- **Untried variants:** criticality of level sets under Möbius-invariant notions (projective APs / cross-ratio orbits on PG(1,p)) rather than affine charts; restricted sumsets along the bipartite graph S with the joint constraint over all p − 1 dilations (a Kakeya/direction-type count, close to W31-directions); the census at q = 243 and on more repo witnesses (p ≥ 101) with several random controls.

### W32-polychromatic — Polychromatic / cover-decomposition numbers and discrepancy of the line hypergraph
- **Wave / dir:** wave 32, `2026-12-12_wave32_polychromatic/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/poly.py, singer_part.py, frob_part.py, pc_bounds.py, balanced.py; poly_q*.json, singer_part_*.json, logs)
- **Direction:** NO (lower bound) via cover-decomposition / discrepancy; literature; data
- **Method & exact parameters:** read Bollobás–Pritchard–Rothvoss–Scott, "Cover-decomposition and polychromatic numbers", arXiv:1009.6144v3 (SIAM J. Discrete Math. 27, 2013; the arXiv ID in the original brief was wrong), and extracted exact statements; exact reformulations of c (sparse linear discrepancy D((C+1)/2) ≤ (C−1)/2; C-bounded pencil cover; partition into cap-C sets, cpart); Theorem 1: pc(PG(2,p)) ≤ ⌊N/⌈3(p+1)/2⌉⌋ (Blokhuis + Jamison), pc(PG(2,r²)) = r²−r+1 (Baer + Bruen); CP-SAT (1 worker, 30–300 s/call) for c, pc, pc_C, cpart at q = 2, 3, 4, 5, 7, 8; Singer-subgroup-invariant partitions q = 7 (d = 3, 19), q = 9 (d = 13); Frobenius-invariant searches q = 8, 27; random balanced colourings q = 7..41. About 50 CPU-minutes.
- **Outcome:**
  - BPRS implies only pc(Π) ≥ (q+1)/(ln q + O(ln ln q)) for all planes (for PG(2,p), pc ≥ (1/3 − o(1))p is already known, BMPS06 via W30-lit-typeset) and cap-O(log q) partitions (= known random bound); its tightness examples are not planes.
  - Theorem 1 (SOLID): pc is prime-sensitive (≤ ~2p/3 at primes vs q−√q+1 at squares) but only at |S| ≈ 1.5p. The Blokhuis count is already in W30-lit-typeset (3); new here are the line-containing case (Jamison) and pc(PG(2,7)) = 4.
  - DATA: cpart = 3, 3, 3, 4, 4, (4 or 5), 4 for q = 2, 3, 4, 5, 7, 8, 9 (q = 7: 3 cosets of the order-19 Singer subgroup; q = 9: 7 Baer subplanes; poly_q7.json's "cpart": 5 is stale); c = cpart for q = 2, 3, 4, 5, 7, 9; q = 8: c = 4, no Frobenius-invariant cap-4 partition with 3 or 4 classes, cap-4 partitions UNKNOWN (also in independent review runs). pc = 1, 2, 3, 3, 4, ≥ 5, 7 for q = 2, 3, 4, 5, 7, 8, 9 (proved for q ≤ 7 by Theorem 1 + witness). This computes the W30-lit-typeset untried variant k_C(q) = pc_C for q = 7, 8, 9 (pc_4 = 4 at q = 7 and 7 at q = 9; q = 8 only bounds: pc_4 ≥ 3, pc_5 ≥ 5). Review: at p = 11 the 7 cosets of the order-19 Singer subgroup are not blocking; at p = 13 the 3 cosets of the order-61 subgroup give cpart(13) ≤ 7.
  - Recaps of earlier repo results: R1 (W26-meta-spencer), Prop. 5 parametric blindness (BARRIERS row 29, W26-meta-spencer), Prop. 6(a) second moment c ≥ 4 (row 29), Prop. 6(c) vacuous LP (row 15). Prop. 6(b) (determinant/volume) heuristic. Prop. 7 scale mismatch: items (1)–(4) solid (prime-only size theorems sit at (t+½)p, objects built from a cap-C set of size s ≥ 2p have size ≥ 2tp; corrected in wave 37: s ≥ 2p is Prop. 7's hypothesis, not a consequence of Lemma Δ(ii), which is the squarefreeness of G and excludes no sizes, e.g. the Klein set s = 21 < 2p at p = 11); the conclusion "a contradiction can come only from such a T" is heuristic. Needed input (I_C) is equivalent to the conclusion for t = 1.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier (parametric blindness + scale mismatch); same missing step as wave 30 ("bounded loads ⇒ intermediate-scale structure").
- **Untried variants:** cpart(PG(2,p)) vs c(PG(2,p)) for p = 11, 13 by other means than Singer subgroups; pc(PG(2,27)) ≥ 19 via F₃-linear blocking sets; whether the repo's one-orbit Singer witnesses are single cosets (then cpart ≤ 8 at p = 461); certified (DRAT) versions of the q = 8 cap-4 partition verdicts; k_C(q) at q = 11, 13.

### W32-target-cap4 — "No cap-4 blocking set in PG(2,p), p ≥ 13": general-p skeleton, reach of the paper's lemmas, Lemma T*, Cor T* as LP cuts at q = 17, 19 (with deepening)
- **Wave / dir:** wave 32, `2026-12-12_wave32_target_cap4/` (memo.md, review.md; deepen.md, review_deepen.md; adversarially reviewed, required edits applied; scripts/skeleton.py, lemma_test.py, lemmaT_test.py, clean_count.py, jspec.py; deepen_scripts/tstar_lp.py, tstar_cert.py, cube_counts.py, clean_lp.py; review_deepen_scripts/)
- **Direction:** NO (lower bound): reduction analysis + partial lemma + pipeline cut
- **Method & exact parameters:**
  - General-q version of the paper's Sec. 2 skeleton (moment window, D = t2+t3 identity, per-point identities 3v4 = s−1−v2−2v3, 3v1 = q+4−δ−2v2−v3, cases (k,s)); recomputes the 37 cases at q = 13; 44/65/107/334 cases at p = 17/37/101/1009. Applicability map of Lemmas P, Δ, T and Ball-on-U for p up to 1009.
  - Prop 2.1: (Δ) is implied by the blocking + cap-4 conditions when (q+1−w)⌊2e/3⌋ ≤ e(e−1).
  - Lemma T* = paper Lemma T with 3f ≤ p−2 relaxed to f ≤ p−2 (same proof; algebraic centres η_Q ≡ 0; ℓ ∩ S ≠ ∅); Cor T*: ≤ (p+2f)/3 cube directions per line (trivial for n ≤ f).
  - Tests of P, Δ, T* on cap-4 sets at p = 7, 11 and q = 8, 9, 16, 27; clean-point count (T* vs mod-3 lower bound) for p ≤ 2003; 4-line j-invariant spectra. Under 5 CPU-minutes.
  - Deepening: Cor T* as cuts in the level-one type LP of results/counting on every (k,s,t4) open in final_status_p17/p19 (328 + 393 spectra): clean types on tangents/4-lines (s ≡ p+1 mod 3), single-defect types on 2-/3-lines (other residues); ρ = LP max of cut left side / bound; exact Farkas certificates for removals. Cube directions per line vs bound on q = 9 s = 19, p = 7 (4 sets), Klein p = 11, p = 13 near-misses (s = 28, 29), local-search near-misses p = 17 s = 36, p = 19 s = 41. LP min of clean points at s ≡ p+1. About 10 CPU-minutes. Review of the deepening re-ran all s ≡ p+1 spectra with an independent LP.
- **Outcome:**
  - SOLID: skeleton (restates repo material); Prop 2.1 (Δ has no content beyond the counting bound inside the W1-A03-T1 window for p ≥ 31; independent scan: empty for 31 ≤ p ≤ 1019; known in substance as the 2/3 barrier, W16-nearcube); Lemma T*, Cor T* (an immediate relaxation of the paper's Lemma T: the hypothesis 3f ≤ p−2 is unused in its proof; in characteristic 3 the proof fails for every f).
  - DATA (repeat/extension of W19-charfilter-data for P, Δ): P and Δ hold on all char-2/char-3 sets (q = 27 54-set: 287 Δ-lines, max ratio 0.69). Among P, Δ, T* only T* is violated in char 3: at q = 9 by the unital (an exact (1,4)-set, nothing new over W19) and by the s = 19 = 2q+1 set (6 > 5 cube directions on a tangent; spectrum t1 = 40, t2 = 27, t4 = 24, D = 3q, window centre; not an exact (1,4)-set: the first char-3 failure of a repo lemma on such a set). T* holds at p = 7, 11, q = 8, 16 and is not exercised at q = 27 (≤ 1 cube direction per line), so W19's untried variant "q = 27 sets near s ≈ 44" stays open.
  - Clean-point counting with Cor T* + mod-3 identity excludes only sizes outside the T1 window (weaker than W1-A03-T1): a contradiction needs D < 8p/9 (D < p without centres), but D ≥ p−1, and D ≈ 3p at the centre, where the mod-3 identities do not force any clean point. T* itself is a non-vacuous constraint at the centre.
  - Core(p) = A03 on the whole T1 window (≈ 4√p sizes; 128 at p = 1009, not the 64 upper sizes printed in skeleton.txt); hand-generalisable part of the q = 13 proof = window ends only.
  - Deepening, DATA: for s ≡ p+1 the Cor T* cut gives zero gain: 0/91 (p = 17) and 0/122 (p = 19) open spectra removed, ρ ≤ 0.76 and ≤ 0.62, ≈ 0.45 at the centre (confirmed by independent code; redundancy shown for the level-one LP only). Other residues, lower window end, paper's own Lemma T range (f = 4): p = 17 10-31 loses t4 ∈ {60, 61}, p = 19 11-34 loses t4 = 85 (new; 9-31/61 and 11-34/86 were already removed by the paper's Thm poly(c)); EXACT rational certificates checked with two independent row builders; no (k,s) case closed. Net gain 3 of 721 spectra, none at the centre.
  - Deepening, cube counts: max n/bound 0.80 at primes (Klein, p = 11), ≤ 0.29 near the centre at p = 13 (near-miss sets), 0 on the p = 17/19 local-search sets (uninformative: 18–31 bad lines); q = 9 s = 19 has 1.20 (all 6 clean points aligned on one tangent). The level-one LP allows 0 clean points at the centre (minimum over t4 per (k,s) case) in all open cases but 9-36 at p = 17 (10); single spectra force up to 27, irrelevant to Cor T*.
  - HEURISTIC (downgraded in review_deepen.md): in the level-one LP (ρ ≈ 0.45) and on all available prime data T* is far from tight at the centre; there is no proof of Θ(p) slack.
  - ROUTE TO PROOF: no.
- **Why it stopped:** at the window centre D ≈ 3p, so the mod-3 identities force neither clean off-S points nor low-excess lines (needed by Δ), and every prime-sensitive lemma available acts through such objects. Cor T* is redundant as an LP cut for s ≡ p+1 at q = 17, 19, and T* is far from tight at the centre at primes (heuristic: LP and near-miss data only); T* constrains aligned clean points, which only the char-3 alignment at q = 9 produces. Forcing them would be a "bounded loads ⇒ intermediate-scale structure" theorem (waves 30–31).
- **Untried variants:** level-2 LP (verify_l2 types) with the T* cut at the lower end s ≈ 2p − 3 (where ρ > 1); T-cut combined with the Thm poly Δ/P rows in one LP at the lower window end; T2 centre-incidence rows with S-types (needs line-local data, not linear at type level); a "forced clean points" structure statement at the centre (a near-(1,4)-set has a line with ≥ (5/9+ε)p clean points), tested on q = 9, 27 data; versions of T* for near-cube directions with a bounded number of defect lines (a weighted T for points with exactly 2 defect lines; no polynomial identity known); q = 27 sets near s ≈ 44 that exercise T* (W19 untried variant).

### W33-sdp-prime-axioms — Moment LP/SDP augmented by prime-only axioms (Blokhuis, Ball t-fold, Rédei–Szőnyi, CD, SdZ) on derived configurations
- **Wave / dir:** wave 33, `2026-12-12_wave33_sdp_prime_axioms/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/exactlp.py, moment_lp.py, centre_rows.py, twograph_symbolic.py, twograph_rows.py, axioms_on_sets.py, tfold_constructions.py; out/)
- **Direction:** NO (lower bound): attempted escape from W19-charfilter-barrier → barrier
- **Method & exact parameters:**
  - Exact rational LP: moment identities, plus Blokhuis s ≥ 3(p+1)/2, plus Ball rows Σ_{k∈W} t_k ≥ (t_W+½)(p+1) for every W ⊂ {1..C}. Folds certified from the pencil identities with minimality; dual-line-freeness certified conservatively (review: also all rows with the applicability test dropped).
  - Scan of all window sizes for C = 4..8 at p = 101 and 1009, strided at p = 10007 (C = 8, p = 10007 stopped). Centre excess of every applicable row.
  - Two-graph S_q (q = 3^r, r odd): closed-form type (proof via F_3-linearity), margins for every axiom and row for r = 3..15, full incidence check at q = 27 and 243.
  - True-fold Ball for all W on 14 sets: q = 9 Baer and Hermitian, q = 27 and 243 two-graph, primes 7..151.
  - Random/greedy line-free t-fold sets at p = 101, 151, 211 (review: also at the low folds t = 8, 10 at p = 101); conic exterior. About 25 CPU-min.
- **Outcome:**
  - SOLID: Theorem 1, a corollary of W19-charfilter-barrier Thm 1 (new input: Lemma 3.2 and the row margins; the S_q mechanism is W25 §3 / W30-sumproduct / W32-vosper-critical Prop. K; only the closed-form type vector is new). S_q satisfies all type-A axioms: Blokhuis (q/2 − 3/2), Ball on U_{≥2} with floor and true fold q/3 ((5q−9)/6), all LP rows for C = 4..8, with all rows included unconditionally (minimum margin +0.75(q+1)). So the augmented first-order system is feasible for all large real q, hence at large primes, for every C ≥ 4.
  - Theorem 2, asymptotic and conditional only: applicable centre rows have slack 0.10p² (C = 5) and 0.07p² (C = 7), no applicable row at the C = 6, 8 centres, minimum 0.015p² over sampled sizes (the 0.104/0.18/0.23/0.27p² figures were the inapplicable U_{≥2} row). Random line-free t-fold sets have excess O(p^{3/2}√log p), uniform in t ≤ (1−δ)p, so asymptotically any true fold–size theorem is inert for C ≥ 5. The finite-p "inert" claim is REFUTED: at p = 101 random+greedy sets reach excess 5.8p (t = 8) and 6.2p (t = 10), above the LP slack 1.49p and 2.94p of the applicable low-fold rows.
  - Exact scan: Blokhuis removes s < 1.5p (5–6% of the C ≥ 5 windows). For C = 4 the Ball rows remove only lower-end sizes relative to the bare moment LP; relative to W1-A05 Thm 1 the gain is zero at p = 101 (W28-p6), not shown positive at 1009. Nothing for C ≥ 5. The C = 4 centre s ≥ 2p+2 has no applicable row.
  - One-point identity: Ball_true(U_{≥2}) ⇔ max_P ν_1(P) ≥ (t_1 + (3p+1)/2)/(p+1) = mean_{Q∉S} b_1 + 3/2 − 1/(p+1) − t_1(s−1)/((p+1)(N−s)) (the −1/(p+1) term and the max over all points added in review).
  - Data: only the q = 9 Baer subplane violates a type-A axiom; the Hermitian unital passes (+1.30). The p = 13 and 17 sets used are non-minimal. Tangent regularity does not separate char 3 from primes (raw p = 7, 11 values 1.07, 0.75 bracket S_q's 0.95, 0.99). S_q violates only structural axioms: Rédei on graph(x³) ((q−1)/2 directions) and CD on its subgroup level sets.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Counting-level prime axioms are satisfied by the char-3 two-graph family, so Tarski–Seidenberg still applies for every C ≥ 4. For C ≥ 5 they are also Θ(p) too weak against Θ(p²) slack, and asymptotically any true version is too weak because of random t-fold sets. Structural axioms (directions, sumsets, incidences) have no bounded-type linear shadow: they need a forced ≈ p-size structured sub-configuration, the same missing step.
- **Untried variants:**
  - An LP with an explicit extremal variable (max tangent number) plus a stability theorem "t-fold blocking set with near-regular pencil counts ⇒ subfield structure" at primes; it must fail on S_q.
  - The exact profile LP (with pair rows) plus Ball_true as a disjunction at p = 13..31, to measure absorption directly.
  - A finite-p optimal fold–size theorem for the low-fold lower-window rows at C = 7, 8 (not excluded at p = 101).
  - Literature check of Szőnyi's k < p direction theorem, of multiset versions of Ball's bound, and of Ball 1996 in the primary source.

### W33-nie-adapt — Nie's containers + Janson transferred to the deterministic plane PG(2,p)
- **Wave / dir:** wave 33, `2026-12-12_wave33_nie_adapt/` (memo.md, review.md; adversarially reviewed, required edits E1–E6 applied; scripts/plane.py, nearmiss.py, containers.py, summarize.py, sslp.py, amplify.py; data/)
- **Direction:** NO (method transfer) + data
- **Method & exact parameters:**
  - Full re-read of Nie arXiv:2609.07736 (Lemmas 3.1–3.3: randomness only in Lemma 3.3; Lemmas 3.1–3.2 hold in every projective plane).
  - Elementary propositions: vacuity of covering families (Prop. 2.1); leaf size weaker than the arc bound (C−1)(q+1)+1 (Prop. 2.2); amplification lemma via conics (one (1..C)-set ⇒ ≥ 2^{m(q+1)−2mC−2m(m−1)} (1..C+2m)-sets; checked at p = 13, 17) and the sandwich for the trivial per-container bound (Prop. 2.3); down-closed leaf certificates ⟺ NO_C (Thm 3.1); zero supersaturation below m_C ≥ ⌊C/2⌋(q+1) − 2⌊C/2⌋(⌊C/2⌋−1) (Thm 3.2); exact moment-LP supersaturation Σ binom(x_L,C+1) ≥ st/(C+1), #overfull ≥ st/((q+1)(q+1−C)), LP-verified for q ≤ 101 (Prop. 3.3); injected randomness (Prop. 4.1); line-free refinement of containers at cost 2^{(C+ε)p} (Prop. 4.2).
  - Data: Kleitman–Winston containers (f = ⌈q/2⌉, q, |S|) of 54 cap-C sets (witness, near-miss, random maximal) at (q,C) = (7,3/4), (9,3/4), (11,3/4), (13,4/5), (17,4/5), (27,3/4); 162 runs, about 11 CPU-min.
- **Outcome:**
  - SOLID (elementary, no theorem of independent interest claimed): any covering family or down-closed leaf certificate is equivalent to NO_C (Prop. 2.1, Thm 3.1); the trivial per-container bound 2^{|X|} cannot close, and a working count bound is sandwiched between NO_{C+2m} and NO_C (Prop. 2.3).
  - Thm 3.2 application corrected in review: the C = 4 window is 2p + 2.5 ± 2.45√p; two disjoint conics give cap-4 sets of every size up to 2p+2, so zero (C+1)-supersaturation is proved only on the lower half of the window (ending 1/2 below the centre). The upper half needs m_4(p) ≥ 2p + 2.5 + 2.45√p, which is open (reviewer local search: 34 at p = 13, 42 at p = 17; weak). For C ≥ 5 the window ≈ [(C ∓ √(C²−4C))/2]q has centre far above the conic bound.
  - Prop. 3.3: the overfull-line count is minimised by one heavy line; leaves (|X| ≤ 2kq) contain at most ≈ 2k full lines (not Θ(q)); one full line already makes a leaf blocking.
  - Injected randomness: P(some cap-C set blocks 𝓛_ρ) < 1 is equivalent to NO_C for every ρ ∈ (0,1]; only the quantitative union-bound target is harder. The sparsified scheme needs "every cap-C set misses ≥ ((C+ε) ln 2 + o(1))p/ln(1/(1−ρ)) lines" (corrected from p/ρ); explicit sets refute it at p = 7 (7 missed lines, for ρ ≲ 0.875) and p = 13 (4 missed lines, arc28_4external, for ρ ≲ 1 − e^{−9}); as ρ → 1 it becomes NO_C. The heavy-line variant's natural sufficient lemma is false (cap-8 set at p = 461).
  - DATA: containers of non-blocking cap-C sets are blocking where NO_C is a theorem ((7,3), (11,3), (13,4): 15/15 runs at f = ⌈q/2⌉, 5/15 at f = q), alike at q = 9, 27.
  - The needed per-container lemma RB_C ("blocking X, |X| ≤ λp ⇒ Σ binom(x_L,C+1) ≥ δp²") implies NO_C without containers and fails at q = 9, 27; its linear and count variants are false in every plane (a line).
  - Relation: replaces W1-A06's meta-claim by provable statements; W30-lit-typeset ("no primality-using tool acts at |S| ≈ 2p..Cp") is the precursor of the Ball remark. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. In the deterministic plane there is no probability to union-bound against; leaf certificates reduce to NO_C, and supersaturation is zero on the lower half of the C = 4 window. Even non-trivial supersaturation on the upper half would not help, since Thm 3.1 and Prop. 2.1 still make any leaf certificate equivalent to NO_C. Known prime-sensitive supersaturation (Ball-type arc bounds) acts only at size ≈ (C−1)p.
- **Untried variants:**
  - Determine or bound m_4(p) against 2p + 2.5 + 2.45√p: survey (k,4)-arcs in PG(2,p), strong searches at p = 13..61, the trivial bound 3p+1 and moment bounds.
  - An inverse theorem "cap-C sets of size ≥ λp at prime p lie near a curve of degree ≤ C" as a stability form of Thm 3.2 (irrelevant to blocking via AGY).
  - Containers for the dual or tangent structure (lines of load 1), as in W13-rigid (Thm 3.1 applies to any down-closed version).
  - Re-read Ball 1996 (and Ball's (t+½)(p+1) t-fold paper) to state top-of-range prime-sensitive supersaturation exactly.

### W33-synthesis — Cross-wave synthesis: map of NO-proof forms, inverse statement S\*, Closure Lemma, YES requirements, ranked attacks
- **Wave / dir:** wave 33, `2026-12-12_wave33_synthesis/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/maxent.py, curvecover.py, run_cover.sh, kr3_control.py, eta.py, kappa.py, run_kappa.sh, sat_pencil3.py, pg.py; out/*.txt)
- **Direction:** reduction / architecture (NO and YES), plus data
- **Method & exact parameters:**
  - Read BARRIERS_INDEX (69 rows), the TRIED_LOG table of contents and untried list, the memos of waves 24–33, and AGY arXiv:2510.15332 §1, §3.
  - Map: 7 proof forms (counting, local-to-global, algebraic, symmetry, additive inverse, analytic, computational), each with its barrier and the hypothesis to be added. Characteristic filter (Lemma 2.1) and centre filter (Lemma 2.2).
  - Closure Lemma: robust AGY via Entin's Chebotarev (as quoted in AGY Thm 3.2; Entin not read), der(d)/d! ≥ 1/3.
  - S\*(C) and the vacuity analysis. Observation 3.4 (non-reflexivity of known families). Proposition 3.6: σ_alg(K) for full reflexive unions against the max-entropy m_K.
  - Data: m_K for K = 4..12; greedy conic/cubic covers (random interpolation) on the q = 9, 27 sets, 7 W16 cap-5 sets (p = 29..43), cap 6 at 47, 79, cap 8 at 101 (free) and 151 (kr:3), cap 9 at 151, with random controls; kr:3 positive control; skew fractions of {y = x³} ∪ {y = νx³} at q = 27, 29, 101, 233, 1009 and of 4 random cubic graphs at p = 233 (300 trials), 1009 (60 trials); pencil concentration κ on 17 sets; SAT (CaDiCaL, 75 s external kill) for pencil-uniform shapes A (|S| = 2q+1) and B (two-graph, |S| = 2q). About 50 CPU-min.
- **Outcome:**
  - Every NO form needs a structured object of size ≍ p (H1) or a constraint not polynomial on bounded types (H2); H2 reduces to H1 in practice (heuristic).
  - A key lemma for cap C must fail in PG(2,p^r) for odd p ≤ C−1, in char 3 at C = 4 (W33-type1n Thm A with p = 3 plus the moment bound) and in char 2 for C ≥ 6.
  - Closure Lemma (solid mod Entin; routine extension of W1-A01-defin / AGY Thm 3.1 by an exceptional set E, not new): S ⊆ Γ ∪ E with Γ ≤ k curves of degree ≤ D, loads ≤ C, |E| < 3^{−k}p/2 ⇒ not blocking for p > p₁(k,D,C).
  - S\*(C) ⇒ NO, and S\*(C) is equivalent to NO_C at large p (vacuity): a reformulation, not a reduction. As an inverse statement S\*/S\*⁺ is the W30-dichotomy untried variant (and W28-p3-char0 "robust Thm 5").
  - Every known bounded-cap family is a union of non-reflexive curves (exactly where Entin fails).
  - "Algebra is a handicap, so no extremal principle forces S\*" is REFUTED for subsets (review): σ_alg(K) > m_K holds only for full curve sets; 7 general cubic graphs thinned to loads ≤ 12 at p = 307 have skew fraction 0.0007–0.0008 < m₁₂ = 0.0016 (16× below σ_alg(12)). Whether an extremal principle forces S\* is open.
  - Data: q = 27 cap-4 set = 2 cubics (54/54); kr:3 cap-8 set at p = 151 = 4 cubics + 2 vertices (not detected by the sampler); free prime witnesses at random level (2-cubic share 0.07–0.52 against random 0.11–0.43; κ ratio ≤ 0.59 for p ≥ 23 against 26/28 at q = 27), excluding only k ≤ 2, D ≤ 3 coverings; two-graph set at primes has skew 0.107–0.133 ≈ 1/9 (0 at q = 27); 4 random cubic graphs: min skew 0 at p = 233, ≥ 5376 lines at p = 1009; m_K = 0.184, 0.109, 0.063, 0.036, 0.020, 0.011 (K = 4..9; the max-entropy law is W30-dichotomy / W1-A06 H5, only the min-over-μ table is new); W28-p4 floors cross m_K at p ≈ 91/144/233 (K = 5/6/7).
  - SAT: shape B (C = 4) SAT at q = 9, UNSAT at 5, 7, no verdict at 11, 13, 17, 27; shape A SAT at (5,4) and (11,5) (the C = 5 analogue is false at p = 11), UNSAT at (7,4), no verdict at q = 9. Partial repeat of W33-type1n Prop F (looser Boros shape SAT at (7,4)).
  - YES needs an exact, non-algebraic, non-torus load mechanism valid in every plane; none is known.
  - ROUTE TO PROOF: no.
- **Why it stopped:** synthesis complete. S\* has no mechanism and is equivalent to NO_C at large primes; its prime side is the known W1-A01/AGY argument; the one structural argument about S\* (Prop. 3.6 consequence) fails for the subset class S\* uses. Budget about 50 CPU-min, part of it lost to a SAT time limit that did not trigger.
- **Untried variants:**
  - (1) S\* in fixed characteristic: unconstrained cap-4 search in PG(2,27) (whole window, especially small s near 44) and PG(2,81), cap-5/6 in PG(2,25), PG(2,2^r); classify hits with curvecover/κ plus a degree-Q additive-graph detector (Q = 9 Thm-A sets at q = 81 lie on degree-9 curves). Repo status: W25 enumerated additive two-graph sets at q = 27; unconstrained search at q = 27 untried.
  - (2) Pencil-uniform subproblem: certified (DRAT) shapes A/B for p = 11..23, then theory via D(m) = 2p − R(m)/2 and the Rédei/Gács direction spectra.
  - (3) Degree-uniform Chebotarev T_θ (Bonferroni J ≈ 3k, Lang–Weil on collinear tuples), numerics on interpolated curves of degree p^{0.2..0.45}; read Entin's paper for the degree dependence of the error term.
  - (4) Gibbs / subset-thinning test (near-repeat of the W30-dichotomy untried variant): ê_K/N against m_K with 10× the W28-p4 budget at p = 307..503, including thinned unions of k bounded-degree curves as seeds.
  - (5) Explicit p₁(k,D,C) by coefficient optimisation for unions of general cubics and conics.
  - Robust (proportional) Theorem K for S\*⁺.

### W34-c1_tangentfree_shapeB — Tangent-free branch (shape B) and shape A for C = 4: SAT, exact bookkeeping, residues
- **Wave / dir:** wave 34, `2026-12-12_wave34_c1_tangentfree_shapeB/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/gf.py, plane.py, gencnf.py, run_sat.sh, checkmodel.py, dprofile.py, char3_family.py, verify_q9_family.py; out/runs.txt, out/*.model)
- **Direction:** NO (C = 4)
- **Method & exact parameters:**
  - Branch: R ∉ S on no tangent, so all loads through R are ≥ 2 and ε = s − 2q − 2 ≥ 0 (Lemma 1).
  - CNF shapes B0 (R ∉ S, all columns of load 2, slope set I free), Ble2 (all lines through R of load ≥ 2, ε ≤ 2, totalizer encoding) and A (O ∈ S, ℓ∞ ∩ S = {O}, columns of load 3 with O). Symmetry breaking (0,0), (0,1), (1,0) ∈ S; cubes on the second point of column 1.
  - CaDiCaL 3.1.0 with LRAT (lrat-check) and DRAT (drat-trim); 90–150 s caps (compute limit 45 min) at q = 5, 7, 9, 11, 25, 27.
  - Exact identities for B0; explicit char-3 family {x³} ∪ {c x³ + d x + e}.
  - Review: independent naive-subset B0 encoding (pysat Cadical153), with exactly 2 slope points at q = 5.
- **Outcome:**
  - p = 7: B0 and A UNSAT, certified (LRAT + DRAT); first certified B0 instance (B0 independently reproduced, 2.3 s). The W33-synthesis "shape B" (|S| = 2q, O ∈ S) is a different shape.
  - q = 5: Ble2 SAT (ε = 2); B0 with k = 2 SAT, ε = 0 tangent-free, |S| = 12 (review witness: affine (0,0),(0,1),(1,2),(1,4),(2,3),(2,4),(3,3),(3,4),(4,3),(4,4), slopes (3),(4)). So the exact branch is SAT at the smallest prime.
  - q = 9: B0 SAT with ε = 0; explicit family c = −1 (24 triples, independently recounted). q = 27: the family is empty; the char-3 two-graph set (|S| = 2q+1) is never tangent-free (Lemma 1).
  - p = 11 (all shapes), q = 25, q = 27: undecided at 90–150 s ("hours per cube" is an extrapolation from two 150 s cubes).
  - Solid, partial repeat: Σ over non-vertical lines of (4 − x)(x − 1) = 4q exactly, independent of I (the W33-synthesis identity D(m) = 2p − R(m)/2 extended to arbitrary I), so exactly 2q defect lines; the C3 Bhatia–Davis equality claim fails by 4/q.
  - Solid, standard (cf. W14-tangents-M3, W6-arith-B): if 3 ∤ q then D(m) ≥ 1 for every slope, and (k = 2) every affine point lies on a defect line.
  - No obstruction at the level of per-direction residues + second moments + summed point residues. The q = 9 profile split (1,1) violates the 3 ∤ q residue; the prime example is q = 5 (D = 1, 1, 2, 4, 2).
  - Lemma 4: the Rédei factorisation is near-cube in every direction (total defect degree ≤ 4q), i.e. the W16 near-cube setting. Also partial repeat of W33-type1n Prop F (looser Boros shape SAT at (7,4)).
  - ROUTE TO PROOF: no.
- **Why it stopped:** the exact bookkeeping is obstruction-free and its only prime input (3 ∤ p ⇒ D(m) ≥ 1) costs nothing; the Rédei form is the W16 barrier; the p ≥ 11 SAT decision exceeds the compute limit; the ε = 0 shape exists at the prime 5.
- **Untried variants:**
  - Long (≥ 1 h per cube) cube-and-conquer for B0 at p = 11, 13 with a pair-based encoding and redundant "D(m) ≥ 1" clauses.
  - Ble2 at p = 7 with a non-totalizer excess encoding. (later: W43-p5-seed-lift, UNSAT, DRAT-certified in its review)
  - B0 at q = 27 seeded by lifts of the q = 9 family (x^{3^i}, −x^{3^j} + L(x)).
  - Algebraic description of the q = 5 witness and of all B0/Ble2 models at q = 5, 9 under AGL(1,q) × shear, instantiated at larger primes. (later: W43-p5-seed-lift; q = 9 only partial)
  - A stability theorem for near (1,4)-sets with ≈ 3q defect lines (must fail at q = 5 and 9).

### W34-c2_linefree_ball_rich — Ball t-fold route on U plus richness of the dual lines P* (line-free branch)
- **Wave / dir:** wave 34, `2026-12-12_wave34_c2_linefree_ball_rich/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied; scripts/common.py, symbolic.py, budget.py, check_ii.py, relax.py, relaxF.py, sweep.py, controls.py, p19.py; out/)
- **Direction:** NO (C = 4), relaxation test + barrier
- **Method & exact parameters:**
  - Exact richness |P*∩U| = (s−1+2v2+v3)/3 ≥ r = ⌈(s−1)/3⌉; excess table E = |U| − t(p+1) from 2f = 6p−4+5a−a² (re-derivation of W28-p6 / W37-recombine A1).
  - Lemma S (elementary rewriting of the moments): Σ_U (x−3)(x−4)/6 + Σ_{∉U} x(x−1)/6 ≤ s(s−1)/6 + 2|U| − sr, budget B ≈ 5p.
  - (ii) W28-type padded t-fold sets at p = 13, s = 23..29 (14 cases: 11 valid, 3 padding misses).
  - (iii) Relaxation R0, two-stage CP-SAT: F a greedy/CP-SAT blocking set with load ≤ 5..7, then U minimising |U| under t-fold, line-free, richness, the moment range and E ≤ 7p/3, at p = 11, 13, 17, 19, s = 2p..2p+5. Controls: real sets at q = 7, 9, 11, 27.
  - Review: independent CP-SAT re-check at p = 11, 13, and the coupled level sec2 (U ⊆ lines of F-load ≥ 2) at p = 11, 13.
- **Outcome:**
  - Richness removes all W28 generic witnesses: the rich points do not even block.
  - R0 is feasible at p = 11 (s = 22..27), p = 13 (s = 26..31) and p = 17 (s = 36, 39) with E = 13..33 < 7p/3, using near-(1..4) sets F (max load 5–6); the repo 29-point (1..5)-set at p = 13 works directly (E = 22, independently confirmed). p = 19 not reached.
  - E ≤ 7p/3 is implied by the moments, so a contradiction needs E > E_max (≈ 4.7 / 4 / 3.3 × Ball's bound, the W28 figure).
  - Line-free framing obsolete: Ball's Thm 4.2 needs no line-free hypothesis for t ≥ 2 (W37-mine-blocking Result A); the line-free constraint only tightens R0.
  - sec2 (review): p = 11 feasible at s = 23, 27, infeasible at 24..26; p = 13 infeasible for 7 F at s = 29..31. sec2 is satisfied by every real (1..4)-set, so it is a coupled (U, F) condition close to the original problem, not a Ball-route bound; at p = 13 it is uninformative.
  - Controls: the q = 27 54-set lies in the line-free branch (E = 35, richness ≥ 19); q = 9, s = 22 does not; the q = 9, s = 28 set violates Ball's bound (|U| = 63 < 65), as it should.
  - KILL criterion met in scoped form (p ≤ 17). ROUTE TO PROOF: no.
- **Why it stopped:** barrier (data for p ≤ 17, heuristic beyond). By Lemma S, richness means "F is a (1..4)-set up to an O(p) defect budget"; near-(1..4)-sets with O(p) lines of load 5–6 exist at p = 11, 13, 17 and satisfy everything Ball can see. For large p, R0 feasibility is the existence of such sets (open), i.e. the original problem in a ±1 form.
- **Untried variants:**
  - sec2 at p = 17, 19 centre sizes with a better F generator, and at q = 9, 27 with near-(1..4) F that are not real sets.
  - The R0 sweep at q = 9, 27 beyond the real sets.
  - p = 19 / 23 centre with a better F generator (trimmed cap-5 sets of larger size, symmetric F).
  - The core K = {lines of load 3 or 4} as a partial multiple blocking set of the s dual points P*; literature bounds for t-fold blocking of a point subset of size ≈ 2p that use primality. (later: W42-coresecant-partial-blocking; none found, R_K feasible at the p = 13 centre)

### W34-c3_direction_load_tradeoff — Direction–load tradeoff DLT(C) for the two-graph shape
- **Wave / dir:** wave 34, `2026-12-12_wave34_c3_direction_load_tradeoff/` (memo.md, review.md; adversarially reviewed, required edits R1–R10 applied; scripts/lowdeg.c, dlt_sat.py, run_free.sh, rand_fun.c, dlt_sa.c, heuristic.py, char3_control.py, cb_sat.py, run_cb.sh, splits.py, q9_split.py, gf.py; out/)
- **Direction:** NO (reduction attempt)
- **Method & exact parameters:**
  - Conjecture DLT(C): for p ≥ p0(C), cap(f) ≤ C implies |D_f| ≤ N_C, D_f the bijective (= undetermined) slopes of graph(f).
  - Exhaustive degree ≤ 6, p = 7..101 (up to affine equivalence).
  - SAT (CaDiCaL via pysat) for max |D_f| under cap ≤ C, C = 3..6, p = 11..23, 30 s per instance (normalisation f(0) = 0, 0, 1 ∈ D), plus p = 31 fixed D (126 s).
  - 6·10⁵ random functions and permutations at p = 31, 53, 101; simulated annealing (24 runs); first-moment model; char-3/5/7 controls x³, x⁵, x⁷ at q = 9..243.
  - SAT for shape B0 at p = 7..23, C = 4..7, 60 s per instance; exact max |D_h| over all splittings via the graphs Γ_m (brute-forced by the review at p = 7..19).
- **Outcome:**
  - Solid: bijective = undetermined. Lemma 1 (k(C−1) ≤ (C−2)p + 1). Lemma 2 (Rédei moments, a variant of W31-bbm-arcs L2): ≥ k+1 non-tangent lines in every determined direction; needs only C ≤ char, so it holds at char = C, where DLT fails, and cannot prove DLT. Lemma 3: blocking ⇔ Γ_m has no isolated vertex; bijective for some splitting ⇔ Γ_m unicyclic; m ∈ D_f ∩ D_g ⇒ Γ_m 2-regular, and 2-regular ⇔ common bijective slope for some complementary pair of splittings (false for a fixed labelling: p = 5 counterexample); #2-regular slopes ≤ 2 for C = 4; C = 3 impossible for p ≥ 5.
  - Low degree: max |D_f| ≤ 1 for p ≥ 17 (consistent with Cohen 1990 / Chowla–Zassenhaus; Cohen's threshold 484 at d = 6 lies above 101).
  - SAT maxima of k (exact at p = 11, 13; lower bounds at p ≥ 17): 1–4 at p ≤ 23; k = 4 by LS at p = 11 (C = 6) and by non-LS functions at p = 23 (C = 5, 6). UNSATs at (p, C, k) = (11,3,2), (11,4,3), (11,5,4), (11,6,5), (13,3,3), (13,4,3), (13,5,4), (13,6,4), all reproduced independently. Partial repeat of W26-construct-redei (same N_B(p), agreeing values, extended to C = 5, 6); executes the W31-directions untried variant.
  - Random-regime model of the same order as the data (per-cell mismatch at p = 11), so KILL and SUCCESS are undecidable at p ≤ 101 (heuristic).
  - DLT fails for char ≤ C (x³ at 3^r: (q+1)/2 slopes; x⁵ at q = 25: 19).
  - c_B(7) = 5; 4 ≤ c_B(11), c_B(13) ≤ 5; c_B(17) ≤ 6; c_B(19) ≤ 7; p = 23 undecided at C ≤ 7 in 60 s (|T| = C for p = 11..19, |T| = 1 at p = 7).
  - Prime witnesses: max |D_h| over all splittings = 1, no 2-regular slope; q = 9: 5 and {3, 7}.
  - Gap: the family TG(C, K) ("two cap-C graphs cannot block all lines in all but K directions") is equivalent to c_B → ∞ (up to C ↦ C+1), so DLT ⇒ c_B → ∞ is vacuous. ROUTE TO PROOF: no.
- **Why it stopped:** vacuous reduction; witnesses already satisfy DLT; the only algebraic input (Lemma 2) is blind to char = C versus char > C.
- **Untried variants:**
  - Test the random-regime prediction at p ≈ 300–2000: do cap-3 or cap-4 functions exist that are not low-degree polynomials?
  - DLT for char > C over F_{p^h} (q = 25 at C = 3, 4; q = 49).
  - Joint statements on the family {Γ_m} (edges move linearly in m): pencil/Rédei over the pair (u, δ) = ((f+g)/2, g−f).
  - Longer SAT runs for c_B(11), c_B(13) at C = 4 (W34-c1 cubes).

### W34-c5_intergraph_perspectivity — Inter-graph perspectivity detector on two-graph witnesses (one-function reduction)
- **Wave / dir:** wave 34, `2026-12-12_wave34_c5_intergraph_perspectivity/` (memo.md, review.md; adversarially reviewed, required edits 1–8 applied; scripts/gf.py, gen_sat.py, ls.c, ls1.c (compile with `gcc -O2`), gen_all.sh, run_onefunc.sh, detect.py, analyze.py; data/)
- **Direction:** NO (structure detector; prerequisite for the c1/c3 shapes)
- **Method & exact parameters:**
  - Exact detector: max over all splits {f, g} of the columns and all p²(p−1)−1 perspectivities with centre (0:1:0), φ(x,y) = (x, ay+bx+c), of #columns with g = φ∘f, by one (a,b,c) histogram. For a ≠ −1 this is W31-ultra-approx's overlap |φS ∩ S| restricted to that centre, up to an axis correction ≤ C.
  - Witnesses: CaDiCaL with random renaming, clause order and phases, 50 each at (q,C) = (7,4), (9,4), (11,5), (11,6), (13,5), (13,6); min-conflicts LS, 50 each at (11,5), (13,5), (13,6), (17,6), (19,6), (23,8), (29,14), (31,16), plus 17 at (23,7). All 717 verified (also by the review with independent code).
  - Null: 20 random same-profile two-graph sets per witness; per-witness and group z.
  - One-function LS with φ ∈ {y+1, y+x, −y, primitive-root homology, 2y} at (13,5), (17,6), (19,6), (23,8), one seed per cell; the review reran other seeds.
- **Outcome:**
  - KILL criterion met: at every prime the best perspectivity class matches the null (mean z ∈ [−0.23, 0.24], combined z = 0.65, 1.24 for p ≥ 17; none above the null maximum at p ≥ 17). Bounded-cap evidence at p ≥ 17 is 167 witnesses at C = 6..8 ((29,14), (31,16) are uninformative). Extends W31-ultra-approx to two-graph witnesses.
  - Control q = 9: 15/50 witnesses with a full class (10 involutions, 5 non-involutory homology pairs of which only 1 is F_3-additive); group z = 3.83 is driven by the involutions, so the control shows power against exact symmetry, not specifically against char-3 structure.
  - The one-function shape exists at primes: translations at p = 13, 17; involutions up to p = 19; non-involutory homology y ↦ 2y at p = 13 (C = 5, 29 points), 17 (C = 6, 40 points), 19 (C = 7, 45 points) (review witnesses; the memo's zeros were one-seed artefacts). Never produced by the randomised generators.
  - SOLID: Prop. 1 (exactness); Prop. 2 (one-function load formula; Lemma P / A17p inapplicable unless a = −1; second moment p(p−1) + pF, F ≤ C); Lemma 7.1 (Goursat: δ ≥ 1/9 for every subdirect G with full projections; the claimed d = 6 outer-twist exception does not exist, δ = 1/8 there).
  - CONDITIONAL on (H1)–(H2): Prop. 3 (bounded-degree kill of graph f ∪ φ(graph f); uses d < p, automatic at primes; fails at q = 9, 27 since x^p is wild). Method repeats W1-C01-agyq54; subsumed in substance by AGY.
  - ROUTE TO PROOF: no.
- **Why it stopped:** detector negative (as in W31-ultra-approx); the imposed shape exists at p = 13, 17, 19, so it cannot be excluded structurally, and excluding it in general needs a Chebotarev count uniform in degree up to p − 1 (error a power of d!), unavailable beyond d ≈ log p / log log p.
- **Untried variants:**
  - Exhaustive SAT for the one-function shape with a non-involutory homology at C = 5, p = 17.
  - Perspectivities with other centres for non-two-graph witnesses (column decomposition per centre).
  - Approximate non-projective column maps y ↦ ψ_x(y) of bounded algebraic complexity.
  - Polynomial-in-d effective Chebotarev for "no root on two line-section covers" (Bonferroni truncation); S.D. Cohen (1970) as an unconditional source for (H1)/(H2) (unchecked).

### W35-statmech — Lattice-gas / cluster-expansion / Bethe / loop-series lens
- **Wave / dir:** wave 35, `2026-12-12_wave35_statmech/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/count.c, plane.py, bethe.py, bethe2.py, large.py, misc.py, loops.py, subplane_loop.py; outputs in scripts/out/)
- **Direction:** YES (expansions) and NO (Bethe-type upper bounds, loop terms that see characteristic)
- **Method & exact parameters:**
  - Z = Σ_S λ^{|S|} Π_L 1[1 ≤ |S∩L| ≤ C].
  - Shearer / Kotecký–Preiss on the line events (dependency graph K_N) and lopsided LLL (lopsidependency graph K_{N,N}, empty vs overfull).
  - Exact DFS counts n_s(q,C) for q = 2..5, all C, and Lee–Yang zeros.
  - Uniform BP fixed point: canonical Bethe entropy S_B = N[H_C(x) − q h(x)], and a moment-augmented S_B2 with both incidence identities. Thresholds scanned to q ≈ 1000 (grid step 7 above q = 200); values at witness sizes for q = 9, 11, 13, 16, 27, 81, 243, 729 and the primes 41..1229.
  - Chertkov–Chernyak loop series at the uniform fixed point: pair correlation ρ, 6-cycle layer, weight of the Inc(PG(2,3)) subplane loop (review: Hesse loop Inc(AG(2,3))).
  - Möbius line expansion checked at q = 2. Under 2 CPU-minutes.
- **Outcome:**
  - SOLID, REPEAT: the line-dependency graph is K_N, so Shearer = KP = union bound: C ≥ C_UB(q) = 9, 10, 14, 22, 32, 37, 49 at q = 11, 13, 27, 101, 461, 1229, 10007 (C_UB/ln q from 3.6 to 5.3, → 2e: Erdős–Silverman–Stein; AGY has 2/ln 2 in Galois planes; parameter-blindness of LLL is W32 Prop 5 / BARRIERS row 29).
  - CORRECTED (review R1): the lopsided LLL graph is K_{N,N}, not K_N: same-type events are lopsided-independent (Harris). Condition (1−p_e)^N + (1−p_o)^N > 1, threshold one below C_UB at q = 13, 211, 461, 1229, 4099, 10007 (equal at 7, 11, 27, 61, 101); still Θ(log q). "Expansion proves existence iff E#bad < 1" holds only for Shearer/KP.
  - SOLID, REPEAT of W31-modcount for the totals: exact Z at q ≤ 5: 64; 468/4330; 640 = 360 Baer + 280 unitals, 370880, 1234016; 14 611 075 (C = 4), 708 297 300 (C = 5), 1 427 890 474 (blocking) at q = 5. New: Lee–Yang zeros, none with Re λ > 0 except q = 5, C = 6 (nearest 0.037 ± 0.087i); the uncapped q = 2, 3, 4 cases are zero-free too.
  - SOLID, NEW: the uniform Bethe fixed point is plane-independent; exact thresholds q_B(C) = 22, 48, 97, 185, 339, 603 for C = 3..8 (not 340, 606: grid bounds; 1054 for C = 9 is a grid bound). Two-sided refutation: not a lower bound (p = 13, C = 4: e^{+54.6}, Z = 0), not an upper bound (q = 81, C = 4: e^{−457}; q = 243: e^{−8771}; p = 1229, C = 9: e^{−5055}; witnesses exist).
  - SOLID, REFORMULATION of W15-growth-firstmoment and the wave-24 moment row: moment-Bethe gives −∞ at C = 3 (moment proof of c ≥ 4), C = 4 threshold between 11 and 13; violated at q = 16, 27, 81 (C = 4) and at the primes 41, 43 (C = 5), 191, 197 (7), 461 (8), 797, 1229 (9). No p = 47 witness (c(47) ≤ 6; +217.6 at C = 6), so 47 is not a violation.
  - SOLID: loop identity puts all plane dependence in subgraph counts. Subplane loops Inc(PG(2,ℓ)) are absent in PG(2,p) (classical), weight e^{−38..−54} at q = 9..243 against a needed ≥ e^{457} at q = 81. The Hesse loop Inc(AG(2,3)) (absent for p ≡ 2 mod 3, present at 3^r) weighs ≈ e^{−22.5} at q = 81. The 6-cycle layer ≈ −(q|ρ|)³q³/6, q|ρ| ≈ 0.5, is super-extensive: the series is not absolutely convergent, so these terms give no inequality.
  - HEURISTIC: "the p versus 3^r separation is non-perturbative". REFUTED: "Z ≤ Bethe(+moments)" as a NO tool, and the dilute-loop truncation NO heuristic.
  - ROUTE TO PROOF: no.
- **Why it stopped:** YES reduces to the union bound (Θ(log q), ESS), because any two lines meet; the lopsided version gains at most 1 in C. NO: every Bethe-type functional is beaten by condensed (orbit) witnesses at primes as well as at 3^r, and the loop series is not absolutely convergent.
- **Untried variants:**
  - Pirogov–Sinai around structured ground states (needs the classification of orbit witnesses).
  - 1RSB / cavity computation with frozen variables (does the cap-C satisfiability threshold lie below the Bethe threshold at primes? p = 13, C = 4 says it can).
  - Exact Z at q = 7, 8, 9 for C = 4 by orbit/transfer counting, to see whether the Bethe error separates q = 8, 9 from q = 7.
  - Barvinok interpolation of a soft model with w(0) = ε.

### W35-proofcomplexity — Nullstellensatz degrees, the order-0 dual, residue-class (Frobenius) certificates
- **Wave / dir:** wave 35, `2026-12-12_wave35_proofcomplexity/` (memo.md, review.md; adversarially reviewed, required edits 1–5 applied; scripts/plane.py, ns_sym.py, ns_singer.py, sos_c3.py, order0_dual.py, frob_c2.py; out_q7_C3_D10.log; review_scripts/ns_indep.py)
- **Direction:** NO (proof-system lower bounds / shape of a proof), data
- **Method & exact parameters:**
  - Encoding: A-axioms x_T = 0 (C+1 collinear) and B_L = Σ_{|J|≤C}(−1)^{|J|}x_J. NS degree decided via the dual: PGL-symmetric over Q (rank mod 1000003 and 998244353) and F_r (only dual existence conclusive when r divides |PGL|), Singer-symmetric (exact for r ∤ N). Independent Singer-model recheck in review.
  - Explicit SoS identity of degree ≤ 4 for C = 3 (δ_q = (3q²−12q−4)/4).
  - Order-0 dual for q ≡ 0 mod r. Frobenius k^r = k certificates for C = 2. Transfer statements T5 for uniform certificates over R/Q, F_p and a fixed F_r.
  - About 12 CPU-minutes (q = 7, C = 3, D = 10 run: 306 s).
- **Outcome:**
  - SOLID, KNOWN (README / ENCODING.md §2, W12-radon P4, BARRIERS moment-identity row): C = 3 has a uniform SoS refutation of degree ≤ 4 for q ≥ 5 (fails at q = 4); C = 2 has degree 2.
  - SOLID, NEW data: NS_Q degree for C = 2 is 6, 7, 6, 7, 7, 7 at q = 3, 4, 5, 7, 8, 9; at q = 5, C = 2: F_3 4, F_5 5, F_2 6 (review adds q = 3: F_2 4, F_3 5). For C = 3: 10 at q = 5 (also exactly 10 over F_7), ≥ 11 at q = 7; at q = 5, F_2 and F_3 ≥ 10, F_5 ≥ 7.
  - SOLID, NEW: order-0 dual (T3): any F_p-refutation for PG(2,p) and any F_3-refutation for PG(2,3^h) has degree ≥ 2C; the plane's own field sits in the class q ≡ 0 shared with 3^h, so it cannot separate p from 3^h at low degree.
  - SOLID: Frobenius certificates for C = 2 are residue-class objects (q mod r); T5(a,b): uniform polynomial-type certificates over R/Q or over F_p (p-integral coefficients) transfer to 3^h.
  - CORRECTED (review) T5(c): over a fixed F_r validity depends only on q mod r; with q = 2, 4, 8 counted as C = 4-sat orders, the open classes are {6, 10} mod 11 and {0, 6, 10, 12} mod 13 (r = 3, 5, 7: none). p = 13 ≡ 2 (mod 11) is closed, so p = 13 is not a test case; the first open-class prime mod 11 is p = 17 ≡ 6 (c(17) ∈ {4,5} unknown); class 0 mod 13 is the order-0 regime.
  - CORRECTED hypothesis test: the original premise "C = 3 sat only at q = 3, 4" is false (c(PG(2,2)) = 3), so every class mod 2 and mod 3 is closed and F_3-NS ≥ 10 at q = 5 is only a data point. Corrected first test (judge): class 5 mod 7 is genuinely free of C = 3 examples (sat only for q ≤ 4); at q = 5, F_7-NS degree is 10, the same as over Q: no cheap residue-class certificate there.
  - HEURISTIC: NS degree for C = 3 grows with q (two data points); "positivity is essential" (NS only; polynomial calculus and cutting planes not measured).
  - ROUTE TO PROOF: no.
- **Why it stopped:** NS needs degree growing with q even where SoS degree ≤ 4 suffices. Positivity with uniform bounded types is W19. The plane's field F_p is the "q ≡ 0" class shared with 3^h (order-0 dual). The only niche left (hybrid positivity + Frobenius mod r on open classes) has no testable prime of known status, and no certificate for C = 4 was produced.
- **Untried variants:**
  - Hybrid SoS + Frobenius-mod-r certificates on the open classes (r = 11: {6, 10}; r = 13: {0, 6, 10, 12}); first prime test p = 17 ≡ 6 (mod 11), conditional on c(17) = 5 (unknown).
  - Polynomial calculus degree (R-operator) and resolution width versus the repo's q = 13 DRAT proofs; cutting planes / Chvátal–Gomory rank (proposed as W36-cuttingplanes).
  - NS degree for C = 3 at q = 8, 11 to settle growth; C = 4 at q = 13 (degree ≥ 8 over F_13 by T3).
  - Orbit-level SoS at the 9-arc scale (quasipolynomial arc counts).

### W35-pfr-km — PFR/Marton, Kelley–Meka/Bloom–Sisask, Croot–Sisask, Bogolyubov–Ruzsa, arithmetic regularity
- **Wave / dir:** wave 35, `2026-12-12_wave35_pfr_km/` (memo.md, review.md; adversarially reviewed, required edits R1–R9 applied; scripts/ff.py, search.py, tests.py, moments.py, cube.py; data/; review_scripts/indep.py, t1_verify.py, t2_charts.py, t3.py, t3lib.py, t4.py, t5.py)
- **Direction:** NO (structure from deficits), with a small YES probe (cube images)
- **Method & exact parameters:**
  - Subgroup census (F_p²: lines only; F_{3^r}²: 56 630 F_3-subspaces at r = 3).
  - Dual load function h(m,b) and its Fourier identity ĥ(u,v) = q·(transform of the vertical fibre at x = u/v).
  - Fixed-pattern first moment; rank-1 Bohr budget; conic as the density-|G|^{−1/2} example for KM/BS.
  - Torsion dichotomy for GGMT bounded-torsion PFR; collapse lemma for GAPs; conditional PFR ⇒ energy bound.
  - Data: 21 sets (min-conflicts search p = 7..61, caps 5–8; q = 9 cap 5 and Baer; q = 27 cap 6 and two-graph) against 20 random sets each (5 for U², subgroup, Bohr). Statistics: Fourier max, 3-APs, energy, doubling, U² of h, subgroup increments (all F_3-subspaces), rank-1 Bohr z-scores (p ≤ 43). Review: all p²+p+1 charts for the 12 witnesses with p ≤ 31; Bohr with 60 samples and a Poisson normaliser; level sets of h and h² at p = 31, 43, 61.
  - Cube-image hill-climb at p = 13, 31, 61 (30 s each).
  - arXiv abstracts read: 2302.05537, 2302.07211, 2309.02353, 2311.05762, 2404.02244, 2306.13403, 1011.0107. About 7 CPU-minutes (+4 in review).
- **Outcome:**
  - SOLID, KNOWN (projection–slice / Radon identity: W12-radon, W12-flat T1, W35-linearforms §3): Prop 1.2, the dual h is Fourier-uniform (max|ĥ|/q² ≤ C/q) for any A with bounded fibres; holds for random sets too. Level sets {h = k} and h² are uniform only empirically (review: |z| ≤ 1.8).
  - SOLID, elementary: Prop 2.2, every fixed finite family of collinear (C+1)-patterns has expected count c^{C+1}p^{3−C} → 0 in random sets (a hypothetical KM-type sifting could not see the cap; KM itself is a 3-AP theorem).
  - CORRECTED: Prop 2.3, rank-1 Bohr increments are ≤ Cp/|A| ≈ C/c at every radius (increments up to C/c do occur); larger ones need rank ≥ 2; there is no long GAP in torsion 3 (proper progressions have length ≤ 3, Bohr sets in F_3^n are subspaces).
  - CORRECTED: Prop 2.1, KM/BS vacuous at α = c/p; the conic bound needs a completion / incomplete-sum bound (excess O(√p log²p) per box), sharp up to logs (parabola box).
  - SOLID modulo citations, largely KNOWN (W30-sumproduct: H = graph of x³, two-graph e = 0.292; W32-vosper-critical): Prop 3.1, GGMT torsion dichotomy, polynomial in char 3, (2K)^{O(p³)} in F_p²; the subgroup form of Marton is false in F_p² for unbounded p.
  - SOLID: Prop 1.1 (56 630 subgroups at q = 27), Prop 3.2 collapse lemma (the W30 Theorem F step). Cor 3.3 (conditional PFR ⇒ E(A) ≤ |A|³exp(−c√log|A|)) is correct but useless: satisfied side of Barrier F-energy (W30 Prop Q: the truth is N^{3−δ}).
  - Data: the search-found prime witnesses are at the random level on every fixed-complexity statistic (3-AP 0.89–1.07×, deficits to −3.3σ explained by load truncation; energy 0.98–1.02×; doubling within 1%, not 0.3%; Fourier max within 2.3σ except +2.9σ at q = 13), also in all p²+p+1 charts (chart-max energy z ≤ +0.8, chart-max 3-AP z ≤ +1.0) and on level sets of h and h². The rank-1 Bohr z ≈ +2.5 at p = 11, 13 (60 samples) is a normaliser artefact (Poisson-normalised +0.2..+1.8). Only additive char-3 sets deviate (two-graph: 3-AP 7.4×, E 2.8×, d = 3 subgroup increment 13.75 vs 4.89; Baer in the Baer-line chart: increment 9 = 1/α). Caveat: random-start search is biased toward random-like sets; no structured prime witness was available.
  - Cube images non-competitive (weak evidence: ~1000 iterations at p = 61, duplicate generator, no points at infinity): 17 empty lines at p = 31 with C = 9; 44 at p = 61 with C = 10.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier "KM-radius / torsion", a restatement of Barrier F-energy and of the missing step "bounded loads ⇒ intermediate-scale structure". Increment tools give positive-radius Bohr structure, which F_p² has at all scales; coset structure comes with torsion-dependent bounds, vacuous exactly in F_p². The radius-0 / subgroup case where primality acts is the hypothesis itself.
- **Untried variants:**
  - Relative (sparse) Kelley–Meka with the incidence measure on flags as majorant (needs a pseudorandom majorant of density 1/p containing A; none known).
  - U³ of h and correlation of the level sets {h = k} with quadratic phases (O(q⁶); the U² test was done in review).
  - PFR in coset-progression form for F_p² (open), which would make Cor 3.3 unconditional (but useless).
  - Cube images with structured (non-digit) subspaces and points at infinity.

### W35-linearforms — Higher-order Fourier / linear forms / sparse transference / dense models over F_p²
- **Wave / dir:** wave 35, `2026-12-12_wave35_linearforms/` (memo.md, review.md; adversarially reviewed, required edits 1–8 applied; scripts/gf.py, analyze.py, moments_u3.py; data/analyze_out.txt, moments_u3_out.txt)
- **Direction:** NO (method obstruction), plus a YES-side check of the Fourier dichotomy. A refinement of W30-dichotomy / W12-radon, not a separate barrier family.
- **Method & exact parameters:**
  - Fixed-t system of C+1 forms in 2 variables: true complexity C−1 for p > C (standard, the (C+1)-AP case).
  - Sparse threshold: κ^{C+1}p^{3−C} non-degenerate copies per system (Conlon–Gowers 1011.4310 / Schacht 1603.00894 first moment).
  - U^k degeneracy at density N^{−1/2}: ‖1_S/δ‖_{U³}⁸ ≥ p²/κ⁴.
  - Radon-L² identity: dense models are line-flat, Var ≤ 1/(4(p+1)), against ≈ 1/κ for S.
  - Falling-factorial deficit identity for padded majorants (m_j = r_j, the uniform s-subset baseline).
  - Census: Fourier max, vanishing coefficients, energy, U³ and r_j on 11 sets (q = 9 Baer and unital, q = 27 two-graph with one ideal point, p = 11, 23, 29, 31, 41, 59, 101, 151) against 8 random sets (3 for U³); review: 30 random sets (12 for U³), independent fields for q = 9, 27. 1 core, nice 19, < 5 CPU-min.
- **Outcome:**
  - Props solid: 1.2 standard; 1.4 known (Conlon–Gowers, Schacht; diagonal x₀ = x₁ excluded; E < 1 once p^{C−3} > κ^{C+1}); 2.1 trivial (U³ ≥ p²/κ⁴ for every set, so absolute U^k carries no information; transference uses ν-relative norms); 3.1/3.2 classical (W3x Lemma F, W30-dichotomy Lemma 5). New: the explicit "every transference loses line data / the fractional model g ≡ κ/p is a YES" phrasing (substance in W26-arith-momentLP), the padded-majorant deficit identity, the U³ numbers.
  - Deficit identity: m₂ ≠ 1 with the raw normalisation E(X)_j/κ^j (0.84–0.97); with m_j = r_j, r₁ = r₂ = 1 (a tautology of the two counting identities), |r₃−1| = 0.0025 to 0.10, r_{C+1} = 0. Error ≥ signal α^{C+1}. The measured padded-majorant offsets (10⁻²–10⁻¹) are mostly a shared finite-size (Poisson vs binomial) offset, single-sample and noise-level: they neither confirm nor refute the identity.
  - CORRECTED (review): witnesses are NOT all Fourier-random. Constructed witnesses at p ≥ 31 have additive energy 3–10 % above random at z = +9.5, +11.4, +14.6, +43.6, +25.8 (p = 31, 41, 59, 101, 151), Fourier-max z = +2.6, +4.1, +3.8, −3.4 (p = 41, 59, 101, 151) and U³ z ≈ +29 at p = 41; the search witnesses at p ≤ 29 are at or below random (energy z = −2.5, −1.0, −0.9). Refines W30-sumproduct (p ≤ 19 only). Still no Fourier coefficient of density-increment size (max|f̂| ≤ 1.35× random), 0 vanishing coefficients at primes.
  - YES sets at 3^r on both sides of the dichotomy (repeat of W30-dichotomy / W31-entropy): Baer energy 3.6× with 72 zeros; two-graph 2.8×; unital 0.97×.
  - Refuted (a hypothetical lemma, never claimed in the repo): "cap ⇒ large Fourier coefficient" at primes, C ≥ 4, p ≤ 151.
  - ROUTE TO PROOF: no.
- **Why it stopped:** Barrier LF (refinement of W30-dichotomy / W12-radon). Single linear systems are below the known sparse threshold; the union pattern x + t·v is the line factorial moment, controlled only by line data; every dense model or transference preserves only bounded tests and is line-flat (the fractional model is a YES); majorant error ≥ signal; what remains is Boolean consistency of integer Radon slices (known tomography). Primality enters only via cyclotomic non-vanishing (W31 Lemma R), which is wrong-sided.
- **Untried variants:**
  - Polynomial-pattern (Bergelson–Leibman / Peluse-type) degree-lowering for x + t·v with t ranging over F_p, applied to the sparse measure (expected to hit line-flatness).
  - Sparse regularity with unbounded line tests (L^p-regularity, arXiv 1510.07139).
  - Exact E_R computation of the padded-majorant deficit (cheap via the identity).
  - Exact characterisation of the load distributions on [1,C] with r_j = 1 for j ≤ C−1.
  - Explain the energy excess of the constructed witnesses (octa, kr) by their symmetry groups.

### W37-recombine — Recombination of wave-37 literature tools with the paper lemmas (Ball on U, defect-tolerant Lemma T, Ball–Gács I(f), small-weight codewords)
- **Wave / dir:** wave 37, `2026-12-12_wave37_recombine/` (memo.md, review.md; scripts/common.py, a1_ballU_core.py, a1_charfilter.py, a2_defect_interp.py, a3_transversal_I.py, a3_q27_targeted.py, a4_defect_codeword.py; data/)
- **Direction:** NO (lower bound): four chains, one small partial result, one conditional theorem (not found in the repo / literature read; no novelty claimed)
- **Method & exact parameters:**
  - A1: Ball t-fold bound (W37-mine-blocking Result A) on U = {x_L ≥ 2} for every s, with the window identity 8D = 24p+9−u² and W1-A05; exact survivors for 13 ≤ p ≤ 1009; Ball row t₄ ≥ B − Q₂ + Q₃ on the open spectra of final_status_p17/p19; characteristic check on q = 9, 27 cap-4 sets.
  - A2: Theorem A2 = Lemma T with defects: H = Newton polynomial of (π_j + (C−2)p_j^Φ)/(C−1), where Φ(X,m) = E_m(X) = ∏(X−c)^{(n−1) mod (C−1)} on a direction set M'; largest aligned M' measured over all lines of the prime witnesses p = 7..31.
  - A3: transversal graphs inside S, exact max of the Ball–Gács index I(f) by meet-in-the-middle, 8–16 (V, ℓ∞) per set at p = 7..31 and q = 9, 27; full V ∈ S scans for q = 9, 11, 13, 27.
  - A4: load-class codewords Σ λ(x_L)[L] against Chouinard / Szőnyi–Weiner Cor 4.10 / Bagchi weight gaps.
- **Outcome:** reviewed (review.md); the four statements hold, required edits E1–E6 applied.
  - SOLID mod Ball 1996: Prop A1, D ≥ ((2r+1)p+2r+3)/4 for T = 3t−r on the whole window. Corrected after review: against W1-A05 Thm 1(B), 1(C) and Thm 2 only 70 sizes are new over 13 ≤ p ≤ 1009 (19 for p ≤ 397), all r = 2 and p ≡ 2 (mod 3) (the W28-p6 case-B gain); the earlier "631 (185)" counted against Thm 2 only, and the r = 0, 1 residue claims add nothing. 6 spectra removed from the open q = 17, 19 lists; no case closed. The q = 9, 27 sets satisfy the row (Tarski). The false "half-window exclusion s ≤ 2p (Lemma Δ(ii), W17)" was removed (counts unaffected).
  - SOLID: Theorem A2: |M'| ≤ (e+(C−2)d0)(p+e)/((C−1)e−(C−2)d0); at the C = 4 centre it kills S only if one line has more than ≈ 2p/3 + O(d0) directions with algebraically aligned defects; generic count (d0+3)/2; void for p | C−1; vacuous for C ≥ 5. DATA: aligned M' ≤ 9; ratio to the bound ≤ 0.16 for the cap-5 witnesses at s ≈ 2.2–2.7p, 0.33 on q7_cap4 at the C = 4 centre (bound above p+1). Spurious-root remark corrected (multiplicity k−1).
  - DATA: max I(f) over transversal graphs 2–4 at p ≤ 31 (q7_cap4: 3 in the full scan) vs the Ball–Gács threshold 3.2–9.2; the char-3 sets have large-I(f) transversals (q = 27: the x³ graph, I = 10).
  - SOLID: Prop A4: codewords on 4 ≤ n ≤ p−2 lines have weight ≥ 4p−8; relevant codewords use n ≥ p−1 lines and would need a clean majority; DATA: weights 0.55–1.0·N.
  - ROUTE TO PROOF: no.
- **Why it stopped:** each chain reduces to a structure statement that the moments do not force and the prime witnesses do not show: aligned defects on > 2p/3 directions (A2), a transversal with I(f) ≳ 2√p (A3), a clean majority (A4), or an excess bound 3–5× Ball's (A1, false).
- **Untried variants:** Theorem A2 with k-th-power cofactors in Φ, searched by a curve-fitting ILP on the q = 17, 19 near-miss sets; the centre-careful count of Cor T* inside Theorem A2; the Ball row in the level-2 pipeline at q = 17, 19; Ball–Gács Conj 2.5 for t = 4, 5 tested on the q = 27 x³ transversal; the q = 27 analogue of Theorem A2 with k = 2 as a characteristic control.

### W38-pencil-uniform-c4 — Pencil-uniform (1..4)-sets (all lines through a point O of load 3: U3) and variants U3m1 / U23 / U34
- **Wave / dir:** wave 38, `2026-12-12_wave38_pencil_uniform_c4/` (memo.md, review.md; adversarially reviewed, required edits 1–9 applied; scripts/plane.py, pu_cnf.py, run_case.sh, pu_cpsat.py, decode.py, analyze_u3.py, profiles.py, moments.py, pu_anneal.py; out/)
- **Direction:** NO (lower bound), restricted shape / stepping stone; the lens is W33-synthesis §2 (pencil-uniform subproblem at the window centre)
- **Method & exact parameters:**
  - Moments and per-point pencil identities; mod-3 defect structure (3 ∤ q, the W1-A03-T1 / W1-A05 mod-3 pencil identity); exact F_3 dual reformulation.
  - W33's per-direction identity (D(m) = #defect lines of slope m) specialised to U3: R(m) = 4q − 2e(m).
  - Graph-piece direction spectrum over all 2^q splits (Rédei, Lovász–Schrijver, Gács).
  - CaDiCaL + drat-trim with symmetry schemes A/B (sequential-counter cardinality); CP-SAT with the redundant pencil identities; q = 4..11, 27; one core, about 40 min. Review: independent encoding (pysat totalizer, scheme B, CaDiCaL 3.1.0, drat-trim), about 17 CPU-min.
- **Outcome:** reviewed (review.md): NO-GO as a route; certified data solid; labels corrected.
  - SOLID (characteristic-blind): U3 forces O ∈ S and s = 2q+3; t2+t3 = 3q+1 with 2q off-pencil defects (8D = 24q+9−(2s−4q−5)² is W1-A03-T1); mean load 3 (resp. 2) on the other pencils of every point; for 3 ∤ q every point ≠ O lies on a defect line, Σe(m) = 2q, e(m) ≥ 1, Σ(δ−2)² = 2q² − 4q (corrected from 2q²); R(m) = 4q − 2e(m).
  - Corrected: the claimed "refutation" of D(m) = 2p − R(m)/2 is withdrawn: the memo had changed W33's definition; with W33's definition the identity holds in U3. Lemma 4.1 (undetermined slope ⇔ all components unicyclic) is W34-c3 Lemma 3(b); Lemma 4.2 (ν ≤ p/2+5) is vacuous next to Rédei's ν ≤ (p−3)/2.
  - DRAT (independently reproduced): U3 UNSAT at q = 7 and 8 (q = 8: 81 s scheme A, 3.7 s scheme B); also U3m1, U34 s = 17 and U23-all-2 (O ∉ S) UNSAT at q = 7.
  - SAT: U3 at q = 4, 5, 9; C = 5 analogue (all 12 pencil lines of load 3) at p = 11, a repeat of W33-synthesis (shape A SAT at (11,5)).
  - Undecided: q = 11 (CaDiCaL 300 s, CP-SAT 240 s, review scheme B 240 s). q = 13 excluded by c(PG(2,13)) = 5. q = 17 not attempted. U3 at q = 27: existence unknown (the known q = 27 cap-4 set is shape B, so q = 27 is not a positive control).
  - None of the 61 repo witnesses has a U3 point (five q = 9 sets have U23 points).
  - The direction spectrum only upper-bounds ν (observed ν ≤ 1), the W31/W33/W34 situation. Nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:** U3 is one zero-variance pencil profile; its structure theory is characteristic-blind, the direction tools give only upper bounds on ν, and certified exclusions stop at q = 7, 8.
- **Untried variants:**
  - W33 untried variant (2), certified shapes A/B for p = 11..23, is still untried (this lead switched to U3).
  - Decide U3 at q = 11, 16, 17 with scheme B plus a pseudo-Boolean / cutting-planes or XOR (F_3) solver, to test whether the q = 7, 8 obstruction is a short mod-3 certificate; or a custom search over the dual F_3 form.
  - Pencil-variance ladder: SAT on "one point with pencil variance ≤ v" for v = 0, 1, 2, … at q = 7, 8, 11. (later: W43-pencil-variance-ladder, V*(7) = 2)
  - "U3 at two points"; classification of the affine F_3-weighted blocking sets of size 2q with conditions (a)–(c) at prime q.

### W38-m4-upper-half — Upper half of the C = 4 window via (k,4)-arc bounds plus blocking constraints
- **Wave / dir:** wave 38, `2026-12-12_wave38_m4_upper_half/` (memo.md, review.md; adversarially reviewed, required edits R1–R8 applied; scripts/window_upper.py, baseline_vs_new.py (corrected after review), refined_cut.py, noQ_gain.py, noQ_beyond_known.py, twoconics_centre.py, orbit_arc.py, check.py, cpsat_arc.py, arcls.c (compile with `gcc -O2 -lm`), plane.py, sweep_*.sh/py; out/)
- **Direction:** NO (size-window reduction): audit + small lemmas + data; barrier. Source of the question: W33 ("the upper half needs m_4(p) ≥ 2p+2.5+2.45√p, open").
- **Method & exact parameters:**
  - Window recomputed: 8f = 24p+9−(2s−4p−5)²; T1 window 2p+5/2 ± 2√(p+17/16); upper half s ≥ 2p+3; halves mirror under s ↦ 4p+5−s.
  - Literature: Ball 1996 (t-fold (t+½)(p+1); m_n(2,p) ≤ (n−1)p+1), Ball–Hirschfeld 2005, Braun arXiv 1808.02702 / 2106.05908 tables (m_4: 32, 38..40, 48..52, 52..58, 58..70, 70..88, 75..94 for p = 11..31), Bruen's (t+1)q−t+2 for line-containing t-fold sets (via arXiv 2512.24689).
  - Lemma Q (cases A/B, p ≥ 7: a point off S with no tangent forces f ≥ 2p−3−⌊(a−2)/2⌋; f ≥ 2p−2 if g4 = 0) and Prop. U (W28 Prop. 3 extended to s ≥ 2p+2: Ball on U / Blokhuis on D, or a no-tangent point); type-level scan for 7 ≤ p ≤ 1000 against W1-A05 Thm 1 + Thm 2, minimal sets.
  - Prop. K: C_1 ∪ C_n ∪ {O} (x²−ny² = λz², n non-square) is a (2p+3,4)-arc with all pencil loads 3 at O (checked p ≤ 61).
  - diag(1,w,w²)-invariant CP-SAT max-arc search (30 s/group, p = 17..61); unrestricted CP-SAT and annealing at p = 13; annealing min-t0 sweep at q = 9, 11, 17, 19, 27. About 45 CPU-min; review about 10 CPU-min with independent code.
- **Outcome:** reviewed (review.md): GO as a barrier/audit entry, NO-GO as a route; accounting corrected.
  - Upper half: 6623 sizes for 7 ≤ p ≤ 1000. Known arc bounds remove 0 (only s = 17 at p = 5). For minimal sets: W1-A05 Thm 1 removes 227, Thm 1 + Thm 2 492, Prop. U + Lemma Q at full strength 69 more: 561/6623 (8.5%), all within the top 8 sizes (corrected from "227 + 0, 334 conditional"; the 2p−2 pencil branch of Thm 1(A) is valid in the upper half by a mod-3 weight argument, the p+1 reading gives only 201). The repo's certificates (p = 17: ≤ 43, p = 19: ≤ 47) agree.
  - SOLID: m_4(p) ≥ 2p+3 for every odd p (Prop. K; improves W33's two-conic remark by one point; probably classical, not found in the literature read), so no size bound empties the upper half. Braun's records are ≥ the T1 top for 7 ≤ p ≤ 23, 70 < 71 at p = 29, 75 = 75 at p = 31; 38 (p = 13), 48 (p = 17), 58 (p = 23) reproduced (CP-SAT optimal in their invariant classes, solver-trusted).
  - For t-fold sets containing a line only Bruen's (t+1)q−t+2 was found; it is below Ball's bound for t > (q+3)/4.
  - Min-t0 sweep: search-limited (it misses the q = 9 unital and the q = 27 54-set); no signal.
  - Correction: the record tables are by Braun, not Kurz. ROUTE TO PROOF: no.
- **Why it stopped:** size bounds cannot act (m_4 ≥ 2p+3; records at the top for 7 ≤ p ≤ 23); blocking constraints are mirror-symmetric in f; the asymmetric part (no-tangent points) is handled by Lemma Q only at the top sizes. The middle of the upper half needs "bounded loads ⇒ structure".
- **Untried variants:**
  - Ball, "On intersection sets in Desarguesian affine spaces", Europ. J. Combin. 21 (2000): does it improve Bruen's affine t-fold bound for gcd(t,p) = 1 (branch (ii), case C)? If so recompute from the 561/6623 baseline with `scripts/baseline_vs_new.py`.
  - Exact certificates for the top 8 upper-half sizes at p = 23, 29, 31 with Lemma Q and W1-A05 Thm 1–2 as side constraints.
  - Longer invariant ILP runs for m_4(p), p = 37..61 (does m_4 − 2p stay ≥ 2√p?); exact τ(p,s) (min external lines) at p = 11; the size spectrum of p = 11 cap-4 sets.

### W38-chebotarev-closure — Explicit / degree-uniform Closure Lemma and escape criterion (transversal lines)
- **Wave / dir:** wave 38, `2026-12-12_wave38_chebotarev_closure/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/plane.py, skew_stats.py, deg_uniform.py, cover.py, consts.py, fq_tests.py, check_conic_char.py, summarize.py; out/)
- **Direction:** NO (enlarging the class of structured sets that provably fail), with explicit constants; carries out W33-synthesis untried variants (3) and (5)
- **Method & exact parameters:**
  - Read Entin arXiv:1805.05454 (TeX), AGY 2510.15332 §1–3, AGY23 2208.13299 §1–3, Cafure–Matera math/0405302 (statement).
  - Theorem A: Entin's qualitative monodromy (Thm 1.2) makes the ordered-tuple incidence surfaces W_j geometrically irreducible; Cafure–Matera explicit Lang–Weil then gives an inclusion–exclusion count of skew lines. Theorem B: Bonferroni at odd J₀(k). Theorem C: conics via χ(−Q*(ℓ)) and 1-D Weil sums. Prop D: Blokhuis + Aubry–Perret. Prop E: Entin Thm 4.1 on PSec → Sec.
  - Numerics: k ≤ 8 random conics, k ≤ 7 random cubics at p = 101..503 (5 seeds); degree D ≤ 40 at p = 503; E-covers at p = 101..251; q = 9, 27 (Boros / Bruen–Fisher pairs). About 6 CPU-min; review about 8 CPU-min (including concentric and pencil conic families up to p = 3001).
- **Outcome:** reviewed (review.md): GO as a quantitative NO-direction memo; four claims corrected.
  - SOLID mod Entin + Cafure–Matera (constants reproduced): explicit p₁ with |E| < σp/2: 3.7·10¹¹ (2 conics), 7.8·10¹⁰ (1 cubic), 4.6·10²⁰ (2 cubics), 1.2·10⁵⁰ (5 cubics); degree-uniform θ_k = 3/(13J₀) = 0.077, 0.033, 0.021, 0.018, 0.014 for k = 1..5. Explicit but astronomical.
  - The k = 1 content (Prop D, θ = 1/4; the k = 1 column of Theorems A, B) adds no non-blocking set: every set covered has |S| < 3(p+1)/2, so Blokhuis kills it; AGY23 Thm 1.1 (θ = 1/6 at any q) and Thm 1.2 (cubics, q ≥ 5) already beat it.
  - SOLID: Theorem C (conics) #skew ≥ 2^{−k}p² − (k−1+2^{−k})p^{3/2} − O(k²p); certified |E| 14 (k = 2, p = 101), 10 (k = 3, p = 503); threshold k ≲ (½ − o(1)) log₂ p (corrected from 0.43). Known in substance (Szőnyi, AGY Thm 1.1, W13 Lemma W / W30 Theorem PS).
  - Prop E (Frobenius coset with a joint derangement ⇒ not blocking): a necessary condition for escape, exact only for transversal lines (corrected from "⇔"); mechanisms: coupled monodromy (char-2 conics) and constant-field twist (y = cx^Q, y = c′x^Q), matched exactly at q = 9, 27.
  - Corrected: "at primes nothing of degree < p escapes" is false (AGY23 Thm 1.4: reflexive irreducible blocking curves of every degree ≥ 4p^{3/4}+1 at infinitely many p); true only for fixed D and p ≫_D 1.
  - DATA: random conic unions have error ≤ 1.3p, but concentric and pencil conic unions (the Abbott–Liu / Szőnyi blocking constructions) have ≈ 0.1–0.4·p^{3/2} (review, p ≤ 3001), so "b₃ = 0 ⇒ k ≈ log₂ p" is refuted for symmetric families. Random cubic errors ≈ σp^{3/2} times a factor growing roughly linearly in k (heuristic).
  - Novelty: the explicit degree ≥ 3 constants and the transversal-line form of Prop E are not found in the repo / literature read; the ceiling map is AGY23's introduction; AGY §2 already runs Cafure–Matera for conics. ROUTE TO PROOF: no.
- **Why it stopped:** finished. The kill class is algebraic and load-blind, capped by AGY's blocking curves; constants are vacuous for D ≥ 3; the S\* step (bounded loads ⇒ algebraic covering) is untouched.
- **Untried variants:**
  - Load-aware closure on concentric (x²+y² = c_i z²) and pencil (yz = x²+a_i z²) conic unions at p = 101..2003: minimum extra points to block their skew lines with all loads ≤ 4 or ≤ 5.
  - H³_c(W_j) as a ∏S_{d_i}-representation (k-uniform relative error); per-centre uniform position (θ ≈ 1/(2J₀)); an irreducible interpolant through a small-load blocking set (θ ≈ 1/2 ceiling for k = 1); classification of jointly intersective subgroups of S_{d₁}×S_{d₂}; the exact E-threshold (data ≈ p/k^{1.5}).

### W38-joint-uncertainty — Joint (multi-pencil) Tao / Chebotarev uncertainty via the Fourier slice theorem
- **Wave / dir:** wave 38, `2026-12-12_wave38_joint_uncertainty/` (memo.md, review.md; adversarially reviewed, required edits 1–8 applied; scripts/gf.py, sets.py, joint.py, flagzeros.py (`--extra` path added after review), norms.py, robust.py, charts_check.py; out/)
- **Direction:** NO (attempted) → method obstruction + data; the untried variant of W30-lit-typeset Lemma U; a refinement of W35-linearforms Barrier LF, not a separate barrier
- **Method & exact parameters:**
  - Theorem Z (cone theorem; repeat of W35-linearforms Prop 3.3 = W31-bbm-arcs Lemma R / L1); Corollary U (exact Lemma U margin p − m_d − 2 + [mean ≠ mode]); Lemma M (modulated line sums vanish only if p divides the line count, every q); Proposition N (radial line = one Galois orbit of α_d ∈ Z[ζ_p]; N_d ≡ |A|^{p−1} mod p; v_p(N_d) = first nonzero mod-p moment); Proposition R (no ℓ²-robust Tao); Proposition S (joint Parseval = second moment).
  - Data: all-flag census (balanced flags, isolated zeros, Lemma U) at p = 7..31 (witnesses and random), q = 9 (Baer, Hermitian, local search, random), q = 27 (two-graph + 1, local search cap 6, random); per-chart census in 4 charts for p ≤ 41, 2 charts at p = 59, 101; exact norms at p = 7..19 (276 directions). About 2.5 CPU-min; review reproduced the headline data with independent exact code.
- **Outcome:** reviewed (review.md): GO as a barrier/consolidation memo after corrections.
  - At primes every support-uncertainty statement on integer data derived from S reduces to "no balanced direction"; witnesses and random sets both have 0 balanced flags, 0 isolated zeros and 0 vanishing modulated sums at every p tested.
  - Corrected: (Z3) was wrong (radial-line Chebotarev minors on Z_p² can be singular: U = F_p^*(1,0), T on x = 0); the modulated-line bound is 1 + τ(d) (tangents at d; τ = 8 at p = 31, C = 5), not 1 + C; Meshulam's instance is vacuous for |supp F| ≥ p (Blokhuis bounds |S|, so |A| ≥ 3(p+1)/2 − C); the spectral-energy share of k directions is O(kC/p).
  - SOLID: Prop N (checked 276/276; review 1590/1590 random g at p = 5..13); its p-adic part is the mod-p (Rédei) moment lens, its archimedean part is slack by ≈ p^{(p−1)/2}. Prop S gives exactly C ≥ 4.
  - DATA: q = 9 sets of every kind have isolated zeros; at q = 27 the two-graph obstruction has none while random and cap-6 sets have about 1000 flags with zeros (985–1110 for random). Constructed witnesses at p ≥ 31 deviate from the random Jensen gap only in charts whose line at infinity is a side of their invariant triangle.
  - Theorem G (three prime-specific pieces: balanced directions, mod-p moments, Galois-invariant power sums): pieces solid, exhaustiveness heuristic. Literature not cited before review: arXiv:1808.07424 (uncertainty in finite planes), Bonami–Ghobber 1003.5060. ROUTE TO PROOF: no.
- **Why it stopped:** wrong-sided, the W35-linearforms / W31-directions / W31-modcount barrier: primality only forbids cancellation; the joint ℓ² content is the second moment; a contradiction needs "bounded loads ⇒ cancellation or structure".
- **Untried variants:**
  - Joint statements across different charts (projective chart changes do not act linearly on f̂).
  - Class-group / unit structure of Z[ζ_p] on the p+1 elements α_d (units seen at p = 7; heuristically slack).
  - Garcia–Karaali–Katz symmetric uncertainty for chart-fixing groups (moot for integer data by Theorem Z).

### W39-cuttingplanes — Cutting planes: CG closures, symbolic floors, RoundingSat refutation sizes
- **Wave / dir:** wave 39, `2026-12-12_wave39_cuttingplanes/` (memo.md, review.md; adversarially reviewed, required edits 1–9 applied; scripts/plane.py, cg.py, rank1.py, mkopb.py; out_rank1_*.txt; rs_logs/)
- **Direction:** NO (proof-system shape) + data; executes the W35 untried variant "W36-cuttingplanes"
- **Method & exact parameters:**
  - CG closure of P = {x ∈ [0,1]^N : 1 ≤ s_L ≤ C}: symmetrisation (Lemma U, standard: Bödi–Herr–Joswig arXiv:1012.4941); Fischetti–Lodi separation MIP (HiGHS) at uniform points for q = 5, 7 (C = 3), |α_j| ≤ 3..4 in the memo, K = q+2 (full range) in the review; Gomory loop with Singer-orbit aggregation and exact-rational cut certificates (did not complete level 1 at q = 5 in 10 CPU-min).
  - Symbolic analysis of floors (Prop. Q, Prop. D′).
  - RoundingSat 2 (d4edbf7, no SoPlex) on OPB encodings, plain and aggregated (k ≥ q+1, k ≤ Cq, stars q·x_P + k ≤ C(q+1), x_0 = 1): q = 4, 5, 7, 8 at C = 3; q = 11, 13 at C = 4; 85–240 s limits. About 37 CPU-min, plus about 13 CPU-min of review reruns.
- **Outcome:** reviewed (review.md): NO-GO as a route, GO as data plus partial barrier after corrections.
  - SOLID (standard): every CG closure is PGL-invariant, so P^(j) = ∅ iff the k-window [L_j, U_j] (attained at uniform points) is empty; U_{j+1} ≤ ⌊U_j⌋. The window that must close at C = 4 is the second-moment interval 2q + 5/2 ± √(6q + 9/4), not [q+1, Cq].
  - SOLID: the first-moment (linear) floors are polynomial (⌈N/(q+1)⌉ = q+1, ⌊CN/(q+1)⌋ = Cq); floors of symbolic chains are quasi-polynomial per residue class (induction over levels, period = lcm over levels of the denominators of the polynomial parts; Prop. Q).
  - REFUTED (by review): "periodic floors arise only from constant-denominator multipliers". Counterexample u = 1/(2q+1) on the summed lower line rows gives k ≥ ⌊q/2⌋ + 1 (period 2).
  - SOLID, corollary/restatement (W19 Thm 1 + W33 F(C) ≥ C−1 + Dirichlet; BARRIERS rows 29/77/82 in CP language; relabelled Prop. D′ to avoid the W33-type1n Prop. D clash): an incidence-only symbolic CP chain refuting cap C for all large primes needs rounded quantities whose polynomial part has a denominator divisible by at least 3 (C = 4), or by every prime ≤ C − 1 (C ≥ 5). Necessary only; 2 | D for C = 4 is open (c*(2)).
  - NUMERICAL: CG rank ≥ 2 for C = 3 at q = 5 and q = 7 (midpoints t = 21/62, 29/114 lie in P^(1); full-range rank-1 MIP with K = q+2, floating point, review run). Not exact-rational. Endpoint MIPs inconclusive.
  - NUMERICAL: RoundingSat conflicts, C = 3: q = 5: 25,961 plain / 7,477 aggsb (UNSAT); q = 7: > 1.02·10⁶ plain (limit; review rerun still TIMELIMIT at 2.93·10⁶) / 1,037,633 aggsb UNSAT; q = 8: > 7.1·10⁵ (limit); q = 4 SAT in 23. C = 4: q = 11 UNKNOWN (plain > 1,201,275, aggsb > 1,158,709; feasible, no false UNSAT); q = 13 UNKNOWN after 1,514,998 conflicts (151 s). Single runs, order-dependent by about 10–15% (review re-encoding); growth ×140 from q = 5 to 7 (two data points). Proof logging produced empty files: nothing certified.
  - Observation: N = 307 is prime at q = 17, so only Z₃-invariant cubes from the Singer normaliser remain (Singer subgroups trivial); the CP route for c(17) ≥ 5 was not run.
  - ROUTE TO PROOF: no.
- **Why it stopped:** CP search does not find even the moment argument (rapid growth on the moment-easy C = 3 family); the MIP separation oracle is too slow for an exact rank at N ≥ 31; the only rounding escape from W19 is a period divisible by 3 (C = 4) in the polynomial part of a rounded quantity, and no such cut acting at the window centre is known.
- **Untried variants:**
  - Certified refutation (VeriPB logging fixed in RoundingSat, or an exact PB solver) at q = 7, 8, C = 3; mine the derived cuts for divisions by 3 or q-dependent periods. (later: W43-cp-certified-mining)
  - Exact-rational rank-1 separation at q = 5, 7 (C = 3), to turn the numerical CG rank ≥ 2 into a theorem. (later: W43-cp-certified-mining, Theorem 3)
  - Symbolic rank-2 CG chains with non-constant rational multipliers 1/(aq+b) whose rounded polynomial part has denominator divisible by 3, acting inside 2q + 5/2 ± √(6q + 9/4) (C = 4); test against the q = 27 54-point set.
  - CP refutations over the k-type extended formulation with one quadratic axiom (C = 3 becomes rank 0; measure C = 4 at q = 13 there).

### W39-operator — Operator assignments / synchronous-game NPA for the (1..C) CSP
- **Wave / dir:** wave 39, `2026-12-12_wave39_operator/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied; scripts/plane.py, typealg.py, test_faithful.py, polycheck.py, game_npa1.py, game_npa1b.py, pencil_witness.py, pencil_scan.py; out/)
- **Direction:** NO (lower bound): meta-barrier plus exact SDP computation
- **Method & exact parameters:**
  - AKS (arXiv:1704.01736, abstract and main statement read) dichotomy: Pol(R_{q+1,C}) is the projections only (Post's lattice), so the language pp-defines parity.
  - Commutativity collapse for linear spaces (Thm 2).
  - Synchronous BCS game NPA level 1 (line-answer generators), reduced exactly via the trace-preserving conditional expectation onto the incidence-type coherent algebra (C = 4: 110 types for q ≥ 7, 100 at q = 4, 106 at q = 5).
  - Clarabel at q = 4, 5, 9, 27 (C = 3) and q = 7, 8, 9, 11, 13, 16, 17, 19, 27 (C = 4); exact rational LDL certificates at q = 9, 11, 13, 17, 19. About 12 CPU-min, plus about 3 CPU-min of review checks.
- **Outcome:** reviewed (review.md): GO as a NO-direction barrier/data entry; no mathematical claim refuted.
  - SOLID: Prop 1 (the language pp-defines every Boolean relation; brute-force confirmed by review).
  - SOLID (folklore-level): Thm 2. In any linear space every operator assignment and every perfect game strategy commutes, so loc = q = qa = qc = C\* = alg and nc NS/SoS = commutative NS/SoS; the lens's gap and the meta-barrier "a NO proof must use commutativity" are both vacuous.
  - SOLID: Prop 3 (exact reduction; E_W completely positive by Tomiyama; marginals classed by (|a|, [O ∈ a])); correct PSD form D^{1/2}ℒD^{−1/2} (equivalently ℒD^{−1}). Coherence, faithfulness (C = 4 at q = 5 by the review) and polynomiality checked. Game NPA-1 implies W5-sdp R2 after E_W symmetrisation (Hankel check by configuration type, added after review).
  - DATA: C = 3 infeasible exactly for q ≥ 5 (moment fact, BARRIERS row 29); q = 4 window [7, 9].
  - DATA/heuristic: at C = 4 the window equals the moment window for q = 9..27 and is tighter at q = 7 ([10.06, 22.80]) and q = 8 ([11.53, 25.39]); solver output, partly optimal_inaccurate, no dual certificate.
  - SOLID: feasible at q = 13, C = 4 with an exact rational certificate |S| = 57/2. This is the W5-sdp pseudo-(1,4) witness lifted to two-line laws (Galois average of the s± witnesses); entrywise ≥ 0 iff q ≥ 9 (t₀(s₋) ≥ 1 and t₁(s₊) ≤ q).
  - SOLID (corollary of W19-charfilter-barrier Thm 1): Thm 4, game NPA-1 is feasible for all large q for every C ≥ 4; BARRIERS row 15 amended rather than duplicated.
  - Level 2 (Menelaus, field-sensitive) heuristic only: about 6·10¹² orbitals at q = 13.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Commutativity is free, so the operator lens is commutative SoS; level 1 is incidence-polynomial, hence Tarski-blind; level 2 is out of computational reach.
- **Untried variants:**
  - Game NPA level 2 restricted to concurrent-pencil word sets (stays incidence-polynomial, so probably also barred).
  - A symbolic proof that the pencil witness is PSD for all q ≥ 9.
  - Value-gap versions (approximate strategies, ω\* < 1), irrelevant to existence.

### W39-hjelmslev — First-order lift obstruction to PH(2, W_2(F_q)) (Z/p², GR(9,r)); Hjelmslev (1..C)-sets
- **Wave / dir:** wave 39, `2026-12-12_wave39_hjelmslev/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied; scripts/hj.py, sanity.py, char3_sets.py, run_primes.py, minimal.py, lemmaT_check.py, accident.py, hesse21.py, ph.py, ph_sat.py; data/)
- **Direction:** NO (attempted invariant separating primes from 3^r) / barrier
- **Method & exact parameters:**
  - ob(S) := class of the Witt carry (ℓ̃·s̃)/p in H¹ of the cellular sheaf on the incidence graph (points, lines with ≥ 3 points); decided exactly over F_p by growing random subsystems; sub-configurations certify large sets (functoriality).
  - Sets: Baer PG(2,9), PG(2,25); two-graph sets A(3,r,1) at q = 9, 27, 81 and A(5,2,1), A(5,3,1), A(7,2,1); 70 obstructed witness files (69 distinct; q13_cap5_illes_pisinger24 duplicates W16 PG2_13_cap5_s24_1; includes 3 mod-r B-sets) plus 3 unobstructed, at 52 primes p = 5..1229 (650-point subsamples for p = 167..1229); deletion-minimal certificates vs random controls at p = 11..61 and q = 9, 27; 2500 random sets for P(ob = 0 | h¹).
  - Hjelmslev c(PH(2,R)) by CP-SAT / CaDiCaL at q = 2, 3. About 40 CPU-min, plus about 15 CPU-min of review recomputation with independent code.
- **Outcome:** reviewed (review.md): GO as a NO-route / barrier entry; no verdict-changing error, corrections to wording, labels and counts.
  - Premise reversed: every char-3 cap-4 set tested is obstructed. Theorem B (von Staudt p-cycle; solid; likely folklore, cf. BARRIERS row 20, W20-gadgets-theory, Brylawski) covers Baer subplanes and PG(2,p). Minimal certificate: Möbius–Kantor 8_3, which needs a root of x² − x + 1 (≡ 3 mod 9 at the double root; classical over fields, over GR(9,r) computed only).
  - ob ≠ 0 at all witnesses except three 21-point sets with ob = 0: q11_cap4 (Klein, the c(PG(2,11)) = 4 witness), a (1..5)-set at p = 13 whose profile matches the Hesse 21-configuration (equivalence not checked), and one unidentified cap-5 set at p = 11. "All three come from characteristic 0" is heuristic. Random sets of the same size are obstructed the same way; minimal certificates 12–27 points for witnesses (12–29 overall), excess −1 to 1 (small sample).
  - Prop. N (solid, elementary): PH-incidence counts of a section lift are the same function of the PG loads in W_2 and in F_q[ε] (where everything lifts), so no identity built from these counts forces ob ≠ 0. Lemma T (solid; special case of Prop 3.1(a)): Teichmüller vs naive carries differ by a coboundary.
  - Prop 3.1(c) wording corrected: J on (ξ, α) has rank 2n + 2|Λ| − 8; 2n − 8 is the rank of the α-eliminated system.
  - Lemma 1 (solid, elementary): no (1..C)-set of a level-2 Hjelmslev plane with C ≤ q is a section; PH-sets project to the trivial fractional relaxation.
  - DATA: c(PH(2,Z/4)) = 4 > c(PH(2,F_2[ε])) = 3; c(PH(2,Z/9)) = c(PH(2,F_3[ε])) = 4 (UNSAT verdicts uncertified; Z/4 and Z/9 at C = 3 reproduced by the review). Theorem B rules out only the Fano-section candidate; it does not explain the C = 3 UNSAT.
  - Heuristic P(ob = 0 | h¹ = h) ≈ p^{−h} (observed 0.10, 0.011, 0 for h = 1, 2, 3).
  - Overlap: partly repeats and extends W20-bmy-liftA (census p ≤ 17); first-order shadow of W21-height and W20-liftA; cf. W28-p3-char0. ROUTE TO PROOF: no.
- **Why it stopped:** ob ≠ 0 is generic (random and char-3 YES sets); ob = 0 occurs for the p = 11 cap-4 witness; counting cannot see it; the rigorous char-p effects need (p+1)-point lines or p = 3. The window centre is never touched.
- **Untried variants:**
  - Obstruction tower W_k (k ≥ 3) for the three ob = 0 witnesses.
  - Data-only check whether ob = 0 coincides with characteristic-0 liftability for all witnesses with p ≤ 61 (vs W21-height), including projective equivalence of the p = 13 21-point set with Hesse-21.
  - c(PH(2,Z/25)) vs c(PH(2,F_5[ε])), and DRAT certificates for the q = 2, 3 UNSATs.
  - c(PH) ≤ 2c(PG) via oval fibres (Rédei directions enter at prime q).

### W39-mixed-order — Chain Prop 4.1 → Ball t-fold → Lovász–Schrijver on the dual set U = {x_L ≥ 2}; conditional fold–Ball dichotomy (with deepening)
- **Wave / dir:** wave 39, `2026-12-12_wave39_mixed_order/` (memo.md, review.md, deepen.md, review_deepen.md; adversarially reviewed twice, required edits E1–E7 and E1–E4 applied; scripts/plane.py, metrics.py, sets.py, gen_ls.py, table.py, ball_vs_pin.py, nu_dual.py, run_nu.py, run_nu27.py, deepen_*.py; data/table.*, ball_vs_pin.json, nu_dual*, ls/, deepen_*, rs_deepen/, ls_deepen/)
- **Direction:** NO (lower bound): reduction analysis + lemma + data + solver test
- **Method & exact parameters:**
  - Pinning identities for C = 4; Prop 4.1 and Ball (t+½)(p+1) vs the pinning for all window sizes, 5 ≤ p ≤ 1009; tangent/defect identities (S blocking).
  - |U|, t-vectors, τ_P, e_P, n_Q, e_Q on 13 repo witnesses (p = 7..101, C = 4..7), local-search sets (q = 5, 7, 9 cap 4; q = 13 cap 5), S_A(9, 27, 81), Baer(9), unital(9); GF(9) = GF(3)[x]/(x² − x − 1).
  - Dual-transversal ν_U (CP-SAT, 15–90 s per flag) at q = 7, 9, 11, 13, 17, unresolved at q = 27, 31; random-line-set control (review).
  - Deepening: fold of U = ⌈T/3⌉ + k with min_{Q∉S} e_Q = r + 3k; filters (averaging, tangent-line count, 2-secant count, Ball with t < p/2, Result A) for 11 ≤ p ≤ 1009 and 1 ≤ u ≤ 6, elementary filters for prime powers ≤ 729; pencil profiles on q7_cap4, q11_cap4, S_A(9, 27, 81) and 38 local-search sets (q = 5, 7, 8, 9); RoundingSat 300 s at q = 13, s = 28, 30, base vs pencil symmetry breaking; branch "r = 2, k = 1" by RoundingSat / CP-SAT at q = 7, 8, 9, 11.
  - About 20 + 48 CPU-min, plus about 30 CPU-min of review checks.
- **Outcome:** reviewed (review.md, review_deepen.md): GO as a NO-route record; no novelty for Prop 1 or Lemma 2(ii).
  - |U| = F + (D − t3)/3, so |U| ⟺ t3 and a contradicting |U|-bound ⟺ t3 < 0 (circular). Restatement of W37-recombine Prop A1.
  - Ball with the s-determined fold ⌈T/3⌉ cuts nothing for (u−5/2)² < p − 4.75 (repeat of W37-recombine A1; BARRIERS W28-p6, W33, W37): 5,310 cut / 2,269 killed / 0 central with 2 ≤ t < p; 5,294 / 2,259 / 0 with t < p/2.
  - Ball with the set's own fold (review R2): conditional prime-using cut; k = 2 impossible, and k = 1 bounds t3 beyond averaging, impossible at 654 r = 2 central pairs (outer part of the band). Its k = 0 branch holds S_A(3^r), q7_cap4, q11_cap4.
  - Deepening, SOLID (elementary): k ≤ 1 (some Q ∉ S has e_Q ≤ r + 3) in every projective plane of order q ≥ 8 for s = 2q + u, 1 ≤ u ≤ 6, by averaging + tangent-line + 2-secant counts + (q−1) | 6; no Ball, no primality. Averaging kills 825/990 pairs, the tangent-line count 165.
  - Deepening, SOLID mod Ball: in the k = 1 branch t3 ≤ (5/2 − r)p + 5u − u² − r − 17/2, p/2 below averaging; violated by q = 9 local-search sets (t3 = 24 > 18), so prime-only, but it leaves k = 0 untouched.
  - NOT DERIVABLE (statement open): "r = 2 ⇒ k = 0" from moments + averaging + line counts + Ball; excluded only at (p, u) = (11, 6), (17, 6), (23, 6), (29, 6), i.e. 4 of 330 pairs; a second-moment count adds 0 kills. Heuristic: 0/14 local-search r = 2 sets have k = 1 (5 distinct spectra); solver timeouts are not evidence of UNSAT.
  - DATA: forced pencil (tangents and 4-secants plus ≤ r defect units at e_Q = r) holds on S_A(3^r), q7_cap4, q11_cap4 (all outside 1 ≤ u ≤ 6) and on most local-search sets (k = 0 in 28/38, k = 1 in 10/38, all r = 0); kill criterion (b) fired. Pencil symmetry breaking at q = 13 is valid but gave no speed-up (all TIMELIMIT at 300 s: 2.44·10⁶ base vs 1.58·10⁶ pencil at s = 28; 2.55·10⁶ vs 2.25·10⁶ at s = 30).
  - τ_P ≈ q/3 at the centre (premise "bounded tangent degree" false); dual directions trivial or uniform mod p (W37 Lemma W); ν_U attains the LS ceiling at p = 7 (cap 4) and p = 13, 17 (C = 5 witnesses), but random 34-line sets in PG(2,7) also do (6/6 flags), so no information; θ = t3/F: prime cap-4 (p = 5, 7, 11) 0.25–1.00, q = 9 0.11–0.89, S_A 0.64–0.66. No separation.
  - ROUTE TO PROOF: no.
- **Why it stopped:** |U| carries one integer (t3) beyond s; Ball with the s-determined fold is dominated, with the set's own fold it bounds t3 only inside the k = 1 branch, and the k = 0 branch holds the char-3 sets (Tarski barrier); LS on U saturates generically; the forced pencil carries no characteristic information.
- **Untried variants:**
  - Decide "r = 2 ⇒ k = 0" at q = 7, 8, 9 with longer exact runs; if true at q = 8, 9 it is not characteristic.
  - Prime-field t-fold stability (Szőnyi–Weiner type) on the 2/3-secant multiset weighted by defect, in the k = 0 branch; compare with S_A(3^r). (later: W42-szonyi-weiner-defect; vacuous at primes, char-3 Theorem C3 mod SW Thm 4.3)
  - Pencil symmetry breaking combined with the level-1 type LP rather than plain PB search.
  - ν_U at q = 27 with a constructive F_3-linear start; the analogous pinning for C = 5 (two free parameters).

### W40-topological — Equivariant topology (Dold, Smith, Z_p-index, Hom/box complexes, convex relaxations) for the NO direction
- **Wave / dir:** wave 40, `2026-12-12_wave40_topological/` (memo.md, review.md; adversarially reviewed, required edits 1–6 applied; scripts/planes.py, enum.c, run_enum.py, cubechi.c, nerve.py, smith_check.py, check_lemma31.py, invariant_sets.py; data/invariant_sets.out; the AG(2,5) enumeration binary, about 20 MB, is not kept and is regenerated by `run_enum.py AG 5 4`)
- **Direction:** NO (attempted); barrier / obstruction
- **Method & exact parameters:**
  - (T1) Solution complex K_C = union of cubes [A, B] of (1..C)-sets (convex family; K_C ≃ order complex ≃ nerve N_min of minimal sets ≃ N_max); free action of the translation group T = (Z_p)^{2h} for C < p (Lemma 2.2); χ congruences, Smith theory, Dold.
  - (T2) Hom / multihomomorphism complexes (Lovász; KOWZ arXiv:2003.11351) for Π → T_C with the Boolean template T_C (weight in [1, C]), full-line (n+1)-ary injective encoding, test structures Γ with Z_p ⊂ Aut(Γ); incidence-graph encoding.
  - (T3) Convex relaxations and test maps to W_p (load vectors on a parallel class).
  - Exhaustive enumeration and χ / b₀ by zeta transform: PG(2,2..4), AG(2,3..5) at C = 3, 4; Betti numbers of N_min over F_2, F_3, F_5, F_7 where small; Smith check; CP-SAT search for translation-invariant (1..C)-sets at q = 4, 5, 7, 8, 9, 11, 16, 25, 27 (C = 3..5).
  - About 15 CPU-min, plus about 6 CPU-min of independent review checks (own brute force, own cubical boundaries, independent CaDiCaL encoding).
- **Outcome:** reviewed (review.md): GO as a barrier entry, NO-GO as a route.
  - SOLID: Lemma 2.2, C < p ⇒ T acts freely on F_C and K_C, so q² | χ(K_C) and K_C is not acyclic when non-empty.
  - SOLID but tautological: emptiness principle (Observation 2.4; first draft called it a theorem): for C < p, NO_C ⇔ "F_C ≠ ∅ ⇒ K_C F_p-acyclic / dim-connected / χ ≢ 0 mod p". ∅ satisfies every freeness invariant; "invariants certify only existence" is meta framing (heuristic).
  - SOLID, full-line encoding only: Hom(Γ, plane) is discrete (two points span a line), so every equivariant obstruction is exactly a finite SAT certificate (a family of lines with no (1..C)-transversal), with ≥ q+2 lines (Lemma 3.3); the certificate may be the whole plane. Precise form of W26-topo-homology (iii) ("only finite-q certificates"), so a partial repeat. Ternary collinearity encodings are not discrete and not covered. The incidence-graph encoding sees the Tits building ≃ ∨_{q³} S¹ (classical).
  - SOLID: every G-invariant convex relaxation contains the collineation-fixed uniform weighting (Prop 4.1); Dold on load vectors gives equipartitions only (Prop 4.2).
  - CORRECTED in review: "translations act freely iff C < p" is false; only C < p ⇒ free holds. PG(2,3), C = 3 is free (0 fixed sets, 9 | χ = −234); freeness fails at q = 2, 4, 8, 9, 16. C < p holds equally for q = p^h (q = 25, C = 4 INFEASIBLE for Z_5-invariant sets, immediate from Lemma 2.2, as are q = 5, 7, 11).
  - CORRECTED in review: 5³ | χ(K_4(AG(2,5))) = 6000 = 2⁴·3·5³ is unexplained data, not W31 Thm D (conditional on Fix(J3) = 0, needs p ≥ p_J(C), C = 4: p ≥ 7; v₅(N(5,4)) = 2) and not Sylow-5 freeness (|F_4| = 2 522 200 ≡ 75 mod 125).
  - DATA (independently reproduced): |F_C| 64, 468, 4330, 640, 370 880, 172, 120, 2 522 200; χ(K_3(PG(2,3))) = −234, ∨ 235 S¹; PG(2,4), C = 4: 832 sets fixed by a translation, χ(K^g) = −48; Smith congruences hold (automatic). Invariant sets: 7 points at q = 4 (C = 3), 13 points (Baer PG(2,3), loads {1,4}) at q = 9; q = 27, C = 4: (Z_3)² UNSAT (two independent solvers, no certificate), Z_3 UNKNOWN (600 s and 540 s).
  - Novelty: standard tools applied to this CSP; the collapse statement in this form is not found in the repo / literature read (Matoušek; KOWZ), probably folklore in substance.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Topology certifies only existence or balance; for this CSP it reduces to orbit counting (satisfied by N = 0) or, in the full-line encoding, to finite SAT certificates, and its use of primality depends only on C < p, which PG(2,p^h) shares.
- **Untried variants:**
  - Ternary collinearity encoding (non-discrete Hom complex): connectivity and Z_2 / Z_3-index at q = 3, 4, 5; check whether any bound separates PG(2,p) from PG(2,p^h) beyond C < p freeness.
  - Explain 5³ | χ(K_4(AG(2,5))), or flag it as a coincidence via a second free case (e.g. AG(2,3), C = 2).
  - q = 27, C = 4: DRAT/LRAT certificate for the (Z_3)²-invariant UNSAT; settle Z_3 by symmetry-broken cube-and-conquer.
  - pp-encodings with counter variables (KOWZ minion invariance; collapse expected to persist); filtered / relative complexes for the YES direction only.

### W40-defect-ilp — Defect-tolerant Lemma T pushed to its limits: cofactors + exact alignment search, centre-careful A2*, Prop U ceiling, characteristic control, Ball row recount, Ball–Gács Conj 2.5
- **Wave / dir:** wave 40, `2026-12-12_wave40_defect_ilp/` (memo.md, review.md; adversarially reviewed, required edits R1–R6 applied, R7 is a commit-time note; scripts/common.py, s1_spectra_recount.py, s2_nearmiss.py, s3_align.py, s4_bezout_hmin.py, s5_bg_conj25.py, s6_thresholds.py, s7_identities.py, s8_free_weights.py; data/)
- **Direction:** NO (lower bound) via W37-recombine Theorem A2; reduction + barrier (no novelty claimed; the statements were not found in the repo / literature read)
- **Method & exact parameters:**
  - Theorem A2* (pair count with exact secant numbers and centres z ≤ h) for any H; Prop U (a_m ≤ Ch); Prop E (π_j = ψ_j + kφ_j and Newton); Prop C3 (char | k); free-weight analysis (dimension of free weights at j = 1 on every line; residues μ_b, all b, profiles d ≤ 30, p = 101, 1009).
  - Exact maximum aligned M' per (line, d0), cofactor-free and with u ≤ 1 cofactors (all p² affine P₁, levels ≥ 2 exact), on q7 (5 sets), Klein, q13_cap5, q13 near-misses (2), q17/q19 cap-5, own p = 17 (s = 36) and p = 19 (s = 41) local-search near-misses (2 each), q = 9 (6 sets), q = 27 54-set; 70 sampled lines at p = 17, 19, 120 at q = 27; null model with re-drawn defect intercepts.
  - Minimal degree of a dual curve through all secants of the clean pencils (rank), against h_need of A2*.
  - Ball row + W32 Lemma T (f = 4) removals on final_status_p17/p19; Ball–Gács Conj 2.5 at t = 4, 5 on x³ over F₂₇ and on monomials / binomials at p = 11..31.
  - About 25 CPU-minutes, plus about 3 CPU-minutes of independent review checks (own GF(q), random frames, own alignment / cofactor / rank code; full scan of near-miss p17 seed1).
- **Outcome:** reviewed (review.md): GO as a barrier / reduction row, NO-GO as a route.
  - SOLID: Theorem A2*, |M'|(ā − h) ≤ h(|A| − h); for the A2 polynomial |M'| ≤ h(p+e−h)/(e − ρ̄ − (k−1)ū) (ρ = v₃ for C = 4); d0 = 0 gives Cor T*; at the C = 4 centre ≈ 5p/9 + O(d0) (W37 had 2p/3).
  - SOLID as scoped (scope corrected in review, first draft said "any weights"): Prop U, every count of A-incidences with one dual curve through secants of pencils of one line, unweighted or weighted by at most the multiplicity of H(X,m) at the root, needs |M'| > |A|/C (≈ p/2 at every C-window centre), in every characteristic. Tangency intersection-multiplicity weights and non-A point sets are not covered.
  - SOLID, cofactor-free only (corrected in review): Prop E, for p ∤ (C−1)(C−2), aligned defects ⟺ the C-secant sets are fibres of one dual curve of degree (e−d0)/(C−1) (≈ p/3 at the C = 4 centre: ≈ 5p²/27 points vs dimension ≈ p²/18). With k-th-power cofactors they are fibres of a rational function.
  - SOLID + DATA: Prop C3, in char | C−1 the defect power sums equal π_j (0 failures on 72 665 (direction, j) pairs); q = 9 sets aligned on every direction of the best line's d0-class (6–9 directions), q = 27 54-set 24/24 at d0 = 5 and at d0 = 3; A2* (exact formula) formally violated there (8 > 7.43, 9 > 7.22, 9 > 7.64, 24 > 20.5, 24 > 17.83), so A2 passes the characteristic filter.
  - CORRECTED in review: the "A2*" table columns used the weaker W37 form h(p+e−h)/(e + ⌈e/k⌉ − h), not the §1 formula (exact q7_cap4 d0 = 5: 11.67, not 17.5; Klein d0 = 6: 22.0, not 33.0); relabelled, no conclusion changes.
  - DATA: exact aligned maxima at primes ≤ 4 cofactor-free, ≤ 6 with cofactors, equal to the null model within ±1, except Klein (p = 11), aligned with u = 1 cofactors on every line (all 28 w = 3 lines 9/9 at d0 = 7; all 84 w = 1 lines 8/8 at d0 = 9) at d0 ≥ 0.64p, where A2* > 2p (structure, not a one-line outlier; corrected in review). All A2* values at p ≤ 19 exceed p+1. h_min ≥ h_need + 1 on every line (asymptotically ≈ 0.82p vs 0.54p, heuristic: assumes secant dual points in general position).
  - DATA (exact at p = 101, 1009, d ≤ 30): free weights at primes = multiples of n−1 (except degenerate lines); with free weights the family is Cor T*. A NO proof would need freeness on the hypothetical S, again an alignment statement.
  - Bookkeeping, no new removal (corrected in review): Ball (W37) + W32 Lemma T (f = 4) removals give 327 → 324 open spectra against the paper at p = 17 (9-31/61 was already removed by the paper's Thm poly(c); final_status_p17.txt still lists 328), 393 → 390 at p = 19; no case closed, open sizes [30,43], [34,47] unchanged.
  - DATA: Ball–Gács Conj 2.5 consistent (x³ over F₂₇ on a cubic; 39 prime (f, t) cases on conics / cubics); uninformative.
  - ROUTE TO PROOF: no.
- **Why it stopped:** reduction barrier. The A2 hypothesis is the char-(C−1) congruence n−1 ≡ ε transported to primes, where it becomes "the C-secants of > 5p/9 pencils of one line lie on one dual curve of degree ≈ p/3" (cofactor-free; with cofactors, fibres of a rational function). No general mechanism forces it (only n−1 is a free weight), it is automatic only in char | C−1, and prime data sit at the null level except structured sets at large d0 (Klein). Non-forcing is heuristic + data, not an impossibility proof.
- **Untried variants:**
  - Tangency-weighted Bezout count (gap in Prop U): weight (Q, m) by the intersection multiplicity of η_Q with H; measure on the p = 17, 19 near-miss sets, q7_cap4 and Klein. (later: W42-tangency-bezout; excess O(1), at or below chance)
  - Non-A incidence counts (second gap in Prop U): complement of S, tangent-line points, 0-line intersections.
  - Cofactor alignment as fibres of a rational function: parameter count for p ∤ k(k−1); explain Klein's full cofactor alignment via PSL(2,7). (later: W42-cofactor-fibres; Klein's alignment is the classical g = 0 Rédei-quotient component)
  - Group-invariant (1..4)-sets at p = 29..101 with cofactor alignment > 5p/9 + O(d0) at small d0 (d0 < 0.3p), where A2* would bite. (later: W43-structured-alignment, cofactor-free; symmetry forces ≤ (p−1)/2)
  - Cofactors of degree u ≥ 2; several lines ℓ at once; a Z/p² version of n−1 ≡ ε (mod 3) at p ≡ 1 (mod 3); the q = 27 analogue with k = 2.

### W42-loweredge-2p — Lower-edge lemma "no (1..C)-set with |S| ≤ 2p+K(C)" at primes (Blokhuis + 1-mod-p stability)
- **Wave / dir:** wave 42, `2026-12-13_wave42_loweredge_2p/` (memo.md, review.md; adversarially reviewed, required edits R1–R9 applied; scripts/plane.py, verify_c5.py, verify_file.py, verify_homog.py, ls_min.c (not built in place), run_scan.sh, sat_cap.py, char3.py, shape.py, run_shape.py, momentlp.py, firstmoment.py; data/)
- **Direction:** NO (attempted finite lemma) → refuted; data
- **Method & exact parameters:**
  - Reduction to minimal blocking subsets; general-C moment identity Σ(C−x)(x−1) and its root σ_C p; moment LP with the Blokhuis–Brouwer tangent row (computed at p = 61, 101, 211; C = 4, 5, 6, 8).
  - Prop D: Σ(x−k)² = (b−k(p+1))² + p(b−k²), so δ_k ≥ that/C²; compared with the Szőnyi–Weiner Thm 1.1 threshold √(q/2)(q+1) (arXiv:1901.09649; q > 17).
  - Char-3 calibration on S_A at q = 9, 27 (loads, minimality, mod-3 defect).
  - Re-verification of repo witnesses (W16-cap5data, wave-34 c5 files, q7/q11/q13 sets) with two independent checkers.
  - Tabu local search for minimum size at p = 17..53, C = 6, 7, 8, 10 (one seed, 30 s each); size-capped CNF with CaDiCaL 3.1.0 (calibration only); independent-lines first moment at s = 2p, 2p+7.
  - Review: own homogeneous checker, own GF(9)/GF(27) with other moduli, first moment recomputed, repo search (W3-sporadic `coords/`). About 20 + 3 CPU-min.
- **Outcome:** reviewed (review.md): GO as a NO / data entry, NO-GO as a route.
  - REFUTED (finite form), from repo data alone (W16-cap5data, W3-sporadic): witnesses down to 2p−7 at p = 19, 29, 41: (p, C, |S|) = (19, 6, 31) I31, (29, 6, 51), (41, 7, 75); also (19, 5, 33 = 2p−5), (13, 5, 21 = 2p−5), (23, 6, 48 = 2p+2), (37, 5, 77 = 2p+3). By monotonicity in C: p0(C) > 37 for C ≥ 5 (K ≥ 3), p0(C) > 29 for C ≥ 6 and p0(C) > 41 for C ≥ 7 (K ≥ −7). The first KILL clause (29, C = 6, ≤ 65) is decided (SAT, 51 points).
  - Exact minima: 12 at (7, 4) (BBW / dual Hesse, W1-A05); 21 at (11, 4) (repo certificate); 21 = 3(p+1)/2 at (13, 5), the known BBW 2003 §5.3 sporadic set (PRIOR_ART.md).
  - SOLID: Prop D and Cor D1 (proof corrected in review): for p ≥ 2C⁴ every subset of size ≥ p+1 of a bounded-load set has > √(p/2)(p+1) lines ≢ k mod p for every k, so Szőnyi–Weiner stability never applies. A uniform generalisation of W1-A05 Prop V; same conclusion as W28-p1 and W37-mine-blocking B11 (class H3); not a new obstruction.
  - SOLID (computed at p = 61, 101, 211): the BB tangent row adds nothing to the moment LP; for C ≥ 5 counting stops at Blokhuis 1.5p (σ_5 ≈ 1.38, σ_6 ≈ 1.27).
  - Char-3 calibration (overlaps W42-szonyi-weiner-defect): S_A at q = 27 has 79 < 103 lines ≢ 1 mod 3 (load 4 ≡ 1).
  - DATA: the local-search "trend" (excess 0 → +21 over 2p) is a weak-search artefact. A re-run of the scan command at (17, 6) during logging reached 31 = 2p−3 (`data/ls_p17_C6_s31.txt`, checked twice; not reviewed).
  - HEURISTIC: random-level sets at 2p+K vanish only near p ≈ 53–73 (first moment).
  - ROUTE TO PROOF: no.
- **Why it stopped:** the finite lemma is false, already from repo witnesses. For the asymptotic form, the prime inputs act only below 1.5p (Blokhuis) or at defect O(p^{3/2}) (stability, void by Prop D). The missing step "bounded loads ⇒ structure" reappears at the lower edge.
- **Untried variants:**
  - Certified exact minima m(p, C) at (17, 5), (19, 5), (17, 6), (19, 6) (DRAT), or certified bounds. (later: W47-loweredge-decay; m(19,6) = 31 via the BBW 2003 classification)
  - Group-invariant SAT (W3-sporadic group list plus icosahedral, S4, A5 families) at |S| ≤ 2p+K, K ∈ {−7, 0, 5}, C = 5..8, p = 43..101: record the largest p with a witness and compare with the first-moment extinction curve (a witness beyond it falsifies the heuristic). (later: W47-loweredge-decay)
  - Weighted F_p-multisets on S that are near k mod p (outside Prop D).
  - A "lower edge ⇒ near two-graph centre R" lemma (min_R #lines of load ≥ 3 through R bounded) as a structural target.

### W42-coresecant-partial-blocking — Core K = {lines of load 3, 4} as a partial multiple blocking set of the dual lines P*
- **Wave / dir:** wave 42, `2026-12-13_wave42_coresecant_partial_blocking/` (memo.md, review.md; adversarially reviewed, required edits R1–R6 applied, including the fix of `controls_K.py` and the regenerated `out/controls_K.out`; scripts/kcommon.py, controls_K.py, r0_witness_K.py, rk_abstract.py, rk_repoF.py, rk_twostage.py, rk_derived.py; out/)
- **Direction:** NO (C = 4); literature search + relaxation test; recombines W34-c2 Lemma S with the W37-A1 Ball row on U (the W34-c2 untried variant)
- **Method & exact parameters:**
  - Exact multiplicity 3|P*∩K| = s−1−n2+n3 (= W37-mine-blocking Result B / Lemma W plus n3). Lemma K0 (the r − n2 demand is richness), Lemma K1 (derived demand ⇔ n3 ≥ Σ_{k≥5}(k−1)n_k), Lemma S-K (slack 3t3), Prop K2 (non-ceiling excess over counting = t3/2).
  - Literature: the wave-37 table plus arXiv sweeps (multiple / t-fold / relative / partial blocking, Héger, Nagy, grid covering with multiplicity).
  - Controls q = 7, 9, 11, 27; derived-K test on the c2 R0 witnesses (p = 11, s = 22..27; p = 13, s = 26..31; repo 29-set); abstract R_K by CP-SAT, joint (60 s) and two-stage (c2 U, then split), plus a derived model. About 45 CPU-min.
  - Review: own PG(2,p), own CP-SAT models, R_K+ (off-S weighted demand) at the p = 13 centre (two-stage, 11 U; joint 400 s + 240 s). About 40 CPU-min.
- **Outcome:** reviewed (review.md): GO for archiving as a negative result, NO-GO as a route.
  - SOLID: the identities above; the core demand is the W37 Lemma-W identity reweighted (only the K/D split is new). 3K + D is a full weighted dual multiset (≥ T off S, ≥ s−1 on the P*).
  - SOLID: a contradiction from the demands alone needs excess δ > max_type t3/2 (≤ f/2 ≈ 3p/2; 19.5 at p = 13, s = 29); ceiling demands lower the bar (q = 27: 17 instead of 26). "≈ 3× Ball's excess" is heuristic.
  - Literature (negative, not exhaustive): no prime-only bound for partial multiple blocking of ≈ 2p lines; T ≈ p is outside Ball t < p/2 and BHSz T ≤ 3p/8+1.
  - DATA: the derived K kills every c2 R0 witness (20–29 of s points violate). The abstract R_K is feasible, verified, at p = 11 (s = 23, 24) and at the p = 13 centre (s = 29, repo (1..5)-set, |U| = 92, E = 22, |K| = 79, |D| = 13). R_K+ is open there (two-stage infeasible for 11 U, joint UNKNOWN); the R_K witness violates the off-S demand at 30/154 points. The q = 27 54-set satisfies everything, including R_K+.
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. The core demand is the pointwise form of Σ(x_L − 1) = s − 1 (W37 Lemma W); summed it is the second moment. A theorem whose hypotheses are only the per-line demands cannot separate (prime witnesses with 5-lines satisfy R_K), and the full weighted form is satisfied at q = 27 and lies beyond every prime-only weighted/t-fold bound (T ≈ p).
- **Untried variants:**
  - R_K+ (R_K plus the off-S weighted demand) at p = 11 (all s in the window) and at the p = 13 centre with a joint CP-SAT/MaxSAT model and symmetry breaking (1–2 h per instance); low priority, since q = 27 satisfies R_K+.
  - R_K plus the incidence cap "K-points on ≤ 4 F*-lines".
  - Joint R_K with fold at p = 13, s = 26..28, 30, 31 and at p = 17 with longer limits; the derived model at p = 13 with longer limits.
  - A prime-only "partial Ball" theorem for line sets that are themselves dual (1..C)-sets (would need excess > max_type t3/2 and must fail at q = 27).

### W42-szonyi-weiner-defect — Szőnyi–Weiner / Ball stability on the defect-weighted 2/3-secant multiset; characteristic-3 Theorem C3; deepening (Theorem 27, types, H_p)
- **Wave / dir:** wave 42 (lead + deepening), `2026-12-13_wave42_szonyi_weiner_defect/` (memo.md + review.md, required edits R1–R8 applied; deepen.md + review_deepen.md, required edits E1–E6 applied; scripts/pg.py, sets.py, defect.py, char3_codeword.py, prime_side.py, size_table.py, sat_sizes.py, deepen_sat9.py, deepen_types.py, deepen_types_inv.py, deepen_phi27.py, deepen_hp.py; data/)
- **Direction:** NO (attempted) → barrier at primes + characteristic-3 structure theorem; prime-side hypothesis H_p tested
- **Method & exact parameters:**
  - Load-function reduction e_X = 4(q+1) − s − q[X ∈ S] − 3n1(X): the defect multiset M_e is k mod p for free only when p = 3.
  - Prime side: Ball/Blokhuis t-fold on M_e in the k = 0 branch; SW Thm 1.1 hypothesis (min δ over all nonlinear load functions and k) on 27 prime-field sets (p = 5, 7, 11 cap 4; 13, 17, 19 cap 5); F_3-ranks of PG(2,p), p ≤ 19.
  - Char 3: v = (1 − x_L) mod 3 as a ternary dual-line codeword of weight F; SW Thm 4.3 (q = 3^h, h ≥ 4); supports of ≤ 3-line combinations; data on S_A(9, 27, 81), S_A(27, Q=9), S_A(81, Q=27), Baer(9), unital(9), 12 annealed PG(2,9) sets; CP-SAT for q = 9, s ∈ {16, 17, 21, 24, 25} (90 s).
  - Deepening: add/remove-centre lemma; triangle side count k ∈ {0, 3}; general-h proof that S_A(q) is a (1..4)-set; SW Thm 4.2 at q = 27 plus a functional equation on the centre pencils and an F_3 rank test of the φ-vector (217 → 218; review: all 8 / 26 nonzero φ at q = 9 / 27); CP-SAT with the 9 type rows imposed at q = 9 (≤ 2.3 s each) and q = 27 (100 s, 3 classes; 5 × 25 s with translation invariance); CaDiCaL on q = 9, s = 16, 24, 25 with symmetry breaking (240 / 110 / 110 s, no DRAT certificate); H_p on 11 repo witnesses p = 7..61 plus 55 random unconstrained controls.
  - About 17 + 37 CPU-min, plus 12 + 6 CPU-min of review checks.
- **Outcome:** reviewed (review.md, review_deepen.md): GO as a barrier plus a characteristic-3 structure result, NO-GO as a route.
  - SOLID: the reduction; in the k = 0 branch the t-fold bound is vacuous for (u − 5/2)² ≤ p − 11/4 (partial repeat of W1-A05 Prop V / W28-p1 Props 1–2 / W28-p6 / W39-mixed-order). DATA: δ_min = 0.37–0.67·N against the SW 1.1 bound 0.12–0.19·N.
  - SOLID mod SW Thm 4.3, characteristic 3 only (Theorem C3): every (1..4)-set of PG(2,3^h), h ≥ 4, has |S| ∈ [2q, 2q+5] (38 of 44 window sizes excluded at q = 81); its defect lines are exactly the pencils of three centres of type A (in S, 3-secant pencil) or B (outside, 2-secant pencil); 8 configuration types, each fixing u except collinear BBB (u = x_m ∈ {1, 4}), 9 rows in all; k = 0 points lie on the sides.
  - SOLID: tAAA ⟺ tAAB, tABB ⟺ tBBB, cAAA ⟺ cAAB ⟺ cABB ⟺ cBBB1; S_A(q) ∪ {B-centre} is a (1..4)-set of size 2q+1 for every q = 3^h. For h ≥ 4 the size list is {2q, 2q+1} plus conditional terms; 2q+2 is a size ⟺ 2q+3 is.
  - SOLID mod SW Thm 4.2 (Theorem 27): every (1..4)-set of PG(2,27) has 53 ≤ |S| ≤ 60 (in the F = 2q case the pencil counts give s = 2q + x_m ∈ {55, 58}, corrected in review); 54 and 55 realised, 53 and 56–60 open.
  - DATA: all 9 type rows realised at q = 9 (one example per type); s = 21 exists at q = 9 (collinear AAB); s = 16, 24, 25 UNKNOWN, s = 17 not run. At q = 27 the classes tBBB, chain, cBBB4 are UNKNOWN.
  - SOLID: Prop 4 (any plane of order ≢ 0 mod 3: the mod-3 defect vector is never a few-pencil combination); mechanism = W28-p1 Prop 1, only the Hamming-distance corollary is new to the repo.
  - DATA (H_p KILLED at data level): H_p ("n1 within o(p) of κ + an O(1)-line combination mod p") fails on all 11 repo witnesses: distance ≥ δ_0 − 3(p+1) = 1.2p … 47p; δ_0/N 0.37–0.81 (0.65–0.81 excluding the 3-valued p = 11 set) against random unconstrained subsets 0.60–0.85. This refutes H_p at every tested p, not asymptotically.
  - Novelty: Theorem C3, the type equivalences, Theorem 27 and the H_p measurement were not found in the repo / literature read (short corollaries of SW Thms 4.2/4.3, possibly known to specialists).
  - ROUTE TO PROOF: no.
- **Why it stopped:** the defect multiset is stable only when 3 is the characteristic. There the forced three-pencil structure is realised by S_A(3^r) (Tarski barrier). Every solid result uses 3 | q, 3 ∤ q−1 or v_φ ∉ C_1. At primes neither the t-fold form (fold ≤ 2 vs mass ≈ 6p) nor the k mod p form (δ ≈ 0.4–0.7N) has its hypothesis, and H_p is off by Θ(p) lines at random level. The missing step is "bounded loads ⇒ structure".
- **Untried variants:**
  - q = 9 sizes 16, 17, 24, 25: hull-codeword enumeration (weight-18/22 words of the 36-dimensional hull at s ≡ 1 mod 3) or DRAT-certified SAT with 20+ min per size. (later: W47-C3-deepen; all four excluded by exhaustive computation)
  - q = 27 sizes 53, 56–60 and the three open type classes (longer or more symmetric CP-SAT); an algebraic model of the q = 9 chain witness; constructions of tBBB / the chain / cBBB4 for h ≥ 3.
  - Characteristic-2 analogue: v = (1 − x_L) mod 2 as a binary codeword for odd C in PG(2,2^h).

### W42-tangency-bezout — Tangency-weighted Bezout count (gap R1 of W40 Prop U): weighted A2*, local excess structure, multiplicity profiles
- **Wave / dir:** wave 42, `2026-12-13_wave42_tangency_bezout/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/tw.py, t2_table.py, t3_thresholds.py (import W40 `common.py` read-only); data/tw.json, tw_allR.json, tw_cap5.json, t2_table.md, t3_thresholds.txt, run logs)
- **Direction:** NO (lower bound) via W37/W40 Theorem A2*; reduction + data (the W40-defect-ilp untried variant)
- **Method & exact parameters:**
  - Theorem A2*-W: pairs (Q, m) weighted by ord_m η_Q = I_P(L_Q, H); Prop UT (tangent cones; horizontal line ⟺ r_P > s_P); Cor H (the Lemma-T shape puts its multiplicity on R_m); formal ceilings; Prop LC; general-position dimension heuristic at the C = 4 centre (β = 1/3, 1/2, 2/3; γ = 1, 2; p = 101, 1009, 10007).
  - Data: least-degree curves through all secant dual points of each line's clean pencils (also the largest d0 class; all R_m ∉ S for the near-miss sets); 3 random kernel elements plus a greedy tangency-maximising element (3 restarts); exact weighted loads, singular / horizontal / tangent-at-A / tangent-at-centre profile, baseline Σn_P/(q+1), T_need.
  - Sets: q7_cap4, Klein q11_cap4, q13_cap5, q17_cap5, q19_cap5, p37 cap-5 (77 points), W40 near-miss p = 17 s = 36 and p = 19 s = 41 (2 seeds each), q = 9 sets_q9[0, 6, 10, 20], q = 27 54-set. About 10 CPU-min; review re-implementation about 25 CPU-min (0 assertion failures over ≈ 1 860 curves).
- **Outcome:** reviewed (review.md): GO as a barrier / reduction row, NO-GO as a route.
  - SOLID (routine): |M'|(ā − h) + T ≤ h(|A| − h) (|M'| > h), T = tangency excess; a^w_m ≤ Σ_P n_P r_P + E_m ≤ Ch + E_m.
  - SOLID (Cor H): for the A2 / Lemma-T shape every smooth point with μ ≥ 2 has horizontal tangent (primal point R_m ∉ S): the forced multiplicity contributes zero excess at A-points; tangencies at simple roots and singular points are not excluded, only not forced.
  - SOLID (formal; algebra corrected in review): simple contact gives the weighted ceiling |A|/(C+1) (0.40p at the C = 4 centre vs 0.50p); A2* at d0 = 0 becomes 5p/9 + 2/9 − (5/9)t̄ + O(1/p), and (5p+2)/12 ≈ 0.417p if every 4-secant point were a tangency at an A-point. R1 is a genuine formal gap.
  - Prop LC: rank ≤ dim − 1 SOLID but trivial; "one linear condition per unit" HEURISTIC. HEURISTIC: weighted margin ≤ −0.27p² (p = 101; → −0.30p²) in general position.
  - DATA: random-H excess t̄ = 1.18–1.77 at primes 7, 13–37, 0.00 / 0.69 at Klein; baseline 0.96–2.0; never more than ≈ 0.33 above it, several sets well below (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22). Greedy t̄ ≤ 2.5 on full pencils, 4.45 mean (7.2 max) on q13_cap5 d0 classes, 5.2–6.3 on clean-only near-miss pencils; max per-line T_greedy/T_need = 0.82 (7), 0.5 (11), 0.57 (13), ≤ 0.40 (17, 19), 0.15 (37). Klein is Bezout-saturated. No characteristic effect.
  - Kill criterion (weighted within 1 of unweighted): literally NOT met (holds only at p = 11; random H up to 0.77 over 1, greedy up to ≈ 1.5 over 1). KILL in substance, a reviewer-accepted judgement: O(1) excess at or below chance against Θ(p) needed; the A2* threshold moves ≈ 0.8 directions.
  - Novelty: multiplicity counting for Rédei / dual-curve polynomials is classical; only this application to the A2*/Prop U count was not found in the repo / literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the weights are only as strong as a construction that forces tangency at points of A. The Lemma-T construction puts its multiplicities on R_m (Cor H). Large excess would be an unproved S*-type envelope-curve structure statement. Measured excess is O(1), at or below chance.
- **Untried variants:** weights from singular points forced by a construction (H singular at 3-secant points); several lines at once (tangency between the dual curves of different lines); incidences with off-S points (the second gap in Prop U); exact flex-excess census on the greedy curves; tangency-weighted counts on structured near-centre prime families (unions of cubic images, p ≥ 101).

### W42-cofactor-fibres — Cofactor alignment as fibres of a rational function (gap R2 of W40 Prop E); parameter count; Klein's alignment
- **Wave / dir:** wave 42, `2026-12-13_wave42_cofactor_fibres/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied, including the p-for-q fix in `s2_search.py`; scripts/ff.py, s1_newton_trivial.py, s2_search.py, s3_centre_counts.py, s4_verify.py; data/)
- **Direction:** NO (lower bound) via W37/W40 Theorem A2*; reduction / barrier refinement (the W40-defect-ilp untried variant)
- **Method & exact parameters:**
  - Proofs (labels prefixed to avoid collisions): W42-R (k-th-power fibres of Λ/((X^q−X)Φ) = Φ₀/Φ; power-sum form with d_m + k·u_m = D; sufficiency of any bidegree), W42-F (divisor type ⇒ dual curve of degree g), W42-K (Rédei quotient Φ₀ = Λ div (X^q−X) on every line over every F_q; classical), W42-B (A2* in terms of g, where ā > h), W42-G (g ≥ 0.682 f̄ at e ∈ {p+1, p+2}), Lemma T (triangularity), sharpened Prop E (min(d0, f) levels), W42-O (first moment, uniform-E model only).
  - Data: Klein stabiliser (order 168, orbits); Φ₀ check on all lines with e ≤ p−1 of 13 prime sets (535 lines, in 9 sets); exact alignment search with all cofactors of degree ≤ 1 on all lines of 13 prime sets (p = 7..19, C = 4, 5), ≤ 2 on the five p = 7 sets, 30 Klein lines and 20 arc28 lines, every admissible g with D ≤ 14, null model (2 redraws) and level-wise prediction; char-3 controls q = 9 (4 sets, all lines), q = 27 (8 lines); centre scan at p = 101, 1009, 10007. About 9 CPU-min; review about 15 CPU-min.
- **Outcome:** reviewed (review.md): GO as a barrier / refinement row of the W40 Lemma-T barrier, NO-GO as a route.
  - SOLID: W42-R, W42-F, W42-B: B(g) = (e−(k−1)g)(q+(k−1)g)/(σ̄+(k−1)g); Cor N (g ≤ 0 ⇒ B ≥ p; no bound at all if σ̄ + (k−1)g ≤ 0); W42-G (ū ≤ 0.318 f̄ ≤ 0.106p, g² > p v̄₃/4); Lemma T; sharpened Prop E. W42-K is classical (Rédei divisibility), not new.
  - W40's Ψ-side count (5p²/27 vs p²/18) overstates the codimension (true ≤ d0·|M'|); the fibre-side count with cofactors is underdetermined and is not a codimension.
  - W42-O / level-wise count: overdetermined at the centre in the uniform-E model only (Θ(p²) bulk, linear near the cube corner, Prop O exponent < 0 in 96–98% of cases); the model over-counts the entropy of split E_m, so nothing transfers to the split null model or to S.
  - Klein's full alignment (9/9, 8/8, 4/4; 8/8 on w = 4 lines with u ≤ 2) is exactly the g = 0 Rédei-quotient component, with B(0) = 22.0–25.67 ≥ 2p; at g ≥ 1 Klein is at the null level (consistent with W43-structured-alignment).
  - DATA: g = 0 max = #eligible in 257/257; g ≥ 1 max ≤ null max + 1 in 5143/5143 (equal or below in 5020). Char 3: 27/27 at q = 27; corrected B exceeded formally in 170/844 records, all at g ≥ 2 (a p-for-q bug first gave 582/844); the q = 9 g = 0 above-null maxima are W42-K, not a char-3 effect.
  - ROUTE TO PROOF: no.
- **Why it stopped:** with cofactors the alignment hypothesis is "k-th roots of the fibres of one rational function", and A2* sees only the fibre degree g. Useful g is ≥ 0.68 f̄ (nearly cofactor-free), the W40 dual-curve statement again. The only structured prime alignment (Klein) is the classical g = 0 component, which A2* cannot use. No forcing mechanism is known at p ∤ k.
- **Untried variants:**
  - Divisor type with g ≈ 0.2p on structured centre-size families (unions of cubic images at p ≥ 101).
  - A rigorous first moment in the split (intercept-redraw) null model, and one with the (k−1)u gain.
  - The cube corner (profiles near (2/3, 0, 0, 1/3)), where the margin is only linear: a combined Cor T* + small-D count.
  - Several lines at once; the p-adic lift of Φ₀ at e = p−1, p.

### W43-pencil-variance-ladder — Pencil-variance ladder (SAT + DRAT per pencil profile) at q = 7, 8, 11, controls q = 5, 9; is the q = 7 obstruction aggregated mod-3 counting?
- **Wave / dir:** wave 43, `2026-12-13_wave43_pencil_variance_ladder/` (memo.md, review.md; adversarially reviewed, required edits E1–E6 applied; scripts/plane.py, profiles.py, ladder_cnf.py, ladder_run.py, check.py, aggregate.py, aggregate2.py, agg_ladder.py, witness_var.py, analyze_set.py; out/)
- **Direction:** NO (lower bound), restricted shape; sequel to W38-pencil-uniform-c4 (executes its untried "pencil-variance ladder")
- **Method & exact parameters:**
  - Pencil profiles a at O (σ = [O ∈ S]) with V_O = Σ_{L∋O}(n_L − μ)², μ = (s + qσ)/(q+1), enumerated inside the moment window; V = 0 is U3 or U2 (O ∉ S, all loads 2).
  - Per-profile CNF: exact unary line counters, one-hot load indicators; PGL(2,q) on the pencil (3-transitive) plus kernel (x,y) ↦ (x, by+cx+d) symmetry breaking.
  - CaDiCaL 3.1 + drat-trim; independent model checker; pysat CaDiCaL fallback after one incomplete printed model.
  - Counting relaxation: class-level LP and per-pencil-line ILP (per-point identities, so per-point mod-3 congruences; per-pencil-line z-counts = W38 §2.4; class-level pair counts), exact integer rechecks.
  - q = 7 (V ≤ 2 complete), q = 8 (V ≤ 4, 20 s per profile; (1,7,1,0) 120 s), q = 9 (V ≤ 2), q = 11 (counting for V ≤ 3, one SAT probe). About 55 CPU-min; review about 30 CPU-min with an independent encoding and a different symmetry-breaking scheme.
- **Outcome:** reviewed (review.md): GO as data, NO-GO as a route.
  - SOLID: q = 7, V*(7) = 2. All 24 profiles with V < 2 impossible: 16 DRAT-verified UNSAT, 8 LP-infeasible (HiGHS); three of these (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) are LP-only, confirmed UNSAT by the reviewer's independent SAT encoding, no DRAT. V = 2 realised by 4 profiles: (1,6,1,0) s = 16, (4,4,0,0) s = 12, (0,1,6,1) s = 17, (0,4,4,0) s = 13; independently reproduced.
  - CORRECTED in review: "V*(8) ∈ (0, 4]" was unsupported (U2 at q = 8 UNKNOWN in the memo's scan). The reviewer finds U2 and all four V = 8/9 profiles UNSAT (solver only, no DRAT); with U3 (DRAT, W38), V*(8) ∈ [14/9, 4] at solver level. V = 4 realised by (2,5,2,0), s = 18.
  - Controls: V*(5) = 0 (review run) and V*(9) = 0 (U2 and U3 SAT). V* = 0, 2, ≥ 14/9, 0 at q = 5, 7, 8, 9: not monotone, no prime/composite pattern.
  - CORRECTED in review: "low-variance points are isolated" holds only for the window-centre witnesses (s = 16, 17); the s = 12 witness has 9 points with V = 2, the s = 13 witness 8 points with V = 31/8 (below the repo minimum 39/8).
  - SOLID as scoped (scope corrected in review): every LP-feasible profile is ILP-feasible (126/126 over q = 7, 8, 9, 11), including all 16 q = 7 profiles that need SAT. So the q = 7 obstruction is not explained by aggregated mod-3/pair counting (class-level pair counts only, not all pair counts). W38 §2.5's exact, incidence-level F₃ reformulation is untested. For U2 the same negative was already in W34-c1.
  - Repeats (review): U2 = W34-c1 shape B0 (UNSAT at p = 7, SAT at q = 5, 9 there); σ = 1 profiles (0,1,7,0), (0,0,7,1) at q = 7 = W38 U3m1. σ = 0, (0,7,1,0) and (0,6,2,0) UNSAT here partly decide W34-c1's untried "Ble2 at p = 7" (later fully decided by W43-p5-seed-lift).
  - Novelty: the ladder, V*(7) = 2 and the counting-model results were not found in the repo / literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the ladder breaks at V = 2 already at q = 7, at the window centre, and V*(5) = V*(9) = 0, so a "some point has low pencil variance" restriction cannot reach general (1..4)-sets; the UNSAT proofs are not aggregated counting proofs; q = 8 and q = 11 do not close in budget.
- **Untried variants:**
  - W38 §2.5's exact F₃ reformulation at the level of individual line incidences, plus two-point (pair-of-points) pencil profiles, on the q = 7 UNSAT profiles against q = 5, 9; Sherali–Adams level 2.
  - Fix V*(8) exactly with certificates (DRAT for U2 and the four V = 8/9 profiles; cube-and-conquer for the profiles in [14/9, 4), starting with (1,7,1,0)); q = 11 ((1,10,1,0) and the 28 LP-feasible profiles with V ≤ 3) and q = 13.
  - DRAT for the three HiGHS-only q = 7 exclusions (each about 0 s with `DRAT=1`).
  - A "min-max" ladder (minimum over points of the maximum variance).

### W43-structured-alignment — Symmetry-forced alignment for Theorem A2*: transport, invariant criterion, Theorem SA (forced ceiling (p−1)/2), structured families at p = 29..101
- **Wave / dir:** wave 43, `2026-12-13_wave43_structured_alignment/` (memo.md, review.md; adversarially reviewed, required edits 1–6 applied; scripts/pgp.py, groups_lsinv.py (copy of compute/lsinv/groups.py), s1_line_stabilisers.py, s2_forced_alignment.py, s2b_transport_check.py, s3_split_torus.py, s3b_dihedral_halftorus.py, s4_witness_alignment.py, s4b_cofactor.py, s5_examples_crosscheck.py, s6_char3.py; data/)
- **Direction:** NO (family-level, via W40 Theorem A2*); barrier / measurement (no novelty claimed; the statements were not found in the repo / literature read). Executes the W40-defect-ilp untried variant "group-invariant (1..4)-sets at p = 29..101 with alignment > 5p/9 + O(d0)".
- **Method & exact parameters:**
  - Lemma 0 (alignment = dual curve of degree d0 missing ℓ*, multiplicity 0 at ℓ*), Prop S1 (transport by Stab(S) ∩ Stab(ℓ); uniqueness for |M'| ≥ d0+1, so orbit alignment is all-or-nothing), Prop S2 (linear stabilisers: alignment ⟺ ∏(1 − v/κ_i) = Σ F_t(α0) v^t with invariant F_t), Theorem SA (elations excluded, J3 never aligns at d0 ≥ 1, p′ case via Dickson + torus monomial invariants).
  - s1: line-stabiliser orbits for the sweep/lsinv groups, kr, csd, cnd and the split torus, 17 primes 29..101. s2/s2b: whole-orbit alignment of random invariant sets and transported admissible data (d0 = 2..10); s2b skips singer:* and kr:r, r ∉ {2,3,4}.
  - s3: full split conic torus, exhaustive over R (|R| ≤ 4), plus a Weil bound. s3b: dihedral half torus csd((p−1)/2), exhaustive over ≤ 3-orbit unions (all p) and ≤ 4-orbit unions (p ≤ 47). s4/s4b: repo witnesses (p = 29..101), exact max_fit, u ≤ 1 cofactors. s6: q = 9, 27 char-3 control.
  - About 11 CPU-minutes; review about 6 CPU-minutes (independent diagonal-cyclic family scan p = 29..47 with direct interpolation, J3 invariant check).
- **Outcome:** reviewed (review.md): GO as a barrier, NO-GO as a route.
  - SOLID: Lemma 0, Props S1, S2. Theorem SA, after the review's proof fixes ((i) S ⊂ a for elations; (ii) transvection top-form argument replacing an unproved invariant claim; (v) |R̄| ≤ 2 in the i ≠ j case): symmetry *forces* alignment (for every admissible defect datum) on at most max((p−1)/2, 16) directions; equality for p ≥ 37 only for the split conic torus and its dihedral extensions. (p−1)/2 < |A|/4 (Prop U) < 5p/9 (A2*) at the C = 4 centre.
  - REFUTED as worded (review): "symmetry can make at most (p−1)/2 directions aligned". One coincidence at one direction aligns a whole orbit, up to p−1 directions (Prop S1(c)); seen in s2b (kr:4, Hesse) and, in the reviewer's diagonal-cyclic scan, only in degenerate sets with d0 ≥ p−2 (A2* vacuous); 0 A2* violations there.
  - CORRECTED in review: corollary table restricted to Blokhuis-feasible e: the largest biting d0 is 0 / 2 / 3 at p = 29 / 61 / 101 (ρ̄ = 0; 0 / 1 / 2 for ρ̄ = d0/2), not ≤ 1 / ≤ 4 (conservative error); ρ̄ = 0 values computed by the reviewer, not stored in data/. "d0 ≥ 0.30p" corrected to 0.29p (p = 37: 11/37). The numerical confirmation does not cover all s1 groups.
  - DATA: forced alignment exactly (p−1)/2 (kr:2, csd), (p−1)/3 (kr:3), (p−1)/4 (kr:4), ≤ 8 for the other groups checked. Full split torus: clean class only at p = 29, 31 (d0 = 16, 24, A2 not admissible), none at 37..101, none for p > 2700 (Weil). Dihedral half torus: clean (p−1)/2-orbits at p ≤ 47 with d0 ≥ 0.29p, best |M'|/A2* = 0.565, none with e < 0.75p at p ≥ 43. Witnesses: aligned 3–5 vs null 3–4 (C = 5), d_m ≥ 1.15p (C = 7). Char 3: 8 and 24 vs null 4, above (q−1)/2 (Prop C3, not symmetry).
  - ROUTE TO PROOF: no.
- **Why it stopped:** symmetry forces at most half a line, and the half-line families have d0 = Θ(p) on every clean orbit and no clean orbit where A2* bites; going further needs alignment on more than half a line without symmetry (W40 Prop E / S*), which nothing here forces.
- **Untried variants:**
  - D-family and split-torus window centre (4-orbit unions) for 53 ≤ p ≤ 101; the gap 103 ≤ p ≤ 2700 for the full torus.
  - s2b on singer:* and kr:r for r ∉ {2,3,4}; store the ρ̄ = 0 corollary table.
  - Theorem SA over F_{3^r} (semilinear groups, modular invariants) to quantify the char-3 crossing.
  - "Partial symmetry" (half a line by symmetry plus the other half by a second structure, e.g. two tori sharing ℓ); cofactors u ≥ 2; Klein at p ≡ 2, 4 mod 7.

### W43-p5-seed-lift — Algebraic description of the q = 5 tangent-free B0 seed; exhaustive B0/Ble2 at q = 5, 7; lifts to p = 11..101
- **Wave / dir:** wave 43, `2026-12-13_wave43_p5_seed_lift/` (memo.md, review.md; adversarially reviewed, required edits E1–E4 and nits N1–N3 applied; scripts/enum.c, classify.py, stabR_merge.py, witness5.py, torus.py, verify_torus.py, famscan.c, famdrive.py, xcheck_sat.py, gf.py, common.py; data/)
- **Direction:** NO-branch calibration (tangent-free shape, W34-c1) and YES-side lifts. Executes the W34-c1 untried variants "Ble2 at p = 7" and "algebraic description of the q = 5 witness".
- **Method & exact parameters:**
  - Exhaustive column backtracking (`enum.c`) for B0/Ble2 at q = 5, 7 (C = 4); q = 9 B0 partial (one of 8 column-1 cubes, 10 min).
  - G-orbit classification (AGL(1,q) × shear × Frobenius, orbits of flagged pairs (S, ℓ∞)); merging under Stab(R); Stab_PGL(3,5) of the witness; (σ, δ) column invariants.
  - Character two-graph families {h, h+u}, {h±u}, u = a + b·w (w ∈ {1, χ, ω₃, ω₄, ω₆}), h monomial / Dickson D₅ / x^{(p±1)/2+j} / random; exact minimal B0 cap at all primes 11..101 (exhaustive in (a, b, c₀) for p ≤ 31).
  - μ_r-invariant SAT (M_{β,e}: (ξ, Y) ↦ (βξ, eY), r | p+1) for the exact ε = 0 shape, p = 11..29, C = 4..6.
  - About 50 CPU-min; review about 25 CPU-min (own brute force, own torus code, own Ble2 encoding with DRAT).
- **Outcome:** reviewed (review.md): NO-GO as a route, GO for archiving.
  - SOLID: q = 5 B0 has 10 G-orbits (k = 1..4: 2, 2, 4, 2) and Ble2 50; the ε = 0 tangent-free (1..4)-sets of PG(2,5) form one Stab(R)-class, with full stabiliser Z₃ = μ₃ of the non-split torus at R and R the unique tangent-free point. deg σ = 4 = q − 1 (generic) in every representative (corrected in review from "no low-degree description"); the only structure found is the μ₃ torus symmetry.
  - SOLID: p = 7 B0 UNSAT reproduced. p = 7 Ble2 UNSAT: the lead's two runs (enumeration; fresh CaDiCaL 1.5.3 encoding, 59 s) are uncertified; DRAT-certified in review (independent sequential-counter encoding with |S| ≤ 2q + 4, CaDiCaL 3.1.0 UNSAT in 262 s, drat-trim VERIFIED on a 274 MB proof; CNF sha256 prefix 4770746efea4daef; proof not stored, regenerable in about 10 min). Closes the W34-c1 "unknown".
  - DATA: character two-graph families have min cap 5, 5, 8, 7, 13, 16, 16, … ≈ p/2 at p = 11, 13, 17, 19, 23, 29, 31, …, 101 (independently reproduced), driven by the ℓ∞ forced-slope constraint (random-h control ≈ p); KILL triggered. p = 13 cap 5 by {x⁴, x⁴ + a + bω₃} is a degenerate few-horizontal-lines configuration.
  - REPEAT (review): the μ_r torus lift is the mixed-torus spiral-similarity group ξ ↦ (β/e)ξ of W15-sq-lemmaP-thmT (Theorem T) / W26-alg-mixedtorus (which already has small-d cap-6 sets at p = 41, 53); only the ε = 0 constraint is new. Its SAT sets (cap 5 at p = 11, cap 6 at p = 17, 19; unique valid e, explained by Theorem T plus the homology argument) give no new upper bound: c(PG(2,11)) = 4 and c ≤ 5 at p = 17, 19 are known. UNSAT at (11,3,4), (11,4,6), (13,7,5) (uncertified); timeouts at p = 23, 29.
  - q = 9 (partial): 7 orbits, char-3 additive (σ linear or x³ + linear), restating the W34-c1 family {x³, −x³ + dx + e}.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the seed's only structure is a μ_r subgroup of the mixed torus, which lifts only as a known small-group invariant search; definable two-graph lifts die (AGY); sizes sit at |S| = 2p + 2 (lower window edge); nothing uses primality.
- **Untried variants:**
  - Complete B0 at q = 9 (all 8 column-1 cubes) and Ble2 at q = 9; B0/Ble2 at p = 11 with DRAT; classify the char-3 additive structure of all q = 9 models.
  - Archive the Ble2 p = 7 DRAT proof (or a compact LRAT) and certify the torus UNSATs (11,3,4), (11,4,6), (13,7,5).
  - μ₃-torus SAT at p = 23, 29, 41 with long cubes; torus groups combined with the split torus at R (r | p − 1); the exact shape at C = 5 for p = 13 without symmetry.

### W43-cp-certified-mining — Certified CP refutations (RoundingSat + VeriPB), mining of derived cuts, exact Chvátal-closure non-emptiness (protection lemma)
- **Wave / dir:** wave 43, `2026-12-13_wave43_cp_certified_mining/` (memo.md, review.md; adversarially reviewed, required edits R1–R5 applied; scripts/plane.py, mkinst.py, wrap_proof.py, run_one.sh, mine.py, lpcheck.py, exact_rank.py; out/)
- **Direction:** NO (proof-system shape) plus data. Executes the W39-cuttingplanes untried variants "certified refutation + mining" and "exact rank-1 separation".
- **Method & exact parameters:**
  - RoundingSat 2 (d4edbf7, unchanged); the empty W39 proof logs came from the OPB header (the logger needs `#equal= intsize=`). VeriPB 3.0.2 (618134f) built from source.
  - Base formula = line rows plus symmetry-breaking units (none / x₀ / triangle / frame; Lemma 1: a (1..C)-set contains a triangle, and a frame if |S| > 3C−3). The aggregated moment rows are re-derived inside the proof.
  - C = 3 at q = 5, 7, 8, 9 (q = 11 UNKNOWN at 300 s).
  - Core extraction (DAG ancestry) and exact re-evaluation; divisor/saturation/depth statistics; LP implication on 400 sampled core constraints per proof.
  - Protection lemma for Chvátal closures, exact-rational code checks on PG(2,q), q = 5, 7, 9, 13, 27.
  - About 28 CPU-minutes; review about 6 CPU-minutes (regenerated proofs, independent base-formula parser, DAG and rank code).
- **Outcome:** reviewed (review.md): GO as a solid data/negative memo, NO-GO as a route.
  - SOLID: VERIFIED UNSATISFIABLE for (1..3)-sets at q = 5 (unconditional sb = 0; frame 163 conflicts), q = 7 (frame 5,366; x₀ 970,144), q = 8 (frame 44,724), q = 9 (frame 447,861); reproduced in review with matching conflict counts and proof hashes. q = 11 UNKNOWN after > 2.77·10⁶ conflicts. Control q = 4 SAT.
  - SOLID: the moment rows k ≥ q+1, k ≤ Cq and the stars never occur in a core (direct ancestry check; reviewer re-verified with every preamble row replaced by `p 1` at q = 5 sb0, 7 sb4, 8 sb4). The memo's original support-based argument was a non sequitur (corrected in review).
  - SOLID (counts) / HEURISTIC (interpretation): divisions by 3 are 14–20% of effective divisions (2 of 5 at q = 5 frame), generic "divide by the propagating coefficient" steps on local constraints; divisions by q, q+1 not over-represented; no evidence of q mod 3 dependence, but 3 data points confounded with proof size (heuristic, weak). About 40–50% of sampled core constraints not LP-implied; depths 81–4,603.
  - SOLID as P^(K) ≠ ∅ (scope corrected in review): Theorem 3, (1/r)·1 ∈ P^(K) whenever q+1+K(r−1) ≤ Cr and q+1−K(r−1) ≥ r, in every plane of order q. A rank bound only when P_I = ∅: CG rank ≥ 2 for C = 3 at every q ≥ 5 (upgrades W39's numerical q = 5, 7 claim); for C ≥ 4, rank ≥ ⌈C/2⌉ for large q only if P_I = ∅ (open; vacuous at C = 4, q = 9, 11).
  - REFUTED in review: "the C = 4 first-closure survivors contain the second-moment interval". Survivors k ≈ [2q−2, 3q+3] cover the centre 2q+5/2 and the upper part, only 36–65% of the interval for q = 5..1009.
  - Novelty: protection technique standard (Chvátal–Cook–Hartmann 1989, Eisenbrand–Schulz 2003, Pokutta–Stauffer); the application and the certified data were not found in the repo / literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the certified refutations are local case analyses plus generic roundings with no q-arithmetic to mine; C = 3 is already moment-refuted; C = 4 at q ≥ 13 is out of reach (C = 3, q = 11 already times out); the closure bounds are independent of q and give a rank bound only under the open infeasibility hypothesis.
- **Untried variants:**
  - VeriPB-certified C = 4 at q = 13 with frame units (stronger solver, or cube-and-conquer over frame-line load classes).
  - Produce VeriPB certificates for the q = 7 pencil instances U2/U3 (W34-c1 B0, W38, W43-pencil-variance-ladder) and extract minimal unsat cores over line constraints.
  - Exact CG rank at q = 5, C = 3: is (1/3)·1 ∈ P^(2)? Sharper protection lemma covering the lower end of the C = 4 moment interval.
  - Mining proofs on the k-type extended formulation (W39 variant), where a global row is available from the start.

### W44-dual-gowers-nonclassical — Higher-order Fourier on the dense dual load: classical/bracket inverse theorems at p versus non-classical F₃-phases at 3^r
- **Wave / dir:** wave 44, `2026-12-13_wave44_dual_gowers_nonclassical/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/gf.py, dualgowers.py, run_all.py, symfit.py, check_rows.py, n3_strata.py, n3_r7.py; data/)
- **Direction:** NO (attempted); carries out the W35-pfr-km untried variant "U³ of h".
- **Method & exact parameters:**
  - Dual load h(m, b) on G = F_q² ≅ F_p^{2r}, f = h − E h; normalised N_d = |G|‖f‖_{U^d}^{2^d}/v^{2^{d−1}}, ρ_d = (N_d/|G|)^{2^{−d}}.
  - Exact N₃ on 17 prime sets (p = 11..59; caps 4, 5, 7) and at q = 9, 27; stratified/sampled N₃ at q = 243, 2187; sampled N₄; random comparisons (3–4 sets). Review: independent code, N₃ from the definition (no FFT), exact N₄ at q = 27 and p = 11.
  - Symmetry counts ν_c, ν_t and correlations c_t, τ_t via FFT; random sets closed under one involution (p = 31, 43, four involutions).
  - Row-hyperplane controls g_e = [Tr(m^e b) = 0] at q = 27, 243.
  - About 15 CPU-min (review about 6 CPU-min), 1 core, nice 19.
- **Outcome:** reviewed (review.md): negative verdict confirmed, headline narrowed to d = 3.
  - SOLID: Prop 1, shear dictionary: dual translations = elations with centre V∞; among collineations fixing V∞ and ℓ∞, only the involutory homologies with centre V∞ induce z ↦ t − z on the dual group (an exact dual symmetry need not come from a collineation).
  - SOLID: Prop 2, reflection identity ‖f‖_{U³}⁸ = E_t‖f(·)f(t − ·)‖_{U²}⁴ (|G| odd), so N₃ ≥ Σc_t⁴ and N₃ ≥ Στ_t⁴.
  - DATA + heuristic: N₃ ≈ 3 + Σc_t⁴ + 3Στ_t⁴ within ±0.2 on 13 of 15 table sets (q9 Baer +15.8 and unital +5.07 explained separately). The O(1) excess ≈ +1 is, in every observed case, one involutory homology with centre V∞: chart-dependent, shared by primes and 3^r. Non-symmetric prime sets: N₃ − 3 ∈ [−0.06, +0.16].
  - SOLID (partly a repeat): Prop 4, two-graph rows h = 1 + 3[Tr(m^{(q−7)/4} b) = 0] (β_m ∝ m^{3(q−3)/4}), F₃-degree r (cyclotomic weight wt₃((q−3)/4) = r − 1). The index-3 row structure is W32-vosper-critical Prop K (also W30-sumproduct); only the explicit β formula is added. At q = 27 the two-graph is the cubic control g₂ up to a linear change of variables.
  - SOLID: Prop 5, classical control N_d(g_e) ≥ (1 − O(1/q))|G|2^{−2^{d−1}} if wt₃(e) ≤ d − 2; hence ρ_{r+1} ≥ (1 − O(1/q))/√2 for the two-graph: the 3^r family is U^{r+1}-structured.
  - DATA: two-graph N₃ = 4.08, 5.99, 5.54 at q = 27, 243, 2187, so ρ₃ = 0.52, 0.32, 0.18: T1 with d = 3 fails on the 3^r YES family (numerical, 3 points). Fixed d ≥ 4 is UNTESTED, not refuted.
  - CORRECTED in review: "N_d ≈ d" is false at d = 4; exact N₄ is heavy-tailed across sets (q = 27: two-graph 8.47, random 7.33, 4.88, 5.16; p = 11: cap4 5.57, random 5.4–20.2).
  - Heuristic: T2's Weil step is fine for classical phases; for nilsequences the degeneracy sets are O_M(1) bounded-degree curves, and S may meet them in Θ(p) points; AGY excludes only containment.
  - Novelty: Gowers norms of the dual load not found in the repo / literature read. Related: W34-c5_intergraph_perspectivity (perspectivity detector at (0:1:0)); W35-linearforms U³ z ≈ +29 for 1_S at p = 41 (whether the K5 homology explains it is unchecked).
  - ROUTE TO PROOF: no.
- **Why it stopped:** T2's step "degenerate pencils ⇒ S on a curve ⇒ AGY" does not go through (AGY excludes containment, not Θ(p) incidences: the known missing "bounded loads ⇒ structure" step, Barrier F-energy / LF). T1 fails at d = 3 on the 3^r family, and its only O(1) signal is a chart-dependent homology count.
- **Untried variants:**
  - Exact U⁴ / U⁵ of the dual load on the 3^r family (q = 243, 2187, FFT-exact) and on prime witnesses vs random sets, reported as z-scores: does ρ₄ also decay (would refute fixed-d T1)?
  - Incidence test for the T2 gap: maximum number of points of prime witnesses on a conic / cubic / quartic vs random sets and vs the 3^r two-graph (cuspidal cubic holds Θ(q)).
  - Prove N₃ = O(1) for the two-graph family (count signed facet relations for β ∝ m^{3(q−3)/4}; needs the F₃-linear structure of x³ − mx).
  - Relative / sparse inverse theorems with the incidence majorant (W35-pfr-km variant) at the 1/|G| scale; a chart-averaged N₃ as a symmetry-free invariant.

### W44-sg-core-bounded-kelly — Sylvester–Gallai core: force a large SG-free piece (A), exclude it at prime order (B, bounded-rich Kelly over F_p)
- **Wave / dir:** wave 44, `2026-12-13_wave44_sg_core_bounded_kelly/` (memo.md, review.md; adversarially reviewed, required edits 1–9 applied; scripts/pg2.py, sgcore.py, core2.py, maxsg.py, linearized.py, constructions.py, run_*.py; out/)
- **Direction:** NO (two-step route) plus side conjecture.
- **Method & exact parameters:**
  - SGcore(S) = max SG-free T ⊆ S, CP-SAT (ortools 9.15, 1 worker; indicator model, plus a clause model with decision |T| ≥ k). Run on: q = 9 Baer and unital, the q = 27 two-graph, the p = 11..19 cap-4/5 results, 63 W16 cap-5 witnesses p = 19..43 (at p = 19 only the first 20 of 78 files alphabetically; the review ran all 78 and the 2 p = 11 files; p = 13, 17 W16 sets not run), the p = 41 K5, p = 47 cap-6, K7 (p = 59..139) and kr:3 K8 (p = 151..193) witnesses.
  - Max non-collinear C-rich SG-free sets in the whole plane, 5-point normal form (q ≤ 13).
  - (1..4)-sets of PG(2,9) found with random objectives (13 sets, sizes 18–28).
  - Theory: linearised families G_p, Φ; cubic subgroups/cosets SG-free iff 3T = 0; Lefschetz/Chebotarev transfer; Hirzebruch filter.
  - About 40 CPU-min (review about 20 CPU-min, independent code), 1 core, nice 19.
- **Outcome:** reviewed (review.md): "no" verdict holds; one stated consequence was false, several claims overstated, much of the claimed novelty is prior art or repo history.
  - DATA: best cores found are one line or (by line spectrum, heuristic) Hesse 9, Fermat 12/18, Klein 21 (whole p = 11 witness; p = 37, 43, 71; p = 113 ≥ 21, the claimed proof was not logged), Wiman 45 (whole p = 19 s45_1 witness). Certified exact for only 6 of 20 large sets; the rest are lower bounds (p = 113: a 12 s run gave 12, truth ≥ 21).
  - (A) is unsupported: no mechanism; at primes it is implied vacuously by #1159-NO, so prime data cannot test it; q = 9 sets of size 22 with core 4 are not evidence against an asymptotic εq statement.
  - CORRECTED: the linearised families (x, x^p) and Φ refute only the extension of (B) to F_{p^r} when char ≤ C; over prime fields (B) is unaffected. (B′) (char 0 or char > C) is a separate, stronger conjecture. The families are KNOWN (Roulleau arXiv:2412.19334 Thm 1, cuspidal cubic in char 3 and char 2; KSzT arXiv:2401.14766); only the odd-p, (p+1)-rich Φ was not found in the literature read.
  - SOLID, REPEAT: (B) ⇒ M_C(ℂ) < ∞, open; for C = 3 this is Urzúa's Question 3 = W4-fp-greentao Prop A; Lefschetz transfer as in W28-p3-char0.
  - SOLID: Prop 3 restricted to subgroups and cosets of cubic groups (≤ 9 points off char 3).
  - DATA: non-liftable maxima at small p (p = 5, C = 4: 16; p = 7, C = 4: 22; both fail Hirzebruch). C = 3: p = 5 none, p = 7 gives 9, p = 11 gives ≥ 19 (non-Hesse, {3:57}, KSzT 2024, found in review; passes Hirzebruch, so the filter is one-sided; Hirzebruch census already in W20-bmy-liftA).
  - ROUTE TO PROOF: no.
- **Why it stopped:** (A) has no mechanism and cannot be tested at primes; (B) contains the open Urzúa Q3 / complex bounded-rich SG finiteness problem and already has a non-Hesse sporadic at p = 11.
- **Untried variants:**
  - Exact closure-DFS for C = 3 (STS embeddings) at p ≤ 31, to map the sporadics beyond the 19-point F_11 set.
  - Certified upper bounds for the 15 uncertified cores; the p = 13, 17 W16 witnesses.
  - Characteristic-sensitive replacement: p-rank of the incidence matrix mod p of the 3-rich lines (check W26-coding-R1 / W12-flat first).
  - (1..4)-sets of PG(2,27) with small cores; (B′) at q = p², p > C.

### W44-wigner-mub-tensor-magic — Discrete phase space: S as a Wigner-positive operator with flat marginals in all q+1 MUBs; magic (trace norm) and the prime dimension
- **Wave / dir:** wave 44, `2026-12-13_wave44_wigner_mub_tensor_magic/` (memo.md, review.md; adversarially reviewed, required edits R1–R6 applied; scripts/gfq.py, wlib.py, t1_identities.py, t2_tracenorm.py, t3_subgroups.py, t4_semicircle.py; review_scripts/; data/)
- **Direction:** NO (attempted).
- **Method & exact parameters:**
  - ρ_S = (1/s)Σ_{u∈S_aff} A_u with the Wootters / Gibbons–Hoffman–Wootters phase-point operators on C^q.
  - Exact eigenvalues at q = 9, 27 (Baer, unital, two-graph), 81, 243, 729, 2187 (Γ_r, two-graph), and for 13 prime witnesses p = 11..139 (C = 4, 5, 7), each against 1–5 random sets of the same size.
  - Hölder/energy bounds; semicircle moments M_1..M_4; Theorem S checked on random F_3-subspaces at q = 27, 81 (review: 18 more at q = 5, 9, 27).
  - About 12 CPU-min (review about 3 CPU-min, independent code), 1 core, nice 19.
- **Outcome:** reviewed (review.md): all mathematics confirmed; one labelling error corrected.
  - SOLID: dictionary I1–I6 (errors ≤ 2e−14): Wigner function = 1_S/s; MUB marginals = affine loads/s; Tr ρ² = q/s; entries = fibre Fourier coefficients (projection–slice of W38-joint-uncertainty / W12-radon); Tr ρ⁴ = phased additive energy.
  - SOLID, folklore in substance: Theorem S, ‖ρ_G‖₁ = q/√(|G||rad G|) for subgroups (subsystem/gauge-group stabiliser algebra). Cor S_p (only {p, 1} at primes) = W30 Thm F(i) / W35-pfr-km.
  - SOLID, REFUTES the field-agnostic (A): Theorem T, two-graph (1..4)-sets at q = 3^r (elementary (1..4) proof for every odd r added in review) have ‖ρ‖₁ ≥ q/(2q·3^{−(r−1)/2} + 1) → ∞; measured 2.79, 8.35, 24.75 at q = 27, 243, 2187 (≈ 0.53√q).
  - CORRECTED: (A_p), bounded trace norm at primes, is equivalent to NO_C given Corollary W (restatement, not refutable by data).
  - SOLID modulo W30 Cor F′: Corollary W, no PSD ρ_S for p ≥ p₀(C); proved growth only √κ_C(p) (polylogarithmic), against the observed Θ(√p).
  - DATA: the 13 prime witnesses are at the random semicircle level (‖ρ‖₁ ≈ 0.849 q/√s within about 1–3%, |z| ≤ 2.7). Load-only / monomial tests detect ≤ C(1 + o(1)).
  - Novelty: the phase-space encoding and Theorem T not found in the repo / literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the field-agnostic half is false (Theorem T); the prime half is equivalent to NO given Corollary W, whose only prime-sensitive input (trivial subgroup lattice) is Barrier F-energy; flat MUB marginals restate the max-load condition.
- **Untried variants:**
  - Stabiliser-Rényi magic M_α (α = 2, 4): prove or refute that it is a function of the phased energy (I6), which would place it in Barrier F-energy.
  - Other monotones (stabiliser rank, robustness, mana of the Clifford-twirled ρ_S); edge eigenvalue λ_max vs the semicircle edge 2/√s.
  - Wigner-type lenses on non-Desarguesian planes (no phase space: no lens).

### W45-f3-incidence-test — Incidence-level F_3 model, integer load windows and two-point counting model on the q = 7 pencil profiles (U2, U3, all V < 2)
- **Wave / dir:** wave 45, `2026-12-13_wave45_f3_incidence_test/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/plane.py, profiles.py, relax_cnf.py, run_relax.py, twopoint.py, run_twopoint.py, f3_dual.py, regen.sh; out/)
- **Direction:** NO (lower bound), proof-shape test; sequel to W38-pencil-uniform-c4 §2.5 and W43-pencil-variance-ladder (executes its untried "exact F₃ at incidence level, plus two-point pencil profiles").
- **Method & exact parameters:**
  - Literal F_3 dual model (W38 §2.5 generalised to any profile; CP-SAT, one worker) in modes F3 (mod-3 only), block (N ≥ 1) and exact.
  - Integer load-window relaxations R[lo,hi] with the exact pencil at O: [1,∞), [0,4], [1,5], [1,6]; CaDiCaL 3.1 + drat-trim (proofs outside the repo, sha256 prefixes in the logs); SAT models re-solved with pysat CaDiCaL 1.9.5 and re-checked.
  - Two-point model: exact q × q grid of the pencils at O and O′, exact per-point identities at every grid point and on OO′, row/column-resolved far-line counts, S-pair second moments; every admissible O′-type, each tested separately; CP-SAT with exact re-verification.
  - q = 7: all 24 profiles with V < 2; controls q = 5, 9 (V = 0). About 25 CPU-min; review about 6 CPU-min with independent code (own planes, sequential-counter window solver without symmetry breaking, F_3 rank routine).
- **Outcome:** reviewed (review.md): KILL for both models confirmed; wording and scope corrected.
  - SOLID, known in substance (W38 §2.5 remark, W28-p1, W34-c1): Prop 2.1, every set with the prescribed pencil satisfies the incidence-level F_3 system, so the F_3 model is feasible for every profile at every q (confirmed on all 24). For 3 ∤ q the congruence part is forced, equivalently the F_3-rank of (points ≠ O) × (lines ∌ O) is q² (25, 49, 121 at q = 5, 7, 11); at q = 9 the rank is 36 and the dual form degenerates. CORRECTED: only the mod-3 statements of W38 §2.4 follow, not its integer/moment consequences (|𝒟| = 2q, Σδ = 2q, Σ(δ−2)² = 2q² − 4q); "every point lies on a line with n ≢ 1 mod 3" is profile-dependent.
  - SOLID DATA: the 16 central q = 7 profiles, U2 and U3 included, become SAT under [0,4] and under [1,5] (also [1,6], [1,∞)); reviewer reproduced 32/32 independently. So any refutation must use both n_L ≥ 1 and n_L ≤ 4 off the pencil; residues mod 3 add nothing. Edge profiles: [1,5], [1,6] UNSAT (DRAT) for the 5 bottom ones; [0,4] UNSAT (DRAT) for 0;(0,1,7,0);23, 2 UNKNOWN at 60 s.
  - Two-point aggregated model (each O′ separately, no cross-O′ consistency): feasible on all 64 central q = 7 instances, infeasible exactly on W43's 8 LP-edge profiles (uncertified but redundant with W43). Controls q = 5, 9 feasible.
  - Exact F_3 dual: UNKNOWN at 300 s at q = 7 (primal CDCL 2–3 s; heuristic "worse encoding").
  - Novelty: only the window and two-point data were not found in the repo / literature read; Prop 2.1 is folklore-level. Nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:** the F_3 layer is implied by the pencil, per incidence; the q = 7 obstruction lives only in the exact two-sided integer range; this two-point relaxation coincides with the one-point LP on these profiles.
- **Untried variants:**
  - Joint multi-centre model: three non-collinear centres with central q = 7 profiles imposed simultaneously and consistently (exact incidence on the triangle grid); Sherali–Adams level 2 on the primal.
  - DRAT/LRAT for the 2 UNKNOWN edge cases under R[0,4], and proof-logged [1,5] single-line relaxations.
  - The window test at q = 8 (U3 DRAT-UNSAT there) and q = 11.

### W45-q7-core-extraction — VeriPB/LRAT/DRAT certificates and minimal unsat cores for the q = 7 pencil instances U2, U3, B0
- **Wave / dir:** wave 45, `2026-12-13_wave45_q7_core_extraction/` (memo.md, review.md; adversarially reviewed, required edits R1–R6 applied; scripts/plane.py, inst.py, mus.py, run_mus.py, families.py, relax5.py, certify.py, control.py, nec_sample.py, tools.py, regen.sh; out/)
- **Direction:** NO (lower bound), restricted shapes. Sequel to W34-c1, W38-pencil-uniform-c4, W43-pencil-variance-ladder and W43-cp-certified-mining (whose untried variant this is).
- **Method & exact parameters:**
  - Pseudo-Boolean formula: one 0/1 variable per point, rows LB/UB per line and EL/EU per pencil line, O unit, symmetry units (0,0), (0,1), (1,0) ∈ S (scheme A); binomial CNF, group selectors.
  - Certificates: RoundingSat + VeriPB 3.0.2, CaDiCaL 3.1 LRAT + lrat-check, DRAT + drat-trim; proofs (10–43 MB) kept outside the repo, sha256 prefixes only.
  - Group MUS by deletion (pysat CaDiCaL, 3–4 seeds), necessary-row test over all 118 groups, relaxation families, "≤ 5" relaxation of one line (6 lines × {U2, U3}).
  - q = 8 U3 sampled criticality (10 rows). Controls U3 at q = 5, 9 and U2, B0 at q = 9 SAT.
  - About 40 CPU-min; review about 12 CPU-min with an independent sequential-counter encoding.
- **Outcome:** reviewed (review.md): GO for the certificates and data, two headline claims corrected.
  - SOLID: U3, U2, B0 at q = 7 UNSAT with VeriPB, LRAT and DRAT certificates (≈ 1.9·10⁵ RoundingSat conflicts), full and MUS; reviewer re-ran VeriPB and lrat-check on samples.
  - SOLID, a symmetry consequence: every off-pencil row is necessary (79 non-trivial under the units; unnormalised all 98 = 49 LB + 49 UB, since (x,y) ↦ (x, by+cx+d) is transitive on the 49 off-pencil lines; cf. arXiv:2412.13606 on symmetric MUS extraction).
  - CORRECTED (refuted in review): "8 EU + 3 EL suffice" / "3 pencil lower bounds suffice" is a normalisation artefact (the units absorb EL(x=0)). Unnormalised: all 56 three-subsets of pencil lower bounds SAT, 42/70 four-subsets UNSAT, so ≥ 4 are needed. MUS sizes 94, 94, 96 are of the normalised formula. B0's normalised MUS uses no ℓ∞ row.
  - "No single pencil row necessary": true, but for EL(x=0), EL(x=1) and O (U2) only after the reviewer's relocated-unit check.
  - NUMERICAL: one line relaxed to ≤ 5 stays UNSAT (12 cases here; all 49 lines × {U2, U3} in review; no proof log). Near-witnesses found have load 6–8 on the dropped line. q = 8: 10/10 sampled rows critical.
  - No proper sub-configuration core (sub-plane, conic, triangle); this does not exclude a global counting or polynomial proof. No primality signature (heuristic). ROUTE TO PROOF: no.
- **Why it stopped:** every axiom-level refutation must use all off-pencil rows, forced by symmetry once one row is critical; there is nothing smaller to lift to q = 13 (already excluded by c(PG(2,13)) = 5); the NO verdict rests on W43 (pair counting fails) plus the absence of a sub-configuration core. Pencil-restricted analogue of W19 Theorem G.
- **Untried variants:**
  - Full necessary set at q = 8 (two solves suffice by the orbit argument) and for B0.
  - The smallest k such that "one line ≤ k, all others ≤ 4" is SAT, as a function of q (q = 7: k = 6), with proof logging.
  - Exact unnormalised pencil cores (which 4-subsets of pencil lower bounds are UNSAT, and why 42 of 70).
  - Cores relative to cubes (fixing the pair on x = 2).

### W45-vstar-arithmetic — Certified V*(q) (LRAT cube-and-conquer, Frobenius reduction) at q = 7, 8; q = 11 probe; does V* > 0 track q mod 3 / primality?
- **Wave / dir:** wave 45, `2026-12-13_wave45_vstar_arithmetic/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied, R4 by weakening the reproducibility claim; scripts/enc2.py, cnc.py, solve_one.py, pairing.py, u2_poly.py, run_all.sh, plus plane.py, profiles.py, ladder_cnf.py, check.py from W43; out/)
- **Direction:** NO (lower bound), restricted shape; sequel to W43-pencil-variance-ladder (executes its untried "fix V*(8) with certificates; q = 11, 13; DRAT for the HiGHS-only q = 7 exclusions").
- **Method & exact parameters:**
  - Lemma P: S ↦ S ∪ {O} pairs (σ = 0, (a1,a2,a3,0), s) with (σ = 1, (0,a1,a2,a3), s+1), V preserved; so U2 ≡ U3, and partners outside the moment window exclude profiles.
  - Direct-subset CNF (5-subset clauses, one-hot pencil loads, totalizers), W43 symmetry breaking, cubes = load placements on x = c (c ≠ 0, 1) × optional points of S on x = 0, Frobenius orbit reduction (Lemma F).
  - CaDiCaL 3.1 `--lrat`, lrat-check per cube; proofs (up to 335 MB) kept outside the repo, sha256 recorded; kissat 4.0.4 SAT probes.
  - About 47 CPU-min; review about 15 CPU-min with an independent encoding (different GF(8) modulus, symmetry scheme B) and an exhaustive Lemma-P test over all 4330 (1..4)-sets of PG(2,3).
- **Outcome:** reviewed (review.md): GO as certified data, NO-GO as a route.
  - SOLID: Lemma P (elementary; analogue of W42-szonyi-weiner-defect deepen Lemma 3.1); Lemma F.
  - SOLID: V*(7) = 2 fully certified. CORRECTED bookkeeping: 21 W43 DRAT profiles + 3 new LRAT (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) = 24; window exclusions via Lemma P are a redundant second proof.
  - SOLID: V*(8) ≥ 2 (U2 via W38 U3 + Lemma P; both V = 8/9 and both V = 14/9 classes LRAT; two 14/9 profiles by window). V = 2: (1,7,1,0), (3,6,0,0), (6,3,0,0) classes LRAT-UNSAT; (0,3,6,0) HiGHS-only; (0,6,3,0) ↔ (0,0,6,3) (s = 21/22) OPEN (review: UNKNOWN at 240 s / 200 s). So V*(8) ∈ {2, 20/9, 26/9, 32/9, 4}, = 2 iff (0,6,3,0) is realisable (granting HiGHS for (0,3,6,0)); levels 20/9..32/9 come from 7 LP-feasible classes.
  - q = 11: (1,10,1,0) unknown at 120 s; 14 Lemma-P classes undecided. Polynomial pair family (deg ≤ 3) gives no U2 at q = 5, 7, 8, 11, 16 (24 at q = 9); it misses the known q = 5 sets, so it is narrow. q = 13: vacuous (c = 5; V* = ∞ by convention).
  - CORRECTED (heuristic): V* = 0 at q = 3, 4, 5, 9; 2 at 7; ≥ 2 at 8. Only "V* > 0 ⇔ q ≢ 0 mod 3" and "V* > 0 ⇔ q prime" are refuted; otherwise no correlation visible in 7 data points; "char 3 ⇒ V* = 0" open. Nothing uses primality. ROUTE TO PROOF: no.
  - Reproducibility: reviewer reproduced CNF, proof and aggregate hashes bit-for-bit on (3,6,0,0) cubes 0–1 and (6,3,0,0); the recorded (0,8,1,0) run had no `frob`, so run_all.sh gives different cube-CNF hashes (noted).
- **Why it stopped:** the threshold is a finite-q property of a restricted shape already broken at bounded V; centre-of-window classes at q = 8 cost minutes per cube and q = 11 is out of budget; no arithmetic signal.
- **Untried variants:**
  - Decide (0,6,3,0) ↔ (0,0,6,3) at q = 8 by finer cubes (loads on x = c × S-points on x = 0 and one more vertical, Frobenius reduction, LRAT per cube) → V*(8) exactly; LRAT for (0,3,6,0).
  - Finish q = 8 levels 20/9..32/9 (7 LP-feasible classes) for the full q = 8 ladder.
  - Test "char 3 ⇒ V* = 0" at q = 27 (F_3-linear additive ansatz, elation-invariant orbit model).
  - q = 11 by cube-and-conquer on x0/x1 points (hours per class); q = 16 (Frobenius order 4); q = 25.
  - Lemma P applied to the W38 / W34-c1 shape tables (dedupe their instance lists).

### W45-b0-ble2-q9-q11 — Exhaustive B0 at q = 9 with elation / char-3 additive classification, Ble2 at q = 9 (partial), B0 at p = 11 (undecided)
- **Wave / dir:** wave 45, `2026-12-13_wave45_b0_ble2_q9_q11/` (memo.md, review.md; adversarially reviewed, required edits 1–7 applied; scripts/gf.py, enum2.c, enum3.c, run_enum.py, classify.py, stabR.py, unipotent.py, gencnf.py, run_cubes.py, run_sat.sh; data/)
- **Direction:** NO-branch calibration (tangent-free shapes of W34-c1). Sequel to W43-p5-seed-lift.
- **Method & exact parameters:**
  - Lemma P (pigeonhole on δ = (f − g)² over the (q − 1)/2 nonzero squares): up to G, columns 0, 1 = {0, 1}, plus a third equal-δ column {a, a+1} for B0 (12 cubes at p = 11); two equal-δ columns for Ble2.
  - Fail-first column enumerator with slope-coverage and forced-slope cap propagation (`enum2.c` / `enum3.c`); all 8 column-1 branches at q = 9 (C = 4), calibrated against W43 at q = 5 (600 models, 10 orbits) and q = 7 (UNSAT).
  - G-orbit classification (|G| = 93312) with σ-type (L / X3 / O), additive-pair and δ-coset tests; Stab(R) merging by τ_c; exhaustive search for PGL unipotents fixing R.
  - Ble2 at q = 9: 6-minute partial run. p = 11 B0: cube 1 of 12 by enumerator (150 s) and CaDiCaL 3.1.0 with DRAT (8 min). p = 7 B0 re-certified with an independent encoding (drat-trim VERIFIED, CNF sha256 prefix 309adce95e1afa11).
  - About 48 CPU-min; review about 40 min with an independent pysat enumerator, own F₉ and group code.
- **Outcome:** reviewed (review.md): GO as a solid calibration result, NO-GO as a route.
  - SOLID: Lemma P (i)–(iii), re-derived in review.
  - SOLID: q = 9 B0 has exactly 1200 symmetry-broken models in 7 G-orbits (k = 1: 1, k = 2: 3, k = 3: 1, k = 4: 2; |S| = 19..22) and 5 Stab(R)-classes; orbit–stabiliser check gives 576 for every orbit; reviewer re-verified validity, orbits and stabilisers independently (completeness rests on enum2.c). W43's partial 7 orbits were already all of them.
  - SOLID: two k = 2 G-orbits have deg σ = 8, correcting W43's "σ ∈ {linear, x³ + linear}"; every class has an additive chart and an order-3 elation fixing R.
  - CORRECTED: "the q = 9 existence of B0 is fully explained by elations" is FALSE as a claim (heuristic reading only). Fact E (folklore; W14-tangents-A17p, W31-modcount) excludes only elation-invariant sets at primes, not B0 sets at primes; B0 exists at q = 5 with no unipotent symmetry (elation part implied by Fact E).
  - DATA: q = 9 Ble2 (partial, not exhaustive; 343 models, 37 orbits): 29 orbits without an order-3 unipotent symmetry fixing R, so Ble2 is not uniformly elation-symmetric; σ-type additivity not tested.
  - NOT DECIDED: p = 11 B0 (cube 1 of 12 open after 8 min; partial proof discarded); p = 11 Ble2 not run.
  - Novelty: the full q = 9 B0 classification not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** the q = 9 classification closes the elation-symmetry question for B0, but the decisive prime test (p = 11) exceeds the budget; q = 5 already has a prime B0 set without unipotent symmetry, and B0 is a special shape (all lines through R of load 2).
- **Untried variants:**
  - p = 11 B0: all 12 Lemma-P cubes to a verdict with CaDiCaL + LRAT (or enum2.c with orbit counts if SAT), one cube re-checked with an independent encoding.
  - Exhaustive q = 9 Ble2 with σ-type additivity tested in every chart, checked by orbit–stabiliser counts.
  - p = 11 Ble2 with the 2-column normalisation and cubes on the excess columns.

### W46-exact-u4-u5 — Exact U⁴/U⁵ of the dual load on the 3^r two-graph family and prime witnesses (R1 of W44-dual-gowers); deepening: ramification criterion (Theorem B) and family table
- **Wave / dir:** wave 46 plus deepening, `2026-12-13_wave46_exact_u4_u5/` (memo.md, review.md, deepen.md, review_deepen.md; review edits E1–E7 applied to memo.md and deepen.md §1, D1–D4 to deepen.md; scripts/common.py, gowers.c, selftest.py, twograph.py, run_3r.py, phase.py, phase_event.c, run_phase.py, run_primes.py, run_capnull.py, run_pencil.py, deepen_moments.c, deepen_constants.py, deepen_families.py, deepen_unital_formula.py, deepen_phasecheck.py; data/)
- **Direction:** NO (tests the field-agnostic input T1 of W44-dual-gowers-nonclassical at d ≥ 4; executes its untried "exact U⁴/U⁵"; deepening consolidates the result as a YES-side barrier).
- **Method & exact parameters:**
  - Exact (no sampling) Gowers sums S_d = Σ_h Σ_ξ |FFT(Δ_h f)|⁴ in C, with ±h, permutation and automorphism-orbit reductions (8 / 28 / 160 orbits at q = 27 / 243 / 2187). Two-graph S = {(x, ±x³)} ∪ {V∞}: N₃, N₄, N₅ at q = 27; N₃, N₄ at q = 243 (413 350 transforms of size 59 049); N₃ at q = 2187.
  - Pure-phase identity f = ω^P + ω^{−P} + 1/q − 1[b = 0] − 2·1[m = 0], P = Tr(m^{3(q−3)/4}b); exact cube-event counter for ‖ω^P‖_{U^d} (validated against complex FFT on 15 cases), q = 27, 243 (d ≤ 5), 2187 (d ≤ 4).
  - Six prime witnesses (p = 11, 13, 17, 19, 23, 31) vs 20 uniform random sets each and a cap-matched greedy (0..C) null; pencil-collapsed split at p = 11, 13, 17.
  - Deepening: Lemma 2 with amplitudes; ramification-independence lemma and zero count via the pole divisor of a norm; classification of degenerate cubes; exact level-set moments at q = 3³..3¹¹; exact FFT U³ (U⁴, U⁵ where cheap) for unital (Q = 3, 5, 7), Baer (Q = 3, 5, 7), S_A (Q = 5: q = 25, 125; Q = 3: q = 81), trace triple (q = 16..128).
  - About 52 + 13 CPU-min, 1 core, nice 19. Reviews used independent GF arithmetic, numpy FFT Gowers engines and cube-event counters.
- **Outcome:** reviewed: GO as a solid negative (barrier) result, NO-GO as a route.
  - SOLID, Theorem A (verified step by step): for q = 3^r (r odd) and every d ≥ 2, ‖ω^P‖_{U^d}^{2^d} ≤ Pr[Δ_{k₂..k_d}M(m) = 0] ≤ K_d/q, K_d = 3^{d−1}/2 + 2^{d−1} + 10^{2^{d−1}}, via M(m)²m³ = χ(m) (Lemma 1 = W44 Prop 4 with β renormalised), Kummer independence of the shifts and the Bézout inequality (Fulton Ex. 8.4.6 / Heintz 1983). Hence ρ_d(f) → 0 for every fixed d: the **field-agnostic** fixed-d T1 is false in every order on a (1..4)-family. CORRECTED: "bounded algebraic degree ⇒ uniform" is FALSE (M = m³ or any additive M gives U³ = 1); the condition used is Kummer independence of the shifts of M² = χ·m^{−3}. A prime-only T1 is neither refuted nor supported.
  - EXACT DATA: N₃ = 4.0803, 5.9931, 5.5380 (q = 27, 243, 2187; ρ₃ = 0.523, 0.317, 0.181); N₄ = 8.4672 (q = 27, structured order r + 1; confirmed independently) and 5.8177 (q = 243, ρ₄ = 0.562; not independently re-checked); N₅(27) = 8.5731. Phase level: q²‖ω^P‖_{U⁴}^{16} = 15.0999 (q = 243), 15.1006 (q = 2187); rigorous ρ₃ ≤ 0.297, ρ₄ ≤ 0.833 at q = 2187.
  - DATA, primes: uniform null N₄ z ∈ [−2.5, +1.0]; cap-matched null N₄ z = +3.3, +1.0, +7.4, +32 at p = 11..19, mostly pencil-collapsed 1/|G|-scale; p = 31 z = −0.7 (one Singer-invariant witness). Uninformative about a prime-only T1: ρ₄ ≳ 0.7 for every set at |G| ≤ 961; p11, p17, p19 have k < 2; the cap-matched null is non-blocking and affine-only.
  - SOLID (deepening), Theorem B: if M has an algebraic model with an isolated finite singular point (R), then ‖1_A ψ(Tr(M b))‖_{U^d}^{2^d} ≤ K'_d/q² with explicit K'_d, and ≥ C(d,2)/q² − O(q^{−3}) (order sharp). (R) is SUFFICIENT, not "the dividing line" (M² = 1/(m(m − 1)) is uniform outside (R)). Two-graph constants K'_3 = 273, K'_4 = 263 182; computer-assisted moment bounds give ρ₄(f) ≤ 0.529 (3⁹), 0.394 (3¹¹), 0.719 (2187).
  - SOLID (deepening), family table: the two-graph, S_A(Q) for all Q = p^e ≥ 3 and the char-2 trace triple are uniform at every fixed d; K'_3 = 7 for the triple, sharpness numerical/heuristic only (5.80, 6.39, 6.69 at q = 16, 32, 64). S_A(3, ν) at q = 81: ρ₃ = 0.393 for ν = g (root of x⁴ + x³ + 2), ν-dependent (0.3918–0.3930 for 5 other ν). Baer (ρ₃ → 1, ρ₄ → ∞) and the Hermitian unital (‖f‖_{U³} ≥ 1, ρ₆ → ∞) are not uniform but have cap √q + 1 → ∞. No bounded-cap non-uniform family found.
  - OBSERVATION (solid for the listed families only): all known uniform bounded-cap families have p ≤ C − 1 (additive ones via W33's p + 1 step, R4 and Lemma D); "exist exactly in p ≤ C − 1" is NOT proved. A char ≥ C T1 is untouched.
  - Novelty: Theorem A/B as Gowers-norm statements not found in the repo / literature read. Related: second-order zero differential spectra (Boukerrou et al. ToSC 2020; arXiv:2309.04219, 2310.18568, 2409.11693), vanishing flats (arXiv:2006.01941), FKM trace-function uniformity (arXiv:1211.3282, 1405.2293; analogy only). ROUTE TO PROOF: no.
- **Why it stopped:** R1 settled negatively: every known bounded-cap YES dual load is an (R)-phase sum, Gowers-uniform at every fixed order, so a fixed-order Gowers NO argument must be prime-only or char ≥ C in its first step, which is the missing step "bounded loads ⇒ intermediate-scale structure" again. Theorems A/B give no prime-side lever, and the prime data at the computed sizes cannot test a prime-only T1.
- **Untried variants:**
  - A prime-only T1 statistic with a normalised null (e.g. excess of N₃/N₄ on non-pencil cubes against a matched (1..C) sampler), computable at p = 59..193. (later: W49-prime-T1-normalised; null level on 11/19 witnesses, N3 only)
  - Lang–Weil on the cube variety for the exact constant c₄ = 15.10; extend Lemma 3.1 to multi-term linearised graphs.
  - An algebraic (not Fourier) detector of "row frequencies on a curve with an isolated branch point", tested in characteristic p ≥ C.
  - Independent recomputation of N₄(243), N₅(27), the q = 2187 phase counts and the 3⁹, 3¹¹ moment bounds.

### W46-prank-sg-invariant — p-rank of the S-restricted 3-rich incidence matrix as a characteristic-sensitive replacement of the SG core
- **Wave / dir:** wave 46, `2026-12-13_wave46_prank_sg_invariant/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied; scripts/prank.py, run_witnesses.py, summarize.py, ell_window.py, random_control.py, gen_sets.py, char_side.py, plus pg2.py and constructions.py from wave 44; out/)
- **Direction:** NO (invariant search) / barrier; executes the untried variant of W44-sg-core-bounded-kelly; a variant of W31-entropy-slicerank §2.3.
- **Method & exact parameters:** M_k = (k-rich lines of S) × S, 0/1; rk_l for primes l by random compression plus elimination (full-rank results are certificates); rk_Q = max of ranks modulo three primes near 10⁶. Sets: 446 prime blocking witnesses (p = 7..193: W16 cap-5 ×420, q7/11/13/17/19, p41_K5, p47 cap 6, K7 p = 59..139, K8 p = 151..193); 80 uniformly random sets at (13, 29), (23, 57), (41, 99); q = 9 Baer, unital and 16 CP-SAT (1..4)-sets; q = 27 two-graph and its 27-point core; q = 16 Baer; KSzT 19-point F_11 set. l-window test: all l < 200 against l = p on 425 sets. About 22 CPU-min, 1 core, nice 19; review about 40 CPU-min with independent exact elimination and Gram certificates.
- **Outcome:** reviewed (review.md): NO-GO, data confirmed, novelty and several counts corrected.
  - DATA: rk_p(M_3) = rk_Q = |S| (free_3 = 0) on 446/446 prime witnesses (428 re-checked independently) and 80/80 random sets. M_3 defects at small l, witnesses only: 10 at l = 2, 4 at l = 3, 1 at l = 41 (PG2_13_cap5_s22_1); none at l = p. M_3 has no l-defect for any l > 41 on any witness, so the l-window comparison has no power for M_3; M_C has 1 set with δ_p > 0 against 1.39 expected (descriptive).
  - DATA (YES side, confirmed independently): unital q = 9 (δ_2 = 7, δ_3 = 0), two-graph q = 27 (δ_3 = 0) and the 22-point q = 9 (1..4)-sets have full 3-rank; deficient are Baer subplanes (q = 9: δ_3 = 6; q = 16: δ_2 = 11), some 20-point q = 9 sets (δ_3 = 2) and the non-blocking SG-free core {(x, x³)} at q = 27 (δ_3 = 4). KSzT 19: MᵀM = 8I + J, δ_3 = 1, δ_11 = 0.
  - SOLID, standard: Smith-form reading of δ_l (Prop 1); row-weight congruence (Prop 2; never at p for M_3 since C < p; 241 of 420 W16 sets have δ_5(M_5) > 0, 233 with rk_Q(M_5) = |S|); Gram / Hamada–Assmus–Key bound for linear-space pieces (Prop 3; sharp form: for l ∤ r−1, δ_l = 1 iff every k-rich line meets S in a multiple of l). The pencil identity (old Prop 4) is an identity with no kernel information; "the plane adds nothing to ker M_3" is withdrawn (Baer and core deficits are char-p geometric). The unital 2-rank 21 = q³ − q² + q is known (Brouwer; Jaffe–Tonchev; McGuire–Tonchev–Ward) and already in W31.
  - Novelty: variant of W31-entropy-slicerank §2.3; only the M_3 data on 446 witnesses and the l-window count were not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** stop criterion met: on the data the invariant equals |S| − free_3 = |S| and separates nothing (witnesses, random sets, YES sets alike). rk M_3 is monotone in S and ≤ |S|, so it is already barred by W31 Prop SR4.
- **Untried variants:**
  - Ranks of M_3 over Z/p² (p-adic level, Chandler–Sin–Xiang style); expected generic for the same reason.
  - The Smith-form p-part of the full restricted code C_p|_S (all lines) is largely dead: W31 Lemma SR3 (tangent rows are unit vectors) and W31 already has the A[·,S] ranks.

### W47-C3-deepen — Characteristic-3 theorem C3: q = 9 exact sizes, q = 27 types, char-3 ingredients; deepening: full (1..4)-spectrum of PG(2,9) via small-weight words of the ternary code
- **Wave / dir:** wave 47 plus deepening, `2026-12-13_wave47_c3_deepen/` (memo.md, review.md, deepen.md, review_deepen.md; review edits E1–E7 applied to memo.md and as errata in deepen.md §1, nits N1–N3 applied to deepen.md; scripts/plane.py, sat9.py, cpsat9.py, types27.py, sa_check.py, stab9.py, variance_bound.py, deepen_pg9.py, deepen_isd.py, deepen_bz_prep.py, deepen_bz.c, deepen_bz2_prep.py, deepen_bz2.c, deepen_classify.py, review_deepen_chk.c, review_deepen_*.py; data/)
- **Direction:** characteristic-3 side result (finite window of Theorem C3) plus identification of the char-3 inputs for the prime case; continues W42-szonyi-weiner-defect.
- **Method & exact parameters:**
  - Memo: moment-fixed counts F = t2 + t3, K = t3 + 3t4 (Lemma 1.1) and a normal form (a point on three 4-secants, Lemma 1.2) as implied constraints; CaDiCaL 3.1.0 + DRAT on q = 9, s = 16 (300 s, 240 s, 7 t3-cubes × 25 s); CP-SAT 1 worker: s = 16 (22 s), 17/24/25 (90 s each); exact pencil classification of S_A(9, 27) and S_A + B; cyclic-centre tBBB ansatz at q = 9, 27 (180 s); collineation counts of the q = 9 witnesses; variance bound (Prop 3.1) for the load codeword at primes. About 43 CPU-min.
  - Deepening: Lemma A (v = 𝟙 − Σ_{P∈S} P* ∈ C*, weight F(s), in the hull iff s ≡ 1 mod 3) and Lemma A′ (v = P1* − P2* forces s ∈ {19, 22}); exhaustive Brouwer–Zimmermann counts of the hull [91, 36] and of C [91, 37] up to weight 18; frame-normalised exhaustive enumeration of C up to weight 22 (Lemma B); randomised Lee–Brickell ISD as a cross-check. About 15 CPU-min; independent reviewer C program about 20 CPU-min.
- **Outcome:** reviewed: memo NO-GO as a route, GO for archiving after E1–E7; deepening SURVIVES as a finite result.
  - Memo DATA: q = 9, s = 16 INFEASIBLE by CP-SAT only (uncertified; reproduced independently in 18.6 s); CaDiCaL runs all UNKNOWN (even the SAT controls s = 18, 21 not found in 60 s); 17, 24, 25 UNKNOWN; 21 exists. q = 27: only S_A (tAAB) and S_A + B (tAAA); the cyclic tBBB ansatz is instant at q = 9 and UNKNOWN at q = 27.
  - Corrected in review: "only χ1–χ3 use characteristic 3" is FALSE; the type table and support counts use F_3-coefficient arithmetic (χ4 added). Prop 3.1 (wt(A·1_S − j𝟙) = N − t_j ≥ N/(C−1)² = Θ(p²) at p ≥ C) is TRUE but elementary, needed the complement/Blokhuis step, and is a partial repeat of W42 Prop 1 / BARRIERS rows 35, 121; "H_χ false for every prime" holds only for p ≥ max(C, p0(C, c)), one-directional. The ]q+1, 2q[ gap at q = 9 is Lavrauw–Storme–Van de Voorde arXiv:1201.3290 Thm 4 (not Chouinard). χ3 needs h ≥ 3 and q > 27.
  - Deepening COMPUTED (exhaustive computation by two methods, reproduced by the reviewer's independent program; not certified): the hull has A_w = 0 for w < 18 and A_18 = 8190, all ℓ1 − ℓ2 (one PΓL orbit, stabiliser 10368); C has A_10 = 182 and no words of weight 11–17 or 20–22; the weight-19 words are ℓ1 + ℓ2.
  - SOLID given these counts: PG(2,9) has no (1..4)-set of size 16, 17, 24 or 25; its (1..4)-spectrum is exactly {13, 18, 19, 20, 21, 22, 23, 28}. The kill condition (exotic weight-18 hull words) is not met; the planned CNF/DRAT step for 17/24 was not needed.
  - Novelty: the spectrum and the counts A_18 = 8190, A_20 = A_21 = A_22 = 0 not found in the repo / literature read (the weight distribution may be tabulated somewhere; LSV Remark 2 covers only q prime). Prime-side part: partial repeat. ROUTE TO PROOF: no.
- **Why it stopped:** the finite question is closed. The mechanism (a load codeword of weight F(s) must be a weight of the p-ary code) rests on 4 ≡ 1 (mod 3); at primes p ≥ C the load codeword has weight Θ(p²) (Prop 3.1, BARRIERS rows 35, 121), so nothing transfers to prime orders.
- **Untried variants:**
  - A DRAT/LRAT or VeriPB certificate for q = 9, s ∈ {16, 17, 24, 25} as an independent check.
  - The weight principle at q = 27 inside 53 ≤ s ≤ 60 (needs structural small-weight results for the [757, 217] code); q = 27 local-search sampling of (1..4)-sets; the shifted two-graph search (Remark 3.2); ABB/BBB classes at q = 27, 81 with long budgets. (later: W50-BBB27 — spectrum of PG(2,27) in 54–59; no order-9-symmetric tBBB/tABB.)
  - (1..p+1)-sets in PG(2,p²), p ≥ 5, where χ1 holds for the loads 1 and p+1.

### W47-loweredge-decay — Does the lower edge |S| ≈ 2p die out where the first moment predicts? (group-invariant SAT + exact minima)
- **Wave / dir:** wave 47, `2026-12-13_wave47_loweredge_decay/` (memo.md, review.md; adversarially reviewed, required edits R1–R8 applied; scripts/gsat_size.py, scan.py, run_phase2.sh, gmoment.py, exact_min.py, lemma_m4.py, charthree.py, copies of gsweep.py, groups3.py, plane.py, verify_homog.py; data/)
- **Direction:** NO-side falsifier test (executes the W42-loweredge-2p untried variants) plus data.
- **Method & exact parameters:**
  - (a) Exact-minimum CNF: minimal S, |S| = s exactly, case split on the max load m, max-load line z = 0 with 3 fixed points plus (0,0), Blokhuis–Brouwer tangent row; CaDiCaL 3.1.0, 150 s per case, (19, 6, 30), m = 4, 5, 6. Lemma M4 (C = 4 mod-3 incidence count).
  - (b) Orbit SAT with weighted size cap (order encoding) for A5, S4, Hesse (216, 72), Klein, Singer + Frobenius (all d | p²+p+1), torus, conic and nonsplit-torus groups; p = 43..101, C = 5..8, probe 2p+5 then descend (and from 3p); 6–45 s per call (120 s for S4 at 59, 61); only groups with ≤ 140 orbits plus S4, A5. Every SAT model re-checked over all lines and by the W42 homogeneous checker.
  - Binomial-surrogate and G-invariant first moments; char 3: q = 9 exact minima (plain SAT), q = 27 Frobenius-invariant probes. About 49 CPU-min, 1 core.
- **Outcome:** reviewed (review.md): GO as a data / NO-side entry after R1–R8; NO-GO for the headline and as a route.
  - SOLID (witnesses, not found in the repo before): A5-invariant (71, 7, 147 = 2p+5); S4-invariant (43, 8, 81 = 2p−5), (43, 7, 89) and (53, 8, 105 = 2p−1). Group-minimality (A5 at 71 for C = 7, 8; S4 at 43) is solver UNSAT (CaDiCaL; reproduced with kissat in review), uncertified.
  - NOT falsified (draft headline "model beaten at p = 71" FALSE): under the W42 hypergeometric model the (71, 7/8, 147) set lies exactly at the last prime with E ≥ 1 (log10 E = +0.2 / +2.2); it exceeds only the binomial surrogate (−4.7 / −2.5), which agrees with W42 only at K = 0.
  - Largest p with a witness ≤ 2p+K (C; K = −7/0/+5): C = 5: none known/19/37; C = 6: 29/29/29; C = 7: 41/41/71; C = 8: 41/53/71; hypergeometric model: C = 5: 41/53/61; C = 6: 43/59/67; C = 7, 8: 47/61/71. No entry exceeds the model.
  - Computation of a heuristic model: G-invariant first moment log10 E_G = −5.9 (29, 6, 51), −7.8 (41, 7, 75), −12.0 (71, 7, 147), −7.0 (S4 (43, 8, 81)) (several draft values were wrong); witnesses use short orbits.
  - DATA (restricted-search upper bounds): best excess over 2p (C ≤ 8): −5 (43), +11 (47), ≤ −1 (53), +17 (59), +7 (61), +5 (71), +27 (79); no evidence either way on a 2p + f(p) law.
  - Part (a) SUPERSEDED by the Blokhuis–Brouwer–Wilbrink 2003 classification (cited in PRIOR_ART.md): m(19,6) = 31 (I31); m(19,5) ∈ [31, 33], m(17,6) ∈ [28, 31], m(17,5) ∈ [28, 33]; the (19, 6, 30) SAT runs were unnecessary. Lemma M4 solid, elementary, weaker than W1-A03-T1.
  - Char 3: m(9, C) = 13 for C = 4..8 (Baer, Bruen); q = 27 Frobenius-invariant: 63 found at C = 7, so ≤ 63 at C = 8 (the draft's 69 was inconsistent; unverified, no witness saved). ROUTE TO PROOF: no.
- **Why it stopped:** the lower edge is populated by sporadic symmetric configurations whose existence follows short-orbit arithmetic, not a first moment (random or symmetric); the one candidate exceedance sits exactly at the W42 model's edge, and the excess data cannot show a law for the true minimum.
- **Untried variants:**
  - DRAT/LRAT certificates for the group-minimality claims (A5 at (71, 8, ≤ 146) and (71, 7, < 147); S4 at (43, 8, ≤ 80) and (43, 7, ≤ 88)); exact m(17,6) ∈ [28, 31] and m(19,5) ∈ [31, 33] using the BBW classification to prune size 3(p+1)/2.
  - S4 / A4 / order-≤ 12 groups at p ≥ 59 with long runs; Valentiner A6 (p ≡ 1, 19 mod 30); PSL(2,7) at p ≡ 2, 4 mod 7.
  - Predict the A5 / S4 excess from the rational short orbits (p mod 60) and test at p ≤ 200.

### W47-light-pencil-C6 — Light-pencil lemma at C = 6 (V ∉ S with all but one line of load ≤ 3; V ∈ S with ≤ 1 line of load ≥ 5)
- **Wave / dir:** wave 47, `2026-12-13_wave47_light_pencil_c6/` (memo.md, review.md; adversarially reviewed, required edits E1–E7 applied; scripts/enc.py, symenc.py, check.py, verify_prime.py, save.py, construct41.py, first_moment.py, parabola3.py, run_all.sh, plane.py; data/)
- **Direction:** NO (local lemma); the untried variant of W42-twoabsorber-cubic-centre; outcome: lemma false.
- **Method & exact parameters:** CNF (sequential counters; pencil at V = (0:1:0), ℓ∞ exceptional), CaDiCaL 60–120 s per run, q = 9, 11, 13, 17, 19, 23, 27, with variants free / verticals exactly 3 / all q+1 pencil lines exactly 3 (out) or 4 (in). Symmetric SAT under (x,y) ↦ (wx, w^e y) at p = 29..59. Independence first-moment comparison. Three-parabola family p ≤ 101. About 47 CPU-min. Reviewer: independent checker on all 38 data files, independent encoder (pysat totalizers) at q = 7, 8, 9, 11, 13, 17, 23, pencil statistic of the W47-cap6-p59-target set.
- **Outcome:** reviewed (review.md): GO as data, NO-GO as a route.
  - SOLID: (L-out) is exactly the free three-graph shape (Lemma 0); Lemma 1 restated in review: exceptional-line T-load ≤ 5, two one-way transfers, exact full-pencil equivalence ("all pencil loads 3" ⇔ "all loads 4 with V").
  - FALSE (light-pencil lemma): all variants SAT at every q = 9..27 tested, and by the reviewer at q = 7, 8 (where the C = 4 analogue W38-U3 is DRAT-UNSAT), including the window-centre form "all q+1 lines through V of load 3, |S| = 3q+3"; symmetric light-pencil witnesses at p = 31, 37, 41 (only p = 41 near 3p). No prime vs char-3 difference; C = 6 pencil-variance ladder flat (V*₆ = 0, q = 7..27).
  - Explicit p = 41 set {O, (1:0:0)} ∪ Γ_{3x³} ∪ {10x³, 37x³ on squares} ∪ {22x³, 29x³ on non-squares}, |S| = 122, verified independently: CUBIC shape up to (x,y) ↦ (x, y/3); K3 index-2 (diag(a², a⁶, 1)) half-orbits of cuspidal cubics plus two triangle vertices, a known family already barrier-covered asymptotically (W28-p5-torusK Theorem K*e / AGY).
  - "W42 refuted" overstated (review E1): only the existence reading of the W42 pencil remark is refuted (CUBIC shape / vertical cap 3 satisfiable at p = 41, C = 6); the search-difficulty reading is untested.
  - "Cap 6 open at 59" outdated: W47-cap6-p59-target gives c(PG(2,59)) ≤ 6; that set has no light pencil (≥ 16 heavy lines through every outside point, ≥ 22 lines of load ≥ 5 through every point of S).
  - HEURISTIC: the light pencil costs ≈ 1.45q nats of entropy (relative cost only; the absolute first-moment thresholds ≈ 160 / ≈ 185 are not credible). Three parabolas: none for 19 ≤ p ≤ 101 (W35 Paley e.c.).
  - Novelty: the specific p = 41 set and the C = 6 full-pencil data not found in the repo / literature read; the family is known. ROUTE TO PROOF: no.
- **Why it stopped:** nothing to certify; no prime/char-3 dichotomy; any single-pencil obstruction would have to start above p = 41.
- **Untried variants:**
  - Light-pencil (1..6)-sets at p ≥ 43 (start at 43, 47, 59) by imposing the light pencil on the successful mixed-torus and K3 index-2 group instances; the minimum pencil load profile of all known cap-6 sets at 47..67.
  - χ-twisted cubic (K3 index-2) three-graph family at p = 43..71 with the existing krenum/hst1d 1-D census tools; symmetric SAT with k = (p−1)/2, e = 3 and longer limits at 43..61; two light pencils (V, V′) at C = 6.

### W48-multicentre-joint — Joint multi-centre moment relaxations R(q, 𝒞, d) of U2 at q = 7 (k centres, exact x, per-point far-line tiers d = 0..3)
- **Wave / dir:** wave 48, `2026-12-13_wave48_multicentre_joint/` (memo.md, review.md; adversarially reviewed, required edits R1–R8 applied; scripts/mc.py, mc_cp.py, solve.py, run_k.py, batch1.py, batch2.py, k2d2.py, wit.py, extend.py, multisets.py, control_q9.py, variantB.py, plane.py, tools.py, regen.sh; out/*.jsonl, multisets.txt)
- **Direction:** NO (lower bound), restricted shape U2 (≡ U3). Executes the first half (joint multi-centre model) of the W45-f3-incidence-test untried variant; sequel to W45-q7-core-extraction. Partial overlap with W43 per-point identities at k = 1.
- **Method & exact parameters:**
  - One 0/1 variable per point (the grid of every pair / triple of centres is exact); every line through a centre has load in [1,4]; U2 at O; far lines only through per-point aggregates Σ_{L∈F_P} p(n_L) ≥ 0: d = 1 {n−1, 4−n}; d = 2 adds (n−1)(4−n); d = 3 the Lagrange basis on {1..4} (nonnegative virtual distribution); d = 4 exact.
  - Centre families: arcs k = 2..8 (up to the whole conic), collinear k = 3..7; variant B (all three triangle centres U2, or the two extra centres with V < 2), with q = 9 controls.
  - CP-SAT 9.15 (1 worker) and RoundingSat on OPB (pair/triple or unary encodings), valid symmetry units for k = 1, 2, 3; every model re-checked by an independent load count. Lemma E enumeration of admissible bad far-load multisets at q = 5..13. About 39 CPU-min, 1 core, nice 19 (reviewer about 12 CPU-min).
- **Outcome:** reviewed: GO as a recorded negative result, NO-GO as a route.
  - SOLID: tier 0 needs a blocking set of centres (k ≥ q + 1; W45 R1 + Bose–Burton).
  - SOLID: tier 1 SAT at q = 7 for arcs k = 2..8 (every arc in a conic through O; complete 6-arcs untested) and collinear k = 3..6, and with all three triangle centres U2 or V < 2 (reviewer reproduced every model); collinear k = q is exactly the U2 problem (pinned-line Lemma 2). Bounded-k joint relaxation REFUTED as an obstruction.
  - SOLID: tier 3 at k = 1 is UNSAT, but trivially: Lemma E (0 admissible bad multisets at d = 3 for q = 3, 4, 5, 7; counts 1, 2, 5, 11 at q = 8, 9, 11, 13) makes R(7,{O},3) the exact problem. The per-point argument fails from q = 8; R(8 or 11,{O},3) open (UNKNOWN at 90 s).
  - SOLID: the tier-2 k = 1 witness (far loads {0:1, 1:16, 2:16, 4:16}) extends to none of the 56 second centres. OPEN: tier 2 at k = 2, 3 (UNKNOWN up to 300 s, also by the reviewer).
  - FALSE (corrected in review R1): "SAT for every q = 3^r where (1..4)-sets exist"; U2 is known only at q = 4, 5, 9 (q = 27 unknown, BARRIERS row 93), so an all-q certificate must fail at q = 9 at least; the analogy with BARRIERS row 15 is not claimed. Π_2 extreme rays corrected (R5). No primality used. Not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** per-point-identity consistency adds nothing until about q centres pin every far line (the global obstruction); higher moments buy exactness at small q, not locality, and loosen per point as q grows.
- **Untried variants:**
  - Tier 2 at k = 2 and the triangle k = 3 with a stronger encoding (native PB cardinality, core-guided MaxSAT), certified by VeriPB if UNSAT; then q = 11, 13 (54 and 97 admissible bad multisets at tier 2). (later: W51-multicentre-SA2 — RoundingSat profile cubes, 1/16 closed with VeriPB; k = 2 and triangle still open.)
  - Sherali–Adams level 2 on centre-line pairs (the untried half of the W45-f3 variant). (later: W51-multicentre-SA2 — a degree-2 product LP, not SA level 2, feasible even for the exact q = 7 problem; 1/16 profile cubes of k = 2 closed with VeriPB.)
  - Tier 3 at k = 1 for q = 8 (near-exact: only (0, 2^6, 4) survives); mixed tiers; weighted aggregates over S only; complete 6-arcs as centre sets.

### W48-char3-q27 — Does characteristic 3 force V* = 0? F_3-additive two-graph ansatz at q = 27, 81; elation / Frobenius orbit models at q = 27
- **Wave / dir:** wave 48, `2026-12-13_wave48_char3_q27/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/gf3.py, plane_check.py, additive.py, additive_h.py, additive_diag27.py, control_q9.py, orbits_q9.py, orbit_sat.py, orbit_sat2.py, brute_q9_transl.py, recheck.py, pgl_squares.py, weil_check81.py; out/)
- **Direction:** test of the open statement "q = 3^h ⇒ V*(q) = 0"; YES-side construction attempt in characteristic 3. Executes the W45-vstar-arithmetic untried variant; extends W34-c1; related to W33-type1n-primepowers and W38-fixedchar-falsifier.
- **Method & exact parameters:**
  - Lemma A: S = graph(F+a) ∪ graph(G+b) ∪ I with F, G F_3-linear is B0(k) at R iff F, G are scattered, Im(F−m) = Im(G−m) on common slopes, |M_F ∩ M_G| ≤ k ≤ 4, with the coset and I conditions.
  - Exhaustive search at q = 9, 27 (390 scattered maps), 81 (70560 maps, 222 orbit representatives); Prop W (classical Hasse/Weil bound on y² = s(as+b)(cs+d)) for pseudoregulus pairs.
  - Orbit SAT models (pysat CaDiCaL 1.9.5 / Glucose 4): translation (elation) τ-invariant, regular unipotent, Frobenius; Lemma E (0 ∈ I, disjoint Y_r); m₁ cubes and sub-cubes. Controls at q = 9 (W45 orbits, W34-c1 family). About 31 CPU-min (reviewer about 22 CPU-min, own GF(3^h) with other moduli).
- **Outcome:** reviewed: GO as a solid negative computation, NO-GO as a route.
  - SOLID: Lemma A confirmed. Additive B0(k) counts 48/96/48/0 at q = 9 (W45 type-L classes) and 0 at q = 27 and q = 81, independently reconfirmed by direct line loads without Lemma A; min |M_F ∩ M_G| under Im F = Im G is 1, 5, 8; the q = 81 minimum comes from pairs with both members non-pseudoregulus (family not identified; "LP-type" dropped).
  - SOLID: all 390 scattered direction sets at q = 27 are PGL-images of the squares (classical: Lavrauw–Van de Voorde). Prop W (cases b = 0, d = 0 added in review) kills pseudoregulus pairs for all q ≥ 81 (q = 81 spectrum min 14 ≥ 13.25). Standard in method (compare arXiv:2004.09441, arXiv:2607.17493).
  - SOLID: no U2 set is invariant under a regular unipotent element; τ-model at q = 9 gives 6/12/6/18 and hits all 5 Stab(R)-classes.
  - DATA: τ-invariant U2 at q = 27 UNDECIDED (cube m₁ = 1 9.7 CPU-min; sub-cube Y₃ = {2, 3} (corrected from {10, 11}) 1M conflicts; reviewer CP-SAT 600 s); Frobenius U2 at q = 27 UNKNOWN at 90 s. V*(27) open.
  - OVERSTATED (corrected in review R1): "no known mechanism left" (the elation-invariant mechanism, covering all q = 9 classes, is alive and undecided) and "the q = 9 witnesses are a small-h coincidence" (heuristic beyond type L). Lemma A and the q = 27/81 results not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** the additive sub-ansatz is dead (Weil-type equidistribution of scattered linear sets, not primality); the elation model at q = 27 is out of budget (≥ 30 CPU-h by heuristic cube extrapolation); the prime-specific step is the folklore Fact E / W46 Prop B.
- **Untried variants:**
  - Elation (τ-invariant) U2 at q = 27 by cube-and-conquer with CaDiCaL LRAT (5 m₁ cubes × Y₃ sub-cubes, Frobenius symmetry, conflict budgets), calibrated on q = 9.
  - Non-pseudoregulus maximum scattered pairs at h = 5 (q = 243), the last gap of the additive ansatz; identify the family of the q = 81 minimum-8 pairs.
  - "Twisted additive" f, g F_3-linear only on a hyperplane (type X3 at q = 9) at q = 27; full non-symmetric U2 at q = 27 with Frobenius cubes.

### W48-b0-p11 — B0 (tangent-free, all columns of load 2) at p = 11, C = 4: the 12 Lemma-P cubes by CaDiCaL + LRAT
- **Wave / dir:** wave 48, `2026-12-13_wave48_b0_p11/` (memo.md, review.md; adversarially reviewed, required edits R1–R5 (and optional R6) applied; scripts/run_lrat_cubes.py, gencnf.py and gf.py (W45), gencnf_binom.py, run_binom_recheck.py, count_binom.py, enum_mom.c, run_mom.py, lemma_p_check.py, classify_w45.py, summarize.py, regen.sh; data/lrat_cubes.jsonl, binom_recheck_cube0.jsonl, summary.txt, lemma_p_check_q5/q9.txt, p11_B0_cubes.txt)
- **Direction:** NO-branch calibration on a lower-edge special shape; executes the W45-b0-ble2-q9-q11 untried variant "p = 11 B0, 12 cubes with a further split and certificates per cube".
- **Method & exact parameters:**
  - Lemma P (W45-b0, pigeonhole on δ = (f−g)²; distinct from the W45-vstar pairing lemma): 12 cubes (columns 0, 1 = {0,1}, column c ∈ {2, 3} = {a, a+1}, a = 0..5), each split on its first free column into the 55 point pairs.
  - W45 sequential-counter CNF (unsplit cube-0 CNF sha256 prefix 5f45064532d696bc, W45's "cube 1 of 12"); CaDiCaL 3.1.0 `--lrat`, lrat-check per subcube (VERIFIED + empty-clause step required); proofs in scratch, sha256 recorded, deleted.
  - Independent re-check of cube 0: own binomial encoding, split column 10, kissat 4.0.4 + drat-trim. Lemma-P coverage check at q = 5, 9; enumerator with a per-slope second-moment (deficit) cut. About 150 CPU-min on a shared machine (reviewer about 35 min, own projective encoding).
- **Outcome:** reviewed: GO as certified partial data, NO-GO as a route.
  - SOLID: cubes 0–6 of 12 UNSAT (385/385 subcubes LRAT-verified, 27.5 GB proofs not stored, hashes only; proved cover and symmetry reduction); cube 0 re-certified independently (55/55 DRAT VERIFIED). Lemma P loses no orbit at q = 5 (10/10, reviewer-confirmed) and q = 9 (7/7, own enumerator; reviewer covered one branch).
  - DATA: reviewer sample of 20 subcubes from cubes 0–7 (independent encoding, column-10 split, no certificate): all UNSAT. Cube 7 41/55 UNSAT (the 14 open pairs lie inside {5..10}); cubes 8–11 not run (about 234 subcubes, 1–2 CPU-h, heuristic). No SAT anywhere. B0 at p = 11 NOT DECIDED.
  - Not new: the per-slope deficit identity (2q, or 4q when 3 | q) is the W34-c1 identity in per-slope form (no obstruction alone; as an enumerator cut weak, and the q = 9 node figure compares different programs). "B0 empty at p = 13" is already in W45-vstar (no (1..4)-set in PG(2,13)).
  - ROUTE TO PROOF: no; even a full UNSAT is a lower-edge finite fact (|S| = 2p + k) with no primality input.
- **Why it stopped:** time budget; the five c = 3 cubes with a ≥ 1 remain.
- **Untried variants:**
  - Finish cube 7 (14 subcubes) and cubes 8–11 (4 × 55) with the same LRAT acceptance rule, cross-checking one subcube per cube with the binomial encoding; if all UNSAT: U2 empty at q = 11, U3 empty via the W45-vstar pairing lemma, c_B(11) = 5, at most 10 load-2 lines through every R ∉ S. (later: W51-b0-p11-finish — all 12 cubes UNSAT with LRAT; B0 empty at p = 11, c_B(11) = 5, U2 = U3 = ∅.)
  - Stronger symmetry breaking (most frequent δ class, lexicographic leader triple); B0 at p = 17 (finer split); Ble2 at p = 11.

### W48-v8-close — Close V*(8): finer LRAT cube-and-conquer (S-points on x = 0 × x = 1, Frobenius) on the open and HiGHS-only q = 8 classes, then the whole ladder below V = 4
- **Wave / dir:** wave 48, `2026-12-13_wave48_v8_close/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/cnc3.py, agg.py, test_cover.py, check_witness.py, run_all.sh, and enc2.py, plane.py, check.py, profiles.py copied from W45; out/q8_*.jsonl, aggregates.jsonl, test_cover.txt, witness_V4.txt)
- **Direction:** NO (lower bound), restricted shape (low-variance pencils). Sequel to W45-vstar-arithmetic; executes its untried variants 1 and 2.
- **Method & exact parameters:**
  - W45 `enc2` encoding and W43 symmetry breaking; cubes = load placement on x = c (c ≠ 0, 1) × S-points on x = 0 × S-points on x = 1; Frobenius orbit reduction (factor 3, free action).
  - CaDiCaL 3.1.0 `--lrat`, lrat-check per cube; proofs outside the repo, CNF and proof sha256 plus one aggregate sha256 per class kept. Cube cover proved, and tested on all models at q = 4, 5 and capped samples at q = 8, 9.
  - About 130 CPU-min, 2 cores, nice 19 (4970 cubes, 122 CPU-min solve + check, 27.7 GB proofs checked and deleted). Reviewer: independent encoding (own GF(8) modulus, point order, symmetry scheme B, other cube family), about 8 CPU-min.
- **Outcome:** reviewed: GO as certified data, NO-GO as a route.
  - SOLID: (0,6,3,0) ↔ (0,0,6,3) UNSAT (42/42 cubes each side; independent reviewer re-check 126/126 UNSAT, uncertified); (0,3,6,0) ↔ (0,0,3,6) UNSAT (840/840; previously HiGHS-only; reviewer sample 45/45). All 4 classes at 20/9, both at 26/9, and all remaining at 32/9 (σ=0 (0,3,5,1): 2100 cubes) LRAT-UNSAT.
  - SOLID: V*(8) = 4 exactly: all 44 window profiles with V < 4 excluded by LRAT, Lemma P (W45-vstar pairing) or the moment window (reviewer enumerated them independently); V = 4 attained by the W43 (2,5,2,0) witness, |S| = 18 (reviewer found a second one). No q = 8 verdict rests on HiGHS.
  - Interpretation (heuristic): V*(3,4,5,9) = 0, V*(7) = 2, V*(8) = 4. Positivity of V* does not track primality: q = 8 refutes "V* > 0 ⇒ q prime", q = 3, 5 refute "q prime ⇒ V* > 0". "q = 8 more rigid than q = 7" withdrawn (V not normalised across q). At q = 7 the realised V = 2 classes are (1,6,1,0) ↔ (0,1,6,1) and (4,4,0,0) ↔ (0,4,4,0). Not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** the deliverable (V*(8) > 2) is reached and the ladder below V = 4 is closed; the threshold is a finite-q fact about a restricted shape and carries no primality information.
- **Untried variants:**
  - V*(11) (V = 0 rung first, shared with W48-b0-p11) and V*(16) (Frobenius of order 4) with the same cube family; test cover exhaustiveness on q = 9 models first. (later: W51-b0-p11-finish — 5/3 ≤ V*(11) ≤ 57/4; rung 5/3 open.)
  - A human-readable reason why (1,7,1,0) and (0,6,3,0) die at q = 8 but (1,6,1,0) lives at q = 7 (unsat cores of the 42 cubes); certified proofs for the remaining LP-only verdicts at q = 11.

### W49-proportion-AGY — Prime-field proportion lemma on a cubic (δp points of a (1..C)-set on an absolutely irreducible cubic ⇒ C ≥ f(δ) or |S ∩ E| ≤ f(C)p^θ)
- **Wave / dir:** wave 49, `2026-12-13_wave49_proportion_agy/` (memo.md, review.md; scripts/pg.py, witness_groups.py, symmetry_p103.py, curve_lp.py, schur_zp.py, char3_twograph.py, union_test.py, tangent_profile.py; out/*.txt)
- **Direction:** NO (attempted lemma), ending in a reduction barrier; executes the W46-curve-incidence-test untried variant "proportion AGY lemma". Partial repeat of W46-curve-incidence-test (union lemma) and W49-p103-partial-hesse (anatomy, Chebotarev remainder).
- **Method & exact parameters:**
  - Union–averaging argument over PGL(3,p).
  - Exact line profile of A ⊂ E(F_p) via inclusion–exclusion + Fourier r(A).
  - Moment LP with (|A|, T(A)), HiGHS, p = 27, 103, 1009, α grid 0.1..1, τ grid 0..1, C = 4, 5.
  - Exhaustive Schur maxima in Z/p (p ≤ 17) vs F_9.
  - Group anatomy of p = 103 (Hesse t = 84, 72), p = 73, p = 37 s93, K_r p = 151, char-3 two-graph q = 9, 27.
  - Union + greedy pruning at p = 13, 73, 103; tangent profiles of 24 witnesses p = 11..167.
  - About 8 CPU-min; review about 6 CPU-min (averaging at p = 13, 103; Prop. 2 on 120 random subsets; two-graph at q = 81; realisability bound for τ).
- **Outcome:**
  - SOLID, Theorem 1: for any (1..C)-set T, cubic E and A ⊂ E(F_p), some gT ∪ A is a (1..C+3)-set with S ∩ E = A up to ≤ C points (p > 4C²). Hence every L(C, δ), every L_θ and every structure-restricted L_X (near-subgroup or expanding branch) is NO-equivalent. The headline repeats the W46 union barrier (BARRIERS row "Curve-incidence lens", W46 review verdict 11); new are only the averaging step and the property-class closure. f(δ) ≤ liminf c(p) + 3 (W46 SAT data: f(1) ≤ 5 at p = 13, ≤ 6 at 17–29, ≤ 7 at 31–43).
  - CORRECTED in review: Cor. (e) used the Blokhuis bound σ₀ ≥ 3/2 in the wrong direction. The unconditional NO-equivalent threshold for k curves is φ ≤ k/(k + C) − o(1), which tends to 0 as C → ∞; k/(k + σ₀) holds only conditionally on the unknown σ₀. The window k/(k + C) < φ < 1 − η/C has both ends moving with C.
  - SOLID, Prop. 2: the line profile of A is fixed by |A| and T(A); it is a count identity for any set with no 4 collinear points (the only cubic data the moment LP can use). External lines M(A) = N − a(p+1) + C(a,2) − T(A).
  - NUMERICAL: the LP with (|A|, T) is feasible at C = 5 on the whole grid. Its C = 4 exclusions ((0.75, 0), (0.9, ≤ 0.25), (1, ≤ 0.5) at p = 1009) are VACUOUS: every subset of a cubic has τ ≥ (2a − |G| − 6)/(a − 1) (τ ≥ 0.58 at α = 0.75), so the excluded cells are unrealisable.
  - DATA: Schur maxima in Z/p are intervals (≈ 3/4 vs 1 in F_3^r): a primality effect on the cuspidal group only (smooth cubics have small-index subgroups), vanishing at δ = 1. p = 103 anatomy (5 E[3]-cosets per member, T = 174 vs random 122) repeats W49-p103-partial-hesse. K_r p = 151: S ∩ E(F_p) = cusp + all smooth points except the flex (0:0:1).
  - SOLID: the char-3 two-graph is a minimal (1..4)-set containing a whole cuspidal cubic, all points essential, for every q = 3^r (two-line proof; checked at q = 9, 27, 81). It is the Bruen–Fisher cuspidal-cubic construction (via AGY's introduction); only the minimality observation is new. So a proof of the essential version (Lemma Ess) must use a property failing in char 3 (p ≠ 3 / non-strange curve).
  - HEURISTIC: Lemma Ess is NO-equivalent via pruning when YES families have Θ(p) points with O(1) tangents (witness means 2.4–13.75, no monotone trend; pruning gave 75/117 essential points at p = 103, cap 10). Not proved.
  - CONDITIONAL, Prop. 5 (robust containment): same counting as the W49-p103-partial-hesse Lemma M / W33 / W38 (repeat). ROUTE TO PROOF: no.
- **Why it stopped:** a proportion lemma at any δ, θ or structure class implies NO_{C−3} by union–averaging (W46 union barrier), so the AGY "containment vs proportion" gap is NO itself. The moment LP sees only (|A|, T(A)), which excludes nothing realisable. The essential version fails in char 3 and is reduced only heuristically.
- **Untried variants:**
  - Prove the pruning reduction for Lemma Ess: independence of k_t tangent events under PGL(3,p) for k_t > 3; a bounded-tangent lemma for (1..C)-sets, separating p prime from char 3. (later: W52-bounded-tangent-lemma — reduced on two classes; smooth Ess false at q = 5^odd.)
  - Outer Galois points (j = 0 cubics) as blockers: from them every line meets E in 0 or 3 points.
  - The window k/(k + C) < φ < 1 − η/C for k fixed and C large.

### W49-prime-T1-normalised — Prime-only N3 of the dual load off the pencils against a group-matched (same orbit instance) null, p = 59..193
- **Wave / dir:** wave 49, `2026-12-13_wave49_prime_t1_normalised/` (memo.md, review.md; scripts/gowers_engine.py, selftest.py, identify_groups.py, run_main.py, run_extra.py, run_char3.py, check_reflection.py, summarise.py; out/main.jsonl, out/summary.md, out/char3.jsonl)
- **Direction:** NO (tests whether prime witnesses carry fixed-order Gowers non-uniformity; executes the W46-exact-u4-u5 untried variant "prime-only T1 statistic with a normalised null")
- **Method & exact parameters:** decision rule pre-registered in memo §1 (author's statement; not verifiable from the files). Exact N3 = |G|‖f‖_{U³}⁸/v⁴ of the dual load on G = F_p² (chart z = 1), split into pencil-collapsed cubes and the rest (N3_rest, primary). All stored witnesses at p ≥ 59 are group-invariant (icosa, Klein, Hesse, hesse_sub, Singer subgroups, kr:3). Null = distinct invariant (1..C)-blocking sets of the same orbit instance from `compute/lsinv` tabu search (same group; subgroup at p = 71, 97; mixture of K_r classes at p = 151, 193), 4–18 per witness; secondary unstructured greedy (0..C) null. 11 usable tests of 19 witnesses (p = 59, 71, 73, 83, 89, 97, 101, 103, 109, 151, 193); 107, 113, 137, 139 untestable, 157..181 not run. Calibration at q = 9, 27 (two-graph, Baer, unital) over F_3^{2r}. About 45 CPU-min; review about 15 CPU-min with an independent engine (autocorrelation form), random even-f test and size-slope test.
- **Outcome:** NULL LEVEL on the 11 testable witnesses (8 of 19 untested). Engine and table values reproduced in review.
  - DATA: |z| ≥ 3 only at p = 97 (+6.5, mismatched null; an unexplained +0.013, not size, not the reflection count) and p = 109 (+3.1, Δ = +0.0012; plausibly a size artefact, witness 5.6% larger than every null). Max |Δ| = 0.013 ≪ 1. ρ3 falls 0.43 → 0.308 (p = 59 → 193), implied by N3 ≈ 3, not independent evidence. Drift: witness in the upper half of its null at 8 of 11 tests; Stouffer ≈ +2.6, inflated by small-n sd; size mismatch (up to 25%) and kissat-vs-tabu sampling untested.
  - Power: the test excludes a prime-only T1 only at δ ≳ (3/|G|)^{1/8} ≈ 0.31–0.43 (S2: δ ≳ p^{−1/4}); smaller δ is untested, not refuted.
  - DATA + HEURISTIC, REPEAT of W44 (predictor 3 + Σc_t⁴ + 3Στ_t⁴, V∞-homology): N3 = 3 + (number of point reflections of h in the chart) + O(10⁻²). The +1 at p = 59, 89, 101 comes from diag(1, −1, 1) ∈ tetra ⊂ icosa; it is generic for any even function (random even f on F_59²: N3 ≈ 4.00 vs 3.00; antipodal cubes 2x + h1 + h2 + h3 = 0). The draft's "solid lower bound N3 ≥ 1" is vacuous (N3 ≥ 1 for every f, W44 Cor 2.1).
  - Controls: Baer q = 9 N3 = 51.9, unital q = 9 N3 = 9.09 (chart-dependent), q = 27 two-graph 4.080 (reproduces W44/W46).
  - Novelty: the group-matched null for Gowers statistics of the dual load was not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered stop: the tested prime witnesses are at null level at detectable strength (δ ≳ 0.3); the only O(1) signal is the generic even-function +1 (W44), shared by the char-3 YES family; with W46 Thm A/B, fixed-order U³ is O(1) on both sides.
- **Untried variants:**
  - An unconditional bound N3 = O_C(1) for all (1..C)-sets (count 8-tuples of S whose dual cube system has rank < 8; X_ε = −B(ε)/A(ε), A, B affine in ε; separate degenerate cubes, the baseline 3 and the +1 for even h). This would give a barrier for every d = 3 T1. (later: W52-N3-barrier-theorem — exact identity, but the completion count is the open ρ₃ → 0.)
  - Subgroup nulls for p = 107, 113, 137, 139 and runs at p = 157..181; size-matched nulls; exact or sampled N4_rest; a chart-averaged N3; a statistic with power at δ ≲ 0.25.
  - Explain the p = 97 excess and the 1/|G|-scale drift (sample kissat solutions of the same instances as the null).

### W50-heavy-pencil-lemma — Heavy-pencil lemma h_4(V) ≥ cp, theory lens: Blokhuis–Brouwer at essential points (Theorems A, B), near-U3 reduction, char-3 insufficiency family (Theorem C)
- **Wave / dir:** wave 50, `2026-12-13_wave50_heavy_pencil_lemma/` (memo.md, review.md, STATUS_STOPPED.md; scripts/hpl.py, hcount.py, test_small.py, analyse_primes.py, check_thmB.py, inS_stats.py, yes_sets.py, translate_family.py; out/). Wave 50 was stopped during deepen: scripts/dp_*.py and out/dp_core.jsonl, out/dp_witness_scan.txt are partial and unreviewed, not cited.
- **Direction:** NO (structure lemma at one pencil); theory companion of W50-heavy-pencil-census.
- **Method & exact parameters:**
  - Split HPL into V ∈ S (essential, WLOG minimal S) and V ∉ S; combined the pencil count with Blokhuis–Brouwer (≥ 2q+1−s tangents at essential points) and with Blokhuis 1994; audited the Rédei / lacunary step; built an insufficiency family T = TG ∪ (TG + (0,1)) in PG(2,3^r).
  - Two checkers sharing the GF tables of hpl.py, plus brute force at q ≤ 27, on the 183 census prime witnesses with p ≤ 211 and on TG / unions at q = 9, 27, 81, 243; R1 controls (3 reps). About 8 CPU-min; review about 6 CPU-min with fully independent code.
- **Outcome:** review verdict GO as a theory/negative entry after R1–R8 (applied); NO-GO as a route.
  - SOLID, near-repeat: Theorem A, (C−2)h_3 ≥ max(q−1, s−q−1) and (C−3)h_4 ≥ max(2q−1−s, s−2q−1) at essential V, every Desarguesian plane; derived from Blokhuis–Brouwer with W14-tangents-identity (T), as in W1-A15 T3 and W42-loweredge-2p. HPL_in(c) can fail only if |s − 2q| ≤ (C−3)cq + 1 (linear band; o(q) only for h_4 = o(q)).
  - SOLID: Theorem B, u(V) = #(lines of load ≠ 3) ≤ 2 + (C−2)h_4(V) at essential V: a small h_4 means a near-U3 centre (W38 shape with O(1) defects). TG attains A and B with equality.
  - SOLID: Theorem C (unconditional via W33-type1n): T is a (1..8)-set of size 4q−3 with h_4 ≥ (q−6)/5 at every point (≈ q/3 measured up to q = 243). Insufficiency only at C ≥ 8 and c ≤ 1/5; an instance of the wave-33 char-3 counting barrier (BARRIERS_INDEX). Prop P2 (h_2 floor via Blokhuis) trivial.
  - HPL_out false at p = 23, 41 (repeat of the census / W47). Corrected (R1): "HPL_in refuted at (11, 5)" is misleading, the W38 U3 point is not essential; essential-point HPL_in has no known prime counterexample (min 0.129p at the p = 31 Hesse set; p ≤ 19 unchecked).
  - DATA: V ∈ S minima mildly above R1 (154/183, median ratio 1.18), inconclusive (R1 non-blocking, all points vs essential points). "Primality enters only through Blokhuis" holds for this chain only and repeats the wave-30 BARRIERS row and W42; Rédei/LS vacuous after Blokhuis (W37 H1, repeat). Remark B1 non-blocking for p ≠ 3 checked only at 5 ≤ p ≤ 43.
  - Novelty: Theorem B's near-U3 form and the explicit Theorem C family were not found in the repo / literature read (short consequences of known results). ROUTE TO PROOF: no.
- **Why it stopped:** essential-point HPL_in reduces, in any characteristic, to excluding near-U3 centres at |S| ≈ 2p, the open W34-c3 two-graph question, which TG realises in char 3; HPL_out is false; and HPL would not give NO without a further prime-only step (Theorem C). Wave 50 then stopped during deepen.
- **Untried variants:**
  - Essential-point HPL_in at p = 7..23: exhaustive / SAT test for a minimal (1..C)-set, C = 5, 6, with an essential V of h_4(V) ≤ 1 (pencil profile fixed: one tangent, one 2-secant, the rest load 3 up to 2 + (C−2)h defects), DRAT for UNSAT, with q = 9, 27 controls that must be SAT; if prime UNSAT vs char-3 SAT, isolate the clause family (a finite form of W34-c3). (Deepen brief, started, stopped, unreviewed.)
  - A prime-only "2-fold Rédei covering" lemma for two-graphs through a point of S with o(p) defective columns; an analogue of Blokhuis–Brouwer for points outside S (Theorem A's role for HPL_out).

### W50-BBB27 — Triangle ABB/BBB classes of Theorem C3 at q = 27: the (1..4)-spectrum of PG(2,27) via Szőnyi–Weiner, symmetric tBBB SAT ansätze, local search
- **Wave / dir:** wave 50, `2026-12-13_wave50_bbb27/` (memo.md, review.md, STATUS_STOPPED.md; scripts/gf.py, gen_tbbb.py, decode.py, check2.py, cpsat_tbbb.py, enum9.py, enum9_classes.py, classify_ls.py, ls27.c, ls27b.c, near27.py, sa27.py, sw27_check.py, watch_cpu.sh; data/)
- **Direction:** characteristic-3 side result (finite window of Theorem C3 at q = 27); continues W42-szonyi-weiner-defect and W47-C3-deepen.
- **Method & exact parameters:**
  - Szőnyi–Weiner arXiv:1901.09649 Property 3.5 checked at q = 27 by exact pigeonhole (holds for δ ≤ 97, fails at 98), giving the Thm 4.3 conclusion for codewords of weight ≤ 97, hence C3 at q = 27.
  - Symmetry reduction of tBBB (Aut fixes the triangle; no torus element; classes τ, ρ, φ, ρφ; Sylow-3 = ⟨ρ, φ⟩).
  - Orbit-compressed CNF (sequential counters), kissat 4.0.4 / CaDiCaL 3.1.0 + drat-trim, CP-SAT cross-model; ⟨ρ⟩ 31 CPU-min per solver, ⟨φ⟩ ≈ 20 min, ⟨ρφ⟩ and ⟨τ⟩ 3 min. q = 9 exhaustive enumeration (768 tBBB sets per triangle, 3 orbits). Local search (74 runs at q = 27, sizes 54–59) with near-miss analysis.
  - About 110 CPU-min (plus about 35 in an interrupted earlier session); review about 35 CPU-min with independent code (own field modulus, CP-SAT model, q = 9 enumeration).
- **Outcome:** review verdict GO as a characteristic-3 side result after R1–R5 (applied); NO-GO as a route.
  - SOLID mod SW Thm 3.6: C3 holds at q = 27, and every (1..4)-set of PG(2,27) has 54 ≤ |S| ≤ 59 (sharpens W42's 53..60). 53 and 60 are excluded because F = 76 is not a support of exactly 3 lines ({79, 81, 82}); the weight principle cannot touch 54–59. 54 and 55 realised (S_A, S_A + B-centre).
  - CERTIFIED (two solvers, DRAT verified, plus two independent CP-SAT models): no ⟨ρ, φ⟩-invariant tBBB at q = 27; hence no tBBB/tABB set with automorphism group of order divisible by 9.
  - DATA: ⟨ρ⟩ UNKNOWN after 1872 s (kissat) and 1869 s (CaDiCaL); ⟨φ⟩, ⟨ρφ⟩, ⟨τ⟩ UNKNOWN; 56–59 undecided. q = 9: 768 tBBB sets on a triangle, stabilisers 6, 2, 3 (confirmed independently). Local search at q = 27 finds only S_A and S_A + B; batch 2 random starts: 13 of 15 end with one violated line (12 a full line), a cost-function artefact; uninformative.
  - Corrected in review: "exactly one of τ, ρ, φ, ρφ" → "at least one"; batch-2 counts; the LSV arXiv:1201.3290 "gap result for q = p²" remark withdrawn (no weight-76 exclusion at q = 27 in the literature read).
  - Novelty: the q = 27 instance of SW 4.3 and the 54–59 window not found in the repo / literature read; may be routine for specialists. ROUTE TO PROOF: no (characteristic 3 only, nothing transfers to primes).
- **Why it stopped:** the order-3 ansätze (252–391 orbit variables) are beyond 30 CPU-min of CDCL; local search is trapped by trivial attractors; everything is characteristic 3.
- **Untried variants:**
  - Order-6 ansätze ⟨ρ, τ⟩ and ⟨φ, τ⟩; cube-and-conquer on the side points for ⟨ρ⟩ / ⟨φ⟩; keep a ⟨ρ, φ⟩ CNF with its DRAT hash in data/.
  - Ansätze for the collinear chain (56, 57) and cBBB4 (58) at q = 27; local search with superlinear overload penalty or full lines forbidden; the q = 81 lift (needs a q = 27 witness).

### W51-b0-p11-finish — B0 at p = 11 (C = 4) finished: all 12 Lemma-P cubes LRAT-UNSAT; consequences; start of the V\*(11) ladder
- **Wave / dir:** wave 51, `2026-12-13_wave51_b0_p11_finish/` (memo.md, review.md; scripts/run_lrat_cubes.py, summarize_all.py, check_cnf_hashes.py, repro_lrat.py, run_binom_recheck.py, gencnf_binom.py, verify_cb5.py, rungs_q11.py, vstar_of_set.py, vstar_upper.py, ladder/cnc3.py; data/lrat_cubes_w51*.jsonl, binom_recheck_w51.jsonl, repro_lrat_w51.jsonl, summary_all.txt, cnf_hash_check.txt, ladder_pilot_q11.jsonl, vstar_klein21.txt)
- **Direction:** NO (lower bound), finite case at one prime; finishes the W48-b0-p11 untried variant "finish cubes 7–11" and starts the W48-v8-close untried variant "V\*(11) ladder".
- **Method & exact parameters:**
  - W45 sequential-counter CNF; the 14 open subcubes of cube 7 and 4 × 55 subcubes of cubes 8–11 ((c, a) = (3, 2..5)); each cube split on its first free column into 55 point pairs.
  - CaDiCaL 3.1.0 `--lrat`, lrat-check; accepted only with VERIFIED, no "NOT", and an empty-clause addition step. Proofs in scratch outside the repo, sha256 recorded, deleted (W51 17.2 GB; W48 + W51 44.7 GB).
  - Cross-check: one subcube per cube 1–11 with the binomial encoding, kissat 4.0.4 and drat-trim (cube 0 done in full in W48). Integrity: all 663 CNF hashes rebuilt; 2 subcubes re-solved.
  - Ladder: rungs from the exact profile table; W48-v8-close `cnc3.py` pilots on both V = 5/3 classes. About 255 CPU-min, at most 3 processes, nice 19, on a loaded shared machine.
- **Outcome:**
  - SOLID: B0 (C = 4) is empty at p = 11. 12/12 cubes, 660/660 subcubes LRAT-verified (W48 426 + W51 234); every cube has at least one subcube re-certified independently (the two pipelines share only Lemma P and the cube definition); 663/663 CNF hashes reproduced; 4/234 W51 records reproduced byte for byte (2 by the reviewer, random picks); a reviewer third encoding gives UNSAT (uncertified) on one subcube. No SAT anywhere.
  - SOLID corollaries: c_B(11) = 5; U2 = U3 = ∅ at q = 11; through every R ∉ S of a (1..4)-set of PG(2,11) at most 10 lines have load 2; 5/3 ≤ V\*(11) ≤ 57/4 (upper bound from Klein's 21-point set). The bound "≤ 10 load-3 lines through a tangent-free R ∈ S" is the W45 pairing lemma applied to Theorem 1, not an independent corollary (review R4).
  - DATA: rung V = 5/3 ((0,10,2,0), (2,10,0,0)) open. 6 recorded pilot cubes, all UNKNOWN (coarse verts-0,1 cubes at 300 s, fine verts-0,1,2 cubes at 120 s); a 7th (c0) was interrupted at 118 CPU-s without a record. Heuristic cost from 1–2 samples per class: ≥ ≈ 64 CPU-h with the coarse family (765 cubes), ≥ ≈ 1285 CPU-h with the fine split (38555 cubes); corrected in review R1–R2 from "≳ 1300 CPU-h, out of reach" and "7 sampled cubes". A plain-SAT generator for (1..4)-sets at q = 11 found nothing in 24 min.
  - Review: GO as certified data after R1–R4, NO-GO as a route. ROUTE TO PROOF: no (lower-edge shape at a single prime, no primality used; the V\* table still does not separate primes from prime powers, V\*(8) = 4).
- **Why it stopped:** B0 decided; the V = 5/3 rung was not closed within this wave's budget (the cube family has no δ normalisation).
- **Untried variants:**
  - Rung V = 5/3 with the δ dichotomy of memo §4.2: either 3 equal-δ columns (Lemma-P cubes plus a 1-point column) or δ exactly 2-to-1 on the 10 two-point columns (rigid perfect-matching branch); start from the coarse family (about 64 CPU-h heuristic), LRAT per cube plus one binomial/kissat cross-check per class.
  - Stronger symmetry breaking for B0 at p = 17. (The cube-level mean subcube times 20, 39, 32, 48, 60 s for a = 1..5 at p = 11 are wall times on a loaded machine, not monotone, and not a scaling measurement; review R3.)
  - The R ∈ S profiles with 11 load-3 lines plus one tangent (σ1; 1,0,11,0), not covered by Theorem 1.

### W51-multicentre-SA2 — R(7, C, 2) at k = 2, 3: degree-2 product LP, RoundingSat profile cubes with VeriPB, q = 11 hunts
- **Wave / dir:** wave 51, `2026-12-13_wave51_multicentre_sa2/` (memo.md, review.md; scripts/sa_lp.py, opb2.py, cubes.py, cp2.py, hunt.py, hunt_b.py, badms.py; out/*.jsonl, out/badms_k2_q*.txt)
- **Direction:** NO (lower bound), restricted shape U2 (≡ U3). Sequel to W48-multicentre-joint; executes its untried variants "tier 2 at k = 2, 3 with a stronger encoding" and "SA on centre-line pairs".
- **Method & exact parameters:**
  - Lemma M (more centres give a stronger relaxation), so k = 2 decides the triangle.
  - Degree-2 product LP (x, z_ab; McCormick; SA level 1 products with centre-line bounds; pairwise products of centre-line bounds; U2 equalities × x_a; tier-2 aggregates), HiGHS, q = 7, k = 1, 2, 3 and the exact problem (24 975 rows). This is not Sherali–Adams level 2.
  - RoundingSat on unary OPB plus redundant identities (Σx = s, per-point incidence identity, Σ C(n_L,2) = C(s,2)), 453 variables / 809 rows; cube-and-conquer over the 16 pencil profiles at the second centre A; W48 units; VeriPB 3.0.2 on the closed cube.
  - CP-SAT hunts (W48 encoding, 1 worker): R(7, triangle, 2) and R(11, triangle, 2) at 900 s; q = 11 cube 0 of k = 2 at 600 s. Bad tier-2 multiset enumeration at q = 7, 11. About 55 CPU-min on a shared machine.
- **Outcome:**
  - SOLID: Lemma M.
  - SOLID as an LP fact: the degree-2 product LP is feasible for k = 1, 2, 3 and for the exact q = 7 U2 problem, so no certificate exists in this LP cone. The LP points are not PSD (minimum eigenvalue ≈ −1.5); LP + PSD moment matrix is numerically feasible (reviewer, Clarabel optimal_inaccurate). Nothing follows for Lasserre in general; a U2-restricted variant of W5-sdp (see also W26-arith-momentLP, W33-sdp-prime-axioms). Corrected in review R1–R3 from "Sherali–Adams level 2" and "no degree-2 SA/Positivstellensatz certificate".
  - SOLID: cube 0 of R(7, {O, A}, 2) (A also U2) UNSAT, RoundingSat 67 s, VeriPB VERIFIED in 4.7 s; the 182 MB proof is an upper bound on certificate size and is not stored (sha256 prefixes only; solver binaries no longer available); reviewer: OPB hash reproduced, redundant and cube rows validated on 19 000 random sets, independent CP-SAT INFEASIBLE in about 9 s (uncertified). Cube 0 is the only cube closed, not shown to be the easiest.
  - NUMERICAL: cubes 1 and 15 TIMEOUT at 420 s, 13 cubes unfinished (reviewer CP-SAT UNKNOWN at 120 s on cubes 1–5). R(7, {O, A}, 2) and R(7, triangle, 2) stay open. q = 11 hunts UNKNOWN; kill condition neither triggered nor refuted.
  - SOLID (enumeration): per-point tier-2 slack grows with q, 5–8 / 29–45 / 53–82 bad multisets at q = 7 / 11 / 13; "weaker by a factor of ~5 at q = 11" is heuristic (R4). Every relaxation is automatically SAT at q = 4, 5, 9, so it cannot separate primes.
  - Review: GO as a partial negative result after R1–R8, NO-GO as a route. ROUTE TO PROOF: no.
- **Why it stopped:** budget (15 of 16 profile cubes open); the degree-2 product LP is feasible even for the exact problem; per-point ingredients weaken as q grows.
- **Untried variants:**
  - CP-SAT with proof logging (VeriPB, or DRAT/LRAT) on cubes 1–15 as a cheap first pass (CP-SAT closes cube 0 in about 9 s against RoundingSat's 67 s); keep OPB and proof files with sha256 and pinned solver versions.
  - Finer cubes for k = 2 (profile at A × loads of the 7 lines through A modulo AGL(1,7)), about 10³ cubes; then the triangle cell for free (Lemma M).
  - Degree-3 products restricted to triples on centre lines; a dedicated DFS over the 2-subsets of the 8 lines through O with tier-2 pruning.

### W51-gap-audit — Strategic gap audit of the attack map (field property × scale × technique × killer), briefs BR-1..BR-7
- **Wave / dir:** wave 51, `2026-12-13_wave51_gap_audit/` (memo.md, review.md; scripts/tfold_aug.py, tfold_c5.py, tfold_ptnull.py, check_q9_43.py, sat_frob.py, zerosum.py, apstrip.py, quadcode.py, renorm.py, plane.py; out/*.txt)
- **Direction:** NO (audit of all NO attempts and the YES side constraining them; empty cells; first falsifiable tests at p ≤ 23 with char-3 controls)
- **Method & exact parameters:**
  - Map: 32 families M1–M32 from BARRIERS_INDEX, TRIED_LOG, PRIOR_ART and the barriers note; 20/32 use a prime property, 12 at the centre of the window. Empty cells E1–E7 with briefs BR-1..BR-7.
  - BR-1: Ball t-fold completion slack σ_t(W) = |W| + τ_t(W) − (t+½)(p+1), exact MILP (HiGHS) on D (loads 2..C−1), U, U₃ of q7, Klein (C = 4) and cap-5 sets at p = 13, 17, 23; char-3 sets S_A(9), S_A(27); 3 random-W controls; CP-SAT check at q = 9.
  - BR-2: CP-SAT (1 worker, 150 s) for involution-invariant (1..4)-sets at q = 25 (Frobenius) and p = 23 (homology), controls q = 9, p = 11.
  - BR-3: zero-sum identity Prop Z at p = 7, 11. BR-4: AP-strip statistic at p = 13..23. BR-5: quadratic load codewords in C_r at q = 5, 7, 9, 11, 27. About 40–45 CPU-min, one core, nice 19.
- **Outcome:**
  - REFUTED (review): BR-1 as a "characteristic detector". D(S_A(q)) at q = 9, 27 is a triangle of full pencils minus two sides; its σ_t values (σ₄ = −2 at q = 9; σ₂, σ₃ = 11, 10 at q = 27 vs random 37–39, 36–38) are those of the bare near-triangle in any plane. 43 = 3q + 2(q−1) at q = 9 is a PG(2,9) effect for q < 13 (not tq + √(tq) + 1, not subfield-type); bare near-triangles at the primes p = 23, 29 show the same ≈ 3.5× gap below random (σ₂ = 9, 12 vs 29–30, 41–43). CP-SAT confirmed the q = 9 value on D only (U FEASIBLE 49, U₃ not run). Prime witnesses on D sit at or above random. BR-1 KILLED entirely.
  - REPEAT: BR-2 q = 25 Frobenius run repeats W30-sumproduct deepen ("baer" class, UNKNOWN 150 s) and overlaps W46-yes-outside-char3; q = 23 and q = 25 UNKNOWN at 150 s, controls SAT.
  - CLOSED: BR-3 (Prop Z identity exact; Z_k depends on the labelled pencil load function, not the multiset, counterexample p = 5; Olson constant of C_p ⊕ C_p ≈ p + √(2p), corrected from O(√p); the char-3 line-locality control is tautological), BR-4 (Prop AP exact; maxima inside the null band 8/8), BR-5 (quadratics not in C_r in 5/5 fields).
  - SOLID: Prop N (κ ≤ 3 at C = 4 for every q; restates W13 Lemma 1). Corrected: lemma D3 needs τ₃(D) < (p+1)/2 + (3p+1−|D|) + 2 (the memo's +1 is sufficient, not equivalent); grid fixed (M2 in Pd×M, M7 in Pz×M, M22 out of Pg×M); "no centre attempt used a non-local functional" narrowed to the t-fold completion number of load-defined derived sets of actual witnesses.
  - The map M1–M32 is kept as an audit: no empty cell with a prime-only signal at the centre. Review: NO-GO as a route, GO as an audit memo after 12 corrections. ROUTE TO PROOF: no.
- **Why it stopped:** no empty cell gives a prime-side signal at the centre; the only non-local inequality tested separates near-triangles of pencils from random line sets in any characteristic.
- **Untried variants:**
  - BR-7 completion functionals (Blokhuis t = 1, Rédei/Szőnyi directions, Szőnyi–Weiner mod p) with the bare near-triangle of full pencils and pencil-degree-matched random line sets as mandatory controls. (later: W55-BR7-completion — CLOSED, every gap reproduced by NT/DM or classical.)
  - BR-6: the R1 lattice at (13, 4) with κ ≤ 3 (Prop N), cube split and budget pre-registered.
  - Lemma D3 (corrected +2 form) and the A2\* alignment lemma ("> 5p/9 aligned directions") tested on the stored prime witnesses and the char-3 S_A sets. (later: W55-D3-lemma — no true instance at primes, q ≤ 9 forced by m₃(q); W55-A2star-alignment — reformulation at C = 4, vacuous at C ≥ 5.)
  - BR-2 at q = 25, 49 with a stronger engine (W30 deepen's "longer runs on q = 25 baer").

### W52-bounded-tangent-lemma — Pruning reduction for essential points on a cubic (W49 Lemma Ess): bijective centres (Prop O), free sets (Prop F), S_A at q = 5^odd
- **Wave / dir:** wave 52, `2026-12-13_wave52_bounded_tangent_lemma/` (memo.md, review.md; scripts/pgs.py, gfq.py, inventory.py, census.py, tangent_hist.py, union_prune.py, prop_o.py, prop_o_q.py, prop_f.py, joint_tangent.py, centres.py, char3.py, sb_scaling.py; out/*.txt)
- **Direction:** NO (essential form of the cubic-proportion lemma); executes the W49-proportion-AGY untried variant "prove the pruning reduction for Lemma Ess"
- **Method & exact parameters:**
  - Inside-line lemma for (X \ D) ∪ E(F_q) (Lemma 0 / Prop N).
  - Prop O: move a point with k tangents to a bijective centre (Fermat outer Galois points, q ≡ 2 mod 3; the cusp of the cuspidal cubic, any q).
  - Prop F: random g ∈ PGL(3,q), sharp 3-transitivity on a pencil, group-law unisecant count, Jensen, collision count.
  - Lemma SA0: origin tangents of the W33 family S_A; S_A at q = 125, 512, 1331.
  - Tangent census and greedy free sets on 92 stored witnesses (p = 11..1229); union + greedy pruning with random smooth Weierstrass cubics; Prop O on all of them; Prop F simultaneous deletion (29 sets); joint tangent probability (3000 trials each); bijective-centre census for Fermat, cuspidal and random smooth cubics at q ≤ 81; char 3: two-graph at q = 9..243; char 2: S_B at q = 8..512.
  - About 3 CPU-min; review about 15 CPU-min with independent GF(p^r)/PG(2,q) code.
- **Outcome:** review verdict NO-GO as a route, GO as a barrier refinement (edits 1–10 applied).
  - SOLID: Prop O (a point with k tangents gives ≥ k Fermat-cubic points each on exactly one tangent, cost C + 3; verified on 92 witnesses, p = 11..1229).
  - SOLID: Corollary BB (with Blokhuis–Brouwer, arXiv 1508.06020 Cor. 6.10): Ess(C+3, δ) on the Fermat cubic at q ≡ 2 mod 3 ⇒ every (1..C)-set has size ≥ (2−δ)q + 2. This lies below the 2p size window, so it reduces only small-size tangent-heavy families.
  - SOLID: Prop F (K ≤ 3, any q, characteristic-free): a 3-free set of size m gives ≥ (1/16 − o(1))·min(m, q/72) essential points. Vacuous on the stored witnesses past p ≈ 250 (3-free sets empty).
  - SOLID but KNOWN in substance: "Theorem 5" (smooth Ess false at q = 5^r, r ≥ 3 odd, C = p + 4; q = 125: ≥ 63 points with exactly one tangent, 64 essential in one greedy order, 66 in the reviewer's; q = 1331: 1068). It is a corollary of W33-type1n (S_A) + Prop O, an instance of W33-synthesis and BARRIERS row 24; it answers the W49 review's q = 5^r question.
  - Corrected: "a proof must use primality" is FALSE as stated. A proof must use a property failing at q = 5^odd with C ≥ 9 (primality, no proper subfield, or p > C − 4); proofs assuming char > C are not excluded. "Char 5 breaks Ess, char 3 does not" is misleading: S_A with Q = 9 also has Θ(q) origin tangents in char 3, which is open only because Prop O has no bijective centre on smooth cubics there. (later: W54-propO-char3 — Fact B3 refutes "no bijective centre in char 3": y² = x³ + a₄x + a₆ with −a₄ a non-square has one; smooth Ess fails in char 3 for C ≥ 7, open for C ∈ {4, 5, 6}.) Cuspidal Ess fails at every non-prime q (not "in every characteristic"). "≤ 3 outer Galois points" holds only for p ≠ 2 (Fermat in char 2 has 4 bijective centres at q = 8, 32).
  - CONDITIONAL: Prop F_K (K > 3) under the joint-monodromy hypothesis H_K; measured probabilities ≥ (2/3)^k (0.0517 vs 0.039 at k = 8, p = 229).
  - DATA: union + pruning gives ≥ 0.4p essential smooth-cubic points in 64/92 runs, ≥ 0.15p in 82/92; mean tangent degree 1.0–2.6 in the minimal sets except p = 797 (one point, k = 30); yield decays roughly like (2/3)^k (data fit); char-3 two-graph k ≈ q/3, pruning collapses to 0 at q = 243.
  - HEURISTIC: pruning saturates at O(log p / f₂) for random-like 2-secant structure.
  - Novelty: Prop O, Prop F and Lemma SA0's tangent count were not found in the repo / literature read. Partial repeats: W33-synthesis, BARRIERS row 24, W33-type1n. ROUTE TO PROOF: no.
- **Why it stopped:** Ess is NO-equivalent on every class the reductions reach; group-law / incidence counting valid for all q with p ≠ 3 cannot prove the smooth form (the q = 5^odd sets realise all its inputs). The unreduced classes U1 (q ≢ 2 mod 3, large tangent degree), U2 (tangent degrees → ∞ but o(p)) and U3 (no linear free set) are again "bounded loads ⇒ structure".
- **Untried variants:**
  - Char > C lane: at q = p³, p ∈ {7, 11, 13}, C ≤ p − 4, search for subfield-free (1..C)-sets with a point on ≥ δq tangents or ≥ δq essential smooth-cubic points (pre-register δ = 0.1). (later: W54-charC-corridor — HIT at q = 169 (r = 2) identical to primes; p³ not decided.)
  - Prop O without bijective centres (k-to-1 or near-bijective centres) in char 3; apply to S_A with Q = 9 at q = 27, 81, 243. (later: W54-propO-char3 — Prop O_gen with conic repair; k-to-1 centres useless.)
  - Tangent-degree growth census at primes on all 264 stored sets (min / median / 10th percentile vs log p, √p, constant), with exact largest K-free subsets by ILP. (later: W54-tangent-census — 265 sets; y_10 ~ √p; K-free ≤ 1 at p ≥ 400.)
  - Prove or refute H_K (Galois group of the K-fold tangent fibre product).
  - A smooth-cubic reduction for p ≡ 1 mod 3; smooth Ess in char 3 with C ≤ 8; cap ≤ 8 in char 5; rigorous S_B pruning asymptotics in char 2. (later: W54-propO-char3 — the first two done: Theorem E′ / Cor BB′ at every q, smooth Ess fails in char 3 for C ≥ 7.)

### W52-N3-barrier-theorem — Exact decomposition of N3 of the dual load; 8-point completion reformulation of "N3 = O_C(1)" / d = 3 T1
- **Wave / dir:** wave 52, `2026-12-13_wave52_n3_barrier_theorem/` (memo.md, review.md; scripts/engine.py, wsum_check.py, xstrata.py, config_check.py, run_witnesses.py, run_char3_strata.py, adversary.py, run_adversary.sh, run_adversary2.sh, baseline.py; out/*.jsonl, out/*.txt)
- **Direction:** NO-route (tries to prove N3 = O_C(1) for every (1..C)-set, which would kill every fixed-order d = 3 T1); executes the W49-prime-T1-normalised untried variant
- **Method & exact parameters:**
  - Fourier / 8-tuple form T = Σ_{P∈S'^8} Σ_{α∈D*(X)} e(−α·Y/p), D(X) = (A + XA)^⊥.
  - Configuration lemma: rank deficiency ⇔ X = −B/A; consistency ⇔ Y = b + mX; d = 1 ⇔ two cubes of lines; completion.
  - Four p⁶-loci (three faces, antipodal) of V = K×K; inclusion–exclusion; stratification of R_gen by d(X) (exhaustive at p = 5, 7).
  - Numerics: exact checks at p = 3, 5, 7; 19 witnesses p = 59..193 with random / conic / cubic / elation controls; char-3 sets q = 9, 27; annealed maximisation of R_gen over (0..C)-sets, s = 5p/2, C = 4, 5, p = 11..47, with a random baseline.
  - About 35 CPU-min, ≤ 2 cores, nice 19; review about 25 CPU-min with independent direct code.
- **Outcome:** review verdict NO-GO as a "barrier theorem" or "reduction"; GO as a NO-route memo (R1–R9 applied).
  - SOLID: Theorem 1, N3 = 3Φ_E + Φ_H − Ω + R_gen, with Φ_E = Σ_xτ_x⁴ (elations), Φ_H = Σ_tc_t⁴ (harmonic homologies, centre V_∞), Ω = 6N2²/|G| − 4Q8 = O(C⁷p⁻⁴ + N2²p⁻²); 1 ≤ Φ_E ≤ N2, 0 ≤ Φ_H ≤ N2 ≤ C²(1 + O(C/p)). Exact; confirmed independently to 12 digits at p = 5, 7. It is an exact form of W44 heuristic H by a standard technique, not found in the repo / literature read (inclusion–exclusion over trivial kernel loci).
  - SOLID with corrected hypothesis: Lemma 2(d) holds for a "7-point system of rank 7" (not "general position"): at most one consistent eighth point; random 7-tuples complete about 50% of the time (16/30 at p = 11).
  - REFORMULATION, not a reduction: "Theorem 4" (now Proposition 4), ρ3⁸ = Comp(S)/(p⁷v⁴) + O_C(1/p); Comp(S) is the d = 1 main term of the same U³ count. "Conjecture B3" (Comp = o(p⁷)) is the open ρ₃ → 0 for (1..C)-sets (Barrier F-energy / LF) renamed. Conditional on the numerical count #{X : d = 2} ≈ 1.2–1.3p⁵ (p = 5, 7, 11).
  - SOLID: Prop 6 (global quadratic phases correlate O(C/√p)); the original proof was incomplete in the rank-1 (ridge) case, rescued by an exact cancellation.
  - DATA: R_gen ∈ [+0.0004, +0.026] on 19 witnesses (computed from the identity); y = x²: p·R_gen ≈ −2 (unexplained); adversary max R_gen 3.66 (p = 11) → 0.0167 (p = 47), random 0.009–0.08; q = 9 Baer N3 = 51.9 explained by W44 periodicity (N3 = 9·N3(G/F₃²)), not by "completion closure"; unital R_gen = 5.25 (cause unknown).
  - Novelty: the exact four-locus form, the completion lemma and the geometric reformulation were not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** every reorganisation of Comp(S) returns to the same completion-equidistribution problem, i.e. "bounded loads ⇒ intermediate-scale structure" (Barrier F-energy / LF; W44 item 6); the inverse-theorem alternative hits W44's T2 gap (Θ(p) points on a conic). Even a proof would only close a route, not bound c(PG(2,p)).
- **Untried variants:**
  - Prove #{X : d(X) = 2} = O(p⁵).
  - Comp(S) = o(p⁷) for S on O(1) curves plus a random part (Lang–Weil on the completion variety); explain the −2/p for conic graphs.
  - Blocking-preserving adversary with double swaps; adversary at p ≥ 53 with a larger budget; chart-averaged Comp(S).

### W53-direction-weights — Direction-dependent partition-of-unity weights: least degree D_min of per-point direction polynomials with all line sums 1
- **Wave / dir:** wave 53, `2026-12-13_wave53_direction_weights/` (memo.md, crosscheck/review.md; scripts/ff.py, geom.py, gelim.c, weights.py, sets.py, run.py, vscan.py, v1extra.py, crosscheck_sympy.py, table.py, t1.py; out/*.jsonl, out/table.md; crosscheck/cc.py, load.py, run_cc.py, extra.py, sympy_check.py and outputs)
- **Direction:** NO (candidate prime-vs-char-3 invariant; pre-registered separation test)
- **Method & exact parameters:**
  - Weights w(P, m) with Σ_{P∈S∩L} w(P, m) = 1 on every affine line L of direction m. Main model: a binary form of degree D per affine point (D_hom, scanned upward, file frame plus 3–4 random frames); nested model with a free vertical value (D_sep); V1 one global polynomial in (x, y, m); V2 lines with |S∩L| ≤ 2 only; V3 coefficients in F_3. Counting null D_cnt = ⌈q(q+1)/|S|⌉ − 1.
  - Sets: char 3 at q = 9 (PG9_c4, three wave-39, three wave-48 additive, Baer, unital) and q = 27 (PG27_c4, four two-graph sets); primes 11..41 (OVERVIEW §4a witnesses plus wave-16 cap-5 sets); q = 25 (PG25_c5, Baer); controls (a line, 2 random minimal blocking sets per q). Degree-0 V-scan over all centres.
  - Gauss–Jordan over table fields, solutions re-substituted; sympy rank cross-check. About 10 CPU-min; independent re-implementation about 5 CPU-min.
- **Outcome:** NO SEPARATION under the pre-registered criterion; all values reproduced exactly by the independent re-implementation.
  - SOLID (elementary, review): solvability ⇔ S blocks the affine lines (Fredholm alternative; C plays no role; D_sep ≤ q − 1, D_hom ≤ q); D_min is monotone under inclusion (any set containing a line, Baer subplane or unital has D = 0, for C up to q + 1); D_hom = 0 is a 0/1-incidence property (all loads ≡ 1 mod p, or signed ±1 weights at p = 3), the known mod-p phenomenon blind beyond C = 2 (W26).
  - DATA: D_min is frame-dependent and not a function of |S| or the line spectrum (q = 13, |S| = 21: D_hom 8, 6, 0); empirically D ≈ 0.965·q(q+1)/|S| − 1.78 (R² 0.93; adding C or a char-3 indicator gives 0.945, C coefficient −0.26, char-3 +0.40). Char 3 is not lower than primes: q = 27 D_hom/q = 0.33 (file frame) / 0.48 (random frames) against 0.15–0.62 at primes; q = 9 small values are forced by square-order substructure.
  - Post hoc, single q: degree-0 V-scan finds a centre V for all 5 q = 27 sets and 0/29 primes (1-mod-3 pencil structure of the construction, not of (1..4)-sets); V1 lower at q = 27 (0.37 vs 0.56 controls), consistent with "low-degree algebraic set".
  - The same limitation applies to rank / interpolation reformulations: maximal rank ⇔ affine blocking, so the cap C is invisible.
  - Novelty: D_min and the elementary lemmas were not found in the repo / literature read. ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered stop (neither half of the separation criterion holds); existence is equivalent to affine blocking and D_min is monotone under adding points, so it cannot be a lower-bound invariant growing with C; nothing in the model uses primality beyond mod-p identities.
- **Untried variants:**
  - q = 81 and q = 49 (no usable coordinatised witness); a weight model that charges F_3-linearised polynomials by their F_3-rank rather than their degree; a frame-free version (minimum over frames).

### W54-propO-char3 — Prop O without bijective centres (Prop O_gen, conic repair), the smooth essential-cubic lemma in characteristic 3, and (deepen) char 3 at C = 4, 5, 6 plus the prime-side test
- **Wave / dir:** wave 54, `2026-12-13_wave54_propo_char3/` (memo.md, review.md, deepen.md, review_deepen.md; scripts/gfq.py, w54.py, centres3.py, propo_char3.py, cap6_try.py, propo_general.py, prime_test.py, deepen_prime.py, deepen_cpsat.py, deepen_transversal.py, deepen_transversal2.py, deepen_alpha.py, deepen_arc.py; out/*.txt)
- **Direction:** NO (essential form of the cubic-proportion lemma, W49 Lemma M = Ess); executes the W52-bounded-tangent-lemma untried variants "Prop O without bijective centres in char 3", "a smooth-cubic reduction for p ≡ 1 mod 3" and "smooth Ess in char 3 with C ≤ 8"; barrier refinement
- **Method & exact parameters:**
  - Prop O_gen: move a high-tangent point t to any centre O ∉ E; tangent images missing E(F_q) are repaired by one point each of a conic through O (+≤ 2 in C); yield = tangent images that are E-unisecants; best of 12–30 random g. Lemma U (averaged group-law unisecant count), Theorem E′, Cor BB′ (Blokhuis–Brouwer, Bull. LMS 18 (1986)).
  - Fact B3 (y² = x³ + a₄x + a₆ in char 3, −a₄ a non-square: bijective centre (0:1:0) in the scripts' (w:x:y) convention) and Lemma T3 (exact tangent degree q/3 in the char-3 two-graph, trace computation).
  - Census of centres over all off-curve points at q = 9, 27, 81 on 2–4 sampled curves per type (sample at 243); review: exhaustive over all smooth Weierstrass models at q = 9 (648) and 27 (18954).
  - Prop O_gen on S_A (x³, x⁹) at q = 9..729 on supersingular j = 0 and ordinary cubics, six deletion orders; cap-6 pruning attempt; q = 25, 49, 625; 26 stored prime witnesses with p ≡ 1 mod 3 (p ≤ 199). About 1 CPU-min; review about 3 CPU-min with independent code.
  - Deepen (B): 17 stored tangent-heavy prime witnesses (p = 101..401, k_max ≥ 0.1p, from the W54 tangent census); routes bij (p ≡ 2 mod 3, y² = x³ + b), a₀ ≤ 3 search (6 curves × 1500 centres), conic repair at the best-a₁ centre; best of 12 g; minimal subsets under 3 deletion orders; pre-registered claim ≥ 0.2p essential smooth-cubic points at cap ≤ C + 5 at p = 401.
  - Deepen (A): full CP-SAT at q = 9, 27 maximising essential points of three cubic classes, C = 4..6; Prop TP (one point per tangent image, a transversal) on the char-3 two-graph at q = 27, 81, 243 (CP-SAT 10–60 s per g), F₃-rational g family (432 maps), over-cap hypergraph at q = 27..729, arc (index-2 coset) variant. About 48 CPU-min; review_deepen about 9 CPU-min with independent code.
- **Outcome:** review verdict GO as a barrier refinement (edits 1–5 applied), NO-GO as a route; review_deepen verdict GO as a barrier refinement after required edits 1–5 (applied), NO-GO as a route.
  - SOLID: Prop O_gen (any centre; cost +3 when a₀(O) ≤ 3, ≤ +5 in general); k-to-1 (Galois-type) centres are useless (a₁ ≤ 3); Lemma U (some centre has a₁ ≥ q/2 − O(√q); the count is W52 Prop F step 1); Theorem E′ (every smooth cubic over every F_q gets ≥ k(1/2 − o(1)) points with exactly one tangent at cap C + 5); Cor BB′ (constant 2δ, all q, but only for sets < 2q).
  - SOLID: Fact B3. Refutes W52's "no smooth cubic has a bijective centre in char 3 at q = 27, 81" (a sampling artefact). Exhaustive over Weierstrass models at q = 9, 27: bijective ⇔ a₂ = 0 and −a₄ a non-square, exactly 1 centre each (caveat: smooth cubics without a rational flex, possible only for ordinary curves with 3 dividing #E(F_q), are not covered).
  - SOLID: Lemma T3 and Theorem C3E: smooth Ess FAILS in char 3 for C ≥ 7 at every q = 3^r, r ≥ 2; every q = p^r (r ≥ 2) fails for C ≥ p + 6. Open for C ∈ {4, 5, 6}.
  - Corrected: "a proof must use primality, or char > C − 6" is FALSE (char 3 with C = 7, 8 and q = 5^odd with C = p + 4, p + 5 violate it). The condition stays primality / no proper subfield / p > C − 4 (W52); char 3 fails exactly from C = p + 4 = 7. Citation corrected: arXiv 1508.06020 is Bishnoi–Clark–Potukuchi–Schmitt, not Blokhuis–Brouwer.
  - Deepen (B) DATA: pre-registered claim PASS at p = 401 (cap 12 = C + 3, 200 points on exactly one tangent, 207–276 essential cubic points in minimal sets), but it is the W52 bijective-centre case (401 ≡ 2 mod 3) and W52 already had 225: not new. At p ≡ 1 mod 3 (p large) no smooth-cubic centre has a₀ ≤ 3 (min a₀ 20 → 97 for p = 103 → 397; review_deepen Weil bound a₀ ≥ (p + 1 − 6√p)/3 − O(1), p₁ ≈ 61), so the a₀ ≤ 3 guarantee is unavailable: guaranteed cost +5, observed +3..+5 (cap C + 3 at p = 103 and 127 G36); repaired yield 0.17–0.30p. All finite: Ess is asymptotic, the remaining hypothesis Ess_pr (§1.4 of deepen.md) is unrefuted and NO-equivalent only on W52-U1 / Prop F classes.
  - Deepen (A) SOLID: Prop TP (elementary, minor novelty), exact load counts of T₃ (N₄ = (q−1)(q−3)/3, N₃ = 2q − 2, N₂ = q), the over-cap criterion at C = 6. DATA: (1..6)-sets with 9 / 23 essential smooth-cubic points at q = 27 / 81 (optimal for their g), yield in [33, 57] for the best g at q = 243 (α(H) ≥ 54 = 0.22q); q = 27 full search: all cubic points essential at C = 6 (q₀ of any char-3 Ess(6) proof is > 27). C = 4: T₃-transversals do not exist at q ≤ 81 (unique 4-secant-free off-T₃ point). HEURISTIC, construction-specific: an o(q) (Θ(√(q log q))) yield at C = 6; the data do not show decay. "The data say smooth Ess(6) does not fail" corrected to "no T₃-based construction shows it failing".
  - Novelty: Prop O_gen with conic repair, Lemma U in this averaged form, Theorem E′, Cor BB′ for all q, Lemma T3 (exact q/3), Theorem C3E, Prop TP and the T₃ load counts were not found in the repo / literature read. Fact B3 is elementary and almost certainly classical (permutation polynomial x³ − ax); the half-cubic arc is classical. ROUTE TO PROOF: no.
- **Why it stopped:** Prop O_gen turns the known non-prime YES families into smooth-cubic Ess counterexamples (char 3 from C ≥ 7), and its only all-q reduction (Cor BB′) concerns sets smaller than 2q. The prime-side test only re-finds W52's finite-p violations, and Ess is asymptotic. Char 3 at C ≤ 6 stays open (T₃-specific, heuristic o(q) yields). The proof condition "primality / no proper subfield / p > C − 4" is unchanged; the "bounded loads ⇒ structure" gap at primes is untouched.
- **Untried variants:**
  - Char 3 at C ∈ {4, 5, 6} beyond T₃: Prop TP on other char-3 cap-4/5 sets (two-graph unions, x⁹ at q = 3^odd with gcd(e, r) = 1 at larger q, GTF), transversals on several cubics sharing O, and a proof that C ≤ 6 forces o(q) essential cubic points (Lemma T3 + the cap-6 obstruction).
  - Exact α(H) at q = 729, 2187 to test the √(q log q) law; a general proof of the C = 4 non-existence of T₃-transversals (needs only the uniqueness of the 4-secant-free point).
  - Ess_pr at primes: the essential-cubic test near the lower edge (|S| ≤ 2.2q) at p ∈ [100, 400]; a k_max census of stored prime witnesses (max over pruning orders, controlling for C).

### W54-charC-corridor — Char > C lane: tangent concentration and essential smooth-cubic points at p > C (HIT at r = 2, deviation from the lens' r = 3)
- **Wave / dir:** wave 54, `2026-12-13_wave54_charc_corridor/` (memo.md, review.md; scripts/dset.py, hc_singer.c, ls_light.c, cubic_prep.py, verify.py, run_all.sh; out/results.txt, run1331.txt, run343.txt, kf_limit.txt, witnesses/)
- **Direction:** NO (test of the W52-review "char > C" escape for a bounded concentration lemma BCL / smooth Ess); data plus elementary lemmas; executes the W52-bounded-tangent-lemma untried variant "char > C lane"
- **Method & exact parameters:**
  - Singer models of PG(2,q) for q = 113, 121, 127, 167, 169, 173, 343, 1331, 2197; difference sets checked for full planarity.
  - Hard-cap weighted tabu search (the W38 tl.c move on implicit Singer lines) with forced tangents at a point (kf ≈ 0.1/0.2/0.3/0.5/0.7q), and forced essential Fermat-cubic points (m ≈ 0.1–0.7q, each with a frozen tangent line); seed 1, 10–20 s per run; prime controls next to every prime power; pre-registered δ = 0.1.
  - p³ runs: q = 1331 at C = 7, 10–13 (60 s, one seed), q = 2197 at C = 9, q = 343 at C = 9–11.
  - Facts F1–F6 (lane emptiness at p = 7, sublines, Szőnyi 1 mod p, Blokhuis–Brouwer, column bound, moment-blindness). Independent FFT verification of the stored sets. About 25 CPU-min; review about 4 CPU-min with independent trace-defined Desarguesian code.
- **Outcome:** review verdict GO as a DATA / NO entry after R1–R9 (applied), NO-GO as a route.
  - DATA: pre-registered HIT at r = 2 in the strong lane at q = 13², C = 9 = p − 4, verified independently: (T) a (1..9)-set of 676 points with a point on 85 = 0.503q tangents (minimal reduction 672 points, k = 85 kept); (E) a (1..9)-set of 723 points with 119 = 0.704q essential Fermat-cubic points (minimal reduction 714 points, all 119 kept). Both sit at the F5 column bound and match the prime controls 167, 173 (0.509q, 0.701q) and W52 prime data; q = 121, C = 8: 0.30q and 0.50q, as at 113, 127. (E) has little discriminating power at |S| ≈ 4.3q (714/723 points essential).
  - The hit kills nothing that prime data had not already killed (controls for (T); W52 union + pruning up to p = 1229 for (E)), except proofs restricted to non-prime q. No p² versus prime difference.
  - The p³ case is NOT decided: the strong lane is empty at p = 7 (F1), but the lane p > C (C ≤ 6) at q = 343 is untested; at q = 1331, 2197 only a single-seed 60-s search (≈ 10⁵ iterations) was run (q = 1331, C = 10: 20620 uncovered lines), a budget artefact, not a frontier measurement.
  - SOLID: F1; F2 (C ≤ p excludes complete F_p-sublines, hence full subgeometries / Baer subplanes / F_p-linear Rédei sets; partial pieces are not excluded; "F2 excludes all subfield pieces" was overclaimed); F3 (|S| ≥ 3(q+1)/2, mod Szőnyi); F4 (BCL(C, δ) ⇒ |S| ≥ (2−δ)q + 2, mod Blokhuis–Brouwer; = W52 Cor BB without Prop O); F5 (column bound, trivial; "it explains every failure" relabelled data / heuristic); F6 solid for the first two load moments and LPs on the load distribution, the SDP / type-based part is heuristic.
  - Novelty: the forced-tangent concentration ≈ 0.5q at primes and p² and the p³ budget numbers were not found in the repo / literature read; forced-(E) at primes repeats W52 union + pruning in substance. ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered hit at r = 2; concentration is identical at primes and prime squares; an asymptotic char > C proof of BCL / Ess must contain the open lower-edge theorem (F4) and a non-moment structure input (the standing "bounded loads ⇒ structure" gap). The literal p³ question was not decided at the budget used.
- **Untried variants:**
  - Weak lane C ≤ 10 at q = 1331 with ≥ 8 seeds and ≥ 30 min per cap, starting from the run that left 20620 uncovered lines; then the pre-registered (T)/(E) tests at δ = 0.1.
  - q = 17³ = 4913 (C ≤ 13) with a faster or symmetric search; the lane C ≤ 6 at q = 343; torus- or Frobenius-invariant searches at q = 1331, 2197; Prop O transfer in the lane at q ≡ 2 mod 3 (first case 11³).
  - Concentration and (E) near the lower edge (|S| ≤ 2.2–2.5q, C = 7, 8, 9) at primes p ∈ [100, 400] and q = 121, 169, against |S|/q and the F5 bound.

### W55-D3-lemma — Corrected D3 lemma (Ball t = 3 completion of the defect set D) at the C = 4 centre
- **Wave / dir:** wave 55, `2026-12-13_wave55_d3_lemma/` (memo.md, review.md; scripts/plane.py, gen_sets.py, d3_eval.py, d3_tail.py, d3_w19.py, m3.py, m3_q9_sat.py; out/*.txt)
- **Direction:** NO (C = 4, W1-A05 + Ball + Lemma Q; wave-51 gap audit §5.2 with the review's +2 correction); partial repeat of W51-gap-audit (BR-1, §5.2)
- **Method & exact parameters:**
  - D3 (+2 form): σ₃(D) = |D| + τ₃(D) − 3.5(p+1) < 0 for D = lines of load 2 or 3 of a (1..4)-set; meaningful only for p ≥ p₀ beyond the largest prime with a (1..4)-set.
  - τ₂, τ₃, τ₄ of D by HiGHS ILP (only τ₃ certified exact) on 46 (1..4)-set instances (fewer distinct): q = 5 (1), 7 (5 stored + 27 CP-SAT, s = 12..20, three seeds per size), 8 (4 W19 profiles), 9 (S_A(9), W19 s = 19, 20, 22, unital, Baer; W19_q9_0 duplicates S_A(9)), 11 (Klein), 16 (W19), 27 (S_A).
  - Uniform-dual tail statistic E⁺ = Σ(d−3)⁺ with random-W controls; line-demand bounds; m₃(q) ILP at q = 5, 7; CP-SAT for m₃(9) ≤ 34 (300 s, UNKNOWN). About 55 core-min, nice 19; review about 15 core-min with independent code and Braun's tables.
- **Outcome:** review verdict GO as a barrier refinement of BARRIERS row 159 (BR-1) after R1–R8, NO-GO as a route.
  - SOLID mod Ball, REPEAT (Prop 1 = W51 Prop B / W37 Result A): σ₃(W) ≥ 0 for every line set at primes p ≥ 7, so D3 has no true instance at primes where (1..4)-sets exist. "Equivalent to NO" was over-interpreted: it holds for the last step of every proof by contradiction and does not show circularity.
  - SOLID (Lemma 2a, Prop 2): D(S_A(3^h)) = pencils at V, H, O minus the sides VH, HO (|D| = 3q − 2) for every h (extends the wave-51 review's q = 9, 27 description, with a proof); τ₃ ≥ q, so σ₃ ≥ q/2 − 5.5 and D3 fails on the char-3 family for q ≥ 27 (exact σ₃ = 1, 10 at q = 9, 27; |D| + τ₃ = 4q).
  - SOLID, folklore/elementary (Prop 3, Lemma N): Σd = f(q+1), Σd(d−1) = f(f−1); D3 ⇒ E⁺ < (q² + 8q + 1)/2 (never binding, E⁺/N 0.00–0.60); deficient points are near-(1,4) pencils.
  - FORCED (review, Braun arXiv 1808.02702 Table 1): m₃(5, 7, 8, 9) = 20, 28, 31, 36, so σ₃(W) ≥ −1, 0, −0.5, +1 for every W. Every q ≤ 9 verdict follows from m₃(q) alone: the two "holds" cases (q = 5 σ₃ = −1; q = 8, s = 23, σ₃ = −0.5, +2 form only) and every q = 9 failure. The memo's "q = 9 unital / Baer open" was FALSE: m₃(9) = 36, so D3 fails there (σ₃ = 1).
  - DATA, set-specific: Klein σ₃ = 7, q = 16 σ₃ ∈ [7.5, 13.5] (corrected from [8.5, 14.5]), S_A(27) σ₃ = 10 (q7, Klein, S_A(27) repeat W51 §5.2 "Distance"). q = 7: σ₃ = 0 at the window ends, 1–2 at the centre (weak data: ≤ 3 seeds per size, probable isomorphic duplicates).
  - ROUTE TO PROOF: no.
- **Why it stopped:** no true instance at primes (Ball), and the covering step must use a property that S_A(3^h) lacks (Prop 2); no prime-only structure theorem ("bounded loads ⇒ structure") is available.
- **Untried variants:**
  - Exact-m_r guard: put Braun's exact m_r(2,q) (q ≤ 9) and best bounds for q = 11, 13, 16 in src as a mandatory lookup; recompute floors m_t(q) − (t + ½)(q + 1), t = 2..5; re-audit earlier completion verdicts for ones forced by m_t(q) alone.
  - Prime-only two-pencil exclusion for D(S) ("no two pencils each with ≥ (1 − ε)(p+1) lines of D"), via Lemma N plus moments, and whether it implies a Ball contradiction at C = 4.
  - The q = 8 Ball-violating 23-set as a char-2 detector with near-triangle controls; the t = 4 ladder at q = 11, 13 with certified τ₄.

### W55-A2star-alignment — Alignment lemma for Theorem A2* at primes: logical status, admissibility = heavy pencils, census on 129 prime witnesses, char-3/char-5 controls, relaxations, direction-polynomial proof attempt
- **Wave / dir:** wave 55, `2026-12-13_wave55_a2star_alignment/` (memo.md, review.md; scripts/a2core.py, run_witnesses.py, run_q9all.py, validate_w40.py, vcheck.py, summarise.py, pls_nm.c, relax_sa.c, relax_check.py; out/census.jsonl, census_table.md, census_q9all.jsonl, census_prime.log, nearmiss/, relax/)
- **Direction:** NO (lower bound) via W40 Theorem A2*; target lemma "centre (1..C)-set ⇒ > 5p/9 aligned directions"; executes the W51-gap-audit untried variant; reduction + census + proof attempt
- **Method & exact parameters:**
  - Props 1, 2, 4 and Cor 3 from n − 1 = ε + k[n = C] and Theorem A2*. V-independence of alignment checked on 373 lines (q = 7, 11, 13).
  - Census on 129 stored prime witnesses p ≤ 139 (a selection: results/q7–q19, W3 sporadic C = 6 files only, W4/W15 orbit sets, sweep p41–p139, W22 torus, W47, W50, W49 G36, the 26 W52 trivial-stabiliser sets; 39 of the 91 W3-sporadic files omitted). Loads verified on all lines; largest equal-degree and admissible classes on all lines; exact cofactor-free maximum aligned set (W40 recursion, Newton up to level 14 for q > 50) on 80 sampled lines per set; d0 = 0 classes skipped by the script. Null model with re-drawn defect intercepts. W40 maxima reproduced.
  - Controls: S_A(9), S_A(27), S_A(25) (x ↦ x⁵, C = 6), all 24 stored q = 9 sets. Own C = 4 near-misses p = 13..43 (pls copy, 15 s, 2 seeds). One-line relaxations at p = 31 by annealing (nM ≤ 24 free; heavy constant v_4 = 7, 8).
  - About 32 CPU-min, nice 19, ≤ 2 processes; review about 12 CPU-min with independent GF(q), chart and exact alignment search.
- **Outcome:** review verdict NO-GO as a route, GO as a barrier memo after R1–R10.
  - SOLID, tautological (Prop 1): at C = 4, "aligned > B on some line" ⟺ no (1..4)-set of that size (A2* / vacuous): a reformulation of non-existence, not a weaker statement, untestable at p ≥ 13. The literal 5p/9 form implies NO only for d0 = o(p) (B ≥ p(1+2β)(5−2β)/9 at d0 = βp).
  - SOLID, partial repeat (Prop 2, Cor 3): d_m = e − (C−1)v_C(m); classes are v_C-level sets; A2 admissible iff v_C ≥ (e−p+2)/(C−2) (fraction (C−1)(C−4)/(C−2)² of the maximum at the centre). Overlaps W40 Prop E (f = (e−d0)/k) and W37-recombine ("A2 vacuous for C ≥ 5"). Prop 4 (trivial): the lemma forces > B points of one line with identical v_4.
  - DATA, corrected: "125/129 below 5p/9" FALSE; ≤ 124/129 (p23_C6_s49 has 13 > 12.78 on line (10,5,1); 12 sets checked on sampled lines only). Omitted witnesses (all group-invariant, below the centre): hesse_p7_C4 4 > 3.89, A5/icosa_p11_C5 9 > 6.11, hesse_p13_C5 9 > 7.22, icosa_p31_C7 25 > 17.2, hesse_p31_C8 24 > 17.2. "aligned/B ≤ 0.509" FALSE: Klein 0.80 at d0 = 0, hesse_p31_C8 0.538, A2* equality at d0 = 0 for hesse_p7_C4 and hesse_p13_C5. "No admissible direction for C ≥ 7" holds only on the 45 census sets (p ≥ 59). No A2* violation anywhere. Kill met only at C ≥ 5 and below the centre; at the C = 4 centre q7_cap4 satisfies the literal lemma (4 > 3.89). Trivial-stabiliser sets: aligned ≤ 6, null ≤ 4.
  - DATA, formal: char 3 S_A(27) 26/26, S_A(9) 8/8, 18 of 19 q = 9 sets aligned on whole classes; char 5 S_A(25) (C = 6, rel −1.14) 24/24 at d0 = 14. "Admissible / above B" is formal only (q in place of p; no class at q = 9, 25, 27 is admissible); S_A(25) is an instance of W40 Prop C3. Near-misses ≤ 5 vs null ≤ 4. Relaxations with 6–8 heavy constant-class directions: aligned 2–3 = null; annealing failed beyond (search failure).
  - SOLID identities + HEURISTIC completeness (proof attempt): subresultant lift of G_m = E_mΨ_m³ needs > (d0+f)(d0+f+1) ≈ p²/9 directions; power sums give one free weight only by W40 Prop F (DATA); cubic characters of F_{p²} re-encode loads mod 3 (no-route and W45 link heuristic; the character sum is trivial by Weil at e ≈ p); Frobenius lifting needs char ∣ C − 1; primality enters only through Newton up to h < p.
  - Novelty: the exact admissibility threshold and the line pencil-uniform shape (Prop 4) were not found in the repo / literature read; the rest overlaps W37/W40. ROUTE TO PROOF: no.
- **Why it stopped:** at C = 4 the lemma is a reformulation of non-existence with no mechanism that proves it; at C ≥ 5 A2 is vacuous at the centre (W37). Prime data are at the null level except group-invariant sets. The direction-polynomial lift has no prime-p mechanism (nonlinear cube variety; about p²/9 specialisations needed).
- **Untried variants:**
  - Prop 4 shape SAT: a (1..4)-set at p = 13, 17, 19 with some line carrying more than (p+1+2d0)(5p+2−2d0)/(9(p+1)) points sharing one value of v_4 (CP-SAT, symmetry breaking on the line, S_A(9), S_A(27) positive controls).
  - Corrected census on all lines, with d0 = 0 classes and all 91 W3-sporadic files (168 stored prime witnesses), max aligned/B over (line, class), group-invariant vs trivial-stabiliser sets against a degree-matched null.
  - Cofactor (u ≤ 1) alignment on the p ≥ 23 symmetric C = 6 sets; a better solver for the one-line heavy constant-class relaxation at p = 31..61 with nM > B.

### W55-BR7-completion — Completion functionals for Blokhuis (t = 1), Szőnyi directions, Szőnyi–Weiner mod p, with NT and degree-matched controls
- **Wave / dir:** wave 55, `2026-12-13_wave55_br7_completion/` (memo.md, review.md; scripts/common.py, plane.py, f1_blokhuis.py, f2_directions.py, f3_bounds.py, f3_szonyi_weiner.py; out/f1_*.txt, f2_*.txt, f3_*.txt)
- **Direction:** NO (wave-51 brief BR-7, cell E7)
- **Method & exact parameters:**
  - F1: σ_add = |W| + β − 1.5(q+1) (β = cheapest addition to a nontrivial dual blocking set) and σ_in = μ − 1.5(q+1) (μ = smallest nontrivial dual blocking subset of W), for W ∈ {T_j, D, T≥2, T≤2}.
  - F2: σ_dir(N) = 2N − 3 − ν_N, ν_N = largest non-collinear k ≤ q subset of S∖ℓ with directions in an N-set; 4 sampled lines ℓ, N ≈ (C+4)/2 … (q+1)/2; collinear U excluded only on lines with > 2N − 3 points.
  - F3: δ_SW = point-weight distance to a k-mod-r multiset (counting lower bound, explicit upper bounds; exact ILP attempted at q = 7, 180 s, [6, 57]).
  - Sets: witnesses q = 7, 11 (Klein), 13, 17, 19, 23, 29 (Singer); S_A(9), Baer(9), unital(9), S_A(27). Controls: NT (near-triangle of pencils and its point dual), NTm, RW, DM (degree-histogram annealed). HiGHS MILP, 6–10 s per call, about 60 core-min; review about 5 core-min with independent code.
- **Outcome:** CLOSED (BR-7). Review verdict GO as a closure memo after edits 1–9, NO-GO as a route.
  - REPEAT, trivial (Prop 0): slack ≥ 0 at primes for every object, so a BR-7 lemma has no true instance at primes (W55-D3 Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1); not by itself a proof of circularity.
  - CLASSICAL (Prop D2): the graph of x³ in S_A(3^h) determines exactly the nonzero squares, σ_dir((q−1)/2) = −4: the Rédei-type x^p example (Blokhuis–Ball–Brouwer–Storme–Szőnyi 1999), already in W31 and W35.
  - SOLID, trivial, not found in the repo / literature read: Prop T (μ(T₁(S)) ≥ |S|; the T₁ gap has the witness farther from tightness than DM, never a signal), F3(c) δ_SW(NT) ≤ 3, and the exact two-pencil control σ_add = q/2 − 1.5 (= 12 for S_A(27) T₃). F3(b) repeats W47 Prop 3.1 / W42 Prop D.
  - DATA: at primes the witnesses equal DM within 0–3 on σ_add (Klein T₄ 3 vs 5 with DM unmatched) and equal RW/DM on σ_dir. Char 3: D(S_A(27)) = NT; Baer(9) −2 is Bruen's bound, and its L1 = 0 DM control is forced to be a Baer subplane (not independent). F2 at q = 9 is uninformative (every set violates); the S_A(27) −4 is explained by construction (D2), not control-killed; computed σ_dir may be below the true value for N ≤ (C+3)/2.
  - F3: Szőnyi–Weiner is NOT prime-specific (arXiv 1901.09649 Thm 1.1, all q > 17) and vacuous at primes by W42 Cor D1. The F3 prime comparison is between histogram-determined counting bounds (DM equal by construction); no exact prime δ_SW is known. "NT minimal" FALSE: Baer, unital and DM-Baer give δ_SW = 0 < 3.
  - ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered kill: every gap is reproduced by NT or DM, is a size identity, or is a classical char-3 mechanism (Bruen, x³ Rédei example, 4 ≡ 1 mod 3); no prime witness is closer to completion-tightness than its control, so no stability theorem gets an input. All completion functionals tried separate char ≤ C from char > C, never primes from prime powers.
- **Untried variants:** exact F2 at p = 17..29 with longer runs and a full collinear exclusion; completion to nontrivial blocking sets with a bounded-multiplicity restriction (the cap C imposed on the completion); non-Desarguesian planes of order 9, 16, 25, 27 as a prime / prime-power detector for these functionals.

### W59-S1-torus — Split-torus-invariant (1..C)-sets with index or width unbounded: moment theorem, exact j0(C) certificate, growth, robust and small-width forms
- **Wave / dir:** wave 59, `2026-12-13_wave59_s1_torus_invariant/` (memo.md, review.md, deepen.md, review_deepen.md; scripts/, out/); includes its deepening
- **Direction:** NO (Strategy 1, structured class: sets invariant under H = H_{s,t}^{(e)}, the index-e subgroup of {diag(a^s, a^t, 1)}), restricted-class result
- **Method & exact parameters:**
  - AGY (Asgarli–Ghioca–Yip, arXiv:2510.15332, DCC 94 (2026) 217) Thms 1.2, 1.3, 1.4, 3.1 re-read first; the case e, t both bounded (≤ Ce + 3 reflexive curves of degree t, p > t) is AGY's and not claimed.
  - Theorem A (|H| ≤ C(p−1), H ≅ Z_a × Z_b with b ≤ C, cyclic H = H_{s,t}^{(e)}); generic-line factorial moments of invariant sets via characters of F_p^*/(F_p^*)^e, free torus action, trinomial monodromy S_t and S_t^k (W28 K*3, completed in deepen.md by Lemmas M1, M2; M1 classical in substance, S. D. Cohen 1980), Riemann–Hurwitz 2g−2+N ≤ (j+2)t^j, non-degeneracy Lemma N (j ≤ 2t−1; exact degeneracy at j = 2t).
  - Exact cyclic-polytope certificate for j0(C), C = 4..14 (reviewer: HiGHS grid + independent sympy facet certificate); Bonferroni growth (Theorem D); Hamming-robust form R* (with W59-S2-conjecture Lemma R + R2); fractional profiles (Theorem E); non-Poisson LP with profile moments for t = 2, 3 (Theorem F, Hausdorff outer relaxation, HiGHS, μ-grid 0.01 / 0.002).
  - Tests: p = 1009, 2521 (s,t) ∈ {(1,3), (1,4), (2,5), (1,6)}, e up to 40; scaling p = 601..5881; 24 character sums at p = 397, 733; q = 9, 27, 31, 37, 243 two-curve sets; CP-SAT least cap over cyclic torus groups at p = 31..61 and q = 9, 27 (uncertified). About 65 min, one core.
- **Outcome:**
  - SOLID: Theorem B, |M_j − μ^j| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2} for j ≤ t, p > t, p ≥ (2j+3)² (K*3 completed; review_deepen.md confirmed). Exact j0(C) = 4 (C = 4..7), 6 (8..11), 8 (12..14), confirmed by two independent methods (closes the W28 C = 11 gap).
  - SOLID: Cor. C, no H-invariant (1..C)-set for C ≤ 14 when j0(C) ≤ t and t^{j0}e^{j0−1} ≤ p^{1/2−ε}, p ≥ p0; Theorem D, cap ≥ min{(t−1)/ℯ², (1/25) log p / log(te log p), (p−1)/(et)}; Theorem R* (no (1..C)-set within δ(C)p of an invariant set); Theorem E (t = 2 covers C ≤ 7, t = 3 covers C ≤ 11 for thin profiles); Prop. B+ (moments to 2t with an additive-energy term).
  - SOLID (numerical certificate): Theorem F, t = 2: no (1..4)-set (e ≤ p^{1/6}); t = 3: no (1..6)-set (e ≤ p^{1/6}), no (1..7)-set (e ≤ p^{1/8}); the residual (three whole cubics) is AGY's class, closed by the proof of AGY Thm 3.1 (Entin) or Lemma M2 + W (density 1/27). Reviewer LP margins 0.009–0.036.
  - Prop. 3M (structure only): for p^{1/6} ≤ e ≤ p^{1/4−ε}t^{−3/2}, an invariant (1..4)-set has the q = 27 law (2/3)δ₁ + (1/3)δ₄.
  - REFUTED (review): "only H_{1,3}-type groups carry cap-4 sets at q = 27": {y = ±cx⁵} ∪ V (H_{1,5}, tame) and {y² = ±cx⁵} ∪ V (H_{2,5}) are also (1..4)-sets (55 points, generic law {1: 468, 4: 208}); they are not blocking at q = 243 (9680 empty lines each), a Frobenius-twist coincidence at n = 26. Two-graph monodromy is AGL(1,3) ≅ S_3, not Z/3.
  - Review corrections applied: K*3 label, (j+4)t^j genus bound, Prop. S attribution (scheme of W28 §4), M_4 coefficient 3μm_3, general base points, Thm F residual cites the proof of Thm 3.1, Thm D (t−1)/ℯ².
  - Novelty: Theorem B and the window results not found in the repo / literature read; the moment-LP + Bonferroni scheme is W28 §4 Prop. S. Only survivor of wave 59: a restricted-class theorem, not a route to proof.
- **Why it stopped:** finished for the class. |H| ≤ p^{3/4} (p^{5/6} for t ≥ 4, C ≥ 5), widths 2, 3 at e ≫ p^{1/6}, and t ≥ p^{1/8} need e-uniform moments; no bridge from general (1..C)-sets to the class (S2-AI ≡ NO_C).
- **Untried variants:** exact (rational) certification of the Theorem F LP; j = 2t+1 for t = 2; Katz-type monodromy of the Kummer family over class tuples; |H| ≤ p^{5/6} with completed sums (Deligne on the full product variety); a written restricted-class note citing AGY (later: W59b-S1-torus-extend lowered the index loss).

### W59b-S1-torus-extend — Split-torus invariant sets: index loss e^{j−1} → e^{(j−2)/2}τ^j, profile windows, Hypothesis SR
- **Wave / dir:** wave 59, second round (recorded as W59b; the memo calls it W60-S1-torus-extend), `2026-12-13_wave59_s1_torus_invariant/` (deepen2.md, review_deepen2.md; scripts/deepen2_*.py, out/deepen2_*.txt)
- **Direction:** NO (Strategy 1, structured class), restricted-class result
- **Method & exact parameters:**
  - AGY v2 re-read (Thms 1.2, 1.3, 1.4, 3.1, Entin Thm 3.2, §5: the translate pencil y z^{d−1} = x^d − αz^d, unipotent, not torus).
  - Review fixes of deepen.md written out (§3); index loss lowered by Parseval on the coset characters for the two free positions of the constrained sum (Lemma C), spread τ = Σ_c √(β_c(1−β_c))/μ ≤ √e; Prop. L (exact for single-orbit profiles).
  - Hypothesis SR tested by exact class-tuple counts at p = 1009, 2521, 4201, (s,t) ∈ {(1,3), (1,4), (2,5)}, j = 3, 4, e ≤ 63; q = 9, 27, 31 controls. Under 2 min, one core.
- **Outcome:**
  - SOLID: Theorem B♭, |M_j − μ^j| ≤ 5(j+4)t^j(1 + Φ_j)μ^j p^{−1/2}, Φ_j ≤ e^{−1}(1 + √e τ)^j (use the min with Theorem B: for single-class profiles B♭ alone is weaker). C♭: profiles with β_c ≥ e^{−a} have window 12t⁴e^{1+2a} ≤ p^{1/2−ε} at C ≤ 7, t ≥ 4; a = 1/4 gives |H| ≥ p^{2/3}t^{8/3}. D♭, F♭, R*♭ likewise.
  - SOLID: Prop. L, the triangle-inequality method gains nothing on one-orbit-per-curve profiles (exactly (e^{j−1} − 1)μ^j).
  - HEURISTIC: Hypothesis SR_j would give loss e^{(j−1)/2} for every profile (implication solid). Data: dispersion 0.56–2.42, flat in e; max deviation ≤ 8.3√mean as an average of maxima (single tuples up to ≈ 10; review). Bound μ^jΦ_j within a factor 1.0–2.2 of the exact W_j (review correction of "1.0–1.3").
  - q = 27: the H_{1,3}, H_{1,5} two-curve sets have e = 1, τ = 0, B♭ = B, vacuous (≥ 1455 at j = 3); M_3 = M_4 = 7.385 against 8, 16. Failing step: Lemma M1 (char > t, prime field).
  - Review: AGY Thm 1.4 inference softened (its blocking unions are translates, not torus orbits); vertex (1:0:0) handled through the proof of Thm 3.1 or Lemma M2. Bounded t with boundedly many curves met is AGY's class (subset monotonicity), not claimed. ROUTE TO PROOF: no.
- **Why it stopped:** thin profiles (one H-orbit per curve), which the S2 bridge would produce, need cancellation between different twisted character sums (SR), i.e. joint equidistribution of growing families of Kummer sheaves; not available.
- **Untried variants:** prove SR_3 by a second-moment / sheaf-independence argument on X × X; Katz-type monodromy of the Kummer family; Singer analogue of Lemma C (needs a Singer moment theorem first).

### W59-S1-singer — Singer-subgroup-invariant sets: size bound (Theorem A), curve avoidance (Theorem B), window emptiness, exact table
- **Wave / dir:** wave 59, `2026-12-13_wave59_s1_singer_invariant/` (memo.md, review.md; scripts/, data/)
- **Direction:** NO (Strategy 1, structured class K_Singer), with data
- **Method & exact parameters:**
  - Coset-union model T + mZ_N; AGY Thms 1.2, 1.3, 3.1 re-read first (0 hits for Singer, torus, cyclic, subgroup, invariant).
  - Theorem A (maxL ≥ (q+d)/(q+1), plus Bhatia–Davis); Lemma E (Eisenstein-norm divisibility d₁ | a² − ab + b²) and Theorem B (gcd/Bezout telescoping); e_min by rank mod p on 40 pairs, p ≤ 79, d ≤ 250.
  - CP-SAT min cap over all T for every m | N with m ≤ 2p+2, primes 5..400 (175 instances, 20 s each), and q = 9, 27, 81 (60 s); divisor-window statistics for primes ≤ 10⁵. About 35 min, one core.
- **Outcome:**
  - SOLID, known in substance: Theorem A, C ≥ (1 − o(1))d/q (the size bound; W1-A16(C), W56 Cor 2a).
  - SOLID: Theorem B, sharpened in review: an orbit of a Singer subgroup of order d lies on no curve of degree < √d (first version √(d/3); hexagon |a|, |b|, |a−b| ≤ e). With A16(B), √d ≤ e_min ≲ √(4d/3). So ℓδ ≥ √d for any covering by ℓ curves of degree ≤ δ: the class is outside AGY's for d → ∞. Not found in the repo / literature read. Gives no bound on C.
  - COMPUTED: exact Singer min caps p ≤ 400, m ≤ 2p+2 (163/175 optimal; reviewer brute force agrees on 8 instances); q = 9 min 4 (Baer m = 7, Kestenband m = 13); q = 27 class empty (N = 757 prime); q = 81 ≥ 8 for m ≤ 91, m = 511, 949 unresolved.
  - Window empty (no divisor of p²+p+1 in [√p, N/√p]) for about 36% of primes in [10⁴, 10⁵]; N prime or 3·prime for 14.5%.
  - REFUTED: "Singer structure explains c(PG(2,3^r)) = 4" (r = 3, 5; r = 4 modulo m = 511, 949; true at q = 9); "K_Singer alone can be Strategy 2's class".
  - ROUTE TO PROOF: no.
- **Why it stopped:** the proved regime is the size regime; the window d ≤ Cq needs W28 Conjecture J; the class is empty on a large set of primes and at q = 27.
- **Untried variants:** close the factor 2/√3 in Theorem B; a torus analogue of Theorem B to delimit AGY for K_torus; resolve q = 81, m = 511, 949 with a certified run; check whether K_Singer ∪ K_torus is non-empty at every prime (divisors of p−1, p+1, p²+p+1 together) (later: W59b-S1-singer-moments for the moment theorem).

### W59b-S1-singer-moments — Singer moment theorem: unconditional only in the size regime; sandwiched between forms of Conjecture J in the window
- **Wave / dir:** wave 59, second round (recorded as W59b; the memo calls it W60-S1-singer-moments), `2026-12-13_wave59_s1_singer_invariant/` (deepen2.md, review_deepen2.md; scripts/deepen2_*.py, scripts/review2_*.py, data/deepen2_*.txt)
- **Direction:** NO (Strategy 1, structured class K_Singer), moment input for chain CH
- **Method & exact parameters:**
  - AGY v2 re-read first. Exact moment formula M_j = Σ_r C(j,r)ρ^{j−r}(q+1−r)_{j−r}W_r (Möbius over set partitions, Gauss sums over F_{q³}); |V_r| ≤ r!(q+1)^{r/2}; ℓ¹/ℓ² bound; Möbius inversion over subsets of T for the relation with Conjecture J; Stickelberger / Hasse–Davenport / subfield flags (Lemma P).
  - Numerics: formula (7 cases), SM bound (1824 sets, p ≤ 1500), window deviations (118 pairs (p, m), p ≤ 68491), q = 9, 81, 243 controls. About 6 min. Reviewer: independent log-table model for q = 4..128 incl. 9, 27, 81, primes 7..137.
- **Outcome:**
  - SOLID: Theorem SM, explicit, all prime powers, all j; Poisson moments to order j whenever m ≤ q^{j/(2j−2)−ε} (d, m unbounded). Cor. SM2: that range is inside the size regime, so the j0 certificate excludes nothing new. Cor. T0 (size regime, robust). Lemma Z: no 1-dimensional F_q-subtori, so no analogue of torus Lemma N.
  - REFORMULATION, corrected in review: Prop. E is J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}, not an equivalence (MT sees only A(h) + A(−h)).
  - SOLID: Lemma P, no semiprimitive (−1 ∈ ⟨p⟩) / lift / subfield degeneracies at primes (direct purity test: 0 of 33384 pairs p ≤ 127); COMPUTED: they occur at q = 9, 81 (Baer m = 73: M₃ = 9.86 against μ³ = 1.42). q = 27: no proper non-trivial Singer subgroup.
  - HEURISTIC: window deviations at the Poisson sampling scale, consistent with J. ROUTE TO PROOF: no.
- **Why it stopped:** in the window the moment theorem needs Conjecture J (cyclotomic numbers of order ≍ q over F_{q³}, beyond Weil; no tool, W29); for d = o(q) more than J.
- **Untried variants:** J for the k = 2 maximum over shifts only (one-parameter Fermat-type family); exploit L(qx) = L(x); averaging over patterns for d = o(q); J statistics of the unflagged window subgroups at q = 3^9 and q = 3^10.

### W59-S1-robust — Almost-invariant sets: stability version of Strategy 1 (torus subgroups)
- **Wave / dir:** wave 59, `2026-12-13_wave59_s1_almost_invariant/` (memo.md, review.md; scripts/, out/)
- **Direction:** NO (structured class, stability form for the Strategy-2 bridge)
- **Method & exact parameters:** notions compared (Hamming d_1(S,H), energy E_H, L² mass; L1 factor 4; approximate stabilisers L2 via Kneser); one-sided S1 = Bonferroni on S1-torus Theorem B + counting; two-sided S2 = facet functionals of the moment polytope + Cauchy–Schwarz on bad lines; constants Z_r(K), ρ(C). Tests: orbit-level least violation (CP-SAT, 6 s) for H_{1,3}, H_{1,4}, H_{1,5}, e ∈ {1, 2, 5}, C ∈ {4, 6}, p = 31, 61, 101, 151; q = 9, 27, 243 controls; point-level CP-SAT at p = 31; energies of 58 stored prime witnesses (p ≤ 103). About 35 min.
- **Outcome:**
  - SOLID given S1-torus Theorem B: S1 (no cap; Z_7(2) = 0.130, Z_9(3) = 0.037, Z_13(4) = 0.016), not found in the repo / literature read; S2 (δ0 = 0.0218, 0.0162, 0.0094, 0.0017 for C = 4..7), a repeat in substance of W59-S2-conjecture Lemma R + R2 (which hold in the wider range t ≥ j0).
  - R1, R2 elementary; R3 (correlation barrier, E_H ≥ (1−o(1))/(e(c+t))) a repeat in substance of the union barrier (W46, W49-proportion-AGY Thm 1, W59-S2-conjecture Prop U); it yields NO_{C−t} only.
  - Review: the bridge conjecture is equivalent to NO_C (same vacuity as W59-S2-bridge Prop R). §8.2 misstated: the table bounds only the distance to torus+vertex invariant sets (side orbits excluded); with side orbits the p = 31 optimum drops from V = 135 to 27 (vacuous at p ≤ 61). §8.3: 4 full-order exceptions (p = 7, 11, 19, 53), 22 for |H| ≥ √p; the S1/S2 range is empty at p ≤ 103, so the witness data say nothing about the conjecture.
  - q = 27: H_{1,5}, H_{1,8} cap-4 sets exist with two vertices (54 points); Frobenius twist at n = 26. ROUTE TO PROOF: no.
- **Why it stopped:** finished; the bridge needs Hamming closeness at scale δ0(C)p, which cannot be weakened to correlation (R3) and is equivalent to NO_C.
- **Untried variants:** S1/S2 for widths 2, 3 at large index (deepen.md Theorem E/F give the moments); Singer version once a Singer moment theorem exists; witness energies over all tori; certified versions of the p = 31, 61 optima with side orbits allowed.

### W59-S2-conjecture — Strategy 2: structure conjecture S2-AI and the chain CH to NO
- **Wave / dir:** wave 59, `2026-12-13_wave59_s2_conjecture_chain/` (memo.md, review.md; scripts/, out/, review_scripts/)
- **Direction:** NO (Strategy 2: conjecture + Strategy 1 ⇒ c(PG(2,p)) → ∞), reformulation
- **Method & exact parameters:** triage of candidate conjectures (density increment, correlation, H-energy, fixed-η and o(1)-almost invariance, existential symmetrisation V5) for split-torus subgroups (wide t > C; window j0(C) ≤ t ≤ C, e ≤ p^γ) and Singer subgroups; Prop U (union into K), Lemma Z, majority rounding with exact cap (Lemma R), robust Cor. C by compactness (Lemma R2), Lemma W (j0(C) ≤ C). Checks: CP-SAT invariant (1..4)/(1..5)-sets for t = 4..8 at q = 9, 27, 81, 243, 729 and p = 31..101 (e ≤ 3, uncertified); LP margins ξ*(C), C = 4..12; 60-digit test of j0(C) ≤ C for odd C ≤ 41. About 6 min.
- **Outcome:**
  - SOLID: Theorem CH, S2-AI(C) ⇒ no (1..C)-set for p large. Review: it works with the constant tolerance η*(C) = ξ(C)/(2C(C+1)), ξ(4) = 3/8 (S2-AI*), and it is the rigorous completion of the S1-torus memo §8 robustness sketch. Lemma R (exact-cap and missed-line bounds not found in the repo; rounding folklore), Lemma R2, Lemma W (even C proved, odd C ≤ 41 computed), Prop U (repeat of W49 Thm 1).
  - REFORMULATION: by Lemma R + R2, S2-AI(C) and S2-AI*(C) are equivalent to NO_C for p large. "Fixed η is as hard as NO" holds only for tolerances independent of C.
  - q = 3^r: fails under the tame (char > t) reading (width-4 groups wild in char 3); unrestricted reading not established; at q = 27 the class is empty (4⁴ > √27). Review CP-SAT: q = 27 width 4 at e = 1, 2 INFEASIBLE; H_{1,5}, H_{2,5}, H_{1,8}, H_{1,3} carry (1..4)-sets.
  - Review: BARRIERS row numbers in the memo were shifted by +9 (cite by wave id); Cor. Z2 sketch level. ROUTE TO PROOF: no.
- **Why it stopped:** the chain is complete; the conjecture is NO_C in another form, has no mechanism, and finite-p witnesses (bounded or trivial stabilisers) are far from almost-symmetry.
- **Untried variants:** existential version V5 (c_K(p) vs c(p)) at more primes; a Singer analogue of Lemma R2 (needs Conjecture J); Lemma R2 for wild groups in characteristic 3.

### W59-S2-bridge — The increment bridge "bounded loads ⇒ structure in K": transfer identities, Theorem A barrier, robust bridge RB
- **Wave / dir:** wave 59, `2026-12-13_wave59_s2_increment_bridge/` (memo.md, review.md; scripts/, out/, review_scripts/)
- **Direction:** NO (Strategy 2 bridge), reduction + barrier + data
- **Method & exact parameters:** Singer model (loads = correlation with a perfect difference set) and torus model (Jacobi multipliers); transfer identities between the H-energy of S and the H-variance of the loads; Parseval calibration against W59-S1-robust R2/R3; Theorem A (random sets with κ = 3 ln q, Chernoff, fixed-point structure of PGL(3,q), union bound over q⁸ elements); Prop. P from W2-amplif; Prop. R from W59-S1-robust S1(i). Controls: q = 9 Singer cosets, q = 27 two-graph set, primes with p²+p+1 prime (< 10⁵). Numerics p = 5..23 identities, overlaps at p = 31, 61, 101, 151 and 6 witnesses p = 7..19. About 6 CPU-min.
- **Outcome:**
  - SOLID: transfer identity (Singer), two-sided torus version (degenerate mass ≤ 3C/(p−1) of the total mass of f; review wording); Cor. B (torus version sketch). Lemma W corrected: automatic correlation is E_H ≥ 1/|H|.
  - SOLID, elementary: Theorem A, a (1..⌈12 ln q⌉)-set with d_1(S,H) ≥ (3/4 − o(1)) q ln q for every nontrivial H ≤ PGL(3,q); any δp-closeness bridge needs p₀(C) ≥ e^{C/12}/2. Not found in the repo / literature read.
  - REPEAT: Prop. P = W2-amplif in substance. REFORMULATION: Prop. R, RB(C) ⇔ X_C (same vacuity as W59-S1-robust, W33 S*, W38 X_K), conditional on S1(i) ⇐ torus Theorem B.
  - REFUTED (review): "the bridge need not use primality": RB with the class K^{(1)} is false at q = 3^r (two-graph sets ≈ 2q away; 1.992q at q = 243), so any proof of RB must be prime-sensitive.
  - COMPUTED: 704/9590 primes < 10⁵ have p²+p+1 prime (Singer part of K empty). ROUTE TO PROOF: no.
- **Why it stopped:** the bridge reduces to X_C and needs an inverse theorem "non-Poisson load law ⇒ 99%-periodic load colouring" that must use primality; no mechanism.
- **Untried variants:** test RB on near-optimal cap-C sets at p ≈ 300–1000 from a stronger optimiser; improve the constant 12 in Theorem A (alteration); line-side energy increments for the load colouring (later: W59b-S2-bridge-weakest for the weakest inverse statement).

### W59b-S2-bridge-weakest — Weakest inverse statement for the bridge; emptiness collapse; the 1% split; Frobenius window sets
- **Wave / dir:** wave 59, second round (recorded as W59b; the memo calls it W60-S2-bridge-weakest), `2026-12-13_wave59_s2_increment_bridge/` (deepen2.md, review_deepen2.md; scripts_deepen2/, out_deepen2/, review_scripts_deepen2/)
- **Direction:** NO (Strategy 2 bridge); meta-theorem, reduction, char-3 control, data
- **Method & exact parameters:** bridges as pairs (hypothesis class, conclusion) with a Strategy-1 partner; logic M1–M3; kill line from W59-S1-robust S1(i); ladder from W1-A13 Thm 1 and W2-amplif; Singer variance-fraction identity; R3 against the j0 values; Frobenius two-graph sets y = x^{3^k}, gx^{3^k} at q = 9, 27, 243; annealing (skew + 3·overload) at q = 7..19, 27 with C = 3, 4, symmetry statistics over the diagonal torus and 1500–3000 random PGL elements. About 25 CPU-min.
- **Outcome:**
  - SOLID (logic): with a proved partner no inverse statement is weaker than NO_C; every bridge whose partner kills the conclusion on its class is a nonexistence statement.
  - Corrected (review): every Q_C^{(g)}, 1 ≤ g ≤ C+2, lies between NO_{C+1} and NO_C; the weakest is Q_C^{(1)}, not Q_C^{(C+2)}; none is known to be equivalent to NO_C.
  - SOLID: F1, Σ_ℓ(L − P_H L)² = q|S|(1 − E_H), for any collineation group; F2 orbit fill; F3, the R3 barrier is vacuous for 4 ≤ C ≤ 9 in the window.
  - OBSERVATION (downgraded from a theorem): NO_C = Q1% ∧ S1% (1% energy on window tori, middle range random level < η < 1 − δ0/(4C)); both halves open; G(c) holds only on the S2 sub-window with a strict ε-threshold.
  - Prop. T: Frobenius two-graph sets are (1..4)-sets invariant under H_{1,3^k}, width up to √q (sets already in the repo: W25-nondesarguesian §3, W33 Thm A; only the window-shape remark is not found in the repo). Q1% false at q = 3^r proved only for diagonal tori (conjugates at random level numerically).
  - DATA: no torus symmetry in near-minimisers at p ≤ 19; review found 8 skew lines at q = 13, C = 4 (table: 9). ROUTE TO PROOF: no.
- **Why it stopped:** the only non-reformulation split needs the open middle-energy Strategy-1 theorem S1% and an inverse theorem Q1% with no mechanism, which fails (in analogue) at q = 3^r.
- **Untried variants:** S1%(C, η) at C = 4..7 by mixed moments (Theorem B on the invariant part, cap on the rest) or an LP over (L_U, L_rest); δ0(C) for C = 8, 9; the conjugate-torus repair of Q1% at q = 3^r (Bezout + stabiliser); Singer analogue of Prop. T at q = 3^{2r}.

### W60-monodromy-check — Independent verification of Lemmas M1, M2, N, W and Theorem B (torus monodromy), extension to F_q
- **Wave / dir:** wave 60, `2026-12-13_wave60_monodromy_check/` (memo.md, review.md; scripts/, out/, review_scripts/)
- **Direction:** NO (structured class, Strategy 1), verification
- **Method & exact parameters:** proof of M1/M2/W/N and Theorem B (W59 torus deepen.md §2–3, base point of deepen2 §3.2) rewritten from scratch: normal form σ^s = κγ, f = Z^t + Z^{t−s}, Lüroth/critical-value indecomposability, Jordan, descent, branch point w*/κ, Newton polygons, Goursat with distinct transposition branch points, tame Riemann–Hurwitz, Weil for Kummer sums, valuation argument over γ = 0 (ramification index s(t−s)). Chebotarev (Fix, sign) statistics with own GF(p^r) code (cheb.c) at p = 1009, 4001, 10007, 30011, (s,t) ∈ {(1,2), (1,3), (2,3), (1,4), (3,4), (1,5), (2,5)}, k = 1..3 curves (93 runs), and q = 3^2..3^9, 5^2..5^5; 2088 character sums T(c, m) at p = 3001, 4001; sympy checks of discriminants, critical values and Newton data for t ≤ 8. Review: own GF(p^r) code (branch locus, loads at q = 27, 243, p | s collapse, Weyl images, Lemma N sums at p = 61, 73). About 12 CPU-min plus 3 for the review.
- **Outcome:**
  - SOLID (third independent pass after W59 deepen.md and review_deepen.md): M1, M2, W, N and Theorem B with constant 5(j+4) (3(j+4) suffices for q ≥ 49).
  - SOLID: everything holds over F_q with char ∤ st(t−s); the condition is sharp, including p | s (review: disc = cκ^aγ^b; b odd gives a shared F̄(√γ), so M2 fails; b even puts the group in A_t, so M1 fails).
  - SOLID after review completion: every tame representation of H_{1,3}^{(e)} over F_{3^r} (unit multiples, Weyl images (2,3), (−1,2), index-e subgroups) has width > n/(3e); the error is ≥ n^{j−1}/(3^j√q), vacuous for j ≥ 2.
  - REPEAT: the q = 3^r mechanism (common quadratic resolvent, sign correlation −1 for r odd and +1 for r even, loads {1,4}) is W59 torus deepen.md §7; not in the repo before are the exact sign-correlation and TV numerics (TV to the index-2 coset 0.0256 → 0.0001 at q = 27 → 6561).
  - Second failure mode at q = 27 (review): tame H_{1,5}-invariant (1..4)-sets satisfy every lemma; only the quantitative threshold fails.
  - DATA: primes TV/random-baseline ≤ 1.13, |sign corr| ≤ 0.003; branch locus exactly {w*/κ}. AGY constants "not explicit"; AGY Remark 3.3 (p ∤ d−1) covers only nonsingular curves, so the char ∤ st(t−s) refinement is outside it. ROUTE TO PROOF: no.
- **Why it stopped:** finished (verification). It supports only the restricted torus class; the S2 bridge is untouched (equivalent to NO_C).
- **Untried variants:** Lemma N at j = 2t+1 beyond the padded solutions; Katz-type monodromy of the Kummer family over class tuples (Hypothesis SR); exact rational certificate for the W59 Theorem F LP.

### W60-torus-narrow — Split-torus-invariant sets of every width t ≥ 2 at large index: root-product law ν, Theorems G, G′, G_rob (includes deepening)
- **Wave / dir:** wave 60, `2026-12-13_wave60_torus_narrow/` (memo.md, review.md, deepen.md, review_deepen.md; scripts/, out/, deepen_scripts/, deepen_out/, review_scripts/, review_deepen_scripts/)
- **Direction:** NO (structured class, Strategy 1)
- **Method & exact parameters:** Lemma N extended to all j (degenerate characters = constant exponents on full curves with zero sum, Vieta product of roots); coupled root-product model ν (uniform line class r, uniform Frobenius in S_t per curve, classes uniform on a hyperplane); Theorem B∞ (all factorial moments of ν up to 5(j+4)t^je^{j−1}μ^jp^{−1/2}); Lemma Z (ν(0) ≥ exp(−κ_tμ)); even Bonferroni of length J = 2⌈C/2⌉. Tests: exact load laws at p = 1009, 2521, (s,t) ∈ {(1,2), (1,3), (2,3)}, e ∈ {12, 36, 60}, 5 profile types; truncated LP over profile families (J = 3..C, C ≤ 7); char-3 control q = 9, 27, 243 and p = 1009, 3001. Deepen: explicit P0(C,t,e), least-p table (t = 2, 3, 5, C = 4..8, e = 1..10⁴), G′ threshold L0 = 203.24, Lemma Bon exact (J ≤ 40 symbolic, C ≤ 60 integer), Lemma Z uniform in t by argument (chord slope of ln, derangement partial sums), field tests q = 9, 27, p = 31, 61, 211, 1009. Under 10 CPU-min in all.
- **Outcome:**
  - SOLID (restricted class): Lemma N∞, ν, B∞, Lemma Z with κ_t ≤ (3/2) ln 3 = 1.6479 for every t ≥ 2; Theorem G (no invariant (1..C)-set for every width t ≥ 2 when C < (p−1)/(et) and p ≥ P0, e.g. least p = 10^{24.5} at t = 2, C = 4, e = 100); Theorem G′ (p ≥ ℯ^{203.3}, every t ≥ 2: cap ≥ min{(1/5) log p / log(te log p), (p−1)/(et)}, Theorem D's (t−1)/ℯ² term removed); G_rob with tolerance η(C) = ℯ^{−1.648C′}/(5C(C+1)), uniform in t.
  - AGY: bounded-e entries (p0 = 10^{12.9} at t = 2, C = 4, e = 1; e = 10) are AGY's class, effective constants only; beyond AGY only e → ∞ (curves met ≫ log p); AGY's c₀ is not explicit, so no specific column is certified beyond AGY.
  - REFUTED (review): memo §7 "char > t", "wild inertia" for (1,5) in characteristic 3, "wrong even asymptotically". The hypothesis is char ∤ st(t−s); (1,5) in char 3 is tame and its failure is pre-asymptotic (P(0) = 0.165 at q = 243, 0.115 at 2187, against ν(0) = 0.134).
  - Corrected: H_{2,3} is conjugate to H_{1,3} (two width classes, not "60 independent runs"); "Theorem F stronger" only for C = 5..7; C′ = C(p−1)/(p−2). Review_deepen: at q = 27 {y = ±x⁵} is {y = ±x³} in other coordinates (coordinate cycle; Weyl class depends on t mod 13), so the cap-4 set fails via H_{1,3} (M1/M2) and via a conjugate of H_{1,5} (threshold only, Err_4 ≈ 4.7·10³).
  - DATA: TV(measured, ν) 0.0018–0.029; p = 1009 P(0) against ν(0): 0.2500/0.2500 (t = 2), 0.1131/0.1111 (t = 3), 0.1429/0.1344 (t = 5), 0.0794/0.0819 (e = 3, nine conics). ROUTE TO PROOF: no.
- **Why it stopped:** finished for the class (S1 only); the S2 bridge (equivalent to NO_C), |H| ≤ p^{1−1/(2J−2)}, widths ≥ p^{1/(2J)} and Singer subgroups are untouched. Merge text ("Narrow widths", §10A of deepen.md) is ready for the torus note.
- **Untried variants:** minimal J at t = 2, 3 (is J = 4 enough for C = 5?); B♭ applied to B∞ for spread profiles; an analogue of ν for Singer subgroups (needs a Singer Lemma N).

### W60-torus-small — Torus subgroups of small order |H| ≤ p^{5/6}: planted-line Theorem P, completed sums, one-sided certificates
- **Wave / dir:** wave 60, `2026-12-13_wave60_torus_small_order/` (memo.md, review.md; scripts/, out/)
- **Direction:** NO (structured class, Strategy 1), barrier + reduction below Theorem B's window
- **Method & exact parameters:** H = H_{s,t}^{(e)}, |H| = (p−1)/e ≤ p^{5/6}. Completed sums (Weil/Deligne on the product variety mod the free torus action; per-twist sharpness by Parseval; BGK; Stepanov-type bounds of Garcia–Voloch / Heath-Brown–Konyagin / Corvaja–Zannier type via M_j ≤ e^{j−1}μ^j max N/n). Planted construction: H-saturation of k points of one generic line. LP scans (HiGHS, grid 2·10⁻³) of one-sided moment patterns on {1..C}, C = 4..14. Line-count identity for (1..4)-sets. Lemma A (H-invariant curves of degree < m/t are sides or orbit curves). Exact generic-line moments at p = 241, 1009, 2017, 4001, q = 9, 27; greedy minimisation of M_4 over invariant sets at p = 241, 1009, 4001. About 30 CPU-min.
- **Outcome:**
  - SOLID barrier: Theorem P, M_j(H·X) ≥ m(k)_j/n², so cap-free two-sided j-th moment bounds fail for e^{j−1} ≥ (1+3η)n, i.e. |H| ≲ p^{(j−2)/(j−1)} (p^{2/3} at j = 4), as a sufficient condition; sparse planting blocks the Hamming-robust forms at the same threshold. Review: an explicit set-level witness of W59 torus deepen2 §4.1 (Prop. L) and §4.5 (SR must fail once e^{j−1} ≫ p^{1+2δ}); "exact threshold" and "SR_j optimal" overclaimed.
  - SOLID: 2(t₂+t₃) + (s−2q−2)² = 4q+s for (1..4)-sets, generic law (2/3)δ₁ + (1/3)δ₄ + O(q^{−1/2}); Lemma A.
  - OVERCLAIMED (review): "the needed pattern is M_3 ≤, M_4 ≥ for C = 5..7, alternating for C = 8..14" holds only for certificates using moments j ≤ j0; a lower bound on M_{C+1} alone excludes every C and is never blocked by planting (it restates the target). "(U3) not blocked by planting" holds for single-line planting only; t ≥ 4 is needed wherever "(L4) alone" appears.
  - Wrong witness (review): the q = 27 cap-4 sets have M_4/μ⁴ = 0.540 > 1/2; the right q = 27 witnesses against (L4) are invariant whole-curve pairs (M_4/μ⁴ ≈ 0.29–0.35).
  - Completed sums do not go below p^{5/6} (M3 only from p^{3/4}); §4(a) "p·T" reads "n·T"; the Corvaja–Zannier step is conditional on a non-degeneracy not checked. DATA: planted moments exceed the proven bound (heuristic prediction off by up to ~35% when e^{j−1} ≈ n); random invariant sets Poisson within 5% up to j = 4; greedy deficit trend confounded with search effort. ROUTE TO PROOF: no.
- **Why it stopped:** in the window the per-tuple expected counts are < 1; completed sums are cap-free and per-twist sharp; the remaining targets (U3) M_3 ≤ (1+η)μ³ and (L4) M_4 ≥ (1−η)μ⁴ at |H| ≥ p^{1/2+ε} have no mechanism and would only enlarge the class K (S2 still equivalent to NO_C).
- **Untried variants:** (L4) for t ≥ 4 via Lemma A plus a Stepanov/sum-product argument on H-orbits (proposed for wave 61); multi-line (K_{k,r}) planting against (U3); exact certificates for the C = 11..14 LP rows.

### W60-singer-J — Conjecture J / Singer moments in the window: not provable with current tools; one-orbit statement (A_C); Singer track closed
- **Wave / dir:** wave 60, `2026-12-13_wave60_singer_moments/` (memo.md, review.md; scripts/, out/)
- **Direction:** NO (Strategy 1, class K_Singer), input for chain CH
- **Method & exact parameters:** scope reduction (d ≥ q^{1+ε} lies in the size regime); single-orbit reduction (Lemma 3.1: L* ≥ C+1 excludes all invariant sets); LP for diagonal moment certificates on {0..C} (C = 3..10, λ ∈ [0.5, 6], slack 0 and 2%); obstruction analysis (Deligne dimension count, Katz/FFK, Galois-orbit height via the splitting of p in Q(ζ_m)^{⟨p⟩}, arc inverse theorem); Parseval for all orders (exact checks at 5 (q,m), i = 3..5); stress test at 226 window pairs, 84 primes 2207..99721, J_3 over all or ≥ 10⁶ sampled patterns, J_4 over ~10⁶, Z_3..Z_6, L*; controls p = 7..373, q = 9, 27, 81, 243. About 17 CPU-min; review about 6 with independent code.
- **Outcome:**
  - Not proved: J, J^{(0)}, (A_C). Every window input is a thin-family Gauss/Jacobi phase statement over F_{p³} needing a saving q^{j/2−1}.
  - SOLID, known in substance: d ≥ q^{1+ε} adds nothing; the Singer link needs only (A_C) "no H-orbit is a C-arc"; diagonal moments up to order C cannot certify (A_C) for λ ≤ 1 (truncated Poisson).
  - SOLID (routine Stickelberger-type fact): h(g/√p) = (1/4) log p, so Bilu-type tools fail; it does not separate primes from q = p^r, r odd.
  - Corrected (review): J^dist and J^full were conflated; the stress test measures J^dist_{3,4} and the diagonal only; at the Baer subgroup of q = 81 J^full fails (Z_3/main = 7.2, Z_5/main = 262) but J^dist_3 holds (0.003).
  - REPEAT (review): the arc inverse theorem applied to a (1..C)-set plus the W33 Closure Lemma gives NO_C (S*⁺), so it is not a weaker input (W30-dichotomy, W33-synthesis, W33-nie-adapt); (A_C) fails for every C ≥ 2 at square q (Kestenband, L* = 2 at q = 9, 81). The all-order mean square was sketched in W29 §4.1 (exact formula and integer checks here).
  - COMPUTED: J_3 max|dev|/main ∝ p^{−0.503}, J_4 exponent −0.488; L* ≥ 5 at every sampled pair p ≥ 2207 (but (A_3) fails at p = 61, 67, 79); q = 27, 243 have no window subgroup (N(27) = 757 prime). ROUTE TO PROOF: no.
- **Why it stopped:** no tool for thin-family Gauss-sum phases (Weil/Deligne stop at m ≤ q^{1/2}; Katz/FFK unknown for 2-dimensional tori; Bilu needs height → 0; Stepanov one-sided); the chain still needs S2 (equivalent to NO_C). Singer track CLOSED as a route.
- **Untried variants:** mixed repeated-class patterns of J^full (e.g. Σ_c (L(c))₂L(c+h)); exact rational certificates for the j₁ table; Stickelberger plus Galois structure of the single orbit for a one-sided bound on Z_3. (The arc inverse theorem is not an untried route to (A_C): it implies NO_C.)

### W60-inverse-algebraic — Algebraic inverse statements "bounded loads ⇒ low interpolation degree": classification, collapses, Question A
- **Wave / dir:** wave 60, `2026-12-13_wave60_inverse_algebraic/` (memo.md, review.md; scripts/, out/)
- **Direction:** NO (Strategy 2, inverse half), algebraic angle; no-go classification + data
- **Method & exact parameters:** interpolation degree D_0(S) and robust D_δ(S); chain with the skew-line count of AGY Thm 3.1 (bounded degree); sparse random addition (r = p^{1−ε} uniform points: loads ≤ ⌊2/ε⌋, D_0 > p^θ for ε < 1−2θ); union with k conics; interpolation tautology; torus-window degree bound; Segre-type deficiency (reduced and with multiplicities); exact GF(q) ranks on 66 stored sets (p = 5..103, q = 9, 27) with random controls; RANSAC conic/cubic richness (3000 samples); skew lines of yz² = ±x³ at q = 9, 25, 27, 49, p = 29..101; greedy K-arcs K = 2, 3, 4, 6, p = 31..199. About 30 CPU-min.
- **Outcome:**
  - KNOWN (review): Theorem A (Q_alg(C; D, δ) ⇒ NO_C) is a repeat of the W33-synthesis Closure Lemma (3^{−D/3} in place of 3^{−k}); Cor. A′ is the W33-synthesis vacuity (S*(C) ⇔ NO_C at large p).
  - SOLID: Theorem B, exact inverse statements at degree p^θ, θ < 1/2 fixed, imply NO for a smaller cap (Q^ex_θ(C + 1 + ⌊2/(1−2θ)⌋) ⇒ NO_C; k = 2 for bounded degree).
  - Corrected (review): Prop. C threshold 2C′/⌊(C−C′)/2⌋, vacuous (δ ≥ 1) for C ≤ 21 with C′ = 4; Prop. D vacuous only for degree bounds ≥ √(2C(p+1)); Prop. E is an upper bound (R* class in degree ≤ 3 + 2Cp^{1/6}).
  - FALSE (review): "exactly one zone" — at least three zones remain (robust degree p^θ; bounded degree with δ_AGY ≤ δ < min(1, 2C′/⌊(C−C′)/2⌋); degree in [p^{1/2−o(1)}, √(2Cp))), all hanging on Question-A-type statements (are linear-size K-arcs algebraic?), open; Prop. G kills only δ < η/(2(C′+K)).
  - Overstated (review): "S2 true in characteristic 3" — checked on one stored q = 27 configuration only; the skew-line data repeat W33-synthesis; ν = −1 gives a (1..4)-set only for r odd.
  - DATA: 18/18 asymmetric witnesses interpolation-generic; greedy K-arcs ≈ c_K p^{1−1/K} with a slowly increasing ratio. Publishability at most 5–10%. ROUTE TO PROOF: no.
- **Why it stopped:** every algebraic Q is a reformulation (Theorem A), as hard as NO (Theorem B) or vacuous; the remaining zones depend on Question A with no mechanism, and the S1 half beyond AGY/torus has no tool.
- **Untried variants:** Question A for K = 2 (arcs of size ηp at primes near a curve of degree ≤ p^θ?) and for K-arcs from Singer/torus cosets (proposed for wave 61 with a literature search and exact ranks); a Segre lemma with multiplicities for C-arcs; D_δ at δ > 0 by exact search at p ≤ 31.

### W60-inverse-spectral — Spectral/combinatorial inverse statements Q_J / MNO_J: order hierarchy, exactness polynomial, moment relaxations
- **Wave / dir:** wave 60, `2026-12-13_wave60_inverse_spectral/` (memo.md, review.md; scripts/, out/)
- **Direction:** NO (Strategy 2, inverse half), spectral angle; reformulation + no-go + data
- **Method & exact parameters:** incidence spectra restricted to S (A_SA_S^T = qI + J); order-J Fourier identity (Prop. 3.1); exactness polynomial P_C (Theorem E); LP for j0*(C), C = 4..20; sandwich LP σ table (M = 30; review: top-moment-inequality closure); relaxations A_J(C, ε) and MNO_J; annealing (anneal.c) into A_4(C, 0) for C = 5, 6, 7 at p ≤ 101 (three seeds, 4·10⁷ flips); 556 repo witnesses p ≤ 101 (E_H, ratioF, phase-blind bounds, BSG inputs) with random controls. About 20 CPU-min.
- **Outcome:**
  - SOLID: R (classical; repeat), V2 (variance identities; the C = 4 law (2/3)δ₁ + (1/3)δ₄ repeats TRIED_LOG/W26 entries), Theorem E (J ≥ 2⌈C/2⌉: Q_J is NO_C verbatim; order sharp for C = 5, 6, 7).
  - REPRODUCED/REPEAT: j0*(C) = 4 (C = 4..7), 6 (8..11), 8 (12..14), 10 (15..18), 12 (19, 20); C ≤ 14 repeats W28/W59; C ≥ 11 entries float-LP at margin < 10⁻⁴.
  - SKETCH: NG1 (J < j0*: random sets satisfy the relaxation); "bounded order cannot reach c → ∞" heuristic until j0*(C) → ∞ is proved (conditioned-Poisson route); same barrier as W30-dichotomy and W35-linearforms.
  - Overstated (review): "order 2 is blind" (only the incidence spectrum and total power are fixed; E_H varies, and whether (1..C) forces large E_H is the open S2 question); Prop. 3.1 "conversely" is a definition of the argument class.
  - Overstated (review): "Q_4(6), Q_4(7) refuted at p ≤ 101" has no asymptotic content (C = 7 and C = 6 at p ≤ 79 follow from known witnesses); "MNO_4(5) open and plausible" rests on a search failure (B_5(43) ≠ ∅, p43_K5_klein); "the one exception" false (MNO_5(5), MNO_5(6), MNO_6(7), MNO_7(7), MNO_6/7(8) untested); middle range for C = 8 is {6, 7}.
  - DATA: non-invariant witnesses at the random level in every spectral quantity, differing by a 13–20% deficit of collinear 4-tuples (repeat of W30-dichotomy, W35, W59-S2-data); 30 annealing runs at primes (not 33). ROUTE TO PROOF: no.
- **Why it stopped:** every spectral inverse statement factors through load moments (blind below j0*), is NO_C verbatim, or is a mechanism-free nonexistence statement MNO_J; with W60-inverse-algebraic, W60-singer-J and W59 S2-AI, the S2 bridge is equivalent to NO_C for four families.
- **Untried variants:** rigorous j0*(C) → ∞ with exact recomputation of j0* for C = 11..20 (proposed for wave 61); decide the middle-range MNO_J (perturb known (1..C)-sets by o(p) bad lines); exact certificates for the σ table.

### W60-torus-note — Split-torus-invariant (1..C)-sets with unbounded index: restricted-class note over F_q, explicit constants (includes deepening)
- **Wave / dir:** wave 60, `2026-12-13_wave60_torus_note/` (note.md, memo.md, review.md, deepen.md, review_deepen.md; paper/torus_note.tex and .pdf; scripts/, out/, deepen_scripts/, deepen_out/, review_deepen_scripts/)
- **Direction:** NO (structured class, Strategy 1), restricted-class write-up
- **Method & exact parameters:** rewrite of W59-S1-torus (memo, deepen, deepen2) with all review edits; exact cellwise certificate for j0(C), C = 4..14 (1264 rational cells per C, valid polynomials x−1 and ±Π_{r∈R}(x−r)), giving κ(C), P1(C), ξ(C), δ(C) = ξ/(C(C+1)); independent checker (Newton differences, Sturm counts); Theorem D for p ≥ ℯ^80. Tests: Theorem B at p = 211, 1009, 2017, 4001 (136 runs); Lemma N sums at p = 1009; two-curve sets at q = 9, 27, 243, p = 31, 37; tame-representation widths at q = 9..2187. Deepen (PDF, 14 pages): rewrite over F_q under (T) p ∤ st(t−s), sharpness by discriminant (including p | s), Prop. 11.1 (F_3-linear proof, r odd), Prop. 11.2 stabiliser bound, Theorem P as a limiting remark; own GF(p^r) code at q = 3^6, 3^7, 5^4, 7^3, 125. About 35 CPU-min.
- **Outcome:**
  - SOLID (restricted class, after E1–E3 and review_deepen R1): M1/M2/W/N/B/B♭/C/D/R* over F_q under (T); j0(C) = 4, 4, 4, 4, 6, 6, 6, 6, 8, 8, 8 exact both ways (certified three times); κ(4..14) = 1.20e−3, 6.62e−4, 2.34e−4, 6.87e−5, 9.76e−5, 3.68e−5, 1.10e−5, 4.73e−7, 5.99e−6, 2.08e−6, 6.24e−7 (E1: eight entries of the first version were rounded up); C = 4, t = 4, e = 1 needs p ≥ 4.552·10^10; δ(4) = 1.55·10⁻³.
  - SOLID: Prop. 11.1, {y = ±x³} ∪ V is a (1..4)-set of PG(2,3^r) for r odd (very likely Bruen–Fisher's construction; with a non-square ν it works for every r); Prop. 11.2, every tame representation of a cyclic subgroup of Stab_T(S_r) has et′ > n/6 (data 5, 14, 41, 122 at q = 27..729), so no theorem touches the 3^r witnesses — the "Consequently" needed the τ-argument added in review_deepen.md (R1).
  - Theorem P (W60-torus-small) included as a limiting remark: cap-free two-sided moment bounds fail near |H| ≈ q^{(j−2)/(j−1)} (credited to W59 deepen2 §4.1/§4.5).
  - AGY (re-checked against v2): constants "not explicit"; Remark 3.3 covers only nonsingular curves; novelty only e → ∞ or t → ∞ plus explicit constants. Publishable restricted note estimated at 40–45%. ROUTE TO PROOF: no.
- **Why it stopped:** finished as a write-up; review_deepen R1–R4 (τ-argument, Bruen–Fisher credit with ν, "odd q"/"odd p", M2 kernel wording) still to be applied to the .tex, then an independent referee pass. The bridge from general (1..C)-sets (S2-AI) is equivalent to NO_C.
- **Untried variants:** merge W60-torus-narrow §10A (G, G′, G_rob, N∞, ν) into the PDF (proposed for wave 61); torus stabilisers of the even-r Bruen–Fisher set and of Boros sets against the F_q window (Boros at q = 125 checked as a sketch); sharper cells or LP-optimised valid polynomials to enlarge κ(C); width t ≤ 3 LP (W59 Theorem F) over F_q.

## 3. Computations and data (diagnostics, datasets, heuristic models)

### W1-A03-pclosed — Experimental p-closedness of cap-4 foliations
- **Wave / dir:** wave 1, 2026-12-09_wave1_A03_A11_A13
- **Direction:** data
- **Method & exact parameters:** test v^p ∧ v = 0 on cap-4 sets: 19 at p = 5, 81 at p = 7, 2 at p = 11, plus IP24 (cap 5) at p = 13; random minimal sets at p = 7 as control.
- **Outcome:**
  - All cap-4 sets tested are p-closed; about 93% of random sets are not.
  - Cap-5 figure: 29/60, of which 4 were really cap 4; 25/56 among genuine cap-5 sets.
  - (W2-pclosed-test found the "81 sets" are 2 minimal classes plus supersets.)
- **Why it stopped:** passed to W2-pclosed-test / W2-pclosed-proof.
- **Untried variants:** see W2-pclosed-test.

### W2-pclosed-test — Stress test "cap-4 ⇒ p-closed Rédei foliation" (d < p)
- **Wave / dir:** wave 2, 2026-12-10_wave2_pclosed
- **Direction:** data / NO
- **Method & exact parameters:**
  - Projective-fingerprint classes:
    - cap 4: p = 5 (s = 9, 10), p = 7 (s = 12, 13), p = 11 Klein;
    - near-cap-4 / cap 5: p = 7, 11 (s = 21, 22), 13 (IP24, s = 26);
    - cap ≥ 6: ~180;
    - Rédei-type: p ≤ 19;
    - PG(2,9).
  - P1: local eigenvalue condition. P2: non-minimal reduction (312/312). P3: log first integral.
- **Outcome:**
  - Cap 4: 5/5 p-closed, but p-closedness is NOT cap-4-specific: all Rédei-type sets and IP24 are p-closed.
  - Logic FLAWED: "only non-rational singular points obstruct" is unproved and contradicted; R' needs "semisimple" and multi-chart checks.
  - 103/103 verdicts reproduced.
- **Why it stopped:** only 5 cap-4 classes; not a cap-4 signature.
- **Untried variants:**
  - New cap-4 classes: exhaustive p = 7, s = 14; group-invariant SAT p = 11, s = 22.
  - Prove "Rédei-type ⇒ p-closed".

### W14-tangents-A22sat — Small SAT existence/UNSAT for typed cap-4 sets in PG(2,5), PG(2,7), PG(2,11)
- **Wave / dir:** wave 14, 2026-12-10_wave14_segre_tangents (W14-tangents: sat1j4.py, type1j4.py, gen.c, q7c4/q11c4/q13c5.txt)
- **Direction:** data
- **Method & exact parameters:** CNF with sequential-counter cardinality encodings (pysat): blocking, at most 4 per line, a forbidden load 2 or 3 (type (1,3,4) or (1,2,4)), and |S| = s exactly. Symmetry breaking: line 0 is a 4-line containing its first 3 points. Optional minimality (tangent-variable encoding). Solver CaDiCaL 1.5.3. Also enumeration and annealing lists of cap-4 sets at q = 7 and 11 and cap-5 sets at q = 13.
- **Outcome:** Uncertified verdicts. PG(2,7): type (1,2,4) UNSAT at s = 14 and 17, type (1,3,4) UNSAT at s = 18. Existence data at p = 5, 7, 11. No DRAT proofs; the reviewers did not re-run SAT or annealing. (W7-type124 already has a DRAT-verified UNSAT for type (1,2,4) at PG(2,7), s = 17.)
- **Why it stopped:** Small-scale data only. The certification step was recommended but not done.
- **Untried variants:** DRAT/LRAT certification (drat-trim) of the PG(2,7) UNSAT cases. The same typed encodings at p = 11 and 13 over the full s-window. A symmetric-free (no group) encoding with orbit-based symmetry breaking instead of "line 0 is a 4-line". Different encodings (totalizer or cardinality networks instead of seqcounter). Other solvers (kissat, CP-SAT).

### W15-growth-firstmoment — Moment-conditioned first-moment heuristic for c(p) growth
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-growth/fm2.py)
- **Direction:** NO (heuristic for growth)
- **Method & exact parameters:** First moment of the number of cap-C sets, conditioned on the two moment identities: binomial base, exact factorial second moment, exact ln C(N,s), KL dual. Model thresholds p_C = 11, 31, 79, 181, 373, 727, 1361 for C = 4..10. Fits: C ≈ 1.07 ln p + 1.4 (C = 4..7 only) versus 1.24 ln p + 0.76 (all seven). The "best known cap ≈ 1.04 ln p + 1.5" fit was not reproducible (slopes 0.83–1.00).
- **Outcome:** The numbers reproduce, but the interpretation is unsound. Known witnesses exceed the model at C = 5 (p = 43 > 31) and C = 7 (p = 197 > 181), beating the model by about e^33, e^110 and e^220 (the advantage grows with p). It is a recalibration of the plasma heuristic (known), so not new. The "p ≤ 11: 4 exact" row is wrong for p = 2, 3.
- **Why it stopped:** The model is uncalibrated both ways. It gives weak evidence for Θ(log p) only.
- **Untried variants:**
  - Calibrating against exact counts of cap-4 sets for q ≤ 11 (not done here).
  - A first moment restricted to symmetric (G-invariant) sets, i.e. orbit-level counting. (Later done in W22C-models.)
  - A second-moment or Janson-type estimate.
  - Fitting only on certified exact values.
  - Reading the Illés–Pisinger and Béres–Illés tables (q ≤ 607) for the "best known" column.

### W15-sq-cap4Q25 — Cap 4 in PG(2,25): symmetric exclusions
- **Wave / dir:** wave 15, 2026-12-10_wave15_growth_squareorder (W15-squareorder: orbsat.py, cyc.py, run1.out, run2.out)
- **Direction:** NO (lower bound): data (failed search for cap 4)
- **Method & exact parameters:** CP-SAT at cap 4, Q = 25, under these symmetry classes:
  - order-7 Singer subgroup: INFEASIBLE (~100 s, reproduced);
  - Singer subgroups of order ≥ 21: INFEASIBLE;
  - orders 3 and 7 combined with multipliers 5 or 25: INFEASIBLE;
  - order 3 with multiplier 125: UNKNOWN.

  A random cyclic-subgroup sweep was run with two seeds, but the seeds produced identical runs. It covered only 41 distinct cycle-type signatures (28 INFEASIBLE, 13 UNKNOWN), not the "~113 / 52" reported.
- **Outcome:** c(PG(2,25)) ∈ {4,5} remains open. Only these symmetry classes are excluded, uncertified.
- **Why it stopped:** Budget. Only cyclic classes were tried.
- **Untried variants:**
  - Non-cyclic groups with no perspectivity subgroup of order > 4: Frobenius-twisted elements, and PGL(2,25) acting on a conic.
  - An exhaustive cube split as done for q = 13 (results/q13_cap4_status.md).
  - The order-3 × multiplier-125 class with a longer limit.
  - Truly distinct random seeds.
  - DRAT certification.
  - Cap 4 at Q = 27 (later done in W19-charfilter-data, which found a 54-point set; Q = 25 itself was not redone).

### W16-cap5data — Dataset of 420 cap-5 blocking sets (p = 11..43) and forced-structure tests (A04)
- **Wave / dir:** wave 16, 2026-12-10_wave16_nearcube_ratio_cap5data (W16-cap5data: code/gsat.py, scan.py, stats.py, wit, raw)
- **Direction:** data (plus elementary NO identities)
- **Method & exact parameters:**
  - Sources: repo witnesses, ls.c local search, and group-invariant SAT; p = 11..43; all verified with src/verify.py.
  - Identities: (I1) 4t5 − 2(t2+t3) = s² − (4q+5)s + 4N; (I2) 4t1 − 2(t3+t4) = s² − (6q+7)s + 10N. Hence t1 ≥ (4q²−44q−9)/16 for q ≥ 12 (attained up to a factor 1.037), and t5 > 0 outside 2q ± √(6q).
  - Mod-p criterion: x_L ≡ s − Σ(L·P)^{p−1}.
  - Tests: N1 (congruences of t_i mod 2..6), N2 (5-secant concurrency), N3 (near-4th-power Rédei factors), C1 (narrowing window), C2 (t/N polarisation).
  - About 37 CPU-min.
- **Outcome:** NOT SOLID (compute flawed); the identities are correct but classical (Béres–Illés / Boros; paper.tex Prop. quad). Corrections:
  - 419 vs 420 class count (an independent signature gives 420);
  - N3 is wrong for p ≥ 23: the 5-secant share rises 0.25 → 0.48 (p = 11 → 29), then 0.43 at p = 43;
  - N2 maximum concurrency is 16 (at p = 37, 43), not 14; the ratio range is 0.083–0.231;
  - the headers say "cap=6" although the true cap is 5.

  No obstruction was found. The dataset is probably new.
- **Why it stopped:** Diagnostic only; the naive invariants are refuted.
- **Untried variants:**
  - N1 congruence tests at fixed s (not done; they were run across varying s).
  - 3rd and 4th moments (collinear triples and quadruples) as p grows.
  - An LP/SDP over point profiles with per-pencil identities (but see W19-charfilter-barrier on real relaxations).
  - Settling C1 by exact SAT at fixed sizes (p = 19, s = 37..41).
  - Fixing the CSV.
  - Extending the dataset to p = 47..83 for cap 5 (links to W15-growth-search).

### XR-crossratio — Cross-ratio bias (harmonic / equianharmonic) on secants of cap sets
- **Wave / dir:** post-wave-16 panel check, 2026-12-10_crossratio_check
- **Direction:** data
- **Method & exact parameters:**
  - xr.py over 739 cap-5 sets from W16-cap5data (wit / raw / rawg), p = 13, 17, 19, 23, 37.
  - Fraction of special cross-ratios among 4-subsets of ≥ 4-secants vs uniform 3/(p−2) and 2/(p−2).
- **Outcome:** uniform within 0.01 for non-symmetric sets. Bias only on group-invariant sets (Klein p = 11; p = 37: 0.174 vs 0.086). Symmetry artefact; closed (BARRIERS_INDEX).
- **Why it stopped:** finished (negative).
- **Untried variants:**
  - Other projective invariants (conic-through-5 counts, cubic-through-9) on the same 739 sets.
  - Cap-4 sets at p = 13 do not exist (Q13 pipeline), so the cap-4 version cannot be run there.

### W19-charfilter-data — Characteristic filter of repo lemmas on char-2/3 sets; 7/8-point realisation ideals
- **Wave / dir:** wave 19, 2026-12-10_wave19_charfilter_proofmining (W19-charfilter: lemmas.py, lemma_out2.txt, sets_q8/q9/q16/q27.json, q27.py, realideal.py, enum8.py, singer.py, anneal.py)
- **Direction:** data
- **Method & exact parameters:**
  - Cap-4 sets built at q = 8, 9, 16, 27, including a 54-point Frobenius-invariant set at q = 27. All 17 repo lemmas run on them.
  - 7-point type counts interpolated from primes and compared at q = 9, 25, 27.
  - Realisation ideals: Fano (2), non-Fano 2t−1, MacLane/Hesse λ²−λ+1, Hesse plus a concurrent class (3), and the 9-point configuration (3, λ+1).
  - Enumeration of 8-point matroids for char-3-only realisability (q ≤ 27).
- **Outcome:**
  - Every lemma holds at every prime.
  - At q = 9, eight lemmas fail, all on exact (1,4)-sets (the Baer subplane s = 13 fails all eight; the unitals s = 28 fail O14 and Lemma 0).
  - At q = 27 the single size-54 set passes every applicable lemma, but Lemma T and Delta-char were NOT exercised there (n/a).
  - At q = 8 and 16 about 5–6 of 17 lemmas were n/a (not "most").
  - 7-point counts fail only at q = 2, 4, 8, 16. MacLane is the first char-3-sensitive type. No 8-point matroid is char-3-only.
  - The "new" 9-point configuration is Reid's ternary geometry R9 (known; Oxley p. 516).
- **Why it stopped:** Negative. The toolkit looks characteristic-generic.
- **Untried variants:** Cap-4 sets at q = 27 and q = 81 across the size window, especially small s near 44 where Lemma T/Delta-char apply; then rerun lemmas.py. More than one q = 27 set. A q = 16 cap-4 control via a Singer-orbit ansatz. Formalising "cap 4 ⇒ many near-(1,4) pencils ⇒ 3 | q".

### W20-gadgets-census — Census of minimal non-C-realisable sub-configurations m(S)
- **Wave / dir:** wave 20, 2026-12-10_wave20_bmy_gadgets (W20-gadgets: gsearch.py, fq.py, exh7.py, g27.py, amb_19.txt, batch*.log)
- **Direction:** data
- **Method & exact parameters:** Greedy search for non-C-realisable sub-configurations, Gröbner-confirmed for some. Applied to cap-4, cap-5, near-cap-4, random and q = 27 sets, at p = 5..43; ambient primes 11..107 (not 11..137 as claimed).
- **Outcome:** Compute flawed. The values (~10–16) are greedy upper bounds. 11-point gadgets exist at p = 7, 13 and 19 (amb_19 omitted from the table; p = 13 s22 gives ≤ 11, not 12). There was no amb_7 run. The p = 11 s21 and p = 13 s21 cap-5 sets were called "C-realisable" without a Gröbner check. The claimed growth of m(S) with p is an artefact. Spurious (a−1) factor.
- **Why it stopped:** No signal: the census tracks ambient k(p), not criticality.
- **Untried variants:** Exact minimal gadgets (rather than greedy) at p ≤ 19 with Gröbner on whole configurations. Relabelling the s21 sets as "no gadget found". An amb_7 run.

### W22A-p41-stabiliser — Full stabiliser and explicit recipe of the cap-5 set of PG(2,41)
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** data (structure)
- **Method & exact parameters:** Steps in order: (1) split S by point profile (sizes of the lines through each point) into classes 3, 48, 48; (2) the class of size 3 is the triangle Δ, so the stabiliser is monomial; (3) enumerate all 6·40² monomial maps of PGL(3,41); (4) compute the normaliser N(G48), of order 96; (5) enumerate G48-invariant cap-5 sets with glucose4 (45 orbits). The review re-checked with its own encoding under CaDiCaL 1.5.3 and MiniSat 2.2.
- **Outcome:** Solid (confirmed by review): Stab(S) = G48 = (μ4×μ4)⋊C3, μ4 = {1, 9, 32, 40}, and tetra has index 4 in it. S = Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17), which is Δ ∪ φ⁻¹(two cyclic triples) for the Fermat 4-cover φ. Up to N(G48) it is the unique G48-invariant cap-5 set: 2 solutions, two solvers agree, no certificate. Under G48 the search takes 0.2–0.5 s, against 4436 s under tetra.
- **Why it stopped:** finished. The structure is fully explained.
- **Untried variants:** non-monomial stabiliser elements are excluded by the profile argument, so nothing to add there. A DRAT certificate for the uniqueness. The same stabiliser analysis on the cap-5 sets at p = 37 (toruscyc:3, 93 points; hesse36, 90 points), 43 (octa, 101 points) and 29 (cnd:10).

### W22A-p41-curves — Low-degree curves through the p = 41 set and its orbits (Green Problem 68)
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** data
- **Method & exact parameters:** Dimension of the space of degree-d forms vanishing on each orbit, on A ∪ B and on S, for d = 1..12.
- **Outcome:** Solid: each 48-orbit lies on a 3-dimensional family of degree-8 curves (φ* of conics) and on nothing of degree <= 7. S lies on no curve of degree <= 11 and on exactly one degree-12 curve, φ*(D) with D: (u²v+v²w+w²u) + 6(uv²+vw²+wu²) + uvw. That curve is forced by the symmetry (any 9 points lie on a cubic). φ*(D) has 195 points and line loads 1..9.
- **Why it stopped:** finished. Nothing found beyond what the symmetry forces.
- **Untried variants:** use the whole φ*(D) (195 points, cap 9) or its subsets as a seed for a local search at other p. Degree > 12.

### W22A-cap7-structure — Orbit and curve structure of the sweep's cap-7 witnesses
- **Wave / dir:** wave 22, 2026-12-11_wave22_A_p41_structure
- **Direction:** data
- **Method & exact parameters:** For p = 59, 71, 73, 83, 97, 109: invariance under every sweep group, orbit sizes, and the lowest-degree curve through each orbit (`c7.py`).
- **Outcome:** Confirmed. Orbits: 59 [15,30,30,60,60] (A5); 71 [21,168] (Klein); 73 [9,9,18,36×6]; 83 [19,57×5]; 97 [9,12,216] (G216); 109 [21,63×6]. Small orbits lie on invariant curves; none of the sets lies on a curve of degree <= 12. Review: that is the generic expectation, since every set has more than 91 points.
- **Why it stopped:** finished. No hidden structure was found.
- **Untried variants:** a full stabiliser computation, not just profiles. The same analysis on the kr:r cap-7 sets (173, 197) and on the wave-23 cap-8 sets.

### W22B-growth-fit — Fits of the smallest found cap against ln p
- **Wave / dir:** wave 22, 2026-12-11_wave22_B_local_invariant_search (review)
- **Direction:** data / heuristic
- **Method & exact parameters:** Least squares over 26 primes, 29..149.
- **Outcome:** K = 0.08 + 1.47 ln p (RSS 3.75); constant fit RSS 16.35. Review: saturating fits do better (K∞ = 7.5: RSS 3.10; K∞ = 8: 3.03), and with the cap-7 sets at 173 and 197 the data cannot tell log growth from a plateau. The memo's "consistent with NO, not YES" is refuted as an overclaim.
- **Why it stopped:** the data are upper bounds from fixed effort on a special class.
- **Untried variants:** refit with all later data: W23/W24 cap 8 up to 397, cap 7 last at 197, and W25-Kr-theoremK for K_r. Fits on the per-family minimum rather than the global minimum.

### W22C-models — G-invariant first-moment models (x1, xs, fixr, special, mc, mid) and propositions P1–P3
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** NO (heuristic, about models)
- **Method & exact parameters:** Exact per-line-orbit generating functions, truncated at z^K. Line orbits treated as independent. Variants: product measure (x1), per-size-class x (xs), fixed r-subset (fixr), exact enumeration of short orbits (special), plus Chernoff cost of the two plane identities (mc), and mid = (x1+mc)/2. Orbit structures from the sweep's own generators (`orbstruct.py`); 489 cached structures, p = 13..397. Uses the Block/Brauer lemma (#point orbits = #line orbits).
- **Outcome:** Proved, about the models: (P1) with k_min >= k*(K) (≈ 8·10³ for K = 5), log E <= −(c_K/4)·n with c_5 = .123, c_6 = .083, c_7 = .056. (P2) for bounded |G|, log E_G = (1/g) log E_1 + O(p); the review says this is a sketch only for the K = κ ln p corollary. (P3) the plain-model threshold is ~ e·ln p; plain thresholds 19, 47, 97, 181, 337, 601, 1051, 1789, 5059, 22307 for K = 3..15. fm2 (mc) thresholds reproduced (as in W15-growth-firstmoment): 11, 31, 79, 181, 373, 727, 1361. "1.05 ln p" is an affine-fit slope; local slopes rise 0.97 → 1.60. x1 misses the large-group K = 7 successes by 10–30 nats (p = 107 singer:127:1: x1 = −16.2, fixr = +0.65, true count 2).
- **Why it stopped:** finished. Models only; no statement about planes. No second moment.
- **Untried variants:** a second-moment computation. A (P1) analogue for fixr when |G| ≳ p. The asymptotic slope of the mc model. Calibration at p >= 37. A cap-8 first-moment model (W23 assumed one without computing it). Models for kr:r were computed in W24-kcensus-firstmoment.

### W22C-calibration — Exact solution counts against the models, p <= 31
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** data
- **Method & exact parameters:** `bfcount.py`: exhaustive when n_u <= 22, otherwise cadical enumeration capped at 3000 solutions or 40 s. 80 instances finished, out of 472 jobs (p = 17..31; octa, tetra, icosa, hesse, hesse_sub, klein, Singer with n <= 150; K = 4..7).
- **Outcome:** mid: median error −1.3, sd 1.2, AUC 0.996, with mid fitted after seeing the data. fixr is best for n <= 30 (+0.6, sd 1.0). Every K = 4 instance has count 0. Only one point was spot-checked by the review (hesse_sub p = 19: 0/6/63/190 for K = 4..7); the aggregates were not recomputed.
- **Why it stopped:** budget (392 of 472 jobs unfinished).
- **Untried variants:** finish the 472 jobs. Calibrate at 37 <= p <= 100 with lsinv `count`, which is a lower bound only, or CP-SAT enumeration.

### W22C-sweep-AUC — Models scored against the 387 sweep verdicts
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** data / heuristic
- **Method & exact parameters:** 16 SAT, 176 UNSAT (59 trivially dead), 195 TIMEOUT, from sweep runs plus wave 4/15 logs. AUC of each model, SAT against non-dead UNSAT.
- **Outcome:** K = 5: AUC 1.00 (1 SAT case only); K = 6: 0.75–0.88; K = 7: 0.75–0.86. Biased sample (stop at first SAT); anecdotal.
- **Why it stopped:** finished.
- **Untried variants:** rescoring on the larger wave 23/24 datasets (W24-kcensus-firstmoment did this for kr:r only).

### W22C-bigsweep — Model growth tables, p = 41..211, all candidate groups with <= 4000 orbits
- **Wave / dir:** wave 22, 2026-12-11_wave22_C_invariant_first_moment
- **Direction:** NO (heuristic)
- **Method & exact parameters:** `bigsweep.py` with x1 and fixr, K = 4..7. Stopped after p = 211 (35 primes) because of the time budget.
- **Outcome:** Heuristic, not recomputed by the review. K = 5: the maximum over groups is negative from p ≈ 97–101 on; the fixed families decline (tetra fixr +14 at 41 → −198 at 191). K = 6: positive up to 163, negative at 191..211. K = 7: tetra positive up to 211 (+96 near 170).
- **Why it stopped:** time budget.
- **Untried variants:** extend to p = 400–1000. Small groups (order 3, n ≈ N/3) at p >= 191. Include kr:r, torus:m, toruscyc:m and the conic groups.

### W24-kcensus-firstmoment — x1 and fixr first moments per K_r instance
- **Wave / dir:** wave 24, 2026-12-12_wave24_kcensus
- **Direction:** heuristic
- **Method & exact parameters:** x1 (independent orbits, max over ρ) and fixr (uniform r-subset, rmax = 60), exact DP per line orbit. Recomputed by the review with its own code, agreeing to 3 decimals.
- **Outcome:** x1 is useless here (SOLs at E_x1 = 10^−15.5 for K = 7 and 10^−22 for K = 8). fixr only ranks instances (the SOL fraction rises with E_fixr) and is not a calibrated count. Exact counts: (101,7,kr:3) has 700 solutions against E_fixr = 3.3; (197,7,kr:19) has 196 against 0.004. Solutions clump into T/K_r orbits.
- **Why it stopped:** finished; heuristic only.
- **Untried variants:** a model that quotients by the normaliser T/K_r. Models for the 1-D reduction of W25 (W25-kr3-iid-model gave only the iid model for kr:3).

### W25-kr3-iid-model — Independence model for kr:3 solution classes
- **Wave / dir:** wave 25, 2026-12-12_wave25_singer_barrier
- **Direction:** heuristic
- **Method & exact parameters:** N iid with P(0,1,3) = 1/3, 1/2, 1/6; expected number of solution classes.
- **Outcome:** log10 E for cap 7, k = 3: +0.2 at 197, −1.5 at 307. For cap 8, k = 4: +1.4 at 397, +0.4 at 499, −0.6 at 601, −4.9 at 997. It overcounts (397: E ≈ 25 against 1 actual class) and predicts the cap-8 cutoff near 550, against 397/401 exact. The predicted cap-7 cutoff of about 200 roughly matches (last SOL 149). d_r is smallest at r = 3, which explains why kr:3 is the most productive class.
- **Why it stopped:** finished; not evidence.
- **Untried variants:** correlated model (joint law of N_r(cγ) across c). The same model for kr:2 and r >= 4.

### W25-structure-stabilisers — Full stabilisers and orbit types of the verified cap-5..8 witnesses, 13 <= p <= 397
- **Wave / dir:** wave 25, 2026-12-12_wave25_structure (memo.md §1; no review.md)
- **Direction:** data
- **Method & exact parameters:** Inventory of every point file in notes/research, drafts and compute: 600 distinct verified sets with cap 5..8 and 13 <= p <= 397. Analysed every distinct set with p >= 29, plus 2 per prime below 29. Full stabiliser in PGL(3,p) by backtracking over images of a 4-point frame of S, pruned by pencil-load profiles and pair loads, each candidate matrix checked on all of S; 60 s limit. Line-load histograms.
- **Outcome:** No hidden symmetry: the stabiliser equals the search group for every best-cap witness with p >= 41, except the μ4 sets (|G| = 4(p−1) at 149; 12(p−1) at 173, 197, 293). Three single-orbit Singer sets (229, 283, 359) hit the 60 s limit, so only the search group is certain there. Witnesses use 1 to 11 orbits, of five types: (a) split torus K_r (cap 7 with C = μ4 at 149, 173, 197; cap 8 at 151..397); (b) Singer H_d ⋊ Frobenius, 1–4 cosets (single coset at 67, 79, 107, 229, 283, 359); (c) exceptional groups A5, PSL(2,7), Hesse 216, order 36, G48; (d) monomial (μm × μm) ⋊ C3/S3 at 127, 131, 199, 223, 239, 241 (5–11 orbits); (e) trivial stabiliser only at p <= 43. Every load 1..cap occurs, except gaps in the most symmetric sets (no load 4 at 173, 197; no load 5 at 283). No regularity across primes beyond the two moment identities.
- **Why it stopped:** finished.
- **Untried variants:** finish the three timed-out stabilisers (229, 283, 359). Stabilisers and orbit types of the wave-25 sets above 397 (W25-cap8-401, W25-structure-recipes). Low-degree curve structure of the type (d) monomial sets (W22A-p41-curves did only p = 41).

### W26-phys-locked — Locked witnesses and the locked first moment; five stat-phys side routes
- **Wave / dir:** wave 26, 2026-12-12_wave26_crossdomain (memo.md §1.6; no review.md; the adversarial screen verdict is summarised in the memo)
- **Direction:** data / heuristic model
- **Method & exact parameters:** le.py on 8 repo witnesses: p = 41 (cap 5); 59, 89, 113, 139, 191 (cap 7); 199, 233 (cap 8). Counts of removable points, addable points, valid 1-for-1 swaps, tangents per point of S, share of outside points on a full line. Proposed: first moment restricted to locked configurations (minimal, saturated, ≥ 2 tangents per point) for the 44 cap-7 SOL classes of wave 24 (not run). Side routes argued on paper: MacWilliams/Kramers–Wannier mod p, Chevalley–Warning with restricted variables, orbit congruences, Bethe/replica, locking counting constraints in the moment LP.
- **Outcome:** p = 41, 113, 139, 191, 199: 0 removable, 0 addable, 0 swaps, every outside point on a full line, ≥ 2 tangents per point (2 to 7). p = 59: 150 addable; p = 89: 40; p = 233: 1 addable, 2 swaps. Excess of full lines (p = 191: 3276 lines with 7 points vs 2275 with 6). Screen: KILLED. Locking is explained by density (expected addable points ≈ 10⁻³ at p = 191; heuristic). A locked restriction can only lower E, while the wave-24 discrepancy is an underestimate (700 vs E_fixr = 3.3 at (101, 7, kr:3); 196 vs 0.004 at (197, 7, kr:19)), so calibration within a factor of 10 is impossible. Side routes: MacWilliams mod p vacuous; Chevalley–Warning fails its degree condition by ≈ pC; elation-group congruence gives |Sol| ≡ 0 mod p (empty); Bethe = annealed count (blind to primality); locking constraints add O(1/p) to the moment LP.
- **Why it stopped:** predictor goes the wrong way; side routes vacuous or blind to primality.
- **Untried variants:** test whether a typical non-symmetric cap-C solution is locked (all witnesses come from symmetric searches).

### W28-p4-violfloor — Violation-floor measurement (untried item 20): soft-penalty artefact and hard-cap e_K floor, K = 5..7, p = 53..401
- **Wave / dir:** wave 28, 2026-12-12_wave28_p4_violfloor
- **Direction:** YES-signal test (data) + correction
- **Method & exact parameters:**
  - Prop 0: S = a line gives 1 bad line and soft penalty p+1−K.
  - hk.c: hard-cap (max load ≤ K) weighted tabu search, compound add/remove moves, random-greedy start, 60 s/run, seed 1, noise 0.3.
  - p ∈ {53, 101, 151, 199, 251, 307, 353, 401}, K ∈ {5, 6, 7}; one 300-s run (151, 6).
  - vf.c: soft search + greedy hard repair, K = 6, 30 s, p = 101, 199, 307, 401.
  - Checks: sets re-verified in C and by numpy (4 sets); all 25 sets re-checked in review by an independent pure-Python checker.
- **Outcome:**
  - SOLID: Prop 0 (S = a line: 1 bad line, soft penalty p+1−K). The count of uncovered-or-overloaded lines is ≤ 1 for all p, so it is not a usable floor.
  - DATA: W12 plateau states are one-heavy-line states (W12 cap-5 plateau 20, 52, 94, 145, 206 vs line bound 27, 57, 97, 147, 207, ratios 0.74–0.995; re-run ls2 best states have a load-22 line at p = 31 and a load-99 line at p = 101). The item-20 signal is refuted as evidence. This confirms the barrier already recorded for item 20 ("local-search floor is algorithmic, not evidence") and the W12 review caveat; it adds the mechanism and hard-cap numbers, not a new conclusion.
  - DATA: hard-cap floors ê_5/N = 0.069 → 0.217, ê_6/N = 0.008 → 0.121, ê_7/N = 0 → 0.057 over p = 53 → 401; slopes p^{2.36}, p^{2.58}, p^{2.88} on p ≥ 199. ê ≤ αp (α < 1) only at (53, 6), (101, 7) and trivially (53, 7). Two methods agree within 5%. Budget-insensitive for K = 5, 6 at p ≥ 199 and K = 7 at p ≥ 251 (151/6: 1520 at 1 s, 1500 at 300 s; (199, 7) improves 1222 → 1213 at about 26 s). LS amplification bound c ≤ 7 at p = 53 (repo already has c(53) ≤ 6), c ≤ 14 at 101, c ≤ 28..40 from 199.
  - The LS floor is algorithmic: ê_6(53) = 24 and ê_7(101) = 65, where known witnesses give e = 0 (c(53) ≤ 6, W2-eK-sandwich-witnesses; cap-7 set at 101); review runs ê_8(199) = 250 and ê_8(251) = 736, where W23 cap-8 sets give e_8 = 0.
  - HEURISTIC: amplification from LS sets gives about 5–6.5 ln p, worse than the plain first-moment threshold e·ln q (W22C, P3) and C_alg ≈ 2.07 ln p.
  - Reviewed adversarially (review.md): data re-verified independently; witness list and examples corrected; ROUTE TO PROOF: no confirmed.
- **Why it stopped:** finished; no YES signal, and none is obtainable this way. ROUTE TO PROOF: no.
- **Untried variants:** hard-cap e_K floors seeded from invariant witnesses at the next prime up (perturbative continuation, p → p'); exact e_K for K = 5 at p = 47..61 by ILP to calibrate LS; e_K of unions of two invariant cap-4/cap-5 near-misses.

### W29-violcost — Minimum cap-4 violation cost V(q) = min_S Σ_L g(|S∩L|), q = 13..31 incl. 16, 25, 27
- **Wave / dir:** wave 29, 2026-12-12_wave29_violcost
- **Direction:** NO-direction test (data) + lower-bound attempt
- **Method & exact parameters:**
  - g(y) = [y≢1 mod 3] + (y−1)(y−4)/2 (W28-p1-mod3stab I1). F1: cost ≡ 0 mod 3 (= W28-p1-mod3stab I1). Immediate corollaries: F2: cost 3 ⇔ cap-4 affine blocking set in AG(2,q) (W17-affine-sat11 at q = 13) or exactly one 5-secant with other loads in 1..4; F3: cost ≤ 3e_4 (essentially W3-supersat4 T1).
  - Upper bounds: tabu vt.c (exact gains, tenure 7+q/2+rand(q+1), 20000 no-improve, kicks) 60–240 s/q; annealing vc.c (T 2→0.15, 30000 sweeps/restart) 60 s/q; q = 7, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31; one core, nice 19.
  - Verification: all 20 best sets recomputed from coordinates (verify_best.py; shares gen_plane.gf with the line-file builder) and independently in review (own field arithmetic, pair-line enumeration), 20/20.
  - Calibration: g evaluated on wave-25 witnesses PG16_c4, PG27_c4, PG25_c5.
  - Lower bounds: line-type LP (LP window f(s) ≥ 0: s = 20..37 at p = 13); point-profile + line-type ILP (HiGHS, loads 0..4, exact re-check) at p = 13 (s = 20..37) and p = 17 (s = 34..40).
- **Outcome:**
  - Best costs: 12, 36, 42, 66, 123, 153, 195, 237, 285 at q = 13, 16, 17, 19, 23, 25, 27, 29, 31 (best/N 0.066 → 0.287; q = 17: 45 in the sweep, 42 in a review rerun with another seed, so round agreement measures a seed's basin, not convergence); V(7) = V(11) = 0 found by tabu (archived; annealing also reaches 0 in review, not archived).
  - p = 13: 12 is hit in 2133/3083 tabu rounds; at least four cost-12 load types (two 0 + two 5; two 6; three 0 + one 5 (review); the repo's four 0-lines; 0+5+6 pilot only, not archived); nothing below 12.
  - Calibration (SOLID): witnesses give cost 0 at q = 16 and 27, and 108 at q = 25, while the searches give 36, 195–201 and 153–162, smoothly interpolating the primes. The rising floor is algorithmic, NOT EVIDENCE for growth of V(p).
  - ILP min cost 0 for every s = 22..35 (p = 13; not new, W6-arith-P / W6-arith-B) and 34..40 (p = 17); LP 0 on the LP window [20,37] (repo window W1-A03-T1 is [21,36]). The positive ILP values 9, 6, 9, 9 at s = 20, 21, 36, 37 are for loads restricted to 0..4 (lower bounds on 3·e_4, not on the cost); with loads 0..6: 6, 6, 6, 9.
  - V(13) ≥ 3 (from c(PG(2,13)) = 5, pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}. The first open positive step is V(13) ≥ 6 = F2(a) (W17-affine-sat11, c_aff(AG(2,13)) ∈ {4,5} undecided) + F2(b).
  - Reviewed adversarially (review.md): GO after R1–R10 (8-30 status, novelty of F1, ILP labels, q = 17 bound, load types, field polynomials); ROUTE TO PROOF: no confirmed.
- **Why it stopped:** the upper-bound growth is reproduced where cost-0 sets exist (an extension of the W28-p4-violfloor barrier); counting relaxations are 0 for s = 22..35; any further positive lower bound needs new exhaustive SAT work (F2(a), F2(b)). ROUTE TO PROOF: no.
- **Untried variants:** group-orbit-restricted minimisation of the cost at primes (Singer subgroups, small diagonal groups) to get structured upper bounds comparable with q = 16, 27; F2(a), i.e. c_aff(AG(2,13)) ≤ 4? (W17-affine-sat11), and F2(b) as SAT problems; cost floors seeded from the q = 16 and 27 witnesses' group types at nearby primes.

### W29-pg64cap4 — Cap-4 blocking sets in PG(2,64): group-invariant exhaustive families
- **Wave / dir:** wave 29, 2026-12-12_wave29_pg64cap4 (memo.md, scripts/, data/, review.md)
- **Direction:** data (test of c(PG(2,4^k)) = 4 at k = 3, as a barrier for the W28-p1 Prop 3 mod-3 + counting route)
- **Method & exact parameters:** window 111 <= |S| <= 150 from the two moments. (1) Singer model of PG(2,64): GF(2^18) with x^18+x^7+1, trace-zero difference set D (planarity and 2D = D asserted); all subgroups <x+m, 2^t x + a> of Z_4161 x| Z_18 (m | 4161, t | 18, a mod gcd(2^t-1, m)): 352 choices, 124 distinct orbit partitions; orbit model with 1 <= load <= 4 and the size window, CP-SAT with 1 worker, 60 s per model; UNKNOWN models re-run with the moment identities as redundant constraints (240 s if <= 300 orbits, else 60 s); every INFEASIBLE model re-solved with pysat CaDiCaL 1.5.3, totalizer encoding, no window. Positive control: the same encoding finds the 39-point order-39-coset cap-4 set of PG(2,16). (2) Coordinate model (GF(64), x^6+x+1), 8-10 s per model with the moment constraints: subgroups of the conic/hyperoval stabiliser (C63, C65, C21, C13, C9, C7, C5, E2..E32 translations on the conic, E64⋊C7 and E64⋊C3 (the generators named E4+C7 / E8+C3 generate the full translation group), PGL(2,8), PGL(2,4), PGL(2,2), dihedral, with Frobenius powers), torus groups diag(z, z^k, 1) (62 distinct partitions; every cyclic order-63 torus subgroup is conjugate to one) plus diag(z^3,1,1) and diag(z^3,z^3,1), Baer PG(2,8) stabiliser subgroups (T49 with C3/S3/Frobenius, C7xC7.<sigma>, GF(8)-elation groups), Hermitian-unital subgroups (C63, C63xC9, unipotent subgroups with C7/C9, Frobenius, swap). Spectra of the order-57 coset (57-arc: 0/1/2 = 2052/513/1596) and the order-73 coset (Baer: 1/9 = 4088/73).
- **Outcome:** No cap-4 set found. Singer normaliser: 110 excluded (109 CP-SAT + CaDiCaL; order-19 translations by the reviewer's exhaustive DFS + CaDiCaL), 8 UNKNOWN (m = 1387 with mu = 8, 64, 512; mu = 2, 4, 8 on the full cycle), 6 skipped (> 800 orbits: order 3, x -> 64x, x -> 512x, trivial). Order-19 translations (review computation): no union of any number of order-19 Singer cosets is cap-4 blocking. Reviewer: exhaustive C DFS on the Z_219 reduction, 0 solutions in 15083 nodes, with the PG(2,16) order-13 control recovering {0,7,14}; plus an independent CaDiCaL UNSAT in 25.5 s with x_0 = 1 and no window; no DRAT. So every union of Singer-subgroup cosets is excluded for every subgroup order >= 19, with or without Frobenius (orders 219, 1387, 4161 by the window alone, 73 by the 9-point Baer lines); pairs of 57-arcs never block (exhaustive: all 2628 pairs leave >= 912 external lines) and pairs of Baer subplanes never block. Coordinate families: 103 INFEASIBLE (single solver: conic 25, torus 64, Baer 8, unitary 6), 7 UNKNOWN, 8 skipped. Elementary: no union of two hyperovals blocks. c(PG(2,64)) stays in {4,5}. Reviewed adversarially (review.md): GO after R1–R7 (label/typo fixes; order-19 case closed by the reviewer). ROUTE TO PROOF: no.
- **Why it stopped:** budget (75 CPU-minute cap, 1 core); small groups (order <= 9, >= 237 orbits) time out under CP-SAT.
- **Untried variants:** a DRAT-producing re-run of the order-19 translation model (closed in review without a certificate); groups of order 2..9 (local search for feasibility, cube-and-conquer for exclusion); the remaining torus groups (order 21, torus x| Frobenius); the PG(2,16) semilinear groups of order 4 lifted to q = 64 ((x,y) -> (a x^s, b y^s)); a DRAT re-run of the 109 + 103 INFEASIBLE models; c(PG(2,256)) by the same Singer method; read Illés–Pisinger for q = 64.

### W31-q17-route — q = 17 cap 4: residual cases, exact item counts, type pruning, xcc cost re-estimate, sym1719 check
- **Wave / dir:** wave 31, `2026-12-12_wave31_q17_route/` (memo.md, review.md; adversarially reviewed, required edits applied)
- **Direction:** data / feasibility (computer-assisted); a refinement of W10-q17(C), with the same conclusion. New: exact item count, P0-type pruning, kept-type timings, rounding-failure observation.
- **Method & exact parameters:**
  - Level-1 Farkas certificates regenerated with the repo's cert.py, a rounding retry, and an exact check by
    verify_certs.py / final_status.py, at q = 17, 19, plus controls at q = 13 and 9 (Baer subplane survives).
  - Burnside count over PGL(2,p) of the xcc items (rows of allt4q/mkcaseq.py ported to p), checked against the q = 13
    paper counts and brute force at p = 7.
  - Greedy P0-type pruning by HiGHS MILP (typeprune logic), checked on 6 q = 13 cases.
  - xccl 1.3 search-only timing at q = 17: one full 10-31 item (358 s, 1.17e8 nodes), sub-item sampling (ncol = 2, 3)
    on the most expensive kept type of all 30 cases.
  - A cost model with OVER₂ = 16.1, RATE = 3.26e5/s, Actions factor 2.17 from q = 13 9-30, KEEP = 0.7.
  - The sym1719 job was checked, not dispatched (not recommended by this memo).
- **Outcome:**
  - SOLID: the 30 open cases and t4 windows of results/counting reproduce exactly; the plain cert.py run has 8 rounding
    failures, fixed by the retry. Exact item count 239,882,160 at q = 17 (1.65e9 at q = 19).
  - SOLVER: type pruning gives 32.0 M items (8-33: 102 M → 3.3 M; 9-36: 48.8 M → 2.1 M).
  - HEURISTIC: ≈ 7.5·10⁸ core-hours (item-slot hours) total, an order-of-magnitude estimate whose per-case error can exceed 10×, dominated by 10-36, 11-38, 11-39, 11-40, 10-37, 9-36. Within 10⁴
    core-hours only 10-31 (≈ 4·10³). The s ≤ 32 cases alone cost ≈ 1.2·10⁶.
  - Robust floor: q = 13 mean per item (≈ 35 s) × 22.4 M kept items ≈ 2.2·10⁵ h > 10⁴ (break-even ≈ 1.6 s per item, below the ≈ 2 s CNF generation cost).
- **Why it stopped:** Deciding c(PG(2,17)) is about 5 orders of magnitude beyond a 10⁴ core-hour budget, and either
  answer is one finite data point that does not bear on #1159.
- **Untried variants:**
  - Certify the q = 17 type pruning (port typeprune l2bbK/verify_l2bbK).
  - Port the D1o+R11d drops and measure their q = 17 keep ratio.
  - Level-2 (l2cat) certificates on 10-36, 11-38..11-40, 10-37 to remove t4 values.
  - More samples per case, especially the k = 11 cases where sub-items hit the cap.
  - Measure F with real LRAT checking on the 1.8M-clause CNF.
  - Run 10-31 (≈ 4·10³ core-hours) as the engineering test (carried over from W10-q17).
  - (sym1719, carried over from W10-q17: not recommended here, since it does not change the cost or advance #1159.)

### W32-classify-small — Data-driven classification of small minimal (1..C)-sets, search for a prime-only law
- **Wave / dir:** wave 32, `2026-12-12_wave32_classify_small/` (memo.md, review.md; adversarially reviewed, required edits applied; scripts/geo.py, classify.py, sample.py, invariants.py, analyse.py, summarise.py, stabs.py; out/all_invariants.jsonl, out/stabs.txt)
- **Direction:** data (search for a law true at primes and false at q = 9, aimed at NO)
- **Method & exact parameters:**
  - Frame-normalised isomorph rejection with CaDiCaL 1.9.5 (pysat), minimality encoded through tangent indicators; q = 7, C = 4, |S| ≤ 13 run to UNSAT (solver verdict, no DRAT); q = 9, K = 13 and q = 11, C = 4, K = 21 runs killed.
  - Random-phase SAT sampling with |S| ≥ k_min, plus greedy minimalisation of the W16 local-search cap-5 sets at p = 13 and 17.
  - Invariants: load spectrum, tangents per point, PΓL stabiliser via frames, Hilbert function d ≤ 6, max points on a non-degenerate conic (q ≤ 13).
  - About 40 CPU-min. The review recomputed stabilisers, isomorphisms and Hilbert ranks with independent code (about 10 CPU-min).
- **Outcome:**
  - Exhaustive (solver verdict, no DRAT): q = 7, C = 4, |S| ≤ 13 has exactly 2 classes, a 12-point Hesse set (stab 216) and a 13-point set (stab 24). The 12-point case is known (Cameron's classification of 12-point blocking sets of PG(2,7); the sporadic set is the dual-Hesse S12 of W3-ratio12 / wave 8); at most the 13-point stab-24 class under the cap-4 filter may be new (not checked against small-p blocking-set censuses).
  - Sampled: 435 minimal sets (q = 9: C4 37, C5 18; p = 11: C5 30; p = 13: C5 236; p = 17: C5 114) plus Klein (p = 11, stab 168).
  - The 28 W16 21-point p = 13 sets are one Hesse class (stab 216, 6 tangents per point; all 28 verified in review, the scripts computed 2 representatives).
  - q = 9 C4 classes: 18 (two, stab 8/16), 19 (stab 36), 20 (16), 22 (two: stab 2, and stab 12 with spectrum (30, 27, 0, 34)), 28 (non-classical unital: stab 216, h(4) = 15, so on no quartic, not the Hermitian unital). Baer only at |S| ≤ 13 (Bruen).
  - Window-centre stabilisers at primes (computed in review): 18 sets at p = 11, 13, 17 (sizes 26–46), all trivial.
  - Laws tested: tangent law at |S| = 3(p+1)/2 observed in two classes (expected from Blokhuis-type equality; attribution not checked); Hilbert genericity refuted at p = 13 (3 sets of size ≥ 2p: 28, 28, 30; two more of size 25 lie below the hypothesis), separates q = 9 only for C = 4, and cannot give NO since random sets are generic; mod-p tangent/spectrum residues: no pattern; stabiliser dichotomy separates only at C = 4 (subfield/unital, like Hilbert genericity), not a lever; conic richness: no separation.
  - Conjecture D (small and symmetric, or generic) recorded; even proved, it reduces to the wave-30 barrier (repeats W30-dichotomy in substance).
  - Failures: the p = 11 cap-4 classification was not obtained (the frame-forced K = 21 run and the k_min sampler gave no model in about 5 + 6 CPU-min). ROUTE TO PROOF: no.
- **Why it stopped:** every invariant that separates q = 9 from primes does so only at C = 4 through subfield/unital structure and is satisfied by random sets at primes; at C = 5 nothing separates; Conjecture D restates the "bounded loads ⇒ structure" barrier (W30-dichotomy).
- **Untried variants:**
  - p = 11 cap-4 classification by cube-and-conquer on the (s, t₄) cases of ENCODING.md §11 with isomorph blocking.
  - Exhaustive p = 13 cap-5 for |S| ≤ 24.
  - q = 27 comparison (GF(27) not implemented here).
  - Energy and closure depth per class (wave 30 says random-level).

### W38-fixedchar-falsifier — Falsifier test of the structure picture in char 3: cap-4 search in PG(2,27), PG(2,81) plus structure detectors
- **Wave / dir:** wave 38, `2026-12-12_wave38_fixedchar_falsifier/` (memo.md, review.md; adversarially reviewed, required edits 1–8 applied; scripts/pg3.py, known.py, ls.c, dump.py, fullsat.py, symsat.py, symsat2.py, resolve.py, analyze.py, subsp.py, run_analyze.py; out/, sets/)
- **Direction:** data (test of the W33-synthesis ranked attack 1 falsifier: a random-like cap-4 set in fixed characteristic)
- **Method & exact parameters:**
  - Window by Σ(x−1)(4−x) ≥ 0: [44,69] at q = 27, [143,186] at q = 81.
  - Unconstrained tabu/breakout LS: calibration at q = 9, 11, 16 (unlogged), 60 s at q = 27; full CP-SAT at q = 16 (40 s) and 27 (60 s) (unlogged).
  - Group-invariant CP-SAT, 1 worker, 5–40 s per model: 70 random cyclic semilinear groups at q = 27 (orders 3..39), 14 at q = 81 (orders 20..91), diagonal diag(a, a^Q, 1) groups; window slices and nogood enumeration (capped at maxenum = 6, 3 for diagonal groups) for the groups with hits.
  - Detectors with same-size random controls: pencil concentration κ; chart-free F_3-direction concentration ρ = max_ℓ T(ℓ)/τ (4th point of the PG(1,3)-subline of each collinear triple; T(ℓ) counts F_3-lines in chart ℓ plus C(|S∩ℓ|,3)); affine F_3-subspace coverage; richest conic/cubic; 2-cubic cover. About 46 CPU-min; review about 12 CPU-min with independent GF(27)/GF(81) code.
- **Outcome:** reviewed (review.md): GO only as a DATA / negative entry; indecisive test.
  - Unconstrained LS and full CP-SAT find nothing at q = 16 (where cap-4 sets exist) or 27: the falsifier is untestable without symmetry at this budget.
  - q = 27 random-group models: 70 (10 SAT / 37 UNSAT / 23 UNKNOWN; corrected from 73 = 11/38/24); SAT orders 12, 13, 26 (no order 6); all uncertified, invariant sets only. Window [44,53]: no hit (random models inside the window 6 UNSAT, 8 UNKNOWN; hit-group re-solves 10 + 4 UNSAT). [55,69]: enumeration capped, no exhaustion.
  - At least 130 distinct cap-4 sets at q = 27 (lower bound; enumeration capped): class A, 30 sets of size 54 with T_max 234 (consistent with the Bruen–Fisher two-graph set, equivalence not checked); class B, 38 sets with T_max 208, provably PΓL-inequivalent (T_max is a PΓL-invariant): the two additive graphs in one chart punctured at their common point plus a second ideal point (verified 38/38); 62 sets of size 55 = construction plus a second ideal point. q = 81: two 162-sets from diag(a, a³, 1) of order 40, both with T_max 2080 = the punctured variant, not the construction. "Everything is two-graph type" was only partly right as first worded.
  - Detectors: κ 26/28 against 13–17/28; ρ 0.235–0.265 against 0.06–0.09; F_3-subspaces cover 52–53/54 against 0; 2-cubic share 0.98–1.00 against 0.59–0.67. ρ is the char-3 specialisation of the chart-maximised additive count of W30-sumproduct (nearest relatives W30-sumproduct, W32 / Prop. K); this exact form is not found in the repo / literature read.
  - The claim "the hit groups embed in a two-graph stabiliser" is tautological; the informative share was not computed. q = 11 calibration "Klein-type, bottom of the window" corrected (window [17,32]; "likely Klein" per the repo, not checked).
  - Conjecture R27 (heuristic): every cap-4 set of PG(2,27) has s ≥ 54 and contains two 26-point punctured additive graphs. ROUTE TO PROOF: no.
- **Why it stopped:** only group-invariant sets are searchable, and unbiased search fails even at q = 16; even a proof of char-3 rigidity lives where C = 4 > p = 3 and transfers nothing to primes p > C, where S\* is equivalent to NO_C (W33).
- **Untried variants:**
  - Full (not maxenum-capped) enumeration of cap-4 sets invariant under each group of order 12, 13, 26 at q = 27; equivalence test of class A against the construction; certified UNSAT for s in [44,53] per group (calibration data only, C > p).
  - DRAT / cube-and-conquer decision of cap 4 at q = 27 on [44,53]; order-2 and order-3 groups with longer limits.
  - Share of sampled groups embedding in a two-graph-family stabiliser; stabilisers of classes A and B.
  - The detectors on cap-5 sets in PG(2,81), PG(2,25) and cap-5/6 sets in PG(2,2^r).

### W38-thinning-extremal — Extremal near-misses at primes: full and thinned curve unions vs hard-cap local search vs first-moment model
- **Wave / dir:** wave 38, `2026-12-12_wave38_thinning_extremal/` (memo.md, review.md; adversarially reviewed, required edits 1–10 applied; scripts/tl.c (compile `gcc -O2 -o tl tl.c -lm`), run_grid.sh, gibbs.py; out/grid_p307/401/503.txt, gibbs.txt, smallq.txt (hand summary), grid.log)
- **Direction:** data + heuristics (extremal / inverse statement S\*); W33-synthesis untried variant (4)
- **Method & exact parameters:**
  - tl.c: hard-cap weighted tabu search (W28-p4 move, rewritten, any prime power q) in modes R (unconstrained, random greedy start; "this LS"), C (inside a union Γ of k random graphs of degree 2/3, greedy thinning then restricted search), CF (unconstrained from Γ).
  - p ∈ {307, 401, 503}, K ∈ {5, 6, 8, 10, 12}; R 15 s, C/CF 6 s per run, seeds 1, 2 (below the 10× W28-p4 budget asked by W33 variant (4); review reruns at 60 s gave identical R floors); q = 9, 27, 29, 31 at K = 4.
  - References: static m_K (W33); m_K(p), the W15-growth-firstmoment model (binomial base, exact moments, KL budget) extended to u > 0; σ(K), the best full Zariski-generic union (Chebotarev). About 50 core-min; review about 8 CPU-min with independent code (blocking checks, full unions, GF(27), SLSQP for m_K(p)).
- **Outcome:** reviewed (review.md): GO only as a data and heuristics memo; several readings corrected.
  - Full unions are flat in p at σ(K) (1/6, 1/9, 1/18, 1/36, 1/81 for K = 5, 6, 8, 10, 12; cubics plus two conics when K ≡ 1 mod 3; known). This LS's floors rise: K = 5: 0.197/0.215/0.234; K = 6: 0.102/0.117/0.133; K = 8: 0.016/0.023/0.028; K = 10: 0/0.0004/0.0017; K = 12: 0 at all three primes.
  - Class R is one algorithm's floor: the best is reached in ≤ 1.6 s and never improves (LS floor is algorithmic, W28-p4 / W29), so the crossovers (full unions beat R at K = 5 and at K = 6 for p ≥ 401; extrapolated ≈ 10³ at K = 8) are against this LS, not against random-like sets. R lies above m_K(p) in every computed cell ("LS beats or matches m_K(p)" withdrawn); m_K(p) is uncalibrated (W15's review: witnesses beat it by e^33 to e^220).
  - Thinned unions never win: only K = 12, k = 9 reached its dead floor 3^{−k}; the others sit above it and (apart from K = 12, k = 7) rise with p (the "k > K−3" rule and "K = 6, k = 3 at dead floor" were withdrawn). Best sets at (307/401, 6) are hybrids cubic + conic + fill (0.090/0.101).
  - W33's "7 thinned cubics beat m₁₂" comparison and its review refutation were both against the static m_K, so both are void; W33's status (open) is unchanged. e_12(307) = 0 already followed from the W24 kr:3 cap-8 set. W33's thinned value improved (0.00039–0.00057 against 0.0007–0.0008).
  - True minimisers at (307, 8) (kr:3, W24) and (401, 10) (μ4 cap-9 set, W25) are structured sets that no class here found. q = 27: two additive cubics give u = 0 after adding one point at infinity (the square-ratio union has load 6).
  - (X_K) "e_K(p)/N → σ*(K) > 0 with near-definable minimisers" is heuristic, S\* plus an extremal hypothesis. ROUTE TO PROOF: no.
- **Why it stopped:** the comparison is between one local-search floor, Chebotarev unions and an uncalibrated model in the u > 0 regime; it gives no lower bound on e_K(p) and cannot touch u = 0 at fixed C.
- **Untried variants:**
  - A stronger optimiser (simulated annealing, or LS seeded from the kr:3 / μ4 sets at 401/503) to separate "random-like" from "this LS".
  - K = 7, 9 and p ∈ {1009, 2003}; m_K(p) for K = 10, 12 (vectorise gibbs.py); non-graph curves and torus orbits as in kr:3; algebraic (character) thinning; hybrid "full union with Σd = K−1 + fill" across K.

### W46-curve-incidence-test — Curve-incidence test of the T2 step of W44: richest conic/cubic/quartic on all stored prime witnesses vs controls and char 3
- **Wave / dir:** wave 46, `2026-12-13_wave46_curve_incidence_test/` (memo.md, review.md; adversarially reviewed, required edits R1–R7 applied; scripts/curvemax.c, common.py, run_main.py, run_char3.py, summarise.py, inspect_rich.py, hesse_split.py, conic_sat.py, sanity.py; out/)
- **Direction:** data (test of H(C, D, δ): "every (1..C)-set at a prime has ≥ δp points on a curve of degree ≤ D without line components", the input the W44-dual-gowers-nonclassical T2 step needs).
- **Method & exact parameters:**
  - Pencil scan in C: k_d = N_d − 2 base points from S, one O(s) pass per pencil; m* excludes points on line components.
  - Conics: all 4-subsets when C(s,4)·s ≤ 3·10⁸, else a g-part partition scan (Lemma 1: certifies no irreducible conic with ≥ 3g + 1 points). Cubics: all 8-subsets for s ≤ 30, else 5·10⁷/s random pencils (95% detection threshold reported). Quartics: 10⁷/s random pencils, p ≤ 23.
  - 41 witnesses: q11_cap4, q13_cap5, 20 W16 cap-5 sets p = 11..43, sweep p41 K5 and p59..139 K7, wave-24 K8 kr:3 p = 151..193. Controls: uniform random of equal size (2 for p ≤ 13, else 1) and random greedy with the same cap (p < 150, when it reaches s); first-moment prediction m_fm.
  - Char 3: q = 9 Baer and Hermitian unital; q = 27, 243 two-graph; with controls.
  - Hesse-pencil evaluation on all members; CP-SAT (10 s, 1 worker) for (1..C)-sets containing a whole conic yz = x² or cuspidal cubic yz² = x³, p = 13..43, C = 5..7. About 26 CPU-min, 1 core, nice 19; review about 10 CPU-min with independent code (exact enumeration of all nondegenerate conics at p ≤ 17, own Hesse and K_r evaluation).
- **Outcome:** reviewed (review.md): NO-GO as a route; data mostly confirmed, headline refuted and rewritten.
  - SOLID: Lemma 1 (partition certification; absolutely irreducible curves; Cayley–Bacharach caveat for quartic detection thresholds), Lemma 2 (pencil floor). Exact conic maxima 8, 8, 6, 9, 6, 9, 12, 10 at p = 11..17 reproduced independently.
  - SOLID (evaluation): curve-rich witnesses are group-invariant sets whose orbits lie on invariant cubics. Whole curves: K_r p = 151..193 (4 cuspidal cubics y z² = c x³, p points each; already in W33-synthesis), p = 73 K7 (all 90 points of the Hesse cubic t = 13), p = 37 s93 (4 Hesse members, 81/93), p = 19 s33 (2 members). CORRECTED (found in review): p = 103 K7 is a PARTIAL cover, 45 of the 117 points of each of the smooth Hesse cubics t = 84 and t = 72 (81/315 on the two, 0.44p per cubic), so the cubic cell is ≥ 45, not 24; p = 139 ≥ 27 (t = 136). The claim "the only witnesses with Θ(p) on a cubic are made of whole invariant cubics" is FALSE; the p = 103 cover sits in the containment-vs-proportion gap that AGY does not cover.
  - DATA: other witnesses at random level where the scans can see (conics W − max(U, K) ∈ [−3, +5], conic max 16–24 for p = 59..193; the cubic scan at p ≥ 59 is blind below ≈ 0.6p). Char 3: two-graph cubic 28/54 (q = 27) and 244/486 (q = 243) vs 18 and 21 random; unital on the Hermitian quartic (28/28).
  - TRIVIAL COROLLARY: the CP-SAT certificates (whole conic at p = 13 C = 5, 17–23 C = 6, 29–37 C = 7; whole cuspidal cubic at p = 13 C = 5, 17–29 C = 6, 31–43 C = 7) follow from the union lemma T ∪ conic is (1..C+2), T ∪ cubic is (1..C+3), except the cubic C = 7 cases. So "bounded loads forbid Θ(p) on a curve" is equivalent to NO up to C → C+3 (conic version already in W44 §6).
  - HEURISTIC: no pre-asymptotic evidence that bounded loads force curve richness; H is implied vacuously by NO_C at large p (like S\* in W33-synthesis), so finite data cannot test it; all witnesses have conic max ≥ 0.11p (consistent with H at δ ≤ 0.1).
  - Novelty: partial repeat of W33-synthesis, W32-classify-small, W21-covers, W31-elliptic-pencil, W44 §6. Not found in the repo / literature read: only the degree-4 scan at p ≤ 23, the exact conic table on all witnesses up to p = 89, and the Hesse decompositions at p = 19, 37, 73, 103. ROUTE TO PROOF: no.
- **Why it stopped:** structural: forbidding curve richness is NO itself (union lemma) and forcing it (H) is vacuous at large p; the p = 103 partial Hesse cover shows witnesses can put Θ(p) points on O(1) invariant cubics without containment. The "bounded loads ⇒ intermediate-scale structure" barrier again (W30-dichotomy, W33 S\*).
- **Untried variants:**
  - Dissect the p = 103 partial Hesse cover: full PΓL stabiliser, orbits on the two cubics, a family for p ≡ 1 mod 3. (later: W49-p103-partial-hesse; stabiliser G36, symmetry plus coincidence)
  - A "proportion AGY" lemma: δp points of S on an absolutely irreducible cubic force a lower bound on C. (later: W49-proportion-AGY; NO-equivalent by union–averaging)
  - Exact or high-sensitivity cubic richness at p = 59..193 (Hesse and j-invariant pencils, information-set decoding on the [s, 10] evaluation code); quartics at p ≥ 29; degree 5–6 curves. (later: W49-exact-cubic-richness, invariant cubics and quartics; degree 5–6 and non-invariant cubics below 0.5p still open)
  - Smallest C(p) for a (1..C)-set containing a whole conic, with longer limits and DRAT (asymptotically equivalent to #1159 up to +2).
  - Decompose the 32-point quartic at p = 23 s53. (later: W49-exact-cubic-richness; D4-invariant quartic)

### W49-exact-cubic-richness — Exact / high-sensitivity invariant-cubic richness on the K7/K8 witnesses p = 59..193, quartics p ≥ 29, the p = 23 quartic
- **Wave / dir:** wave 49, `2026-12-13_wave49_exact_cubic_richness/` (memo.md, review.md; scripts/hyperacc.c, pgcore.py, curves.py, witnesses.py, run_main.py, run_quartic.py, summarise.py, quartic23.py, klein_check.py, gfq_calib.py, sanity.py; out/main3.jsonl, quart.jsonl, summary.txt, quartic23.txt, klein_check.txt, gfq_calib.log)
- **Direction:** data (W46-curve-incidence-test untried variants: exact cubic richness at p ≥ 59, quartics at p ≥ 29, decompose the p = 23 quartic)
- **Method & exact parameters:**
  - Stab(S) recomputed (frame method) for 26 K7/K8 witnesses (sweep p59..139, W22 torus p127/131, kr:3 p151..193, W49 G36 p97..139, W47 icosa p71) and the anneal p151 C9 set.
  - Lemma 1: curves with nontrivial stabiliser = F_p-eigenspaces of prime-order elements (one per conjugacy class of subgroups), scanned with one condition per ⟨g⟩-orbit.
  - Exact hyperplane accumulation over P^{k−1} for k ≤ 4 (k = 5 if p⁴ ≤ 3·10⁷); else random (k−3)-nets, ≤ 10⁴ trials, 95% thresholds reported.
  - m* in C (line components) and re-checked in Python (full Bezout test); nets with > d² common S-points skipped (Lemma B).
  - General cubics: random 7-nets, 5·10⁸ operations per set (blind below 0.5–1.5p).
  - Controls: RG (2 random Stab-orbit unions, same orbit-size profile; not (1..C)-sets, symmetry-only control), U (uniform), K (greedy cap-C, p < 150), on the witness's families (not symmetry-matched for U/K).
  - Quartics: W16 p29..43 (general 12-nets + invariant), invariant quartics on all K7/K8 witnesses (RG at p ≤ 103). q = 9, 27 calibration with own GF(3^r) code.
  - About 60 CPU-min, ≤ 2 processes, nice 19; review about 6 CPU-min with independent code (stabilisers, exact scans at p = 83, 109, 137, Klein checks, p = 23 quartic).
- **Outcome:**
  - SOLID: Lemma 1 (exact reduction), Lemma B (Bezout), Lemma OB = Corrádi's lemma (1969; classical, not new) applied to Stab(S)-translates: m² ≤ sm/N + d²s(N−1)/N; rich curves on symmetric sets are nearly invariant; empty for trivial stabiliser.
  - DATA (exact where stated): best invariant cubic 27–45 points for p = 59..139 (median 33), 90 at p = 73 (whole Hesse), p at K_r (cuspidal, by construction). p = 103's 45/117 is an exact maximum over order-3-invariant cubics. Fully exact sets: p = 137 (exact max 24 = 0.175p, from review), p = 109 (30, reproduced), p = 107 (27, not independently reproduced).
  - Certified bounds over all absolutely irreducible cubics (Lemmas 1 + OB): 0.46p (137) to 0.80p (59); none for G216 (p = 97, 139) and torus_3 (p = 127).
  - W − max(RG) ∈ [−27, +9] except p = 73 (+60). Among cubics with nontrivial stabiliser in Stab(S), richness matches the RG controls; non-invariant cubics between ~0.2p and the OB bound are unexamined.
  - Fraction ≥ 0.3p: W 8/8 (p ≤ 100) → 6/12 (101..140) outside K_r, over two bands (n = 20; no non-K_r witness above 139): a flat absolute maximum (27–45) against a threshold growing with p; RG 15/16 → 8/24; U 3/8 → 0/12.
  - Quartics (confirmed in review): W16 p37 s77 and p43 s101 (Stab = PSL(2,7)) contain their unique invariant quartic entirely: 56/56 (a twist of the Klein quartic; the standard model has 38 = p + 1 points, 37 ≡ 2 mod 7) and 80/80 (= |Klein(F_43)|). Others at random level.
  - p = 23 s53: the 32-point quartic F = z⁴ + B z² + A is the D4 = Stab(S)-invariant quartic (4 of its 6 orbits of size 8, |E(F_23)| = 48), absolutely irreducible, unique through its 32 points; quotient by z ↦ −z is the genus-1 curve v² = B² − 4A.
  - Char 3: two-graph 28/28 cubic (q = 27) and unital 28/28 quartic (q = 9) against 8–12 random.
  - Not found in the repo / literature read: the exact invariant-family maxima and certified bounds at p ≥ 59, the RG comparison, the whole Klein quartics at p = 37, 43, the p = 23 decomposition. Partial repeat of W46-curve-incidence-test, W33-synthesis, W21-covers, W31-elliptic-pencil. ROUTE TO PROOF: no.
- **Why it stopped:** structural. Among curves with nontrivial stabiliser, rich curves are explained by the stabiliser; the 0.3p fraction falls only because a flat maximum meets a growing threshold; Lemma OB (Corrádi) is empty for asymmetric sets; forbidding or forcing curve richness is NO-equivalent or vacuous (W46 union lemma, W30-dichotomy, W33 S\*).
- **Untried variants:**
  - Asymmetric witnesses: random-like (trivial or tiny stabiliser) cap-7/8 sets at p = 59..139 from non-invariant local search, then the curve-richness scan and N3_rest on them, where Lemma OB gives nothing. (later: W52-asymmetric-witnesses — 26 sets, random or intermediate level.)
  - Non-invariant cubics with 0.2p–0.5p points on the existing witnesses (exact certification estimated at 10¹⁴–10¹⁵ operations).
  - Exact dim-5/6 families at p ≥ 97 (completes the certificates for G216 and torus sets); Cayley–Bacharach 3×3-grid pencils; degree 5–6 invariant curves.

### W50-heavy-pencil-census — Heavy-pencil census: min_V h_4(V) on all repo (1..C)-sets, C = 5..8, p = 23..571, vs char-3 / prime-power two-graph YES sets (pre-registered H50)
- **Wave / dir:** wave 50, `2026-12-13_wave50_heavy_pencil_census/` (memo.md, review.md, STATUS_STOPPED.md; scripts/pg.py, collect.py, census.py, yes_sets.py, yes_census.py, analyse.py, lp_sat.py, test_small.py, run_all.sh; out/census_table.tsv, yes_table.tsv, manifest_p23_C5-8.json)
- **Direction:** NO (structure statement "every point sees ≥ c(C)p lines of load ≥ 4 at primes"); pre-registered hypothesis H50 with fixed refutation and support rules. Cross-references: W38-pencil-uniform-c4, W43-pencil-variance-ladder, W47-light-pencil-C6.
- **Method & exact parameters:** repository scan → 214 distinct verified (1..C)-sets, p = 23..571, C = 5..8. h_t(V) at all points by two checkers sharing field tables (line enumeration vs projection from V) plus brute force at q ≤ 9; review rechecked the quoted rows with fully independent code. Controls: R1 uniform same-size sets and R2 random-greedy blocking sets (10/3/1 reps; R2 skipped at p ≥ 250). YES side: two-graph sets at q = 9, 27, 81 (cap 4), 25 (cap 6), 49 (cap 8). CaDiCaL 110 s on a C = 5 light-pencil CNF at p = 23 (timeout, no evidence). About 45 CPU-min.
- **Outcome:** review verdict GO as data after E1–E10 (applied); NO-GO as a route.
  - H50 REFUTED literally at C = 6, 7, 8 (m_4 = 0 at p = 23, |S| = 50, 52, 72, and p = 41, |S| = 122; the C = 6 case was already implied by W47's light-pencil sets); at C = 5 only by the pre-registered operational rule (smallest m_4 = 1 at p = 23); the asymptotic form is untestable.
  - Large m_4 is a size effect (HEURISTIC): corr(m_4/(p+1), |S|/(p+1)) = 0.95; all p ≥ 101 witnesses at the R1 level (p = 461: 218 vs 202; p = 571: 274 vs 266, confirmed independently); p = 59 "h ≥ 16" is 16 vs R1 13. The only p ≥ 71 witnesses below 2.5p, (71, 7, 147) and (97, 7, 237), are at the size-effect level.
  - YES side (a repeat of known two-graph shapes): m_3 = m_4 = 0 at V∞ (pencil loads ≤ 2: q − 1 of load 2, x = 0 and ℓ∞ of load 1; the ideal point (0:1:0) is part of S). Corrected in review: "all loads 2" and "no points at infinity needed" were false.
  - Lemma Σ (pencil sum) = per-point equation of paper lem:std; Lemma F (h_4 floor/ceiling) its C-general form, not new; Lemma G = W47 Lemma 0 with k exceptional lines; the asymptotic H50 is a consequence of NO that still implies the W34-c3 two-graph exclusion. ROUTE TO PROOF: no.
  - Hygiene: a `pkill -f cadical` during this lead may have killed CaDiCaL runs of a concurrent job (waves 48/51 LRAT cubes); those runs should be re-checked.
- **Why it stopped:** the separation fails on existing data at both ends: small primes have points with h_4 = 0..3, and the large-p data are all at |S| ≥ 3.0(p+1), where size alone fixes m_4.
- **Untried variants:** near-two-graph (m_3 ≤ 4) SAT at p = 43..71 with the icosahedral / octahedral groups of W3/W47; the census conditioned on |S| ≤ 2.3p once lower-edge witnesses exist past p = 71; a (1..C)-conditioned null (e.g. MCMC over (1..C)-sets at p ≤ 31) in place of R1/R2.

### W52-asymmetric-witnesses — Trivial-stabiliser cap-7/8 sets by plain search (p = 59..139), curve richness and N3_rest vs U/K controls
- **Wave / dir:** wave 52, `2026-12-13_wave52_asymmetric_witnesses/` (memo.md, review.md; scripts/pls.c, make_asym.py, run_stats.py, analyse.py, summarise.py, n3_loadprofile.py, conic_batch.py, first_moment.py, conic_moments.py, ehg_rank_check.py, pgcore.py, curves.py, gowers_engine.py, hyperacc.c; witnesses/ (26 sets); out/*)
- **Direction:** data (W49-exact-cubic-richness untried variant "asymmetric witnesses")
- **Method & exact parameters:**
  - Plain weighted local search (no group) seeded from perturbed invariant witnesses: keep a 1 − f fraction, f ∈ {0.25, 0.5} with the removed seed points forbidden, f = 1 = uniform start. 26 sets verified with src/verify.py and verify_pairs.py, full stabiliser trivial (frame method): C = 7 at p = 59, 71, 73; C = 8 at 103, 113; C = 9 at 139 (extension).
  - Pre-registered statistics (author's statement; not verifiable from the files): R2 (3-nets, T = 20000), R3 (7-nets, T = 20000), N3_rest (dual load, chart z = 1), Inh on the seed's invariant cubic; controls 3 U + 3 K per prime; rule EXCEEDS / RANDOM LEVEL / INTERMEDIATE.
  - Post hoc: conic batches 15 + 15 (p = 103) and 12 + 12 (p = 139); k4-regression of N3_rest on the controls; Lemma CB check (q = 5, 7, 9, 27).
  - About 60 CPU-min, ≤ 2 processes, nice 19; review about 12 CPU-min with independent code (stabilisers by colour refinement, curve counts, CB brute force).
- **Outcome:** review verdict NO-GO as a route; GO as a data entry (R1–R9 applied).
  - DATA: 26 trivial-stabiliser (1..C)-sets at p = 59..139 (not found in the repo before: W25 had trivial stabilisers only at p ≤ 43); trivial stabiliser re-verified independently by colour refinement.
  - No statistic EXCEEDS. R2 (f = 1) and R3 at RANDOM LEVEL (6-control test, low power); R2 (f < 1) and N3_rest INTERMEDIATE. The seeded conic excess is inherited from the seed (p = 139 f = 0.25: 19/25 conic points are seed points) or only partly so (f = 0.5: 11/25, plus upper tail); p = 103 f = 0.5 unchecked. Inheritance fades with the overlap with the seed, not linearly in f.
  - HEURISTIC, post hoc: N3_rest consistent with a load-kurtosis effect under linear extrapolation (A-sets' k4 outside the control range at p ≤ 73); p59 f = 0.25 at +4.0 sd (not +3.6); A − mean(K) up to +0.005 at p ≤ 73 unexplained (≤ 0.001 only at p ≥ 103).
  - The R3 scan is blind below about 0.5p (misses a 39-point cubic at p = 139); the 0.2p–0.5p cubic band, the one relevant to the barrier, is unexamined.
  - SOLID, KNOWN: Lemma CB, binomial moments of curve richness of order ≤ 2d + 1 depend only on s and the line-load histogram (rk(T) = d + 1 + (k − j)); the moment/rank double count of Kaplan–Matei (arXiv 2003.13944). It concerns m_F, not m*, and does not explain the R2 values.
  - Reach: single short runs failed at cap 7, p = 83 (200 s) and cap 8, p = 127, 137 (240 s); cap 9 at 139 takes 0.05 s.
  - Partial repeats: W46-curve-incidence-test, W31-ultra-approx, W49-exact-cubic-richness, W49-prime-T1-normalised. ROUTE TO PROOF: no.
- **Why it stopped:** asymmetric witnesses look random for every detector used, as far as these detectors reach (p ≤ 113 at cap 7/8; conics; cubics ≳ 0.5p; N3_rest); low moments (order ≤ 2d + 1) are functions of the line histogram. The escape route left by W46/W49 is narrowed, not closed.
- **Untried variants:**
  - Exact cubic richness in the 0.2p–0.5p band on the 26 sets plus matched controls (information-set decoding on the [s, 10] evaluation code, certified upper bounds; pre-register a separation rule).
  - Asymmetric reach done properly: ≥ 10 seeds × 30 CPU-min at cap 7 (p = 79, 83, 89) and cap 8 (p = 127, 131, 137), plus a tabu/SAT-repair hybrid; report success curves.
  - U⁴ of the dual load; quartic nets; a symmetric start whose group is then broken.

### W54-tangent-census — Tangent-degree growth census at primes (W52-U2/U3), pre-registered fits, exact K-free sets, Lemma V
- **Wave / dir:** wave 54, `2026-12-13_wave54_tangent_census/` (memo.md, review.md; scripts/inventory_all.py, census_ilp.py, greedy_bounds.py, khist.py, fit.py, q9_q27.py, pgs.py, gfq.py; out/*)
- **Direction:** NO-lens audit (data) of W52's unreduced classes W52-U2/U3 and of the reach of Prop F / F_K; executes the W52-bounded-tangent-lemma untried variant "tangent-degree growth census"
- **Method & exact parameters:**
  - Data: 290 valid stored prime witnesses, 265 distinct sets, 72 primes 7..1229 (C ≤ 12); minimal subsets by seeded pruning (seed 5454).
  - Statistics: min, 10th percentile and median of k_t; fits const / log p / √p pre-registered (`out/PREREGISTRATION.txt`), leave-one-prime-out RMSE, 10% gain plus bootstrap-CI rule.
  - Free sets: maximum K-free sets K = 3..8 by CP-SAT (1 worker, 8/3/1 s limits), repaired by greedy lower bounds and Lemma FB upper bounds.
  - Lemma V (general-C standard equation for tangent lines) checked as an identity on all sets; controls q = 9, 27 (two-graph, CP-SAT (1..4)/(1..5)/(1..6)-sets).
  - About 55 CPU-min; review about 30 CPU-min with independent code (own pruning, HiGHS MILP, own GF(9)/GF(27)).
- **Outcome:** review verdict NO-GO as a route; edits 1–9 applied.
  - SOLID, classical: Lemma V, (C−1)n_1 = Σ_{3≤j≤C−1}(j−2)(C−j)n_j + s(q+s) − (C+2)s(q+1) + 2C(q²+q+1), exact on 265 sets. Its C = 4, 5 cases are already in the repo (W16-cap5data (I2), W28-p1-mod3stab / W3-supersat4, method of paper.tex Prop. quad). Only the general-C form, the mean-degree constants 0.219 (C = 4) and 0.081 (C = 5), and the C ≥ 6 vacuity window [(C+1 ∓ √(C²−6C+1))/2] (e.g. [2.59, 5.41]q for C = 7) are not found in the repo / literature read.
  - SOLID for large p only: Cor V+O (Lemma V + W52 Prop O): for p ≡ 2 mod 3 with p ≥ max(q0, p1) (p1 ≈ 230 for C = 4, ≈ 1600 for C = 5), NO_4 ⇐ smooth Ess_1(7, 0.21) and NO_5 ⇐ Ess_1(8, 0.08) on the Fermat cubic, all sizes; p = 11 has c = 4.
  - DATA: y_10 (per-prime min) selects √p, 0.744√p − 4.94 (LOO 3.60 vs 5.82 for the constant); y_min stays constant (2.85). "W52-U2 is generic" is FALSE as written: 15 of 52 primes ≥ 100 have a witness with k_max ≥ 0.1p (p = 397: k = 133; p = 401: k = 201), which is the Prop O class; the stored witnesses at p ≥ 461 are W52-U2 (orbit-constant k 9–33) up to 2 points with k = 1. Caveats: family mix, C confound, sets-per-prime aggregation bias (13.6 vs 1.1).
  - DATA: no K-free set of size > 1 for K ≤ 8 at any stored p ≥ 400 (exact, confirmed independently), so fixed-K Prop F_K covers no large-p witness; Prop F (K = 3) covers 19/52 primes ≥ 100 (none > 263); coverage at p < 400 depends on the pruning order (lower bounds). The needed K is about the 1/80-quantile of k. q = 27 two-graph: K-free maximum 1; generic q = 27 (1..6)-sets: 17–22 (K = 3), 25–26 (K = 8).
  - HEURISTIC: "no percentile bound from two moments, needs Σx³"; Poisson-null comparison; a growing K(p) gives only p^{1−ε} yields. ROUTE TO PROOF: no.
- **Why it stopped:** Lemma V is the classical standard equation and moves C ≤ 5 into the Prop O class only at large p ≡ 2 mod 3, with Ess open; no fixed-K Prop F_K reaches a stored witness at p ≥ 400; nothing separates primes from q = 9, 27. The gap is again "bounded loads ⇒ structure".
- **Untried variants:**
  - A k_max census of the stored prime witnesses (max over 3 pruning orders per set, per prime), controlling for C and the sets-per-prime bias; pre-register whether k_max/p stays bounded away from 0 among witnesses with C ≥ 8.
  - A non-moment input in the Lemma V window (C = 6, 7): Lemma V with Szőnyi's 1 mod p structure and the Blokhuis–Brouwer tangent lemma, aiming at a lower bound on n_1 inside the window; test on the 265 stored sets and the q = 27 two-graph.
  - A third-moment (collinear-triple) version of Lemma V for percentile or minimum bounds on k_t at C ≥ 6; a census of non-orbit (asymmetric) witnesses at p ≥ 400; Prop F_{K(p)} with K ≈ the 1/80-quantile of k under H_K.
  - (done: Prop O analogue for p ≡ 1 mod 3 — W54-propO-char3 Prop O_gen with conic repair.)

### W59-S2-data — Empirical test of Strategy-2 structure conjectures on witness classes (q ≤ 27, p ≤ 83)
- **Wave / dir:** wave 59, `2026-12-13_wave59_s2_conjecture_data/` (memo.md, review.md; scripts/ (C programs + Python drivers), data/, out/, review_scripts/)
- **Direction:** data (Strategy 2)
- **Method & exact parameters:** approximate automorphisms over all of PGL(3,q) (Lemma S) for local-search (1..C)-sets at q = 9..19 (exhaustive above overlap ≈ 0.76); stabilisers at C = c(q) (q = 9, 11, 13, 17, 19; 135 sets); pencil-periodicity defect (Lemma P) on 36 sets at p = 23..83, periods P ≤ 2C; richest conics (all ≈ q⁵ conics, q ≤ 31); subfield subplanes (q = 9, 16, 25, 27); 84 stored structured witnesses p = 41..2593 classified by group; plain-search reach. About 45 CPU-min.
- **Outcome:**
  - SOLID (elementary): Remark W, the S2-AI window is empty for p < 65536 (C ≤ 7) and p < 2.18·10⁹ (C = 8..11); Lemma S; Lemma P (to be applied only with the attainable periods P = e·gcd(d, (q−1)/e), e ≤ 2, d ≤ C; review).
  - COMPUTED / DATA: window-size (1..C)-sets at primes have trivial stabilisers and no high-overlap collineation (η_H ≥ 0.15–0.17 for every H of order ≥ 3); symmetry only at the minimum size (Klein, Hesse, small groups), decaying within 3–9 points; conics and subplanes at control level; stored structured witnesses are AGY-class (bounded degree and index) or finite groups, none in the window class. q = 27 set: stabiliser C₂ × C₂₆ inside the diagonal torus, containing H_{1,3} (structure real in char 3).
  - HEURISTIC (review): the "contradiction" of the relaxed S2-AI′ at p = 23..83 is only a comparison with the LP illustration of the chain tolerance; no tolerance is defined below p1(C, ε). The p = 23 values 0.0035/0.0055 are artifacts of a non-attainable period (read 0.016–0.021).
  - Scope (review): nothing about subgroups of unbounded order or index, or q → ∞. ROUTE TO PROOF: no.
- **Why it stopped:** finished as a data note; the conjecture's window is empty at every testable p.
- **Untried variants:** existential form V5 at more primes; stabiliser/overlap data at p ≈ 100–300 from group-free searches; Lemma P with attainable periods at p = 89..200.

## 4. Literature and novelty

### W10-status — Status and novelty audit of #1159 and of the repo's claims
- **Wave / dir:** wave 10, `2026-12-10_wave10_status_polymult_q17/` (lead W10-status, `ref_W10-status_1/`)
- **Direction:** literature / tooling
- **Method & exact parameters:** Fetched erdosproblems.com/1159, teorth problems.yaml and formal-conjectures. GitHub search found 1337isnot1337/solved-conjectures (PR 833, REFLEXIVE.md) and Heinz1729/monomial-blocking-curves. Re-verified the upper-bound witnesses p = 23..197 with two all-lines checkers, and regenerated the p = 149 (595 points) and p = 173 (691 points) cap-7 K_r witnesses.
- **Outcome:** #1159 is open as of 2026-12-10. Pre-emption: W1-C01-agyq54 (AGY Q5.4, gcd = 1 case, Θ_d(log q)) was published on 2026-11-26; its effective extension of AGY Thm 1.3 is also pre-empted. The audit mislabelled it as B05 (logic flawed, trivially fixable). Side findings: AGY state Abbott–Liu c > 2/log 2 for all odd q (the dossier says k odd); the Illés–Pisinger range is probably q ≤ 599.
- **Why it stopped:** Finished. Illés–Pisinger, Gács–Szőnyi 2008, ESS 1983 and Abbott–Liu were unreachable (proxy).
- **Untried variants:** obtain Illés–Pisinger 2001 / DIKU TR 97-13 (still unread as of wave 22), Gács–Szőnyi 2008, ESS 1983 and Abbott–Liu by PDF from the user; compare C01's explicit constants with solved-conjectures PROOF.md; check W1-B20 Theorem A against Kestenband 1981, Ebert 1985 and Fisher–Hirschfeld–Thas 1986.

### W22D-novelty — Literature and novelty check of the sweep bounds
- **Wave / dir:** wave 22, 2026-12-11_wave22_D_novelty
- **Direction:** literature
- **Method & exact parameters:** Re-verified all 14 sweep witnesses with 3 verifiers (the review used 4). Read erdosproblems.com/1159 and its forum, BI93 (via the brief), AL2 (recomputed: 2h+2 = 10..22), ESS/Heinz1729 (74–77), and plasma-ai/erdos. About 25 arXiv API queries (listed in the memo). OEIS keyword and value searches.
- **Outcome:** None of the 14 bounds was found in any readable source. Illés–Pisinger 2001 (J. Heuristics 7, annealing for q up to about 600) is UNREAD because the Springer login host is blocked; it could contain all of them. Status: "not found", not "new". BI93 per-prime values are second-hand. erdosproblems.com/1159 unchanged (open, 1 comment, 0 proof claims). No OEIS sequence.
- **Why it stopped:** source access blocked.
- **Untried variants:** read IP01 or DIKU TR 97-13 through a library, interlibrary loan or the authors. Read the BI93 per-prime tables (host real-j.mtak.hu was blocked). Cited-by searches in zbMATH/MathSciNet. The same check for the later bounds (127, 131, 163, 191, the wave-23 cap-8 sets, the six W24-kcensus cap-8 sets). (Later: W25-lit repeated the IP01 access attempts, all blocked, and tabulated all bounds up to 397.)

### W22D-recent-arXiv — Reading of post-2026-11 papers (2612.09330 and others)
- **Wave / dir:** wave 22, 2026-12-11_wave22_D_novelty
- **Direction:** literature
- **Method & exact parameters:** Read Conant–Freitag–Mubayi–Terry arXiv:2612.09330 (every finite partial plane embeds in a characteristic-2 Kantor–Williams semifield plane); Sziklai 2610.30503 and 2610.28002; Low–Schmidt 2611.20974; Braun 2106.05908.
- **Outcome:** None gives a bound on c. The bearing of 2612.09330 on #1159 is our interpretation. Review fix: "no bound on c" should read "no plane-specific bound" (the e ln q + O(1) bound applies to every plane). Suggests non-Desarguesian semifield planes of order 2^n as a test family.
- **Why it stopped:** finished.
- **Untried variants:** compute c for semifield planes of order 2^n. This is being started in W25-nondesarguesian.

### W25-lit — Illés–Pisinger access, arXiv/web sweep 2024–2026, our bounds against the readable literature
- **Wave / dir:** wave 25, 2026-12-12_wave25_lit (memo.md only; no review.md, no witnesses)
- **Direction:** literature
- **Method & exact parameters:** Access attempts for Illés–Pisinger 2001 (J. Heuristics 7, 59–76; DIKU TR 97-13) on 12 Dec 2026: link.springer.com page and PDF (JavaScript challenge), idp.springer.com, doi.org, pureportal.strath.ac.uk, hjemmesider.diku.dk, web.cs.elte.hu (all refused or unresolvable). arXiv API (rate-limited after a few queries) and the arxiv.org abstract search, newest 100 per query, with the query list in the memo; 204 distinct 2024–2026 ids screened by title, abstracts read where relevant. Four web searches. erdosproblems.com/1159 re-fetched. Abbott–Liu AL2 values recomputed. Table of our caps against the best readable source per prime.
- **Outcome:** IP01 still unread. Its instance size (about 360,000 binary variables) suggests q up to about 599 (an inference, not a reading). No 2024–2026 arXiv paper found by these queries gives values of c or bounds for blocking sets with bounded line intersections. GitHub issue teorth/erdosproblems #618 (C >= 3) is weaker than the repo's c >= 4. erdosproblems.com/1159 unchanged (open, last edited 10 April 2026, 1 comment). Not new: p = 5, 7, 11, 13; cap 5 at 23, 29 and cap 6 at 67, 79 (plasma). Every other bound: not found in any readable source, IP01 unread. AL2 never matches our caps for p >= 41.
- **Why it stopped:** source access blocked; arXiv API rate limit.
- **Untried variants:** IP01, DIKU TR 97-13 or the Delft report 97-36 through a library or a copy supplied by the user (contacting the authors is external contact and needs the owner's OK). Full-text search of journals, MathSciNet and zbMATH. Re-run the rate-limited arXiv API queries. Add the wave-25 bounds (cap 8 at 461, cap 9 at 401..1229) to the table.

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

### W30-lit-typeset — Deep literature lens: bounded-intersection transversals, prime-field tools, Lemma U
- **Wave / dir:** wave 30, 2026-12-12_wave30_lit_typeset
- **Direction:** literature (NO side) / data
- **Method & exact parameters:** arXiv API and arxiv.org searches (about 60 queries, listed in memo §5); full TeX of Nie 2609.07736, Héger–Nagy 2409.14213 §1–2, Asgarli–Ghioca–Yip 2301.06019, and grep of Bucić–Jain–Sivashankar 2503.14918, Sivashankar 2606.24878, Alon PRC-IV 2009.12692, Crupi–Ficarra 2507.05037; abstracts of Lewko 2609.27023, Korchmáros–Nagy–Szőnyi 2302.10162, Aguglia–Csajbók–Giuzzi 2305.17103, Csajbók 1310.7204, Bishnoi–Mattheus–Schillewaert 1703.07843, Li–Pott 2003.06678, Huczynska–Klawuhn–Paterson 2510.04675, Emmrich–Kunis 2506.02947, Kovács 2605.23437, De Boeck–Van de Voorde 1804.09511; erdosproblems.com #1159, #664 (+ forums) and a 24-problem tag sweep. Computation: Lemma U (Tao/Chebotarev uncertainty on pencil projections) over all flags for witnesses at p = 7, 11, 13, 17, 19, the Baer subplane and the Hermitian unital at q = 9, the 54-point two-graph set at q = 27, and random blocking sets at q = 9, 13, 27 (uncert.py, a few CPU-min); Lewko's prime-field incidence bound against the exact second moment (lewko_vs_moment.py).
- **Outcome:** No proof, and no conditional proof, of c(PG(2,p)) → ∞ in any source read. Additions:
  (1) Nie Thm 1.2 (proof), with Nie's strict k-arc convention (< k per line): for k = ⌈log q/(40 log log q)⌉ (≥ log n/(100 log log n)), whp no k-arc of a random half R is a transversal, i.e. R contains no blocking k-arc of PG(2,q); equivalently every transversal meets a block in ≥ log n/(100 log log n) points. Alon's size conjecture (PRC-V Conj. 4.7) is open per Nie; the wave-1 E02 memo states remark191 Conj. 3.2 as the size form τ(R_{1/2})/q → ∞. So BARRIERS_INDEX line 21 ("Alon Conj. 3.2 … solved by Nie") and TRIED_LOG lines 106 and 1013 overstate (Nie proves Er81 and the cap form only).
  (2) Héger–Nagy f*-avoiding sets: #1159 is the instance |f*(ℓ)| = q+1−C; the Nullstellensatz degree count needs total degree ≤ N, so it covers only C ≥ q (same wall as the W28 permanent row).
  (3) Disjoint blocking sets (AGY 2301.06019, Beutelspacher–Eugeni, Csima–Füredi, BMPS06, Kriesell's ⌊q/2⌋ conjecture): in PG(2,p) at most 2(p²+p+1)/(3(p+1)) disjoint blocking sets (Blokhuis), against Q²−Q+1 Baer classes in PG(2,Q²). The count differs between prime and square orders only through the minimum nontrivial blocking-set size (Blokhuis 3(p+1)/2 vs Bruen q+√q+1); with BMPS06 it lies in [(1/3−o(1))p, 2(p+1)/3) for primes; no cap information. It concerns the partition version, which is stronger than #1159's YES side, so it is not a NO lever.
  (4) Lewko's F_p incidence bound bounds rich lines from above and is weaker than the exact second moment until k ≳ 30|S|/p at p ≥ 10⁴ (at p = 101 and 1009 the crossover is k = 309–9289); the wrong-direction conclusion is already BARRIERS_INDEX row 29, so this is a quantitative addition only; Kakeya/Furstenberg-type size bounds are capped at 3p/2 by the projective triangle (Fact Z).
  (5) Lemma U: solid (theorem; at primes it holds for every function, so only a joint version could act); as a lever: not useful (data + heuristic). It fails for Baer/Hermitian at q = 9 (52 / 252 flags; 78 / 28 constant flags), but also for random blocking sets at q = 9 (5 of 7 random 30-sets in the review), holds for the q = 27 two-graph set, and the prime witnesses satisfy it (median margin 3–11, p = 7..19; minimum margin 0 at p = 7).
  (6) Erdős–Lovász/Kahn line, few-intersection-number and semiarc papers: no bearing. Non-Desarguesian planes: no arXiv result on bounded caps.
  (7) Reviewed (adversarial, review.md); required edits E1–E6 applied. The Nie overstatements (BARRIERS_INDEX row "Random-deletion design version", TRIED_LOG W1-E02-alon32) and the PRIOR_ART Nie entry were corrected in the wave-30 bookkeeping.
- **Why it stopped:** finished; journal hosts (Kahn 1994, Alon remark191/sum280, Green's list, BMPS06, Csima–Füredi, ISW91) not reachable.
- **Untried variants:** read Kahn 1994 and BMPS06 (cap of their disjoint blocking sets) through a library copy; the partition number with a cap constraint, k_C(q) = max number of disjoint (1..C)-sets, at q = 7, 8, 9, 11, 13 (prime vs square) (later: W32-polychromatic computed pc_C for q = 7, 9 and bounds at q = 8; q = 11, 13 open); a multi-pencil (joint) uncertainty statement that uses that g_d come from one 0/1 set; check remark191 Conj. 3.2 wording against PRC-V Conj. 4.7; ask the Budapest group whether a conditional NO is known (external contact, needs the owner's OK).

### W36-cites-ip — Citation graph (depth 2) around Illés–Pisinger 2001 and its predecessors
- **Wave / dir:** wave 36, `2026-12-12_wave36_cites_ip/` (memo.md, check.md; scripts/fetch.py, crawl.py, crawl2.py, zbmath.py, verify.py, verify2.py; data/ metadata JSON; crawl-file abstracts and keyword-hit zbMATH reviews removed before commit, verify*.json keep short abstracts/reviews)
- **Direction:** literature
- **Method & exact parameters:** backward references and forward citations to depth 2 of Illés–Pisinger, J. Heuristics 7 (2001) 59–76 (IP01), Béres–Illés 1993, Erdős–Silverman–Stein 1983, Abbott–Liu 1985, Boros 1988, Illés–Szőnyi–Wettl 1991, via zbMATH Open API, OpenAlex, Semantic Scholar, Crossref; about 280 works screened (83 via the two IP01 citers, 198 → 44 via the ESS citers); arXiv sources of 25 citing papers grepped; independent re-query of every claim in check.md (zbMATH by Zbl, Crossref, OpenAlex `cites:`, Semantic Scholar, arXiv spot searches).
- **Outcome:** no status-changing item (check). IP01 still unreadable (abstract and review withheld by every index; Springer answers with a browser check); exactly 2 citers in OpenAlex and Semantic Scholar (Szőnyi–Gács–Weiner 2003, Gács–Szőnyi 2008; Crossref counts 1). Boros 1988 confirmed by zbMATH review: for odd p, PG(2,p^e) has a 2p^e-point blocking set with ≤ p+1 per line, so c(PG(2,p^e)) ≤ p+1. ISW91 review states no line bound (the "cap 5/6 for q = 2^r" attribution stays second-hand). "Covering number" appears to be Illés's name (Béres–Illés 1993) for c(Π) (inference). New pointers: Gács–Szőnyi 2008 (91 references covering the whole line), Jensen–Toft chapter (section titles "Property B(s)", "Finite Projective Planes"), Botteldoorn–Coolsaet–Fack PG(2,9) / PG(2,11) data, Abbott–Liu property B(s) papers, Yi Yu's unrefereed Zenodo deposits (three different translation/André-plane settings; one says the universal bound remains open). Check corrections applied: Szőnyi–Gács–Weiner author order, Yi Yu settings separated, XunDi Bai attribution (odd q projective, square q affine), Szőnyi 1997 does not cite ESS83, crawl abstracts removed. No paper found proves c → ∞, c ≥ 5 or O(1) at primes (negative search evidence).
- **Why it stopped:** finished; MathSciNet, Springer full texts and zbMATH web citation lists not reachable.
- **Untried variants:** obtain IP01 (library copy or asking the authors, needs the owner's OK); read Gács–Szőnyi 2008 and the Jensen–Toft hypergraph chapter; read Yi Yu Part V (zenodo.24762576) to see whether #1159 is covered.

### W36-keyword-sweep — Keyword sweep for results on c(Π) over zbMATH Open, OpenAlex, Semantic Scholar
- **Wave / dir:** wave 36, `2026-12-12_wave36_keyword_sweep/` (memo.md, check.md; scripts/sweep.py, sweep_oa_s2.py, extract.py, check_wave36.py; data/candidates.json, key_papers.json, s2_status.json, check_results.json)
- **Direction:** literature
- **Method & exact parameters:** zbMATH Open, 43 queries (MSC 51E21/51E15/05B25 plus free text; 160 review hits); OpenAlex, 25 full-text searches (50 hits each) plus `cites:` for Illés–Pisinger, Béres–Illés, ESS, ISW91, Szőnyi 1992, Tallini 1987, Biliotti–Korchmáros, Biliotti–Francot 2000; Semantic Scholar 15 planned searches (mostly HTTP 429, incomplete); Crossref reference lists; deduplicated by DOI / Zbl / title; independent check of every record (check.md).
- **Outcome:** no status-changing item (check). No paper proves c(Π) ≥ 5 for any plane or determines c for a new order; the published table stops at Illés–Pisinger's upper bounds. "Covering number of finite projective planes" is used only by Béres–Illés and Illés–Pisinger. New class results: Tallini 1987 ((1,n)-sets; covers wave-33 Prop. C for all p, r: the primary source), Biliotti–Francot 1999 (finitely many non-standard (m,n,q) for fixed m; supporting) and 2000, Batten–Dover 2001 (blocking semiovals of type (1,m+1,n+1)), Batten 1991, Biliotti–Korchmáros 1991 (an early single-Singer-orbit search), Cossidente–de Resmini 2008 (minimal transitive co-transitive blocking sets); two-valued bounded-cap blocking sets exist in at most finitely many prime-power planes for each cap. Check corrections applied: Biliotti–Korchmáros "every"/"earliest" dropped (Brouwer 1980, Fisher–Hirschfeld–Thas 1986 earlier), "minimal" restored for Cossidente–de Resmini, Héger–Nagy JCD 33 (2025) 83–93, Boros pages 111–113 vs 111–114, Tallini 1987 primary for Prop. C, BCF 2025 Klein set and Ghent thesis unconfirmed. Abbott–Liu scope ("odd order" in the review vs "q = p^k, k odd" in PRIOR_ART) unresolved without the paper.
- **Why it stopped:** finished; Semantic Scholar leg incomplete (rate limits); no full texts reachable.
- **Untried variants:** read Biliotti–Francot 1999 (the m ≤ 1000 list, against the repo's 210 parameter sets), Biliotti–Korchmáros 1991 (which q, u give blocking orbits and their max e_i), Gács–Szőnyi 2008; finish the Semantic Scholar queries with an API key.

### W37-mine-blocking — Prime-only lemmas on large, double, triple and weighted blocking sets (|S| ≈ 1.5p..Cp)
- **Wave / dir:** wave 37, `2026-12-12_wave37_mine_blocking/` (memo.md, review.md; scripts/oa_find.py, zb_reviews.py, prop3_fullwindow.py, tfold_with_line.py, wdual_check.py; data/ metadata and outputs)
- **Direction:** literature (NO side) + two bookkeeping results
- **Method & exact parameters:** read in full (author preprints) Ball 1996 (multiple blocking sets and arcs), Ball double/triple, Ball polynomial-method survey, Ball–Gács 2009, Szőnyi–Weiner arXiv:1901.09649, Csajbók–Héger arXiv:1805.01267, Blázsik–Héger–Szőnyi arXiv:1909.02867, Bagchi arXiv:1712.07391, Ferret–Storme–Sziklai–Weiner; reviews/abstracts for the rest (tool table B1–B25). Computations: W28-p6 window cut with Ball on U for 5 ≤ p ≤ 397 (prop3_fullwindow.py); CP-SAT minimum t-fold blocking sets containing a line at p = 5, 7, 11; Lemma W checks on cap-4/cap-5 witnesses and the projective triangle.
- **Outcome:** reviewed (review.md). Result A (VERIFIED): Ball's Thm 4.2 has no line-free hypothesis for t ≥ 2, so W28-p6 Prop 3 holds on the whole cap-4 window. Count corrected after review: it excludes 185 sizes beyond W1-A05 Thm 2 (71 primes, 13 ≤ p ≤ 397), but W1-A05 Thm 1(B)/(C) already exclude 166 of them, so only 19 are new (all T ≡ 1, p ≡ 2 mod 3; 58 against Thm 1(B) alone); nothing at the centre. Lemma W (VERIFIED): W = Σ(x_L−1)[L] is a weighted T mod p dual set of fixed size T(p+1)+p, so any weighted Ball bound on W is vacuous and BHSz Thm 2.9 gives only s > 11p/8+2. Page nits corrected (17-page preprint, Thm 4.2 on p. 8). ROUTE TO PROOF: no.
- **Why it stopped:** finished; every prime-only tool needs small fold and excess, small defect, or graph/direction structure.
- **Untried variants:** (later: the I(f) measurement on transversal graphs was done in W37-recombine A3); FSSW/BLSS t mod p results re-read for a version with excess ≈ p; prove optimality of the p = 7, 11 CP-SAT values.

### W37-mine-polynomial — Polynomial-method tools over prime fields: statements, ranges, primality; root-of-unity Rédei
- **Wave / dir:** wave 37, `2026-12-12_wave37_mine_polynomial/` (memo.md, review.md; scripts/oa_lookup.py, zbmath_reviews.py, arxiv_q.py, bb_scalar.py, prop_r_check.py; data/ metadata and outputs)
- **Direction:** literature (NO side) + reformulation + data
- **Method & exact parameters:** zbMATH reviews / course notes / arXiv full texts for Rédei, Blokhuis 1994, Lovász–Schrijver, BBBSS, Ball 2003, Gács 2003, Szőnyi 1996/1997/1999, DSW 2021, Ball–Gács–Sziklai 2008, Ball 1996, Ball–Blokhuis 1996 (double), Blokhuis–Storme–Szőnyi 1999, Blokhuis–Pellikaan–Szőnyi 1997, Szőnyi–Weiner k mod p (1901.09649), Blokhuis–Markó–Szőnyi (2610.41357), Ball–Blokhuis 2013 (root-of-unity Rédei), Biró 2000, BSW03, Alon–Füredi, Brink, Héger–Nagy, DKSS. Computation: Ball–Blokhuis scalar p²-criterion for affine sets with ≤ C per line, p ∈ {11,13,17,31}, C ∈ {4,5,6,8} (bb_scalar.py, ~1 CPU-min); Proposition R checked on q7_cap4, q11_cap4, q13_cap5 and damaged copies (prop_r_check.py).
- **Outcome:** reviewed (review.md); catalogue accurate in substance. 22 tools catalogued; every prime-only tool needs H1 (|S| < 3(p+1)/2), H2 (exact pencil cover / Rédei type), H3 (defect < (√p/2)(p+1) lines) or H4 (|S| ≈ (C−1)p: Ball 1996 Thm 2(ii) on the complement gives s ≤ (C−1)p+1). New: Proposition R (VERIFIED): with a tangent at d0, blocking ⟺ the signed subset-sum counts are constant along every line through d0; scalar content automatic for blocking (Lucas), and on the cap side it excludes exactly n > (C−1)p+1 (recomputed). Sets of even/odd type are void for odd q. Corrections after review: the false "Lemma Δ(ii) and W17 remove s ≤ 2p" removed (they exclude no sizes); U is ⌈T/3⌉-fold for every s; Thm 5.13 of Blokhuis–Markó–Szőnyi has five cases; Ball 1996 is available as the author preprint; two verbatim phrases of Ball's slides paraphrased.
- **Why it stopped:** finished; no tool acts at the centre; the root-of-unity Rédei polynomial is an exact reformulation whose scalar content is the top-of-window arc bound.
- **Untried variants:** group-ring form of the (1..C) condition (all p+1 projections of ∏(1+Z[a]) flat with multiplicities in [1,C]) as a target for an additive-structure argument; read Ball–Blokhuis 2013 §3; ELTE sources (Sziklai's book) once web.cs.elte.hu answers.

### W41-oa-hunt — Search for legal open-access copies of IP01, SGW03, GS08, BST05 and Kahn 1994
- **Wave / dir:** wave 41, `2026-12-12_wave41_oa_hunt/` (memo.md, check.md; scripts/oa_locations.py, retry_rate_limited.sh, check_w41.sh; data/oa_locations.json, access_log.json; caches not committed)
- **Direction:** literature
- **Method & exact parameters:** Unpaywall, OpenAlex, Semantic Scholar and zbMATH Open metadata for Illés–Pisinger 2001 (IP01), Szőnyi–Gács–Weiner 2003 (SGW03), Gács–Szőnyi 2008 (GS08), Boros–Szőnyi–Tichler 2005 (BST05), Kahn 1994 (JAMS 7); access attempts at the publisher copies and every recorded repository location (CiteSeerX, Copenhagen research profile, eprints.sztaki.hu 5122/5644/4026, Rutgers), ELTE / Rényi author pages, CORE, HAL, scholar.archive.org, Semantic Scholar snippet search, EuDML, the cage.ugent.be preprint database; Blokhuis's 1998 Ghent intensive-course notes read outside the repo. Béres–Illés 1993 not re-searched (already read, PRIOR_ART seventh pass). Independent re-query of every claim in check.md (2026-12-13).
- **Outcome:** no new full text read: Kahn 1994 (AMS free back issue) and BST05 (Elsevier open archive) are bronze OA but return bot-verification pages; IP01, SGW03, GS08 closed at the publisher; all author-version hosts unreachable; OpenAlex reports no repository full text for any of the five. zbMATH reviews: BST05 is about defining sets of lines (≤ 22 q log q in general, ≤ 5 q √(q log q) in PG(2,q)); Kahn 1994 proves n(r) = O(r); neither review mentions c(Π) or bounded line intersections. New pointers (not found in the repo before): CiteSeerX 10.1.1.11.6355 (an IP01 submitted version; check: its identity with DIKU TR 97-13 is plausible but UNVERIFIED) and Blokhuis's 1998 Ghent notes (survey of blocking sets; "Erdős" only in a reference title, no Erdős–Silverman–Stein, no "covering"; cites Illés–Szőnyi–Wettl 1991 only for PG(2,9) spectrum constructions and strong representative systems; weak negative evidence). Check correction: the memo's "wave-36 guess that BST05 uses 'covering number' is not supported" was overstated; OpenAlex full-text search still returns BST05 and Kahn 1994 for "covering number" + "projective plane", so the term very likely occurs, probably in the hypergraph cover-number τ sense; the review gives no sign of c(Π). Nothing status-changing (check).
- **Why it stopped:** all reachable sources exhausted; publisher bot checks, unreachable repositories and rate limits.
- **Untried variants:** open CiteSeerX 10.1.1.11.6355 and eprints.sztaki.hu 5122 / 5644 from a normal network; read Kahn 1994 (ams.org) and BST05 (ScienceDirect) in a browser session; retry scholar.archive.org and the Semantic Scholar snippet search for "Illés and Pisinger"; read GS08 for a 2007 status statement.

### W41-forward-boros — Forward citations of Boros 1988, Abbott–Liu and the other early c(Π) papers; keyword sweep
- **Wave / dir:** wave 41, `2026-12-12_wave41_forward_boros/` (memo.md, check.md; scripts/fetch.py, crawl_oa.py, s2_forward.py, oa_fulltext.py, keywords.py, check_verify.py; data/oa_forward.json, s2_forward.json, oa_fulltext.json, keywords.json (1.4 MB, regenerate with keywords.py), classified.json)
- **Direction:** literature
- **Method & exact parameters:** seeds Boros 1988, Abbott–Liu 1985, Abbott–Liu property-B(s) papers (DM 1981, Combinatorica 1987), Abbott–Hanson–Liu 1981, Silverman–Stein 1980, Erdős–Silverman–Stein 1983, Illés–Szőnyi–Wettl 1991, Alon–Füredi 1989, Bissacot–Doin 2017; depth-1 forward citations via OpenAlex `cites:` and Semantic Scholar; OpenAlex full-text search for the citation strings; keyword sweep (zbMATH 22 queries, OpenAlex 13, Crossref 6, arXiv 10) on blocking arcs, (k,n)-arcs without external lines, bounded-intersection blocking sets, property B(s), sets of type (1,n), blocking semiovals; arXiv sources of four papers grepped outside the repo, not stored; independent re-check of every claim (check.md).
- **Outcome:** no value of c(Π), no c ≥ 5, no O(1) bound at primes, no c → ∞ for any family (negative search evidence). Boros 1988 and Abbott–Liu 1985 have 0 linked OpenAlex citers, no Semantic Scholar match, no zbMATH `ci:` result via the API; the full-text search finds only AGY 2026, Yi Yu zenodo.24732985 and Jensen–Toft (all already in the repo); Illés–Pisinger 2001 and Gács–Szőnyi 2008 cite both (confirmed via Crossref reference lists), Béres–Illés 1993 unconfirmed. So nothing indexed after 2008 except AGY 2026 follows up Boros's c(PG(2,p^e)) ≤ p+1 or the Abbott–Liu constant (as far as these indexes show). Additions without bearing: Landman–Robertson 2014, Füredi 1991, Achlioptas–Iliopoulos–Sinclair 2019, Bíró–Hamburger–Pór–Trotter (uses ISW91 only for d ≤ q√q+1), Bhowmick–Roche-Newton 2024 (arc containers), Kim–Lund–Pham–Yoo 2023, Zuanni 1993, Kiss–Szőnyi chapter DOI -6, Blokhuis 1996 (Erdős-80 survey; review silent on ESS, paper unread). Check corrections applied: Bruen–Silverman I/II are by Robert Silverman per zbMATH, not the (Ruth) Silverman of ESS; Bruen–Silverman I has no zbMATH review; Biró et al. has four authors; Cherowitzo–Holder, Czerwiński, Bruen–Silverman II, Kiss–Szőnyi chapter -7 and Mengyán were already in wave-36/37 data (`new_to_repo` flags corrected); Zuanni's cap ≤ k−1 is an elementary dual count, not in the review. Nothing status-changing (check).
- **Why it stopped:** finished; Semantic Scholar title matching failed for five seeds and keyword search hit HTTP 429; zbMATH `ci:` unusable through the API; Crossref has no open cited-by data.
- **Untried variants:** zbMATH web citation lists for Boros 1988 and Abbott–Liu 1985; Semantic Scholar keyword queries with an API key; read the Kiss–Szőnyi chapters 6–7 and Blokhuis 1996 for a statement of the problem's status; confirm Béres–Illés 1993 cites Boros.

## 5. Tooling

### DS2-con-ab — Counting window (a) and mod-3 lemma (b) as extra SAT constraints, q = 13 cap 4
- **Wave / dir:** dossier step 2, 2026-12-10_dossier_step2_a03lp
- **Direction:** tooling (q = 13 pipeline)
- **Method & exact parameters:**
  - aug.py adds (a), (b) and the t4-window T to the canonical dcnf.
  - Kissat 4.0.4 + drat-trim on 11 items from cases 7-25..7-28; variants plain / A / B / T / AB / ABT.
  - 40 random q = 7 items; Klein control.
- **Outcome:**
  - Constraints are implied (they remove no model).
  - AB slower: geometric mean 1.165×, one timeout at 1800 s (7-28 #13677). CDCL is 53–326× slower than xccl 1.3.
  - aug.py asserts on 4 of 40 q = 7 items.
  - Do not adopt.
- **Why it stopped:** no logical strength, no speedup.
- **Untried variants:** none useful. Only if forced: an xccl-integrated version with LRAT export and a speed gate on 30–40 items per case.

### W22B-solver-compare — Solver comparison on p = 41, tetra, K = 5 (155 orbits)
- **Wave / dir:** wave 22, 2026-12-11_wave22_B_local_invariant_search
- **Direction:** tooling
- **Method & exact parameters:** kissat (from the sweep), CaDiCaL for 300 s, CP-SAT with 4 workers for 200 s, ls2 weighted with 3 seeds, ls2 unweighted.
- **Outcome:** kissat 4436 s. CaDiCaL and CP-SAT timed out. ls2 weighted: 1–3 s; the review re-ran it at 0.1–12.5 s, depending on the seed. Unweighted: 4–15 s. Review caveat: CaDiCaL under the larger group toruscyc:4 takes 0.1 s, so choosing the group matters as much as choosing the solver.
- **Why it stopped:** finished. ls2 became the default (later lsinv `ls`).
- **Untried variants:** the comparison at larger p and K = 7/8 hard instances (W24-kcensus-cpsat found CP-SAT no faster than dfs on cap-8 instances). Portfolio or parallel ls2 with many seeds.

### W23-lsinv-tool — compute/lsinv: group-invariant tool for p = 199..997 (build, review, dispatch package)
- **Wave / dir:** wave 23, `compute/lsinv` (README, params.txt), review in `2026-12-12_wave23_largep/review.md`
- **Direction:** tooling
- **Method & exact parameters:** groups.py (singer:d:f, kr:r with gcd filter and canonical classes, torus, toruscyc, hesse, hesse_sub, klein, icosa, octa, tetra). orbinc.c (union-find, O(p²) memory, about 1 s per group at 997). build_instance.py (maxorb 20000, maxnz 1.2e7). lsinv.c modes: `ls` (ls2 port), `dfs maxsel` (complete; fuzz-tested on 600 instances; agrees with CP-SAT), `count` (lower bound on solutions only). driver.py: groups by orbit count, round 0 short dfs, then rounds alternating ls and dfs with slices doubling from 60 s to 3600 s, stop at the first SOL. run.sh: three verifiers, src/verify.py only for p <= VERIFY_PY_MAXP = 500, VERDICT line. params.txt: 40 primes 199..997, 18000 s each; Klist `7` at the 17 primes that already have cap 8, `7,8` at 373, 389, 401..997. Review fixes applied (count wording, FOUND_UNVERIFIED, VERIFY_PY_MAXP, kr:r added).
- **Outcome:** Review: orbits and incidences confirmed at p = 43 (14 specs) and 211 (16 specs). Test chunk 199 K7 (300 s): hesse and torus:6 EXHAUSTED, NOT_FOUND overall. 211 K8 found in 1 s. Build report: p = 997, 18 groups exhausted (not re-run by the review). Re-finds 41 K5, 163 K7, 191 K7, 173 K7, 197 K7 in about 1 s. Packaged, committed; no Actions run results are recorded in the files read.
- **Why it stopped:** awaiting dispatch / results.
- **Untried variants:** the full 40-chunk dispatch (`name=lsinv chunks=40 tools=no`; needs user approval). Remove kr:2/kr:3 from the K = 8 slots at 401..997, since W25-kr1d-census proves them dead there, freeing time; other kr:r classes are still open. Add csd/cnd conic groups and non-K_r cyclic diagonal groups. A cap-9 sweep at 500..1000.

### W24-kcensus-cpsat — Independent CP-SAT cross-check of EXHAUSTED verdicts
- **Wave / dir:** wave 24, 2026-12-12_wave24_kcensus
- **Direction:** tooling / verification
- **Method & exact parameters:** CP-SAT (ortools 9.15, 1 worker), 1 <= Σwx <= K per line orbit, on shared instances. The review used its own instance construction. Side run: 15 s on K = 8 timeouts.
- **Outcome:** 9/9 agreement (INFEASIBLE = EXHAUSTED) at (307,8,kr:6/11/42), (367,8,kr:80/104), (389,8,kr:94), (397,7,kr:5/7/101). The review added (199,7,48), (367,7,23), (367,8,80), (397,7,5), (251,8,73). Extra: (337,8,kr:6/7/18/45) INFEASIBLE. UNKNOWN on 24 others; CP-SAT is no faster on hard cap-8 instances.
- **Why it stopped:** finished.
- **Untried variants:** DRAT/LRAT certificates for family-level UNSAT (none exist). Cross-check of the 8 kr:3 K = 8 EXHAUSTED verdicts, now redone by W25-kr1d-census's 1-D solver (agreement 140/140).

## 6. PG(2,13) cap-4 pipeline (c(PG(2,13)) = 5)

### Q13-round1-direct — PG(2,13) cap 4: direct CaDiCaL on all 37 (k,s) cases
- **Wave / dir:** PG(2,13) pipeline, `results/q13_cap4_status.md` (Round 1, 2026-11-30 → 12-01)
- **Direction:** NO (exact value c(PG(2,13)) = 5, i.e. no cap-4 set)
- **Method & exact parameters:** `src/gen_cube.py 13 k s --drop pt,t4`, CaDiCaL, 16,200 s per case, drat-trim required. Pipeline tested at p = 7 (run 46511080875).
- **Outcome:** 37/37 no verdict (timeouts).
- **Why it stopped:** too hard unsplit.
- **Untried variants:** none useful; superseded by splits.

### Q13-counting-certificates — Counting/level-2 certificates and Lemma T (window and case exclusions)
- **Wave / dir:** PG(2,13) pipeline, `results/counting/*`, `compute/l2cat`, `compute/l2T24`, `compute/c724_l2box`, `compute/lemmaT25`, `compute/n6tomo`, `compute/n5h`
- **Direction:** NO
- **Method & exact parameters:** Exact certificates (Lemmas P and Δ) exclude s <= 23 and s >= 35, leaving 24 cases (24 <= s <= 34). Level-2 integer certificates (l2bb + verify). Lemma T (by hand) plus T3 (1,711 frames DRAT-verified, run 48210142728) gives TMAX = 2 at s ∈ {24, 25, 26}; T4–T6 give TMAX = 3 at s = 24. Root bounds B4. BB86 used for some survivors.
- **Outcome:** Closed: 6-24 (Lemma T), 6-25 (TMAX = 2, every t4 33..37), 7-24 (t4 = 33, 35, 36, 37, 38 (given BB86), 40 by certificates; 39 by DRAT, see Q13-DRAT-splits). Excluded: 7-25 t4 = 33..36 and 7-26 t4 = 36. The l2cat level-2 catalogue (run 47380100182) excluded no t4. TMAX = 3 at s = 25, 26 closes nothing. Lemma T2 (TMAX = 1) probe: 0 of 8 frames decided in 900 s; not pursued. Human review of Lemmas Δ, T and BB86 uses is still open.
- **Why it stopped:** the counting route is exhausted at s >= 25 (survivors remain); replaced by SAT/xcc.
- **Untried variants:** audit item 6 (Q13-audit): TMAX = 2 route (itemg.py) for 6-24 and 7-24 as the primary route (it removes BB86, T4–T6 and the 18,480-item split). Archiving the large level-2 certificates (item 5). Lemma T2 at higher cost (>= 1,500 core-h estimate).

### Q13-DRAT-splits — Case-specific SAT splits with drat-trim (kissat/CaDiCaL)
- **Wave / dir:** PG(2,13) pipeline, `compute/e627t39`, `compute/q13_8_25`, `compute/w_cnc8`, `compute/q13_9_28_lx`, `compute/q13_10_31_lx`, `compute/c724_t39`, `compute/c826_t48`, `compute/c826_all`, `compute/lemmaT25` (T3)
- **Direction:** NO
- **Method & exact parameters:** Splits by t4, P0 type, frame, lex-min pencils and Z-items; every item `s UNSATISFIABLE` plus drat-trim `s VERIFIED`; acceptance scripts rebuild CNF hashes (partially, see Q13-audit).
- **Outcome:** Closed: 6-27 t4 = 39 (3,346 cubes); 8-25 (6,600 items, and independently cube-and-conquer run 47426266247); 9-28 (4,620 Z-items × 220 leaves); 10-31 (1,980 Z-items, about 400 job-hours); 7-24 t4 = 39 (18,480 items); 8-26 (c826_all, 6,600 items covering every t4 at once). Failed or abandoned: u_t1134_82 (0/48 items, 2400 s kissat); c624_t36 (0/49 in 3600 s, split too weak); 8-26 cnc (0/30); 9-29/10-32 local kissat probes (no verdict or too slow); c726_t36 (332,710 items) not dispatched, made unnecessary.
- **Why it stopped:** superseded by the xcc route for the remaining cases.
- **Untried variants:** audit item 4: full CNF rehash for 8-25 primary, 7-24 t4 = 39, and the 9-28/10-31 leaf CNFs. A second DRAT checker on a sample.

### Q13-exact-search — Exhaustive tomography / search programs (no DRAT)
- **Wave / dir:** PG(2,13) pipeline, `compute/e640d`, `compute/t827_39`, `results/q13_826/NOTE_t36.md`
- **Direction:** NO
- **Method & exact parameters:** Independent exhaustive search programs (2–3 per item) on reduced frames.
- **Outcome:** 6-27 t4 = 40: 112/112 items with 0 solutions, three programs. 8-27 t4 = 39: 20/20 items, two programs. 8-26 t4 = 36: 20/20 items. Weaker standard than DRAT; stated as such in the paper.
- **Why it stopped:** finished. 8-26 and 8-27 were later re-closed by DRAT or xcc.
- **Untried variants:** 6-27 through the all-t4 xcc route (`mkcaseq.py 6 27`) for an LRAT closure. This is audit item 3, not started.

### Q13-audit — Adversarial audit of "c(PG(2,13)) = 5" (7 items × 3 lenses)
- **Wave / dir:** 2026-12-10, `notes/research/2026-12-10_q13_audit/report.md` (relates to `results/q13_cap4_status.md`)
- **Direction:** tooling / verification (NO direction at q = 13)
- **Method & exact parameters:** Seven items, each audited through three independent lenses (21 reports): reduction to 24 cases; allt4q coverage; dcnf relaxation; D1/D1o/R8g/R11d drop rules; Lemma T (TMAX; 6-24, 6-25, 7-24); pipeline (xcc + DRAT routes, checkers, acceptance); closed cases. Case lists, t4 windows, drop counts (D1o 0/80/120; kept 472,700), CNF hashes and regenerated certificates were recomputed. ASan on lrat-check-strict.
- **Outcome:** No mathematical error and no uncovered subcase; no gap-serious verdict. S1 gaps: the window kills 6-24/33, 7-24/31, 7-24/32 and 10-33/73 were unarchived (reproduced lemma-free: 1/1, 4/4, 439/439, 6/6 certificates); Lemma T was missing from the paper. S2 gaps: incomplete not-machine-checked list; D1o/R11d unstated, with R11d's xcc justification wrong (it should cite harditems Lemma 2.3); 6-24 t4 = 36 evidence unarchived (LP minimum x = 60 against ≤ 45); stale Q1 bullet; missing CNF-rebuild acceptance for 8-25, 7-24-39, 9-28 and 10-31 leaves; 6-27 t4 = 40 has only exhaustive search, no DRAT. S3: real heap-overflow bug in lrat-check-strict addClause, no impact on the actual runs. Since the audit, `results/counting/l2kills/` was archived, Lemma T is in paper.tex (§lemmaT), the overflow is documented in compute/xcc/NOTE.md, and 23 of 24 cases are closed, with 8-30 running.
- **Why it stopped:** Finished as an audit. Closure was pending the open cases and human review of Lemma Δ.
- **Untried variants:** TMAX = 2 route (itemg.py) on 6-24 (t4 = 33, 35, 36) and 7-24 (t4 = 31..40), removing BB86 and the 18,480-item split (check whether done); move 6-27 t4 = 40 to the xcc/LRAT route; full rehash scripts for 8-25 (about 2 CPU-h) and 7-24-39 (about 8 CPU-h); leaf-CNF sampling in check_base.py; pin the dropd1, dropd1o, mkcaseq and drat-trim versions; second-checker sample of the DRAT proofs (lrat-trim or cake_lpr); add a `v1 ≥ 2q+1−s` verifier option for 7-24-38; human expert reading of Lemma Δ, Lemma T and Lemma 2.3/R8g.

### Q13-round3 — Round-3 decision memo: symmetry reduction, Lemma V1 (priority D1 with m > 1), cost hot spots
- **Wave / dir:** PG(2,13) pipeline, `notes/research/2026-12-09_q13_round3_memo.md`
- **Direction:** tooling / NO (q = 13)
- **Method & exact parameters:** Three angles; GO only if something was found and both refuters voted sound. (1) Symmetry: collineation stabiliser of the normal form (P0, L0, L1, L2, Q1, R, M1); autcheck.py on all 1,980 items of 10-32 and the first 2,500 items of 9-30 and of 7-26; stab.py on pencil representatives. (2) Lemma V1: P0-type priority. 7-27: take a (4,1,2) point as P0 if there is one, else D1 with m = 3 on the (3,3,1) items. 8-29: take a (4,0,2) point if there is one, else m = 2 on the (3,2,1) items. Two refuters (prescheck and verify_l2bbK re-runs, a HiGHS rebuild of the E0–E2 levels, a positive control on PG(2,7) sets and Klein's q = 11 set). (3) Cost hot spots: a cost model from 120 calibration items, log10(nodes) = −2.78 + 1.027k + 0.892 v3 + 0.599 v2; merging over t and over Z; a no-proof prototype of global prunes (k-cap, minimality, total t4 cap).
- **Outcome:** (1) NO-GO: the stabiliser is trivial (orbit-reduction factor 1). (2) GO, 2/2 sound: 7-27 (3,3,1) 137,640 → 109,002 items; 8-29 (3,2,1) 52,700 → 47,260; −34,078 items in all, about 280 CPU-h (about 3 % of the ~9,300 CPU-h then remaining). Preconditions: 8-29 needs the (4,0,2) items to carry no t4 constraint; no mixing with priority rules that prefer 331 over 412 or 321 over 402; the 7-27 m = 3 bound rests on 27 level-2 certificates checked only by the repo's verifier; HiGHS runs are floating point. (3) NO-GO: merging over t saves 0.2 %, merging over Z costs more than 100×, global prunes give 0–0.8 %. By-product: per-case cost table (8-30 about 1967 CPU-h, 8-31 1406, 8-29 1291, 9-31 1281, 7-27 1242, ...).
- **Why it stopped:** decision taken. V1 was not implemented in the pipeline (no `--lemma-v1` flag in the repo); 7-27 and 8-29 were later closed through D1/D1o/R11d (Q13-xcc-route), so V1 is now moot for them.
- **Untried variants:** a V1-type P0-priority lemma for the open case 8-30 (not derived). The CNF-level lex tie-break clause for leader frames that tie on --clsvec (estimated marginal, not pursued). An independent exact level-2 check of the 27 certificates. Checking whether V1 stacks with D1o.

### Q13-xcc-route — xccl exact-cover search with LRAT refutations (D1 / D1o / R11d item filters)
- **Wave / dir:** PG(2,13) pipeline, `compute/xcc`, `compute/allt4q` (mkcaseq, dropd1, dropd1o, typeprune), `compute/x*`, `compute/y*`
- **Direction:** NO
- **Method & exact parameters:** allt4q items (kept types, frame-class lex-leader, `--drop pt`). xccl versions 1.0, 1.2 (about 4.5× faster checks) and 1.3. Every item checked by lrat-check-strict and lrat-trim. accept.py rebuilds every CNF. Drop rules: D1 (Lemma R8g, m = 2, uses BB86), then D1o plus R11d (pinned key table). Calibration: 8 items per case, 120/120 UNSAT.
- **Outcome:** Closed 9-29 (4,620), 7-25 (71,168), 8-27 (24,180), 11-34 (620), 10-32 (1,860), 7-26 (95,440), 9-30 (8,620), 8-28 (33,920), 10-33 (1,380), 7-28 (28,280), 9-32 (5,520), 7-27 (179,960), 9-31 (14,260), 8-29 (52,080), 8-31 (14,140), each ACCEPTED. 23 of 24 cases closed. Open: 8-30 (run 48914447463 and follow-ups, in progress). Several runs were cancelled by the 24 h queue limit and re-dispatched.
- **Why it stopped:** 8-30 still running.
- **Untried variants:** finish 8-30 (needed for c(PG(2,13)) = 5). Audit item 7: fix lrat-check-strict and pin the dropd1/dropd1o/mkcaseq shas in accept.py. Re-run the earlier DRAT-route cases through xcc for one uniform certificate standard. The same pipeline for PG(2,16) or PG(2,17) cap 4 (cost: see W10-q17, about 10¹⁰ CPU-h at q = 17 without a better normal form).

## Untried variants worth considering

The most promising untried variants and combinations across entries. Each bullet gives the entries it draws on, a cost tag (low = hours of local CPU or reading; medium = a day or a CI dispatch; high = large CI campaign or open-ended theory), and the barrier it might hit. Check the cited entries for what was already done before starting.

1. **Finish PG(2,13) case 8-30, then the audit clean-ups** (pin shas, fix lrat-check-strict, move 6-27 t4 = 40 to xcc/LRAT, TMAX = 2 route for 6-24/7-24). Refs: Q13-xcc-route, Q13-audit, Q13-exact-search, Q13-counting-certificates. Cost: medium. Barrier: none; engineering only.
2. **Long dedicated runs on the model-ranked K = 5 targets** (47 singer:1:1, 53 singer:7:0, 47 tetra, 61 singer:13:0) with multi-seed ls2 plus lsinv dfs, ≥ 1 h each, choosing the largest group first (a larger group turned 4436 s into 0.1 s at p = 41). Refs: W22C-predictions, W22B-ls2-sweep, W22B-solver-compare, W22A-p41-stabiliser. Cost: low. Barrier: none known; failure is not evidence.
3. **Full lsinv dispatch with a changed group list**: drop kr:2/kr:3 at 401..997, add conic stabilisers csd/cnd and non-K_r cyclic diagonal groups diag(t^a, t^b, 1), add toruscyc in sweep `candidates()`; also try K in ascending order. Refs: W23-lsinv-tool, W25-kr1d-census, W24-kcensus, SW-sweep-main, W22B-ls2-sweep. Cost: medium (needs user approval). Barrier: W25-Kr-theoremK-type family barriers may extend to these groups.
4. **kr1d solver beyond r = 2, 3**: r ≥ 4 at p = 101..997, kr:2 K = 8 at 347..397, and K = 9 up to p = 2000 to locate where cap 9 dies. Refs: W25-kr1d-census, W24-kcensus, W25-kr3-iid-model. Cost: low. Barrier: Theorem K (cap → ∞ for r = o(log p)); data only.
5. **Pencil lemma / Theorem K analogue for torus:m, toruscyc:m and diag(a^s, a^t, 1) with both gcds > 1**, and an adversarial review of (K3)/(K4). Refs: W25-Kr-theoremK, W15-sq-lemmaP-thmT, W9-construct-C1, W22A-curvefam. Cost: medium. Barrier: no pencil lemma for semiregular groups (W25-singer-S1-S4 S3).
6. **Few-orbit scan extended**: ≤ 4 orbits, plus torus/toruscyc/conic groups; specifically p = 163 singer:399:0 and p = 191 singer:403:0. Refs: W22C-fewcheck, W22A-Gm-SAT. Cost: low. Barrier: fixed configurations block at most 2 orders (W3-sporadic B).
7. **Non-Desarguesian planes**: c(Hall(25)), semifield planes of order 2^n, all planes of order 9, 16, 25, 27 compared with PG, using lsinv-style dfs on orbit instances. Refs: W25-nondesarguesian, W22D-recent-arXiv, W12-otherfamily, W15-sq-witnesses. Cost: medium. Barrier: the e·ln q generic bound applies to every plane (W1-B05, W2-pencil).
8. **c(PG(2,25)) exactly**: non-cyclic groups (Frobenius twists, PGL(2,25) on a conic), then a q = 13-style exhaustive cube split if needed. Refs: W15-sq-cap4Q25, W15-sq-witnesses, Q13-xcc-route. Cost: high for the exhaustive part. Barrier: none; may simply be large.
9. **q = 17/19 cap 4**: dispatch `compute/sym1719` (trivial stabiliser), then try to kill the dominant cases 8-33 (t4 = 65, 66) and 9-36 with side constraints combined: W8-flag forbidden compositions, W9-triangle per-line rows, W8-redei Δ (still bites for p ≤ 53), W14-tangents-M3 congruences. Refs: W10-q17, W8-flag, W9-triangle, W8-redei, W14-tangents-M3. Cost: high (about 10¹⁰ CPU-h without a better normal form). Barrier: counting alone exhausted (W19-charfilter-barrier).
10. **Integer-type / incidence-local counting layers** (the escape routes of the Tarski barrier): a local L layer recording S-point profiles per line, plus off/off pair identities and per-line rows together, at q = 17, 19; or a k = 8 flag-SDP restricted to the MacLane/AG(2,3) family. Refs: W6-arith-P, W8-flag, W9-triangle, W19-charfilter-barrier, W5-sdp. Cost: medium. Barrier: W19-charfilter-barrier if the system is secretly real/polynomial in q.
11. **Mod-3 load stability theorem**: "loads in {0,3} mod 3 except on O(p) lines", combining Szőnyi–Weiner stability with W14-tangents-M3 and the type-[1..C]-mod-p reformulation. Refs: W16-nearcube, W13-galois Th. 2, W14-tangents-M3, W1-A05-window. Cost: high. Barrier: 2/3 barrier on Rédei counts (W16, W17, W18).
12. **Nonlinear mod-r identity with r | p+1** that sees Σn mod (p+1), or Segre-type identities valued in non-linear invariants. Refs: W12-radon, W13-galois, W14-segre-glt. Cost: medium. Barrier: weight-linear blindness (W13-galois Th. 1) if the identity turns out linear.
13. **Singer-coset phase information**: third/fourth moment with Gauss/Jacobi phases for specific m; phase correlation Σ Ŝ(ξ)conj(D̂(ξ)) on the cap-5/6 witnesses at p = 23, 29, 31, 67; small-d sieve. Refs: W25-singer-S1-S4, W12-flat, W1-A16-singer, W9-construct-C1. Cost: medium (numerics) / high (proof). Barrier: obstruction (O), no known cancellation theorem.
14. **Rich curves on cap-4 sets**: rich-conic and rich-cubic counts at p = 13..31, nef-weighted tangency modelling at q = 27, and a Pascal / Cayley–Bacharach forcing mechanism. Refs: W21-covers, W20-bmy-B1B2, W19-charfilter-data. Cost: medium. Barrier: r = 4 neutrality; nothing forces rich curves.
15. **Char-0 question Q**: complex arrangements with ≤ 4 points per line and t2 + t3 = O(n), construct or exclude. Refs: W20-bmy-B1B2, W21-height, W20-bmy-liftA. Cost: high. Barrier: none known (Melchior settles only the real case).
16. **Signed relaxation type A at q = 13, a = 4**, analytically via Rédei (5-line at infinity) and with implied constraints before any SAT; DRAT for q = 7 types A, B. Refs: W13-signedsat, W18-pseudoG, W12-radon. Cost: medium. Barrier: may be as hard as the original problem.
17. **c_aff(AG(2,11)) with a reordered split** (size s first, then orbit, then a second 4-line), cube-and-conquer, with the t2 + t3 window as a constraint. Refs: W17-affine-sat11, W17-affine-values, W1-E01-affine. Cost: medium. Barrier: none; not a reduction to #1159 (data only).
18. **(0,1,4)-sets at p = 17 (v = 52) and p = 23 (v = 25, 28)** using the tight equality structure (a_X ∈ {12,13}, dual (0,2,5)-set of size 34). Refs: W7-014gen, W6-014, W4-steiner. Cost: medium. Barrier: settling it does not give c ≥ 5 (needs stability, W3-supersat4).
19. **Certify cheap uncertified UNSATs**: PG(2,7) typed sets, signed types at q = 7, the 12 cubic-seeded UNSATs at p = 13, the G48 uniqueness at p = 41, the 444 q = 17/19 DRAT proofs (archive). Refs: W14-tangents-A22sat, W13-signedsat, W1-A02-green68, W22A-p41-stabiliser, W10-q17. Cost: low. Barrier: none.
20. **Violation-floor measurement**: long cap-5/6 local search (not invariant) at p ≤ 400, tracking whether the minimum number of violated lines stays ≤ αp with α < 1 (amplification signal). Refs: W12-kahn, W2-amplif, W1-B03-absorb. Cost: low–medium. Barrier: local-search floor is algorithmic, not evidence.
21. **Better counting models**: a second moment, a model quotiented by the normaliser T/K_r, a correlated kr model, calibration at 37 ≤ p ≤ 100; then refit growth with all data up to 397. Refs: W22C-models, W22C-calibration, W24-kcensus-firstmoment, W25-kr3-iid-model, W22B-growth-fit. Cost: low–medium. Barrier: heuristic only, never a proof.
22. **Mixed ring+order definable sets** ({x² mod p compared with y} and similar), outside both A01 and the o-minimal barrier. Refs: W1-A01-defin, W2-nondef, W3-bohr. Cost: medium. Barrier: likely Bohr/band-type forcing (W3-bohr) if the order part is low-complexity. (Later: W32-program-search settles it for clauses that contain a sparse ring atom, by containment + AGY; band / Bohr order-sparse atoms remain open.)
23. **Rigorous deletion step for cubic-image unions** (c ≤ (2.41+o(1)) ln q in prime planes) and the matching lower bound for unions of iid collineation images. Refs: W1-B05-nibble, W2-pencil, W2-bulk. Cost: medium. Barrier: stays at Θ(log q) by construction (e·ln q barrier); improves constants only.
24. **Seeded local search from structured objects**: the 195-point curve φ*(D) at p = 41, small-h Singer orbit unions at p = 23–67, the 75-point singer:3:1 set at p = 31, as seeds at nearby primes. Refs: W22A-p41-curves, W1-A16-singer, W15-growth-witnesses. Cost: low. Barrier: fixed-size seeds fail from p ≳ 66 (W22A-transplant); useful only as starting points.
25. **Read the missing literature** (Illés–Pisinger 2001 / DIKU TR 97-13, Béres–Illés 1993 tables, Gács–Szőnyi 2008, Green's Problem 68 text, Storme–Van Maldeghem 1994): needs PDFs supplied by the user or a library. Refs: W10-status, W22D-novelty, W25-lit, W11-green68, W13-kestenband, W15-sq-witnesses. Cost: low. Barrier: none; decides novelty of every upper bound in the repo.
26. **One-orbit Singer sets at primes where p²+p+1 has a divisor d with 3d in [3.4p, 4.2p]** (571, 829, 919, 941, 991, 997), then multi-orbit singer:d:1 with long complete runs at 401..1000; and src/verify.py on the cap-9 sets. Refs: W25-cap8-401, W25-structure-recipes, W23-largep-K8. Cost: low. Barrier: a few-orbit "lottery" that depends on the factorisation of p²+p+1; says nothing about growth.
