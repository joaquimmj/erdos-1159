# Wave 28, program P6: prime-plane bounds applied to derived dual objects of (1..4)-sets

Date: 12 December 2026. TRIED_LOG id: W28-p6-cap4prime. Read first: W1-A02-green68, W1-A05-window, W3-supersat4,
W8-redei, W10-q17, W13-signedsat, W14-tangents-A22sat, W18-pseudoG, W26-construct-redei, BARRIERS_INDEX.
Scripts in `scripts/` (run from `scripts/`), outputs `*.out` in this directory, sets found here in `sets/`.
CPU: one core, nice 19, about 18 minutes in total.

Labels: **[solid]** proved here and checked numerically; **[solid, cited]** proved here from a cited theorem;
**[data]** exact computation; **[heuristic]**; **[refuted]**; **[known]** already in the repo.

Notation. S ⊂ PG(2,p), every line load x_L ∈ {1,2,3,4}; s = |S| = 2p + a; N = p²+p+1; t_k = #lines of load k;
f = t2 + t3 (defect lines); T = s − p − 1. For a point Q: g_k(Q) = #lines of load k through Q.
WLOG S is a minimal blocking set (deleting points keeps loads in [1,4] while it still blocks).

## 0. Target and verdict

Target (P6): no (1..4)-set in PG(2,p) for primes p ≥ 13. Plan tried: find a derived set (in the dual plane) to
which a prime-only theorem (Blokhuis 3(p+1)/2; Ball's t-fold bound (t+1/2)(p+1)) applies, and use the moment counts
to force a contradiction.

Verdict. One derived object, U = {lines of load ≥ 2}, gives a clean inequality not found in the repo (Prop. 3), but
it applies only to s ≤ 2p+1 (a ≤ 1, the lower half of the window), and like the known defect-set argument
(W1-A05 Thm 2) it only trims the lower window end. The window centre s = 2p+2, 2p+3 and the whole upper half are out
of reach of Prop. 3 for a structural reason (Lemma 2 fails there). Below the centre the derived objects are far from
the extremal configurations of the prime theorems, and at p = 13 the U-only relaxation is satisfiable for
s = 23..27 (§4).
**ROUTE TO PROOF: no.**

## 1. Window and type vectors (recomputed) [solid]

From Σt_k = N, Σk t_k = s(p+1), Σk(k−1)t_k = s(s−1):
- 2f = Σ(x_L−1)(4−x_L) = 6p − 4 + 5a − a², so the window is |a − 5/2| ≤ √(6p + 9/4).
- One free parameter t3: t2 = f − t3, t4 = (s(s−1) − 2f − 4t3)/12, t1 = N − f − t4 (integrality enforced in
  `window.py:types`).

## 2. Derived dual objects

**2.1 Defect set D = {lines of load 2 or 3}** [known, W1-A05]. In case A (s ≡ 1 − p mod 3) D is a dual blocking
set, so Blokhuis gives f ≥ 3(p+1)/2 (W1-A05 Thm 2). Not repeated here.

**2.2 U = {lines of load ≥ 2}.**

Lemma 1 (fold) [solid]. For Q ∉ S, g2 + 2g3 + 3g4 = T, so |U ∩ Q*| = g2+g3+g4 = T/3 + (2g2+g3)/3 ≥ ⌈T/3⌉.
For P ∈ S the same with s − 1 in place of T, so ≥ ⌈(s−1)/3⌉ > ⌈T/3⌉. Hence U is a t-fold blocking set of the
dual plane with t = ⌈T/3⌉ (t ≈ p/3 < p/2 in the window).

Lemma 2 (no line) [solid]. If S is minimal and s ≤ 2p+1, U contains no dual line: a dual line in U is a point
with no tangent; a point of S has one by minimality, and a point Q ∉ S with no tangent has T = Σ(x_L−1) ≥ p+1.

Identity [solid; algebraic consequence of the moment equations]: 3|U| = T(p+1) + p + 2t2 + t3 (from
Σ(x_L − 1) = t2 + 2t3 + 3t4 = s(p+1) − N). Checked as a code consistency test (not as evidence) on 3350 stored set
instances at q = 5, 7, 9, 11 (`excess.py`, 0 failures).

Proposition 3 [solid, cited]. Let p be prime, S a minimal (1..4)-set of PG(2,p) with s ≤ 2p+1. Then
- T ≡ 0 (mod 3): 2t2 + t3 ≥ (p+3)/2;
- T ≡ 2 (mod 3): 2t2 + t3 ≥ (3p+5)/2;
- T ≡ 1 (mod 3): 2t2 + t3 ≥ (5p+7)/2.

Proof: by Lemmas 1–2 and Ball's theorem (a t-fold blocking set of PG(2,p), p > 3 prime, t < p/2, containing no
line, has at least (t + 1/2)(p+1) points), |U| ≥ (t+½)(p+1); insert the identity and t = T/3, (T+1)/3, (T+2)/3.
The hypotheses hold: 1 ≤ t ≈ p/3 < p/2 and p ≥ 13 > 3.
Citation status: S. Ball, Multiple blocking sets and arcs in finite planes, J. London Math. Soc. (2) 54 (1996)
581–593. Primary source unread; the statement is confirmed by a secondary source, arXiv 2512.24689 §1 ("for p > 3
prime and t ≤ (p+1)/2 Ball proved the lower bound tp + t + (p+1)/2 for the size of t-fold blocking sets"; arXiv
1703.07843 gives the same reference). Note: `results/counting/NOTE.md` cites this paper wrongly as JCTA 1996.
Consistency check
(`tfold.py`): exact CP-SAT minima of line-free t-fold blocking sets equal the bound at p = 5, t = 1, 2 (9, 15). The
best sets found at p = 7 (t = 1, 2, 3: 12, 21, 28) and p = 13 (t = 2..8, `tfold_q13.out`) are all ≥ the bound.
At q = 9 sets below the bound exist, as expected (13 < 15 for t = 1).

