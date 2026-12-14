# Wave 31: direction theory over prime fields (lens W31-directions)

Date: 2026-12-12.

Status: research memo, reviewed (review.md); NO ROUTE — the needed lemma ν ≥ (p−1)/2 is circular (equivalent to NO via Prop. 2.1); data instance of W30-lit-typeset.

## 0. Summary

The goal was to use the rigidity of direction sets over prime fields (Rédei, Lovász–Schrijver, BBBSS, Gács, Szőnyi, Ball) to rule out (1..C)-sets in PG(2,p) at the centre of the size window. I looked at four ways of building a direction-theory object from a (1..C)-set S:

1. **Pencil transversals.** A transversal of the pencil at an external point is the graph of a function inside S.
2. **Partial transversals.** Using Szőnyi's extension theorem.
3. **Uniform sub-multisets.** The special-directions viewpoint of Kiss–Somlai, Ghidelli–Kiss–Somlai and Wang.
4. **F_p-weighted multisets.** The modular special directions of Adriaensen–Szőnyi–Weiner.

**Verdict: the route does not lead to a proof.** Every variant needs a *lower bound* on a number of undetermined or uniform directions, roughly p/2. Prime-field rigidity only gives *upper bounds* on that number. A bounded cap pushes the number down, not up. On every witness at prime order the number was measured at 0 to 3, against the (p−1)/2 needed. The only sets where it is large are subfield sets: the Baer subplane at q = 9, and a completion of an F_3-linear graph at q = 27. These are exactly the sets the theorems are designed to allow. So the direction lens detects subfield structure, and the cap does not force any.

Labels: **solid** = proved here or a cited theorem applied correctly; **heuristic**; **refuted**; **data**.

## 1. Setting and dictionary

S ⊂ PG(2,p), p prime, is a blocking set with 1 ≤ |S ∩ ℓ| ≤ C for every line ℓ (a "(1..C)-set"). Assume C < p.

Pick a point P ∉ S and a line l ∋ P, and make l the line at infinity. The p lines through P other than l are the "vertical" lines. The *directions* are the p points m ∈ l \ {P}.

A **transversal** is a set U ⊂ S \ l with exactly one point on each vertical line. U is the graph of a function f : F_p → F_p. A direction m is **undetermined** by U if every line through m other than l meets U exactly once, i.e. x ↦ f(x) − m x is a permutation.

Define

ν_ε(S; P, l) = max #{m ∈ l \ {P} : U has at most one point on every line through m},

over U ⊂ S \ l with |U| ≥ p − ε and at most one point on each vertical line. Write ν = ν_0. For ε = 0, U is a full transversal, and the condition is that m is undetermined.

**Rigidity (cited, solid).** Lovász–Schrijver (1981), from Rédei (1970), and BBBSS (1999) for prime p:

- a non-linear f : F_p → F_p determines at least (p+3)/2 directions;
- equality holds iff f is affinely equivalent to x^{(p+1)/2}.

The vertical direction is never determined, so a non-linear graph has at most (p−3)/2 undetermined finite directions.

**Mechanism under test.** Prove "S a (1..C)-set ⇒ ν(S; P, l) ≥ (p−1)/2 for some flag (P, l)". Then the transversal U would determine at most (p+1)/2 directions, so by rigidity U lies on a line. That gives p points of S on a line, contradicting C < p.

## 2. What rigidity gives, and what the cap gives

**Proposition 2.1 (solid; direct application of LS).** For every flag (P, l) with P ∉ S, ν(S; P, l) ≤ (p−3)/2. If also C ≤ (p−1)/2, then ν(S; P, l) ≤ (p−5)/2.

*Proof.* U ⊂ S has at most C < p points on any line, so f is not linear. LS then gives at least (p+3)/2 determined directions, so at most p − (p+3)/2 = (p−3)/2 finite directions are undetermined.

For the second claim: the equality case x^{(p+1)/2} has (p+1)/2 points on the line y = x (x = 0 or x a square). This exceeds C, so |D| ≥ (p+5)/2. ∎

With Gács's refinement (Gács 2003: a function on F_p that determines more than (p+3)/2 directions determines at least ⌊2(p−1)/3⌋ + 1), the bound improves to roughly (p−1)/3 outside the (p+3)/2 class.

