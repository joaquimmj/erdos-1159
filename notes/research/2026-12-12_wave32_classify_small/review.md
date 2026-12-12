# Review of W32-classify-small (adversarial)

Scope: memo.md, scripts/, out/. Every claim below was re-checked with separately written code: field and plane
arithmetic, frame matrices by Cramer's rule, and PGL stabilisers and isomorphisms counted directly as maps g
with g(A) = B, with Frobenius added at q = 9. Hilbert ranks were recomputed by Gaussian elimination mod p. None
of geo.py, invariants.py or classify.py was imported. Budget used: about 10 CPU-min, one core, nice 19.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | All 436 stored sets are (1..C)-sets and minimal | **CONFIRMED** (independent check, 0 failures). |
| 2 | q = 7, C = 4, \|S\| ≤ 13: exactly 2 classes, stabilisers 216 and 24 | Stabilisers **CONFIRMED** (216, 24). Completeness is a solver verdict only. The method looks sound: frame forced, all frame-normalised images blocked, supersets blocked, which is harmless for minimal sets. It was not re-enumerated. |
| 3 | Klein, p = 11: stabiliser 168 | **CONFIRMED**. |
| 4 | All 28 W16 21-point sets at p = 13 form one class, stabiliser 216 | **CONFIRMED** (27/27 are isomorphic to the first, stabiliser 216). Note that stabs.py and analyse.py computed only 2 representatives, so the "all 28" claim was not supported by the lead's own scripts. It is now. |
| 5 | q = 9, C = 4 class list: 18 (8, 16), 19 (36), 20 (16), 22 (2), 28 (unital profile) | **INCOMPLETE / PARTLY WRONG.** A second 22-point fingerprint is in the data: spectrum (0, 30, 27, 0, 34), h = (…, 20, 22), **stabiliser 12**. The memo lists only the stabiliser-2 22-point class. The 28-point set has **stabiliser 216**, which the memo does not state, and h(4) = 15. So it lies on no quartic and is **not the Hermitian unital**, whose points lie on the Hermitian quartic. It is a non-classical unital. "Unital profile" is correct. |
| 6 | Window centre (2p..3p): every computed stabiliser has order ≤ 2, at primes and at q = 9 alike (summary, L4) | **REFUTED AS STATED.** (a) At primes the lead computed **no** window-centre stabiliser: analyse.py only does size ≤ 22 and q ≤ 13, and stabs.py only does the 21-point sets. The prime half of the claim was therefore unsupported. I computed 18 window-centre sets myself (p = 11: 8, sizes 26–30; p = 13: 8, sizes 28–35; p = 17: 2, sizes 36 and 46). All have stabiliser **1**. (b) At q = 9, C = 4, the window 2q..3q = 18..27 contains stabilisers 8, 16, 36, 16 and 12, at sizes 18, 18, 19, 20 and 22. So "q = 9 alike" is false. For C = 4, L4 **does** separate q = 9 from primes, like L2, and for the same subfield/unital reason. At C = 5 (q = 9: stabiliser 1) it does not. |
| 7 | L1: tangent law at \|S\| = 3(p+1)/2, "known in substance (Blokhuis equality case)" | Data **CONFIRMED** (6 tangents per point for H21, 3 for the 12-point set). The **attribution is unverified**: no reference or derivation is given. Downgrade to "observed in two classes; expected from equality in Blokhuis-type counting (not checked)", or give the reference. |
| 8 | L2: refuted at p = 13 by "5 of 208 non-Hesse sets, sizes 25, 28, 28, 30" | Ranks **CONFIRMED** (each has defect 1 at d = 6). Bookkeeping wrong: the sizes are **25, 25, 28, 28, 30** (five sets). Two have size 25 < 2p = 26, outside L2's own hypothesis 2p ≤ \|S\|. The refutation stands on **3** sets (28, 28, 30). The point that "random sets are generic, so this is no lever" is correct. |
| 9 | L3 (mod-p residues): no pattern | Accepted (read from the data, not re-run). This is consistent with W28. |
| 10 | L5 (conics): no separation | Accepted, with the caveat that conics were computed only on every 4th W16 set and not at p = 17. |
| 11 | q = 9, \|S\| ≤ 13: Baer only, by Bruen | **CONFIRMED.** Bruen gives \|S\| ≥ q + √q + 1 = 13 with equality only for Baer subplanes, and all Baer subplanes are equivalent. Stabiliser 11,232 = \|PGL(3,3)\|·2 is correct. |
| 12 | p = 11, cap-4 classification not obtained | Honest and correctly labelled. |
| 13 | Novelty: "q = 7 two-class list … not found in the literature read" | **OVERCLAIMED.** Blocking sets of size 12 in PG(2,7) that contain no line were classified by Cameron: the projective triangle plus one sporadic non-Rédei set. This is cited, for example, in "Blocking Sets of Index Three" (arXiv:1206.0317). The repo already has the dual-Hesse S12 (W3-ratio12; wave 8 V12). Small-p blocking-set censuses also exist ("Blocking sets in PG(2,p) for small p, and partial spreads in PG(3,7)") and may cover size 13. Only the cap-4 filter and the 13-point stabiliser-24 class may be new, and only that should be claimed, as "not checked against small-p blocking-set censuses". The q = 9 stabiliser table and the "28 W16 sets are one Hesse class" are internal repo facts, so "not in the repo" is fine; call them bookkeeping, not novelty. |
| 14 | Conjecture D, heuristic; reduces to the wave-30 barrier | Labels are fine. The reduction argument is correct: (a)-type sets are killed by the existing group barriers, and (b) is exactly the open "bounded loads ⇒ structure" barrier. This repeats W30-dichotomy in substance. TRIED_LOG should cross-reference it. |
| 15 | Hygiene | Clean: no absolute paths, no tooling mentions in memo, scripts or logs. Minor: run_all.sh writes `out/q11_C4_K21.jsonl`, but the stored file is `q11_C4_K21_TIMEOUT.log`; say so in a comment. |

