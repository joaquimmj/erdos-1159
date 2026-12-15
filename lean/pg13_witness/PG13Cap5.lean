/-
c(PG(2,13)) ≤ 5, finite check in the Singer model of PG(2,13).

Points and lines are both `ZMod 183`; line `ℓ` is the translate `B + ℓ` of the perfect difference set `B`
(Singer difference set of F_13^3 = F_13[a]/(a^3 + a^2 + 2), generator a). `S` is the image of the 29-point set
in `results/q13_cap5.txt` under that model (computed by `singer183.py`, which also re-checks every load).

STATUS: written without a local Lean toolchain; not yet compiled. Target: Lean v4.33.x + Mathlib.
-/
import Mathlib

namespace Erdos1159PG13

/-- Singer perfect difference set modulo 183 (q = 13). -/
def B : Finset (ZMod 183) := {0, 1, 8, 24, 37, 41, 59, 107, 119, 128, 134, 139, 153, 181}

/-- A 29-point set meeting every line of PG(2,13) in 1..5 points. -/
def S : Finset (ZMod 183) := {6, 21, 25, 35, 37, 38, 40, 43, 47, 64, 66, 73, 95, 99, 100, 112, 115, 117, 127, 133, 142, 143, 144, 146, 159, 161, 167, 172, 176}

/-- Line `ℓ` of the Singer model: the translate `B + ℓ`. -/
def line (ℓ : ZMod 183) : Finset (ZMod 183) := B.image (· + ℓ)

theorem card_B : B.card = 14 := by decide

/-- Every nonzero residue is a difference of exactly one ordered pair of `B`
(perfect difference set, so the translates form a projective plane of order 13). -/
theorem B_perfect :
    ∀ x : ZMod 183, x ≠ 0 → ((B ×ˢ B).filter (fun ab => ab.1 - ab.2 = x)).card = 1 := by
  decide +kernel

/-- The witness: every line meets `S` in between 1 and 5 points. -/
theorem S_cap5 : ∀ ℓ : ZMod 183, 1 ≤ (S ∩ line ℓ).card ∧ (S ∩ line ℓ).card ≤ 5 := by
  decide +kernel

/-- Some line meets `S` in exactly 5 points (so 5 is the max load of this witness). -/
theorem S_max5 : ∃ ℓ : ZMod 183, (S ∩ line ℓ).card = 5 := by
  decide +kernel

end Erdos1159PG13