Prime-sensitivity check (data, `scripts/checks.py`):

- The minimum number of determined directions over non-linear functions is 4 at q = 5 (exhaustive), 5 at q = 7 and 7 at q = 11 (random samples plus monomials). This equals (q+3)/2 each time.
- At q = 9 the minimum is 4 < (9+3)/2 = 6. It is attained by the F_3-linear map x³.

**Proposition 2.2 (solid, classical; Rédei / Szőnyi).** Let U be a non-linear graph with n undetermined finite directions. Then for every determined direction y:

- U meets at least n+2 of the lines through y, and
- U misses at least n+1 of them.

*Proof.* Write R(X,Y) = ∏(X + a_i Y − b_i) = X^p + Σ σ_j(Y) X^{p−j}. Then:

- deg σ_j ≤ j − 1 for j ≤ p − 2, because the a_i run over all of F_p.
- σ_j(m) = 0 for every undetermined m and every 1 ≤ j ≤ p − 2.

Hence σ_j ≡ 0 for j ≤ n, and R(X,y) = X^p + g(X) with deg g ≤ p − n − 1.

- The polynomial X + g has exactly r roots in F_p, where r is the number of lines through y that meet U. So r ≤ p − n − 1.
- gcd(h, h′) with h = R(X,y) has degree p − r. It divides h′ = g′ (h′ ≠ 0 because U is not a line), and deg g′ ≤ p − n − 2. So r ≥ n + 2. ∎

The checks in Proposition 2.2 do not involve C at all. It is the standard "lacunary" picture.

**The gap (solid as logic).** Proposition 2.1 is an upper bound on ν. The mechanism needs the lower bound ν ≥ (p−1)/2. That lower bound contradicts Proposition 2.1 for *every* set with C < p, before the blocking property is used. So the mechanism is "blocking ⇒ ν ≥ (p−1)/2", and all of its content sits in that implication.

Moreover, by Proposition 2.1 the lemma "every (1..C)-set has a flag with ν ≥ (p−1)/2" can never hold for an existing set, so it is *equivalent* to the NO statement for that (C, p): the reduction is circular, not an intermediate.

Nothing in the blocking property produces equality conditions "exactly one point per line" for a whole pencil. Blocking only gives "at least one point per line". The only regime where covering becomes exact is |S \ l| = p, which forces |S| ≤ p + C. By Blokhuis 1994 (a non-trivial blocking set in PG(2,p) has at least 3(p+1)/2 points), |S \ l| ≥ 3(p+1)/2 − C > p as soon as p ≥ 2C − 2, so this regime is **empty** for p ≥ 2C − 2. At the centre, |S \ l| ≥ 2p − C, so an exact transversal must be extracted by choice, which is the ν problem.

## 3. Data: ν on witnesses (full transversals, ε = 0)

Script: `scripts/nu.py`, CP-SAT with 1 worker, nice 19. All values are certified OPTIMAL. "needed" is (q−1)/2. Results are in `data/nu_eps0.txt`.

| q | set | \|S\| | flags tested | histogram of ν | needed |
|---|---|---|---|---|---|
| 7 | results/q7_cap4 (cap 4) | 16 | all 328 | 0:79, 1:229, 2:20 | 3 |
| 11 | local search, cap 4 | 21 | all 1344 | 0:840, 1:504 | 5 |
| 11 | local search, cap 5 | 27 | all 1272 | 0:295, 1:966, 2:3, 3:8 | 5 |
| 13 | results/q13_cap5 | 29 | 200 random | 0:93, 1:106, 2:1 | 6 |
| 17 | results/q17_cap5 | 44 | 60 random | 0:27, 1:33 | 8 |
| 19 | results/q19_cap5 | 50 | 60 random | 0:36, 1:24 | 9 |
| 23 | local search, cap 6 | 63 | 40 random | 0:13, 1:27 | 11 |
| 29 | local search, cap 6 | 84 | 30 random | 0:9, 1:21 | 14 |
| 31 | local search, cap 6 | 88 | 30 random | 0:18, 1:12 | 15 |
| **9** | **Baer subplane PG(2,3)** | 13 | all 780 | **0:702, 5:78** | 4 |
| 9 | Hermitian unital | 28 | all 630 | 0:378, 1:252 | 4 |
| 9 | local search, cap 4 | 18 | all 730 | 0:432, 1:250, 2:48 | 4 |
| 27 | local search, cap 6 | 77 | 40 random | 0:12, 1:28 | 13 |
| **27** | **cap-6 completion of graph(x³)** | 82 | the flag (vertical point, l_∞) | **14** | 13 |