Consequences [data, `window.out`, `caseB.out`, `excess.out`].
- The cut depends on t3, not only on s. Since 2t2 + t3 = 2f − t3, it is an upper bound t3 ≤ 2f − bound.
- Scope: only s ≤ 2p+1 (a ≤ 1), the lower half of the window. It kills whole sizes only near the lower window end.
  Asymptotically the surviving sizes satisfy a ≳ 5/2 − √(3.5p) when T ≡ 1, a ≳ 5/2 − √(4.5p) when T ≡ 2,
  a ≳ 5/2 − √(5.5p) when T ≡ 0. The centre and the upper half (s ≥ 2p+2) are untouched. (The labels in
  `excess.out` are printed only for s ≤ 2p+1; an earlier version printed them for all s, which was invalid for a > 1.)
- Compared with W1-A05 (case A ≈ √(3p), Thm 2; case C ≈ √(3.33p), Thm 1(C); case B ≈ √(4p), Thm 1(B)), the only
  gain is case B with p ≡ 2 (mod 3), lower end (there T ≡ 1). The unconditional bound improves from f ≥ (N−s)/(p−1)
  ≈ p to f ≥ (5p+7)/4. (W1-A05 Thm 1(B), f(p−1) ≥ N − s, is re-checked here: in case B, T ≡ −p ≢ 0 (mod 3), so a
  point Q ∉ S on no defect line would have 3g4 = T, impossible; hence the f defect lines cover all N − s points off
  S, and each defect line has at most p−1 points off S.) For p ≤ 200 this removes one size at p = 53, 59, 83, 107, 113, 149, 179, 191, 197 and nothing
  elsewhere. The conditional W1-A05 Thm 3 (≈ 1.5p) remains stronger if its reading is confirmed.
- Not found in the repo: the identity, Prop. 3, and the case-B gain. Prior use of Ball's bound in the repo: Ball's
  t-fold prime bound was already tried on the complement of S (dossier O10, A21 / v3 L07, `results/counting/NOTE.md`,
  PRIOR_ART), where it fails because t ≥ p/2. The point here is the dual set U, with t ≈ p/3 < p/2, which gets
  around that obstruction.

