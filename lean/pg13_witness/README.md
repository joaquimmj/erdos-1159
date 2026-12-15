# Lean: c(PG(2,13)) ≤ 5 (witness half)

| File | What |
|---|---|
| `singer183.py` | Builds F_13³ = F_13[a]/(a³ + a² + 2) (a primitive), the Singer difference set B ⊂ Z/183, maps a PG(2,13) point set given in homogeneous coordinates to Z/183 and recomputes all 183 line loads. `python3 -I singer183.py ../../results/q13_cap5.txt` |
| `PG13Cap5.lean` | Self-contained finite check: `B_perfect` (B is a perfect difference set), `S_cap5` (every translate B + ℓ meets S in 1..5 points), `S_max5`. Status: **not yet compiled** (no Lean toolchain where it was written). |

Checked numerically (singer183.py): 29-point witness `results/q13_cap5.txt` → loads 1..5, histogram
{1: 71, 2: 54, 3: 24, 4: 15, 5: 19}; Illés–Pisinger 24-point set → loads 1..5, {1: 117, 2: 9, 3: 33, 4: 18, 5: 6}.

## Next steps
1. Compile `PG13Cap5.lean` (Lean v4.33.x, Mathlib). If `decide +kernel` is slow, replace by `native_decide`
   only as a fallback (it enlarges the trusted base) or split `S_cap5` with `Fin.forall_fin_succ`-style case splits.
2. **Bridge to the formal statement.** The formal-conjectures statement of #1159 quantifies over
   `Configuration.ProjectivePlane P L`. `plby/lean-proofs`, `ErdosProblems/Erdos707.lean`, defines
   `pdsProjectivePlane` : a `Configuration.ProjectivePlane (ZMod v) (ZMod v)` from any `B : Set ℤ` with
   `IsPerfectDifferenceSetModulo B v` (incidence: `p ∈ ℓ ↔ p ∈ B + ℓ`). That repository has no licence file, so do
   not copy its code here: depend on it (lake `require`) or re-prove the instance. Remaining lemma: derive
   `IsPerfectDifferenceSetModulo (↑B) 183` (a `Set.BijOn` statement) from the decidable `B_perfect`.
   Then state: `∃ S : Finset (ZMod 183), ∀ ℓ, 1 ≤ #{p ∈ S | p ∈ ℓ} ∧ #{p ∈ S | p ∈ ℓ} ≤ 5` for that instance.
3. The lower half (no S with all loads in 1..4) needs the UNSAT certificate (`compute/pg13_final/proof_archive`)
   checked in Lean (LRAT checker route); separate, much larger task.
4. Formal O(log p) upper bound: `plby/lean-proofs` `ErdosProblems/Erdos664/{Probability,Analysis}.lean` has
   affine-line counting over a finite field, independent Bernoulli vectors and sub-Gaussian lower tails; an upper
   tail and a union bound over the p² + p + 1 lines give c(PG(2,p)) = O(log p) formally.