Readings:

- **(data)** At prime order the maximum of ν over about 3,300 flags is 3, at p = 11. Typical values are 0 or 1. The needed value grows like p/2.
- **(data, prime-sensitivity confirmed)** At q = 9 the Baer subplane has ν = 5 > 4 on exactly the 78 flags (Baer line, non-Baer point). At q = 27, the graph of x³ (loads ≤ 3, 13 determined finite directions) completes by local search to a (1..6)-set of 82 points with ν = 14 ≥ 13 (`scripts/subfield27.py`). Completions with cap 4 and cap 5 were not found within 300k steps; that is inconclusive.
- **(data)** Non-subfield sets at q = 9 and 27 (the unital, random cap sets) behave exactly like the prime-order sets: ν ≤ 2. So a large ν only signals a subfield substructure. Sets with small cap but without such structure have small ν whatever the field.

## 4. Partial transversals and Szőnyi's extension (ε > 0)

**Szőnyi's extension theorem (1996; cited).** Let U ⊂ AG(2,p) with |U| = p − ε, where ε ≤ about √p/2, and suppose U determines at most (p+1)/2 directions. Then U extends to a p-set determining the same directions.

Combined with LS, the same contradiction follows from ν_ε ≥ (p−1)/2 with ε ≤ √p/2. Only the cells with ε ≤ √p/2 are inside Szőnyi's range: ε = 1 at p = 13 and p = 19, ε ≤ 2 at p = 31 (q = 9, 27 are not prime and outside the theorem). The cells that reach "needed" (q = 13 with ε = 5, 8; q = 9) are outside the range and give nothing. Data (`data/nu_epsgt0.txt`, 8–12 random flags each, CP-SAT 8–15 s; "nonoptimal" cases are lower bounds):

| q | set | ε = 1 | 2 | 3 | 5 | 8 | needed |
|---|---|---|---|---|---|---|---|
| 13 | q13_cap5 | 1 | 2 | 3–4 | 5–7 | 12 (= all, because \|U\| ≥ 5 is trivial) | 6 |
| 19 | q19_cap5 | 1 | 1–2 | 2 | 3–4 | 6–8 (lower bounds) | 9 |
| 31 | cap 6 | 0–1 | 1 | 1 | – | – | 15 |
| 9 | random cap 4 | 1–2 | 3 | 3–5 | | | 4 |
| 9 | unital | 1–3 | 2–3 | 5 | | | 4 |
| 27 | random cap 6 | 1 | 1–2 | 1–2 | | | 13 |

Inside the range the only data points are ε ∈ {1, 2}.

**Heuristic.** ν_ε ≈ ε + O(1): each deleted point frees about one more direction. Inside the Szőnyi range ε ≤ √p/2 this gives about √p/2, against (p−1)/2 needed. The gap is a factor of order √p and it grows with p. At ε of order p the count becomes trivial, but then no extension theorem applies.

The p = 31 runs with ε ≥ 2 were partly non-optimal, and the runs with ε = 5 and 8 were stopped to stay within the compute budget.

## 5. Uniform sub-multisets and special directions

For a set of size kp, a direction m is **non-special** if all p lines through m (other than l) meet the set in exactly k points. The recent prime-field theory says sets with few special directions are rare or structured:

- Kiss–Somlai, arXiv:2109.13992;
- Ghidelli–Kiss–Somlai, arXiv:2609.21779: no set has exactly k special directions for 4 ≤ k ≤ c√p/log p once p is large;
- Wang, arXiv:2609.20495: complete classification of 4 special directions; none for p ≥ 19.

