# Symmetric cap-4 blocking sets of PG(2,q): none for q = 13 (Track A)

Directory: `results/q13_symmetric` (paths below are relative to it; CNFs and proofs are not stored, their sha256 are in the jsonl files). Tools: CaDiCaL 3.1.0, drat-trim (directory given by the TOOLS environment variable, see `orbsat.py`), `verify.py` of the repo.

## Statement

**Theorem (computer-assisted, q = 13).** If S is a set of points of PG(2,13) meeting every line in 1, 2, 3 or 4
points, then the stabilizer of S in PΓL(3,13) = PGL(3,13) is trivial.

Status: (a) every SAT call behind it ended UNSAT with a drat-trim `s VERIFIED` proof; the reduction from the
theorem to those calls is the hand argument below (classification + orbit encoding + symmetry breaking),
which is checked by the computations listed, not by a proof assistant.

## Argument

1. q = 13 is prime, so PΓL = PGL. A nontrivial stabilizer contains an element g of prime order r, and S is
   then a union of <g>-orbits on points. Conjugating g conjugates the problem, so it suffices to treat one
   g per conjugacy class of cyclic subgroups of prime order.
2. **Classification** (`classes.py`). Every A in GL(3,q) is similar to exactly one rational canonical form:
   companion(x^3+a2x^2+a1x+a0) (a0 != 0), diag(a) ⊕ companion((x-a)(x-b)) (a,b != 0), or aI.
   The script enumerates all of them, keeps the non-scalar A with A^r scalar for a prime r | |PGL(3,q)|, and keeps
   one representative per class of cyclic subgroups (A ~ mu·A^k, keyed by (charpoly, minpoly), which determine
   the similarity class of a 3x3 matrix). Duplicates would be harmless; omissions are what the checks target:
   - **class equation**: sum over all RCFs of |GL|/|C_GL(A)| = |GL(3,q)| exactly (|C_GL(A)| counted by brute
     force: nullspace of X ↦ XA − AX, then count invertible X), so the RCF list is complete and the class
     sizes are right. Holds for q = 5, 7, 11, 13, 17 (`classes_q*.json`, field `class_sum_ok`).
   - **brute force at q = 5**: the number of PGL elements of each prime order, counted over all 5^9 matrices,
     equals the class-sum count (`classes_q5.json`, `bruteforce_agrees: true`).
   - **closed forms at q = 13**: involutions q²(q²+q+1) = 30927; order 13: q⁶−1 = 4826808 (Steinberg);
     order 61: (|PGL|/(3·183))·60 = 88583040; order 7: 3 classes of size |PGL|/(q²−1) = 14473836;
     order 3: 30927·2 (homologies) + |PGL|/432 (diag(1,ω,ω²)) + 2·|PGL|/549 (Singer type) = 4890860.
     All equal the script's counts.
3. **Orbit model** (`orbsat.py`). Variables = <g>-orbits on points. One constraint per <g>-orbit of lines
   (|S ∩ gL| = |S ∩ L| for invariant S): with w_O = |O ∩ L|, the clause (x_O : w_O > 0) and, for each
   inclusion-minimal set T of orbits with Σ_T w_O ≥ 5, the clause (¬x_O : O ∈ T). This is an exact CNF of
   1 ≤ Σ w_O x_O ≤ 4, no auxiliary variables.
4. **Symmetry breaking.** N = N_PGL(<g>) (computed exactly by solving X A = mu A^k X for all mu, k) permutes the
   orbits and maps solutions to solutions. Lex-leader clauses x ≤_lex σ(x) are added for up to 300 elements σ of N
   (seeded random sample). Sound for any subset of the group: the lex-least element of the N-orbit of a solution
   satisfies all of them.
5. **Involution case split** (`split.py`). For r = 2 the plain model (99 orbits) had no verdict after ~11 min.
   Split on U = S ∩ F, F = the 15 fixed points (centre and axis): one representative U per N-orbit on subsets
   with |U| ≤ 5 (the script asserts that the orbit sizes add up to Σ_{k≤5} C(15,k) = 4944), plus one case
   "≥ 6 points of F". Case U adds units fixing F to U and lex-leader clauses for a sample of Stab_N(U) only
   (that stabilizer preserves the case, so the breaking stays sound).

## Results, q = 13, C = 4 (all UNSAT, all `s VERIFIED`)

