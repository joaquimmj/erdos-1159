# Adversarial review of W50-BBB27 (memo.md, scripts, data)

Reviewer: independent reviewer, 2026-12-13. 1 core, nice 19, about 35 CPU-min, mostly an enumeration that did not finish
(see R5). I wrote my own code in scratch; no repo file was edited except this one, and nothing was committed. The lead
directory is matched by `.git/info/exclude` (`notes/research/2026-12-13_wave5*/`), so it cannot be added by accident.

## Independent checks run

1. **SW arXiv:1901.09649 re-read in full text** (local copy of the PDF text): Thm 1.2, Lemma 2.5, Property 3.5,
   Thm 3.6 with its proof, the proof of Thm 1.2, and Thm 4.3 with its proof.
2. **Own GF(3^h), plane and tBBB model** (`indep.py`). It uses a different modulus from the lead (x³ = x − 1 for q = 27,
   x² = −1 for q = 9), CP-SAT, one Boolean per point, symmetry imposed as equalities, and no redundant |T| constraint:
   - q = 27, ⟨ρ, φ⟩: **INFEASIBLE** (0.03 s);
   - q = 9, ⟨ρ, φ⟩ and ⟨ρ⟩: SAT, |S| = 22, |T| = 13 (positive controls).
3. **Own q = 9 enumeration** (pysat CaDiCaL 1.5.3, blocking clauses, own encoding of load ∈ {1, 4}), with every
   solution re-checked against all 91 lines:
   - torus normal form gives 108 solutions;
   - closing them under my own generated M (|M| = 768) gives **768 sets**;
   - the M-orbits have size and stabiliser order (384, 2), (256, 3), (128, 6);
   - sets invariant under each generator: τ 0, ρ 6, φ 8, ρφ 2, diag(−1, 1, 1) 0.

   All of this matches `data/enum9.txt` and `data/enum9_classes.txt`. A normal-form-free enumeration got past 400
   distinct solutions, all valid, before my time budget ran out. That is consistent with 768, but it is not a second
   full count.
4. **Orbit counts by Burnside.** The fixed-point counts below reproduce the lead's orbit-variable counts 252, 258,
   260, 391 and 92:
   - ρ fixes only (1:1:1) among the non-centre points, because 1 is the only cube root of unity in char 3;
   - φ fixes the 10 non-centre points of PG(2,3);
   - ρφ fixes 13 points;
   - τ fixes 28 (27 on x = y, plus (1:−1:0)).
5. **Re-derivations by hand:**
   - |S| = 6 + 2(q − 1) = 58 and |T| = 49 for tBBB;
   - the 3-line support sizes over F_3: triangle 3q or 3q − 2, concurrent 3q or 3q + 1, so {79, 81, 82} at q = 27;
   - Lemma 2.2(a)–(d).
6. **`data/near27.jsonl` recounted** (R6 below).
7. **Literature and logs:**
   - arXiv API abstracts of 1201.3290 and 2309.00490;
   - TRIED_LOG and BARRIERS_INDEX grepped for q = 27, W50 and BBB. No earlier entry does the q = 27 Property 3.5 check
     or the symmetric tBBB SAT runs. W42 deepen §4 explicitly left 53 and 60 open, so this is not a repeat.

## Per-claim verdicts

