import Mathlib

/-!
# The 3-dimensional irreducible module for C13 ⋊ C3 over F3

Let A be the companion matrix of X^3-X-1. It has order 13.
Let B be the Frobenius matrix induced by x ↦ x^3 in the cubic field;
then B^3=1 and B A B^{-1}=A^3. The dual matrices give the
contragredient module. Their characteristic polynomials differ, so the
two 3-dimensional modules are nonisomorphic.

These matrices give the module data for the order-3^7 Heisenberg test
group in research/p-group-p-complement-normal-subgroups.md.
-/

namespace Leinster.OddHeisenberg13

abbrev F := ZMod 3
abbrev I := Fin 3

/-- Companion matrix of X^3-X-1 over F3. -/
def A : Matrix I I F :=
  !![0, 0, 1;
     1, 0, 1;
     0, 1, 0]

/-- Frobenius x ↦ x^3 in the basis (1, α, α^2), α^3=α+1. -/
def B : Matrix I I F :=
  !![1, 1, 1;
     0, 1, 2;
     0, 0, 1]

/-- The C13 generator has order dividing 13. -/
theorem A_pow_13 : A ^ 13 = 1 := by
  decide

/-- The C13 generator is nontrivial. -/
theorem A_ne_one : A ≠ 1 := by
  decide

/-- The C3 generator has order dividing three. -/
theorem B_pow_three : B ^ 3 = 1 := by
  decide

/-- The C3 generator is nontrivial. -/
theorem B_ne_one : B ≠ 1 := by
  decide

/-- The defining relation for C13 ⋊ C3 with action a ↦ a^3. -/
theorem B_A_relation : B * A = A ^ 3 * B := by
  decide

/-- The inverse-transpose matrices give the contragredient module. -/
def Adual : Matrix I I F := Matrix.transpose (A ^ 12)

/-- The inverse-transpose of the Frobenius matrix. -/
def Bdual : Matrix I I F := Matrix.transpose (B ^ 2)

/-- The dual C13 generator has order dividing 13. -/
theorem Adual_pow_13 : Adual ^ 13 = 1 := by
  decide

/-- The dual C3 generator has order dividing three. -/
theorem Bdual_pow_three : Bdual ^ 3 = 1 := by
  decide

/-- The dual representation satisfies the same semidirect relation. -/
theorem Bdual_Adual_relation : Bdual * Adual = Adual ^ 3 * Bdual := by
  decide

open Polynomial

/-- The characteristic polynomial of A is X^3-X-1 over F3. -/
theorem A_charpoly :
    Matrix.charpoly A = X ^ 3 + (2 : F) * X + 2 := by
  eval_charpoly

/-- The characteristic polynomial of the dual generator is X^3+X^2-1. -/
theorem Adual_charpoly :
    Matrix.charpoly Adual = X ^ 3 + X ^ 2 + 2 := by
  eval_charpoly

/-- The two C13 actions have distinct characteristic polynomials. -/
theorem charpoly_ne :
    Matrix.charpoly A ≠ Matrix.charpoly Adual := by
  rw [A_charpoly, Adual_charpoly]
  decide

end Leinster.OddHeisenberg13