| # | r | rep (RCF) | kind | orbits (sizes) | |N| | solve s | proof check |
|---|---|---|---|---|---|---|---|
| 0 | 2 | diag(1) ⊕ comp(x²−1) | homology (involution) | 99 (1:15, 2:84) | 26208 | 18 cases, 23 min total, max 384 s | 18/18 VERIFIED |
| 1 | 3 | comp(x³+1) | diag(1,ω,ω²) | 63 (1:3, 3:60) | 864 | 12.6 | VERIFIED |
| 2 | 3 | comp(x³+2) | Singer type (x³−λ, λ non-cube) | 61 (3:61) | 549 | 19.6 | VERIFIED |
| 3 | 3 | diag(1) ⊕ comp((x−1)(x−3)) | homology diag(1,1,3) | 71 (1:15, 3:56) | 26208 | 14.8 | VERIFIED |
| 4 | 7 | comp(x³+3x²+x+1) | 7 ∣ q+1 | 27 (1:1, 7:26) | 336 | 0.01 | VERIFIED |
| 5 | 13 | diag(1) ⊕ comp((x−1)²) | elation | 27 (1:14, 13:13) | 316368 | 0.02 | VERIFIED |
| 6 | 13 | comp(x³+9x²+x+1) = comp((x−10)³) | regular unipotent (times scalar) | 15 (1:1, 13:14) | 2028 | 0.01 | VERIFIED |
| 7 | 61 | comp(x³+4x²+1) | Singer subgroup | 3 (61:3) | 549 | 0.01 | VERIFIED |

Exact matrices, sha256 of every CNF and proof: `run_q13_c4_lex.jsonl` (classes 1–7),
`split_q13_g00.jsonl` (class 0, 18 cases). CNFs: `q13_c4/`, `q13_c4_split_g00/`.

## Controls

- q = 11 (known answer yes: Klein's 21-set, stabilizer PSL(2,7) of order 168 = 2³·3·7):
  `orbsat.py 11 4` finds a 21-point set for the classes r = 2, 3, 7 and only for them; each passes `verify.py`
  (`hist={1: 84, 3: 28, 4: 21}`), with and without lex-leader clauses. `split.py 11 4 0` finds it in exactly one
  case (centre in S, 4 axis points), the rest UNSAT/VERIFIED (`split_q11_g00.jsonl`).
- Normalizer orders agree with theory (e.g. involution: |GL(2,13)| = 26208; Singer: 3·183 = 549; elation:
  13³·12² = 316368).

## q = 17 (partial, solver time capped)

Classification (`classes_q17.json`, class equation OK, 549 s): prime orders 2, 3, 17, 307; 5 classes of cyclic
subgroups. Counts match closed forms (involutions q²(q²+q+1) = 88723, order 17: q⁶−1, order 307: Singer).

| # | r | kind | orbits | verdict |
|---|---|---|---|---|
| 0 | 2 | homology (involution) | 163 (1:19, 2:144) | **not run** (time) |
| 1 | 3 | 3 ∣ q+1, fixes antiflag (P, ℓ) | 103 (1:1, 3:102) | plain+lex: UNKNOWN at 1200 s. Split on S ∩ (P ∪ the 6 <g>-orbits of ℓ), `split_q17_g01.jsonl`: 6 of 8 cases UNSAT/VERIFIED; **open**: case 1 (S∩ℓ = one <g>-orbit, P ∉ S) and case 6 (same with P ∈ S), UNKNOWN at 900 s each |
| 2 | 17 | elation | 35 | UNSAT, VERIFIED |
| 3 | 17 | regular unipotent | 19 | UNSAT, VERIFIED |
| 4 | 307 | Singer subgroup | 1 | UNSAT, VERIFIED |

So for q = 17 only: no cap-4 blocking set is invariant under an element of order 17 or 307 (verified).
q = 19: not started.

## Reproduce

```
python3 classes.py 13 > classes_q13.json             # classification + class-equation check (~20 s)
python3 classes.py 5 --bruteforce > classes_q5.json  # brute-force cross-check of the counting
python3 orbsat.py 13 4 1200 --lex 300 1 2 3 4 5 6 7  # -> run_q13_c4_lex.jsonl
python3 split.py 13 4 0 1800 5 300                   # involution, 18 cases -> split_q13_g00.jsonl
python3 orbsat.py 11 4 300; python3 split.py 11 4 0 300 5 300   # positive controls (Klein found)
```

## Comparison with prior work

- pw `orbitzoo/orbitzoo_q13.log`: CP-SAT, specific subgroups, UNKNOWN for Singer-3 and conic-2 (= our classes 2
  and 0) at 90 s; no proofs. The classes 3 (homology of order 3) and 5 (elation) do not appear there.
- dvgyl (Lean): the Singer order-3 case (our class 2) needs cap ≥ 5. Our class 2 result agrees.
- Not found in the prior-work copies we checked (no literature search done for this): the full list of prime-order classes with a
  completeness check, and DRAT-checked UNSAT for every one, including the involution.

## Not covered / caveats

- The theorem says nothing about sets with trivial stabilizer, which is the remaining (generic) case.
- Soundness of steps 1–5 rests on the argument above and the listed self-checks; the DRAT proofs certify
  only the CNFs. Independent re-checks (separate code, separate CNFs): the classification was re-derived by hand;
  the 7 classes of order 3, 7, 13, 61 were re-encoded at point level *without* lex-leader clauses, all UNSAT,
  drat-trim s VERIFIED; the involution split (18 cases) was re-encoded with its own lex-leader clauses over
  stabilizers of each case, all UNSAT, drat-trim s VERIFIED. So only the involution class depends on lex-leader. Lex-leader soundness is the standard argument; the case split's coverage is asserted in code.