**2.3 Other load-defined dual sets** [solid, elementary]. Let W ⊆ {2,3,4} and U_W = {L : x_L ∈ W}. The fold that
the pencil identity guarantees at Q ∉ S is the minimum of Σ_{k∈W} g_k subject to Σ(k−1)g_k = T and Σg_k ≤ p+1:
- W = {4}, {3}, {3,4} (for s ≤ 2p+2): 0 (for {3}: g3 = 0, g2 + 3g4 = T);
- W = {2}: 0 in the window (fold 1 only for T = 1, outside the window);
- W = {2,3}: 1 iff T ≢ 0 (mod 3);
- W = {2,4}: 1 iff T is odd, but at P ∈ S it needs s − 1 odd, which never happens together for odd p;
- W = {2,3,4}: ⌈T/3⌉.

So D and U are the only such dual sets to which a blocking-type theorem applies (D is forced to cover every
point only in case A). Sets containing tangents have
fold ≈ p+1−T or ≈ 2p/3 with t1 ≈ 2p²/3 points: no cut.

**2.4 Lacunary machinery on U itself** [known]. The exact information behind U is the weighted dual multiset
Σ(x_L − 1)·L, which has exact pencil sums T off S. Its Rédei polynomial is the dual Rédei / foliation polynomial
of degree d = T (W1-A03-T3, W1-A15). Running the lacunary argument on it is the W8-redei setting (e = p + O(√p), barrier).
Only the black-box use (Prop. 3) gives something not already in the repo.

## 3. Tests on actual sets [data]

Sets: found here by SAT (`findsets.py`, with a conflict budget, so a "found 0" means nothing) and by annealing
(`anneal.py`, no hits at p = 11). Also used: `results/q7_cap4.txt`, `results/q11_cap4.txt`, the 153 W14 21-point
sets at p = 11, and the Hermitian unital at q = 9. Sizes covered:
- p = 5: 9..16;
- p = 7: 12..20;
- p = 11: 21 only, all of type (84, 0, 28, 21);
- q = 9: 13, 18..23, 28.

Outputs: `derived_q5_7_9.out`, `derived_q11.out`.
- Instance counts: `sets/q5.txt`, `q7.txt`, `q9.txt` have 75/77/42 records; exact duplicates (same point list,
  5/6/5 records) are excluded, leaving 70/71/37, plus `results/q7_cap4.txt` at p = 7 and the unital at q = 9,
  giving 70/72/38 instances; p = 11: `results/q11_cap4.txt` plus the 153 W14 sets, 154 instances.
- At p = 5, 7, 11, every stored set (70 + 72 + 154 instances) satisfies Prop. 3 and the D-bound. For the 229 minimal
  instances, the computed fold of U equals ⌈T/3⌉ in 228 and is larger in one, so Lemma 1 is sharp. U contains a
  dual line only for non-minimal sets (Lemma 2).
- Near-tightness: the BBW 12-set at p = 7, type (36,12,0,9), has |U| = 21 against the bound 20.
- q = 9 (where primality must enter): Ball/Blokhuis on U fail for exactly 5 of 38 instances. These are the Baer
  subplanes (s = 13, t = 1, |U| = 13 < 15) and the unital (s = 28, t = 6, |U| = 63 < 65). Both have f = 0 and
  2t2 + t3 = 0. Every other q = 9 set (sizes 18..23) satisfies the prime inequalities. (D carries no information
  at q = 9 since 3 | q.)
- Non-prime planes (`nonprime.py`, repo sets from wave 19):
  - q = 27, s = 54 (a = 0, window centre): type (470, 27, 52, 208), E_U = |U| − t(q+1) = 35 ≈ 1.3q;
  - q = 16, s = 39: E_U = 20;
  - q = 8: E_U = 5..17.

  These all exceed (q+1)/2. So in the centre the Ball-type information does not separate q = 27 from primes.

## 4. Why the route stops