## REQUIRED edits before commit

1. **§2.3 q = 9 C = 4 list and the summary:** add the second 22-point class (spectrum (30, 27, 0, 34), stabiliser 12, h(5) = 20 < 21). State that the 28-point set has stabiliser 216 and lies on no quartic, so it is a non-classical (non-Hermitian) unital, not the Hermitian one.
2. **L4 and the "window centre" bullet:** rewrite.
   - At primes: "18 window-centre sets (p = 11, 13, 17), checked by an independent stabiliser computation in review.md, all have trivial stabiliser."
   - At q = 9: C = 4 window sets (18–22 points) have stabilisers 8–36, so L4 **separates for C = 4** (subfield/unital origin, same as L2). At C = 5 it does not separate.
   - Status: "separates only where L2 does; not a lever." Remove "at primes and at q = 9 alike".
3. **L2:** correct the sizes to 25, 25, 28, 28, 30. Note that the two size-25 sets lie below 2p, so the refutation of L2 as stated rests on 3 sets.
4. **L1:** give a reference for the equality-case tangent count, or downgrade to "observed; attribution not checked".
5. **Novelty paragraph and TRIED_LOG draft:** say that the 12-point PG(2,7) classification is Cameron's (the sporadic set = dual Hesse, already W3-ratio12 / wave 8). Claim at most the 13-point stabiliser-24 class under the cap-4 filter, "not checked against small-p blocking-set censuses".
6. **§2.3 and the 21-point claim:** say that the isomorphism of all 28 sets was verified in review.md; the lead's scripts only computed 2 representatives.
7. **TRIED_LOG draft:** cross-reference W30-dichotomy for Conjecture D. Change "stabiliser dichotomy … blind to the characteristic" to "separates only at C = 4 (subfield)".

## GO / NO-GO

**GO for commit once edits 1–7 are made.** They are text-only; no recomputation is needed. The data and scripts are
sound, the negative result is correctly labelled, and there are no hygiene problems.

SURVIVES AS ROUTE TO PROOF: no — every invariant that separates q = 9 from primes (Hilbert defect, stabiliser) does so only at C = 4 through subfield/unital structure and is satisfied by random sets at primes, while at C = 5 nothing separates; Conjecture D only restates the wave-30 "bounded loads ⇒ structure" barrier.
