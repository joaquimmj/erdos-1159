# Adversarial review — W50-heavy-pencil-lemma (theory lens)

Reviewer run: 2026-12-13, one core, nice 19, about 6 CPU-minutes. Reviewer code is in the session scratchpad and was
not added to the repo. It is fully independent of `scripts/hpl.py`:
- prime fields use plain mod-p arithmetic;
- GF(9), GF(27) and GF(81) use the reviewer's own moduli (i²+1, t³+2t+2, x⁴+x+2), each checked to be a field;
- line–point incidence comes from dual dot products;
- C is taken as the actual maximum load.

Nothing outside this file was edited. Nothing was committed.

## Independent reproduction

| item | memo | reviewer |
|---|---|---|
| 183 prime witnesses (p ≤ 211): loads in [1, C], sizes match the manifest | yes | yes, 183/183 |
| Thm A (h_3, h_4), Thm B, Blokhuis–Brouwer at every essential point of the 183 sets | 0 violations | 0 violations |
| min BB slack | 0 (Hesse p = 31, TG) | 0 |
| min h_4 at essential points, relative to p | 0.13p, Hesse p = 31 | 4/31 = 0.129, Hesse p = 31; next 8/43 (octahedral) |
| HPL_out: h_4(V) = 0 for some V ∉ S | p = 23 (50, 52, 72), p = 41 (122) | confirmed: p23_C6_s50, p23_C6_s52, mf_23_out (72; non-minimal, 63 essential), ms_41_20_3 (122) |
| band rows (min h_4 at essential points) | 6, 10, 4, 13, 10, 8, … | 6 (23/48), 10 (29/51), 4 (31/57), 13 (37/77), 10 (41/75), 8 (43/81) |
| TG at q = 9, 27, 81 | (1..4), s = 2q, BB slack 0, h_4 = 0 at essential points and at V∞ | confirmed; also with the other ideal point (0:0:1) |
| Thm C: T = TG ∪ (TG + (0,1)) | s = 4q−3, loads in [1, 8], min h_4 = 3, 8, 27 | confirmed: 33/105/321, loads 1..8, min h_4 = 3, 8, 27 (outside S), 5, 18, 53 (in S) |
| inS_stats: mean excess, count above R1 median | +2.9, 154/183 | +2.94, 154/183 strictly above (171 ≥), median ratio 1.18 |
| Remark B1: the A-set is not a (1..4)-set for p ≠ 3 | asserted | primes 5..43, both ideal-point choices: every case has empty lines (and max load 5–7 from p = 11) |

Literature: Blokhuis–Brouwer 1986 states that an essential point of a blocking set of size 2q − s lies on ≥ s + 1
tangents, which matches the memo's form (see e.g. https://core.ac.uk/download/19764687.pdf). The arXiv search turned up
nothing that states Theorem A, B or C.

## Per-claim verdicts

1. **HPL_out refuted at p = 23, 41 (C = 6): CONFIRMED.** This repeats the census (W50-heavy-pencil-census E1) and the
   W47 light-pencil sets. It is a re-verification, not a new result.
2. **"HPL false in both halves"; HPL_in refuted at (11, 5) via W38 U3: MISLEADING (required edit R1).**
   - A U3 point O has all q+1 lines of load 3, so it lies on no tangent and is not essential (W38: O ∈ S, s = 2q+3).
   - The memo itself reduces to minimal S, where only essential points matter. In that setting the (11, 5) set is not
     an HPL_in counterexample. S ∖ {O} is a (1..5)-set in which O ∉ S has all loads 2, so it is an HPL_out (h_3 = 0)
     example.
   - Essential-point HPL_in has no prime counterexample in the memo or in the data: the minimum is 0.129p over
     p ≥ 23, and p ≤ 19 is untested.
   - So the half of HPL that matters for the memo's own theorems is unrefuted at primes.
3. **Theorem A: CORRECT (re-derived).** The proof is valid for any 3 ≤ t ≤ C, and the max(·,·) forms follow from
   τ = max(1, 2q+1−s).
   - Novelty is minimal. It is the per-point tangent identity of W14-tangents-identity (T) combined with
     Blokhuis–Brouwer, which W1-A15 T3 already used.
   - W42-loweredge-2p already added the BB tangent row to the moment LP globally.
   - Label: SOLID, elementary, near-repeat.
4. **Corollary A1 / "HPL_in holds unless |S| = 2q + o(q)": CORRECT ONLY WITH PARAMETERS (R2).**
   - For a fixed c, HPL_in(c) can fail only if |s − 2q| < (C−3)cq + 1. That band is linear in q, not o(q).
   - "o(q)" is right only for failures with h_4 = o(q).
   - The SOLID item "HPL_in ⟺ no near-U3 centre at 2p + o(p)" should be stated as two implications with explicit
     parameters:
     - h_4 ≤ h ⇒ u ≤ 2 + (C−2)h and |s − 2q| ≤ (C−3)h + 1;
     - conversely, h_4 ≤ u, trivially.
5. **Theorem B: CORRECT (re-derived).** The identity 2a_1 + a_2 = 2q+3−s + Σ_H(n_L−1) − 2h checks. The uniform bound
   2 + (C−2)h holds for every s. The near-U3 reading is fine, and the TG profile (a_1, a_2, a_3) = (1, 1, q−1) meets it
   with equality, as claimed.
6. **Remark B1: local part CORRECT; the global claim "for p ≠ 3 it is not" is UNPROVED (R5).**
   - The pencil profile at the origin is checked for every odd q: exactly one of m and m/ν is a square.
   - The non-blocking claim is only computational. The reviewer checked primes 5..43.