(a) Centre budget [solid]. E_U = |U| − t(p+1) equals (p + 2t2 + t3)/3, (2t2 + t3 − 1)/3, (2t2 + t3 − p − 2)/3 for
T ≡ 0, 2, 1. In the centre f ≈ 3p and 2t2 + t3 ∈ [f, 2f], so E_U ≥ about 1.33p, p, 0.67p respectively, against
the Ball threshold (p+1)/2. Killing the centre needs a prime-plane theorem saying that a line-free t-fold blocking
set with t ≈ p/3 has excess > ~2p. That is about 3.3 to 4.7 times Ball's bound, depending on T mod 3. (This
concerns s ≤ 2p+1. The centre s = 2p+2, 2p+3 is out of reach of Prop. 3 independently of any excess bound: Lemma 2
fails for s > 2p+1, and U may contain a dual line, as seen at q = 9, s = 22 = 2q+4.)

(b) That theorem is false at p = 13 [data, `relax13.out`]. For s = 23..27 (lower-middle of the window, whose centre
is s ≈ 28.5; s ≤ 2p+1), take a
moment-feasible type with the largest |U|. Line-free t-fold blocking sets of PG(2,13) of exactly that size exist
(CP-SAT plus padding, verified). Their excesses (13) are below the centre values of E_U (15..29). So no statement
that uses only |U|, the fold t and "no line" can exclude these sizes. For s = 20..22 the relaxation was not shown
feasible (not reached), so the barrier is not demonstrated there. [heuristic] The same holds for all p: the
smallest t-fold sets found have excess ≈ p (11–14 at p = 13), while the middle of the window forces E_U ≈ 0.67p–2.3p from the
moments alone.

(c) Where primality enters [solid for the cited bounds, heuristic as a principle]. Both prime inputs (Blokhuis,
Ball) are attained or violated only by (1,4)-type objects (f = 0): Baer subplane and unital at q = 9. Applied to
derived load sets they act as a stability version of Tallini Scafati near f = 0. The moments force f ≈ 3p − a²/2,
so the window centre is the regime farthest from (1,4)-type, and prime-plane extremal theorems give nothing there.
Separating q = 27 (s = 54, centre) from primes needs information on t3 or on collinear triples (the cubic moment),
which no load-defined dual set carries.

## 5. Summary of claims

| claim | label |
|---|---|
| window |a−5/2| ≤ √(6p+9/4), one-parameter type family | solid (recomputed) |
| U is ⌈T/3⌉-fold, line-free for minimal S with s ≤ 2p+1 | solid |
| 3\|U\| = T(p+1) + p + 2t2 + t3 | solid (algebraic; code consistency check on 3350 instances) |
| Prop. 3 (2t2+t3 ≥ (p+3)/2, (3p+5)/2, (5p+7)/2), only for s ≤ 2p+1 (lower half of the window) | solid, cited (Ball 1996, primary unread, statement confirmed by arXiv 2512.24689) |
| case B, p ≡ 2 mod 3: f ≥ (5p+7)/4; one size removed at 9 primes ≤ 200 | solid, cited / data |
| only D and U among load-defined dual sets have positive fold in the window | solid (elementary) |
| prime inequalities fail at q = 9 exactly on Baer subplane and unital | data |
| U-only relaxation feasible at p = 13 for s = 23..27 (lower-middle; s = 20..22 not reached) | data (verified sets) |
| Prop. 3 cannot reach s ≥ 2p+2 (centre and upper half) | solid (Lemma 2 hypothesis; fails at q = 9, s = 22) |
| no derived-set plus prime-black-box argument reaches the centre | heuristic (supported by (a), (b), q = 27) |

## 6. Reproduction

```
cd scripts
python3 window.py 200 > ../window.out          # window and cuts (seconds)
python3 findsets.py 7 10 23 5                  # also 5 7 18 5 and 9 13 28 4 (about 2 min)
python3 derived.py 5 7 9 ; python3 derived.py 11
python3 excess.py ; python3 caseB.py 200 ; python3 nonprime.py
python3 tfold.py 13 2 8 40 ; python3 relax13.py 30   # about 9 min
```

