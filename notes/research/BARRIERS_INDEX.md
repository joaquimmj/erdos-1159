# Index of barriers and dead ends from the attack waves (9–10 December 2026)


Each row points to a committed memo under `notes/research/`. "Barrier" means a proved statement that a whole method cannot reach A03 (no cap-4 blocking set in PG(2,p), p large) or #1159; "dead end" means the route was tried and failed without a general proof.

| Route | Result | Memo |
|---|---|---|
| Rédei discriminant / subresultants / Wronskian on the curve G = 0 | barrier: vacuous for p ≥ 67 in the cap-4 window (the "2/3 barrier") | 2026-12-10_wave16_nearcube_ratio_cap5data |
| p-closed Rédei foliations, Ekedahl quotient, p_g bounds | dead end: C1/C2 false (dual Hesse S12 at p = 7); any (p,d)-only p_g bound misses by a factor ≥ 4.5 | wave16 (W16-ratio), 2026-12-10_wave2_pclosed |
| Mason–Stothers / Davenport / Brownawell–Masser on near-cubes | barrier: blocking identity is the equality case of char-p Mason; abc on the Rédei curve is weak Riemann–Hurwitz (s ≥ 5p/3) | 2026-12-10_wave17_abc_halfwindow_affine |
| Half window s < 2p | already in paper.tex (Lemma Δ (ii)); W17 adds s = 2p and no minimality | wave17 |
| Affine version AG(2,p) | not a reduction (c_aff = 2,3,3,4,4,4,4 for q = 2..9) | wave17 |
| Non-rational part of Disc_T(G); Stöhr–Voloch, Homma–Kim, Weil on the Rédei curve | barrier: exact identity deg E = N − d(p+1−d) − Δ∞ − ε; reached exactly by Klein at p = 11 | 2026-12-10_wave18_nonrational_pseudoG |
| "G-only" relaxation (pseudo-Rédei polynomials) | equivalent to the original problem (G determines S) | wave18 |
| Polynomial-in-q LP / SDP / Sherali–Adams / flag certificates on ≤ 6-point types | barrier (Tarski–Seidenberg): feasible at q = 3^r, so feasible for all large real q | 2026-12-10_wave19_charfilter_proofmining |
| Characteristic filter of all repo lemmas | every lemma also holds in char 2 and 3 except on exact (1,4)-sets at q = 9; cap-4 set of size 54 in PG(2,27) | wave19 |
| Proof mining of SAT refutations for local lemmas | dead end: every bounded local configuration extends (Lemma LE); refutations are global | wave19 |
| Cross-ratio (harmonic / equianharmonic) bias on secants | symmetry artefact; uniform on 739 non-symmetric cap-5 sets | 2026-12-10_crossratio_check |
| Orbifold BMY / Hirzebruch / Bojanowski–Pokora / Langer char-p transfer | barrier ("r = 4 neutrality"): quadruple points enter only through squares; W_2-liftable sets come from char 0 | 2026-12-10_wave20_bmy_gadgets |
| Local realisability / von Staudt gadgets | known (Bell–Funk–Kim–Mayhew 1802.10262; Brylawski 1982); local genericity holds for every point set, so it separates nothing | wave20 |
| Random-deletion design version (Er81, Alon Conj. 3.2 at ρ = 1/2) | solved by Nie, arXiv:2609.07736 (containers + Janson) | 2026-12-10_wave13_rigid_kestenband, PRIOR_ART.md |
| Group-invariant search for cap 5 at p = 47, cap 6 at p = 83 | nothing found (uncertified UNSAT); first-moment model predicts c ≈ 1.05 ln p | 2026-12-10_wave15_growth_squareorder |

Joint conclusion (waves 16–20): a proof of A03 needs a global, arithmetic ingredient that uses the primality of p; counting of bounded configurations, bounded local lemmas, and polynomial reformulations through the Rédei polynomial all stop at the same barrier.
| Curve-augmented orbifold BMY (rich conics/cubics), non-abelian covers | dead end: exact identity breaks r=4 neutrality only through "rich" low-degree curves, which nothing forces to exist; non-abelian covers reduce to the base orbifold inequality; the q=27 "violation" was a tangency artefact | 2026-12-10_wave21_covers_height |
| Characteristic set / height N_S of the whole matroid M(S) | dead end: χ = {p} is generic (non-discriminating); height route empty (Brylawski); a 9-point cap-4 set at p=5 is realisable over Z | wave21 |
| Group-invariant / few-orbit constructions of small-cap sets (wave 22) | dead end as a family: the p=41 cap-5 set (stabiliser G48, recipe on the Fermat 4-cover) does not extend; first-moment models with symmetry keep the same growth law (heuristic); data p<=197 cannot separate log growth from a plateau at 7-8 | 2026-12-11_wave22_SUMMARY.md |
| Large-p invariant search for cap-7 / cap-8 sets (wave 23) | no cap-7 set found at 199<=p<=397 (failed, non-exhaustive searches: not evidence); verified cap-8 sets at 27 of 33 primes 199..397 (34 witnesses); tool compute/lsinv packaged for p up to 997 | 2026-12-12_wave23_largep |
| Lower-bound methods: moments, spectral, discrepancy, rich-line incidence, field-agnostic covering (wave 24 planning) | dead end for c >= 5: the two moment identities (Σx_L = s(q+1), Σx_L² = s(q+s)) give c >= 4 for every plane of order >= 5 and nothing more; AAᵀ = qI+J so spectral/Fourier data add nothing (proved); rich-line upper bounds (Szemerédi–Trotter over F_p, Vinh) cannot force a long secant when applied to S directly (heuristic); any field-agnostic argument is capped by c(PG(2,3^r)) = 4 | 2026-12-12 wave 24 judgement (not a memo) |
| Split-torus family K_r: census p = 101..397, caps 7 and 8 (wave 24 lead A) | family-only: cap-7 SOL up to p = 197, all classes EXHAUSTED/TRIVIAL_UNSAT at 199..397 except 20 timeouts (solver verdicts, no certificates; 9/9 CP-SAT agreement on spot checks); kr:3 cap-8 = 4 cubic orbits + vertices, EXHAUSTED at 313, 349, 359..389; fixed-size first moment ranks instances but is not a calibrated count | 2026-12-12_wave24_kcensus |
| Cap-8 persistence above 400, invariant search 401..509 (wave 25) | data: verified cap-8 set at p = 461 (one orbit of singer:571:1, 1713 points, 4 checkers); the other 18 primes are short-budget timeouts (not evidence); the one-orbit Singer shape needs a divisor d of p²+p+1 with 3d ≈ 3.5–4p, so hits depend on the arithmetic of p²+p+1 | 2026-12-12_wave25_cap8_401 |