7. **Theorem C: CORRECT, but scope and attribution must be stated (R3).**
   - The proof checks: Frobenius is bijective, and there are exactly 2 affine overlaps plus the shared ideal point, so
     |T| = 4q−3. Lemma F with C = 8 gives (q−6)/5.
   - "Suppose TG is a (1..4)-set" can be discharged for every 3^r, r ≥ 2, by W33-type1n (c(PG(2,p^r)) ≤ p+1 via the
     two graphs x^Q, νx^Q). Theorem C is then unconditional.
   - Scope:
     - It shows insufficiency only at C ≥ 8 and for constants c ≤ 1/5 proved, ≈ 1/3 measured. It says nothing about a
       NO proof at C = 5, 6, 7 taken on its own.
     - For c near the Lemma F ceiling, counting alone excludes everything.
   - Attribution: conceptually this is one instance of the W19/W33 barrier (BARRIERS row 76: char-3 two-graph sets
     satisfy every characteristic-free counting axiom).
   - The explicit family with linear h_4 at every point appears new to the repo. Keep it, labelled
     "instance of known barrier".
8. **Prop P2: CORRECT, trivial** (Lemma F with t = 2, plus Blokhuis 1994).
9. **"Primality enters only through Blokhuis; exactly one step uses p prime": OVERSTATED, REPEAT (R4, R8).** This holds
   only for the chain in this memo. The general statement is already BARRIERS row 58 (wave 30: no primality-using tool
   acts at |S| ≈ 2p..Cp) and the W42-loweredge-2p conclusion. Rédei/LS being vacuous after Blokhuis is W37 H1, and the
   memo correctly calls that a repeat.
10. **Missing "2-fold / 3-fold Rédei covering" = W34-c3 / W47 three-graph questions: CORRECT, REPEAT.** These are the
    census Lemma G, W47 Lemma 0 and the W42 untried variant "lower edge ⇒ near two-graph centre", restated.
11. **Data reading "V ∈ S separation is at the random level": OVERSTATED (R6).**
    - The witness exceeds the R1 median in 154/183 cases (84%), with a median ratio of 1.18. That is a consistent mild
      excess.
    - The comparison is biased: it sets the witness minimum over essential points against the R1 minimum over all
      points of a non-blocking random set, with NREP = 3.
    - Call it "inconclusive, HEURISTIC", not "random level".

## REQUIRED edits

- **R1.** §0 item 1, §7 REFUTED, the lead summary and the TRIED_LOG draft:
  - Replace "HPL is false … in both halves" with: "HPL_out is false at p = 23, 41. HPL_in is false only literally, at a
    non-essential point: W38 U3 at (11, 5); removing O turns it into an HPL_out example. Essential-point HPL_in, the
    form relevant after the minimal reduction, has no known prime counterexample (min 0.129p at p ≥ 23; p ≤ 19 not
    checked)."
  - Move "U3 at (11, 5)" out of the refutations.
- **R2.** §0 item 2, §2 and §7:
  - State the band with parameters: |s − 2q| ≤ (C−3)h + 1 when h_4 ≤ h. Use "o(q)" only for h = o(q).
  - Replace "HPL_in ⟺ no near-U3 centre at |S| = 2p + o(p)" by the two explicit implications in verdict 4.
- **R3.** §4 and the TRIED_LOG draft:
  - Cite W33-type1n for TG at all 3^r (Theorem C becomes unconditional).
  - Restrict the conclusion to C ≥ 8 and c ≤ 1/5 (proved) / ≈ 1/3 (measured).
  - Present Theorem C as an explicit instance of the W19/W33 char-3 counting barrier (BARRIERS row 76).
- **R4.** §7 Novelty: cite W14-tangents-identity (T), W1-A15 T3 and W42-loweredge-2p (BB tangent row) as antecedents of
  Theorem A. Mark §5 / item 6 as a repeat of BARRIERS row 58 and of the W42 conclusion.
- **R5.** Remark B1: replace "for p ≠ 3 it is not" with "it is not, for the primes 5 ≤ p ≤ 43 checked (reviewer); no
  general proof".
- **R6.** §0 item 7, §7 HEURISTIC and the TRIED_LOG DATA line: replace "at the random level" with "mildly above R1
  (154/183 above median, median ratio 1.18, mean +2.9); R1 is not comparable (non-blocking, all points vs essential
  points, 3 reps); inconclusive".
- **R7.** §6 and the TRIED_LOG draft hygiene:
  - Checkers A, A′ and B share the GF tables of `hpl.py`. Write "two checkers sharing field tables, plus brute force at
    q ≤ 27", not "two independent checkers".
  - Record this review's fully independent reproduction.
  - State that the 183 sets are the p ≤ 211 subset of the census's 214.
  - Note that the p = 23, |S| = 72 witness is not minimal (63 essential points).
- **R8.** §5 last paragraph: "Exactly one step in the chain uses q = p prime" → "Exactly one step of the chain
  considered here uses …".

## Verdict

**GO as a recorded theory/negative entry, with R1–R8. NO-GO as a route to proof.**
- Theorems A, B and C and Prop P2 are correct. Every number reproduces with fully independent code.
- The theorems are short consequences of known identities. Theorem C is an instance of an indexed barrier.
- The main correction (R1) is that essential-point HPL_in is not refuted at any prime. This does not revive the route:
  Theorems A and B reduce it to excluding near-U3 centres at |S| ≈ 2p, which is the open two-graph question W34-c3, and
  the char-3 sets TG realise that shape.

SURVIVES AS ROUTE TO PROOF: no — HPL_in for essential points reduces, characteristic-free, to the open W34-c3 two-graph (near-U3 centre) question at |S| ≈ 2p, HPL_out is false at p = 23, 41, and by Theorem C (C ≥ 8) a heavy-pencil floor would not give NO without a further prime-only step; the primality analysis repeats BARRIERS row 58 / W42.