## 7. TRIED_LOG entry draft

### W28-p6-cap4prime — Prime-plane blocking bounds on derived dual objects (lines of load ≥ 2) of cap-4 sets
- **Wave / dir:** wave 28, 2026-12-12_wave28_p6_cap4prime
- **Direction:** NO (lower bound): partial theorem (lower half of the window only) + barrier
- **Method & exact parameters:**
  - Dual set U = {lines of load ≥ 2} is a ⌈(s−p−1)/3⌉-fold blocking set, line-free if S is minimal and s ≤ 2p+1.
  - Identity 3|U| = T(p+1) + p + 2t2 + t3 (algebraic consequence of the moment equations).
  - Ball's t-fold prime bound (J. London Math. Soc. (2) 54 (1996) 581–593; primary unread, statement confirmed by
    arXiv 2512.24689 §1; needs p > 3, t < p/2) gives, for s ≤ 2p+1 only, 2t2 + t3 ≥ (p+3)/2, (3p+5)/2, (5p+7)/2
    for T ≡ 0, 2, 1 (mod 3).
  - Prior repo use of Ball's bound was on the complement of S (dossier O10, A21 / v3 L07, `results/counting/NOTE.md`,
    PRIOR_ART), which fails since t ≥ p/2; U has t ≈ p/3 < p/2. (`results/counting/NOTE.md` cites the paper
    wrongly as JCTA.)
  - All load-defined dual sets W ⊆ {2,3,4} screened (only D and U have positive fold in the window; D covers every
    point only in case A).
  - Tests on SAT/annealing/repo sets at p = 5, 7, 11, q = 9 and repo sets at q = 8, 16, 27.
  - CP-SAT minimal line-free t-fold sets at p = 5, 7, 9, 13; U-only relaxation at p = 13.
- **Outcome:**
  - SOLID modulo the primary citation: Prop. 3 (s ≤ 2p+1 only) and the case-B gain f ≥ (5p+7)/4 for p ≡ 2 (mod 3).
    Checked against W1-A05 Thm 1(A), (B), (C) and Thm 2 (Thm 1(B) re-checked here), this removes one size at
    9 primes ≤ 200 (p = 53, 59, 83, 107, 113, 149, 179, 191, 197) and nothing else. Not found in the repo: the
    identity, Prop. 3, the case-B gain.
  - Prop. 3 cannot touch s ≥ 2p+2 (window centre and upper half): Lemma 2 fails there (U contains a dual line at
    q = 9, s = 22).
  - Prime inequalities hold on all p = 5, 7, 11 sets. They fail at q = 9 exactly on the Baer subplane and the unital
    (f = 0).
  - The U-only relaxation is satisfiable at p = 13 for s = 23..27, the lower-middle of the window (verified sets,
    excess 13 vs E_U 15..29); s = 20..22 not reached.
  - The q = 27 54-set has E_U = 35 ≈ 1.3q.
- **Why it stopped:** barrier. Prop. 3 is structurally restricted to s ≤ 2p+1, so it cannot reach the centre at
  all. Below the centre, derived load sets plus Blokhuis/Ball act as stability near (1,4)-type (f = 0); the moments
  put the middle of the window at f ≈ 3p, and closing it would need an excess bound about 3.3 to 4.7 times Ball's
  (depending on T mod 3), which is false for general t-fold sets at p = 13 (s = 23..27).
- **Untried variants:**
  - Read Ball 1996 to confirm the exact hypotheses, and whether it covers sets containing a line. That would extend
    Prop. 3 to s ≥ 2p+2.
  - A weighted (multiset) version of Ball's bound for Σ(x_L−1)L. Its excess is p, so it needs a bound of type
    T(p+1) + c·p with c > 1, for T ≈ p.
  - Combine Prop. 3 with the q = 13 / 17 exact pipelines as a t3-upper-bound side constraint (lower end only,
    bites only for a ≲ 5/2 − √p).