Applied to S itself (`scripts/checks.py`, part b). Special-direction theory needs p | |S \ l|, so only eligible flags (lines l with p | |S \ l|) count:

- Eligible flags: q7_cap4 72 (0 non-special), q13_cap5 336 (0), q17_cap5 **0**, q19_cap5 **0**, q27 completion 4480 (0). At p = 17 and 19 the statistic is vacuous by divisibility; the totals over all flags in `data/checks.txt` (e.g. "0 of 5526 / 7620") overstate the evidence.
- At q = 9 the Baer subplane has 78 non-special flags and the unital has 28; a random cap-4 set has 0.

So S has about p+1 special directions on every line: the theory's hypothesis (few special directions) fails maximally. A uniform sub-multiset would be a k-fold simultaneous transversal, which is the ν problem again with k = 2 at the window centre.

For multisets, Ghidelli–Kiss–Somlai state explicitly that every set of at most p directions is the special set of some {0,1,2}-valued multiset. So the multiset relaxation has no rigidity at all (cited; refutes the multiset variant).

The F_p-weighted variant (weights w : S → F_p with w(ℓ) ≡ 1 on every line through many directions) is a statement about the code of lines. That falls under the proved mod-p code barrier (BARRIERS_INDEX, wave 26: C_p^{*2} = F_p^N), and Adriaensen–Szőnyi–Weiner (arXiv:2411.19201) show that a multiset with k special directions yields a codeword covered by k concurrent lines (the converse is only outlined). Not pursued further (blocked).

## 6. Claims ledger

| # | Claim | Label |
|---|---|---|
| 1 | Every transversal of an external pencil inside a (1..C)-set at prime p determines ≥ (p+3)/2 directions, and ≥ (p+5)/2 if C ≤ (p−1)/2 (Prop. 2.1). Fails at q = 9 and 27. | solid (cited theorem + check) |
| 2 | Lacunary bounds r ≥ n+2 and #empty ≥ n+1 in each determined direction (Prop. 2.2). Independent of C. | solid (classical) |
| 3 | The mechanism "find a transversal or partial transversal inside S with ≥ (p−1)/2 undetermined directions" needs a lower bound that blocking never provides. Exact transversal conditions come from blocking only when \|S \ l\| = p, a regime that is empty for p ≥ 2C−2, since \|S \ l\| ≥ 3(p+1)/2 − C > p (Blokhuis 1994). | solid (logic) |
| 4 | ν(S) ≤ 3 on all ~3,300 tested prime-order flags (p ≤ 31, caps 4–6); needed (p−1)/2 = 3..15. | data |
| 5 | Large ν appears only with subfield structure (Baer ν = 5 at q = 9; x³-completion ν = 14 at q = 27). Non-subfield sets at q = 9, 27 have ν ≤ 2. | data |
| 6 | ν_ε ≈ ε + O(1); Szőnyi range gives ~√p/2 vs p/2 needed. The cells reaching "needed" are outside Szőnyi's range. | heuristic + data |
| 7 | The (1..C)-condition is the opposite of the "few special directions" hypothesis: 0 non-special among eligible flags at p = 7, 13 and q = 27 (vacuous at p = 17, 19: 0 eligible flags). The multiset relaxation is non-rigid (GKS). | data + cited |
| 8 | "Blocking ⇒ ν ≥ (p−1)/2" as a uniform lemma. | circular: equivalent to NO for that (C, p) via Prop. 2.1, so it is not an intermediate (its failure at p = 11..31 only restates that witnesses exist there). Real finding: no graded intermediate; ν = 0..3 on all tested prime witnesses. |

Novelty: the measurements of ν and ν_ε on cap sets are new to the repo; the conclusion repeats W30-lit-typeset (BARRIERS_INDEX row "Literature survey ... Rédei/Gács, Szőnyi"), of which this lead is a concrete, data-backed instance. W26-construct-redei touches undetermined directions from the construction side. Propositions 2.1 and 2.2 are direct uses of known theorems.

## 7. Scripts and data