| # | Claim (memo §) | Label | Verdict |
|---|---|---|---|
| 1 | Lemma 1.1: Property 3.5 holds at q = 27 for δ ≤ 97, first fails at 98 (§1) | SOLID | **CONFIRMED.** (1) SW's proof of Thm 1.2 is exactly "Thm 3.6 + pigeonhole for Property 3.5", and q > 27 is used only in the pigeonhole (PDF p. 10). (2) Thm 3.6 needs only 17 < q, δ < 138 and Property 3.5. (3) Property 3.5 is applied to the original M only; the later steps of the algorithm use 2δ/(q+1) + 5 − (r − 1) with M's δ, so checking it for M suffices. (4) Lemma 2.5(2) gives n ≥ ⌈max(26 − δ/28, 22)⌉ = 23, so some residue occurs ≥ 12 times. 12 > 2δ/28 + 5 holds for δ ≤ 97 (11.93) and fails at 98 (12). The script's non-strict ceiling is conservative. |
| 2 | Cor. 1.2: weight ≤ 97 ⇒ combination of exactly ⌈w/28⌉ lines (§1) | SOLID mod SW 3.6 | **CONFIRMED.** The dual-multiset translation (δ = w(c)) is SW's proof of Thm 4.3 word for word. The exclusion of weight 76 is robust in any case: even if some μ_j were ≡ 0 the supports of ≤ 3 lines are {0, 28, 54, 55, 79, 81, 82}, and 76 is not among them. |
| 3 | Thm 1.3: C3 holds at q = 27; 54 ≤ \|S\| ≤ 59 (§1) | SOLID mod SW 3.6 | **CONFIRMED.** (1) W42/W47 name SW 4.3 (χ3) as the only input that needs h ≥ 4. (2) F = (6q + 5u − 4 − u²)/2 gives 76 at u = −1 and 6, and 79, 81, 82, 82, 81, 79 for u = 0…5. (3) The window [−1, 6] is W42 Theorem 27 (SW 4.2, q > 17). (4) F = 2q (s = 49, 64) lies outside that window anyway. The novelty wording ("may well be known to specialists") is appropriate. |
| 4 | Partial answer on the spectrum method; the spectrum formula with 56–59 conditional (§1) | SOLID | **CONFIRMED** as a logical consequence of the C3 table. "iff" in §0 means "is realised iff one of those classes exists", which is correct given the table. |
| 5 | LSV arXiv:1201.3290 "gap result for q = p², not p³" (§1, §8) | citation | **NOT SUPPORTED.** The 1201.3290 abstract (Lavrauw–Storme–Van de Voorde, DCC 48 (2008)) is about small-weight codewords from linear blocking sets and the dual code; it states no gap result for q = p². The memo read only the abstract. Fix it (R3). It is not load-bearing. |
| 6 | Lemma 2.1: automorphisms fix the triangle (§2) | SOLID | **CONFIRMED.** A non-centre point lies on ≤ 3 support lines, a centre on 28. |
| 7 | Lemma 2.2(a)–(d), Cor. 2.3 (§2) | SOLID | **CONFIRMED.** (1) The torus acts freely, with orbit sizes dividing 26, and gcd(26, 49) = 1. (2) An involution is diag(a, a⁻¹, 1)τ, and a → ac/d normalises it. (3) ⟨ρ, φ⟩ ≅ C3² is a Sylow 3-subgroup. (4) The 13-part lies in 𝒯_0. Aut(S) ∩ 𝒯_0 = 1, so Aut(S) embeds in S_3 × C_3 and has order dividing 18. With the order-9 case excluded this gives order 1, 2, 3 or 6, as Thm 3.1 states. **Wording error:** §0 item 2 says "exactly one of τ, ρ, φ, ρφ". A set with an order-6 stabiliser is invariant under conjugates of two of them. It should read "at least one" (R1). |
| 8 | Thm 3.1: no tBBB/tABB with an order-9 automorphism group (§3) | CERTIFIED | **CONFIRMED.** I could not re-run drat-trim (the proofs and CNFs are in the lead's scratch, and kissat is not on PATH here). My own model, with a different field modulus, no redundant constraint and its own line/orbit code, returns INFEASIBLE, and the q = 9 controls are SAT. The tABB reduction (the A-centre is the unique centre in S, so Aut(S) ≤ Aut(S \ A)) is correct. The CERTIFIED label stands on the lead's DRAT logs plus two independent CP-SAT models. |
| 9 | Encoding = tBBB row (§3) | SOLID | **CONFIRMED.** v = 2(X\* + Y\* + Z\*) gives v = 1 on sides (load ≡ 0, so 3), 2 on one-centre lines (load ≡ 2, so 2), and 0 elsewhere (load ≡ 1, so 1 or 4). gen_tbbb's sequential counter forbids sums ≥ 5 correctly. |
| 10 | ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩, ⟨τ⟩ UNKNOWN (§3) | DATA | **ACCEPTED** as a non-result. The log matches the memo. "Neither evidence for nor against" is the right reading. |
| 11 | Remark 3.2 (φ-invariant sets meet PG(2,3) in the 4 points (±1, ±1, 1); ρ forces (1:1:1) ∈ S) | SOLID | **CONFIRMED.** (1) Sides: load 3 ≡ 0 with φ-orbits of size 3, so neither F_3-point is in S. (2) Lines y = ±x: load 2 with the side point excluded. (3) (1:1:1) is ρ's only fixed point, and 58 ≡ 1 (mod 3). |
| 12 | q = 9 calibration: 768 sets, 3 orbits, stabilisers 6, 2, 3; invariant counts (§4) | SOLID | **CONFIRMED independently** (check 3 above). |
| 13 | First-moment model off by ≥ 2^92 (§4.1) | HEURISTIC | **ACCEPTED.** Correctly labelled, and only used negatively. |
| 14 | Local search (§5) | DATA | **ACCEPTED with count corrections (R2).** The qualitative conclusion (an artefact of the cost function, uninformative) stands. |
| 15 | ROUTE TO PROOF: no | – | **CONFIRMED.** Everything uses 3 \| q and F_3 coefficient arithmetic. |

## REQUIRED edits

- **R1** (§0 item 2): "invariant under a conjugate of exactly one of τ, ρ, φ or ρφ" → "of at least one of". Order-6
  stabilisers exist at q = 9 and contain conjugates of two generators.
- **R2** (§0 item 6, §5 batch 2, TRIED_LOG draft): the batch-2 counts are wrong. `data/near27.jsonl` has 15
  random-start runs:
  - **13** have a unique violated line: 12 of load 28 (a full line in S) and 1 of load 26;
  - 1 has 4 violated lines (loads 0, 0, 5, 26);
  - 1 has 43.

  So replace "14 of 15 … 13 with a full line" with "13 of 15 … 12 with a full line". Also, batch 1 has two
  S_A-perturbed runs that end with v = 1 (s = 57 and s = 59). The §5 list "7, 14, 19–20 or 24–26" omits them; mention
  them, as very probably the same full-line artefact.
- **R3** (§1 literature status, §8): delete or correct "the LSV gap result (arXiv:1201.3290) is for q = p², not p³".
  The abstract of 1201.3290 states no such result. Either cite the paper that actually contains the gap result, after
  checking it, or say "no result excluding weight 76 at q = 27 was found in the literature read".
- **R4** (status line): change "not yet reviewed" to "reviewed (adversarial, review.md)".
- **R5** (§1, nit): add one sentence noting that `sw27_check.py` uses the over-inclusive range 78–82 for 3-line
  supports. This is conservative for the exclusion, and the exact set {79, 81, 82} is derived in the text.

Optional, not required:
- run the order-6 ansätze ⟨ρ, τ⟩ and ⟨φ, τ⟩ (they should be cheap);
- run cube-and-conquer on ⟨ρ⟩;
- keep at least one ⟨ρ, φ⟩ CNF with its DRAT proof hash in data/, so the certificate can be reproduced.

## GO / NO-GO

**GO** as a characteristic-3 side result once R1–R4 are applied. The labels are accurate: C3 at q = 27 and the
54–59 window are SOLID mod SW Thm 3.6, and the order-9 exclusion is CERTIFIED. The rest is honest DATA.
The literature note needs R3. The compute overrun (about 145 CPU-min against the 60-minute default) is disclosed.

SURVIVES AS ROUTE TO PROOF: no — every result is characteristic 3 (3 | q, F_3 pencil arithmetic, SW stability for
composite q); it narrows a finite q = 27 question and transfers nothing to primes.
