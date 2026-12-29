import Mathlib

/-!
# Degree-20 Casas–Alvero reduction at p = 5

The transfer lemma reduces a degree-20 polynomial modulo 5 to U(X^5),
where U is a monic quartic over F_5 with roots 0 and 1. This file checks
the resulting finite coefficient problem using exact polynomial resultants.
-/

namespace Leinster.CasasAlvero.P5

open Polynomial

noncomputable section

/-- The general monic quartic over F_5 with roots 0 and 1. -/
def quartic (A B : ZMod 5) : Polynomial (ZMod 5) :=
  X ^ 4 + C A * X ^ 3 + C B * X ^ 2 + C (-1 - A - B) * X

/-- The Hasse-resultant Casas–Alvero condition for the three nontrivial
derivative orders of a quartic. -/
def hasseCA (A B : ZMod 5) : Prop :=
  let U := quartic A B
  U.resultant (hasseDeriv 1 U) = 0 ∧
  U.resultant (hasseDeriv 2 U) = 0 ∧
  U.resultant (hasseDeriv 3 U) = 0

/-- First possible quartic from the p=5 classification. -/
def U1 : Polynomial (ZMod 5) :=
  X * (X - C 1) ^ 2 * (X - C 2)

/-- Second possible quartic from the p=5 classification. -/
def U2 : Polynomial (ZMod 5) :=
  X * (X - C 1) * (X - C 3) ^ 2

/-- Third possible quartic from the p=5 classification. -/
def U3 : Polynomial (ZMod 5) :=
  X ^ 2 * (X - C 1) * (X + C 1)

/-- The coefficient parametrisation gives exactly the three candidate
quartics found by the p=5 resultant computation. -/
theorem quartic_classification (A B : ZMod 5) (h : hasseCA A B) :
    quartic A B = U1 ∨ quartic A B = U2 ∨ quartic A B = U3 := by
  classical
  fin_cases A <;> fin_cases B <;>
    first
    | exact Or.inl (by ext i <;> norm_num [quartic, U1])
    | exact Or.inr (Or.inl (by ext i <;> norm_num [quartic, U2]))
    | exact Or.inr (Or.inr (by ext i <;> norm_num [quartic, U3]))
    | have hfalse : ¬ hasseCA _ _ := by
        norm_num [hasseCA, quartic, Polynomial.resultant] <;> native_decide
      exact (hfalse h).elim

/-- The three classified quartics really do satisfy the Hasse-resultant
conditions. -/
theorem candidates_are_hasseCA :
    hasseCA 1 0 ∧ hasseCA 3 0 ∧ hasseCA 0 4 := by
  classical
  constructor <;> norm_num [hasseCA, quartic, Polynomial.resultant] <;> native_decide

end

end Leinster.CasasAlvero.P5