- `scripts/plane.py`: GF(q) for q = p, 9, 25, 27, 49, PG(2,q) incidence, and a witness reader.
- `scripts/capsearch.py`: local search for (1..C)-sets, with optional forced points.
- `scripts/nu.py`: CP-SAT computation of ν_ε over flags.
- `scripts/special_q9.py`: Baer subplane and Hermitian unital in PG(2,9).
- `scripts/subfield27.py`: completion of graph(x³) at q = 27 and its ν.
- `scripts/checks.py`: the LS bound by sampling (and the q = 9 failure), plus the non-special flag counts.
- `data/`: generated sets (point indices in the order of `plane.py`) and the outputs `nu_eps0.txt`, `nu_epsgt0.txt`, `checks.txt`.

Compute was about 35 minutes on 1 core at nice 19.

Reproduce from `scripts/`:

- `python3 nu.py 13 ../../../../results/q13_cap5.txt 0 200 1 10`
- `python3 subfield27.py 6 1`
- `python3 checks.py`

## 8. TRIED_LOG entry draft

```
### W31-directions — Direction theory over prime fields (transversals, Szőnyi extension, special directions)
- **Wave / dir:** wave 31, 2026-12-12_wave31_directions
- **Direction:** NO (attempted) → barrier + data
- **Method & exact parameters:** Mechanism: inside a (1..C)-set S find a transversal U of the pencil at an external point P (graph of f) with ≥ (p−1)/2 undetermined finite directions on a line l ∋ P; LS/BBBSS then force U onto a line. Measured ν_ε(S;P,l) = max #directions m with U ⊂ S\l, |U| ≥ p−ε, ≤ 1 point per line through P and through each chosen m (CP-SAT, 1 worker, 8–15 s, all OPTIMAL at ε = 0). Sets: results q7_cap4, q13_cap5, q17_cap5, q19_cap5; local-search cap sets at q = 11 (C = 4, 5), 23, 29, 31 (C = 6), 9 (C = 4), 27 (C = 6); Baer subplane and Hermitian unital at q = 9; cap-6 completion of graph(x³) at q = 27. ε ∈ {0,1,2,3,5,8} (Szőnyi extension range ε ≤ √p/2). Special-direction counts of S on every flag. Literature: Kiss–Somlai 2109.13992, Ghidelli–Kiss–Somlai 2609.21779, Wang 2609.20495, Adriaensen–Szőnyi–Weiner 2411.19201.
- **Outcome:** Prop. 2.1 (solid): every transversal in S determines ≥ (p+3)/2 directions (≥ (p+5)/2 if C ≤ (p−1)/2); fails at q = 9 and 27, as it should. Prop. 2.2 (classical lacunary bounds) is independent of C. The target lemma "blocking ⇒ ν ≥ (p−1)/2" is circular (equivalent to NO via Prop. 2.1). Data: ν ≤ 3 on ~3,300 prime-order flags (p ≤ 31), needed (p−1)/2; no graded intermediate; Baer ν = 5 (q = 9), x³-completion ν = 14 ≥ 13 (q = 27); non-subfield sets at q = 9, 27 have ν ≤ 2. ν_ε ≈ ε + O(1) (√p/2 vs p/2 in Szőnyi's range; cells reaching "needed" are outside it). S has 0 non-special flags among eligible flags (p | |S\l|) at p = 7, 13 and q = 27; vacuous at p = 17, 19 (0 eligible flags); the multiset version is non-rigid (GKS). The F_p-weighted version falls under the mod-p code barrier.
- **Why it stopped:** wrong-sided. Prime rigidity gives upper bounds on undetermined/uniform directions; the cap lowers them further; blocking yields exact transversal equalities only when |S\l| = p, a regime empty for p ≥ 2C−2 (|S\l| ≥ 3(p+1)/2 − C > p, Blokhuis 1994). The route only detects subfield structure. Concrete instance of W30-lit-typeset (see also W26-construct-redei); measurements new, conclusion not.
- **Untried variants:** a direction–load tradeoff N_C(p) = O_C(1) for graphs with all line loads ≤ C (would be a theorem, but only a barrier for this route and for W26-construct-redei); two-pencil perfect-matching structure (ν ≥ 1 is not even forced: ν = 0 is common); Ball's s-divisibility version for p^h (not relevant at prime p).
```
