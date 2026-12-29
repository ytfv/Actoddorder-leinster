import Mathlib

/-!
# Degree-20 Casas–Alvero reduction at p = 5

The transfer lemma reduces a degree-20 polynomial modulo 5 to U(X^5),
where U is a monic quartic over F_5 with roots 0 and 1. This file checks
the resulting finite coefficient problem using exact polynomial resultants.
-/

namespace Leinster.CasasAlvero.P5

open Polynomial

/-- The general monic quartic over F_5 with roots 0 and 1. -/
def quartic (A B : ZMod 5) : Polynomial (ZMod 5) :=
  X ^ 4 + C A * X ^ 3 + C B * X ^ 2 + C (-1 - A - B) * X

/-- The Hasse-resultant Casas–Alvero condition for the three nontrivial
derivative orders of a quartic. A zero resultant is equivalent to a
nonconstant common factor, hence to a common root over the algebraic closure. -/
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

/-- A common root of two nonzero polynomials makes them non-coprime, so
their resultant vanishes. This avoids asking the code generator to evaluate
the noncomputable natDegree used in the general resultant definition. -/
lemma resultant_eq_zero_of_common_root {K : Type*} [Field K]
    {f g : Polynomial K} {x : K}
    (hfg : f ≠ 0 ∨ g ≠ 0)
    (hf : f.eval x = 0) (hg : g.eval x = 0) :
    f.resultant g = 0 := by
  rw [Polynomial.resultant_eq_zero_iff]
  refine ⟨hfg, ?_⟩
  rintro ⟨a, b, hab⟩
  have hEval := congrArg (fun q : Polynomial K => q.eval x) hab
  simp [hf, hg] at hEval

/-- The coefficient parametrisation gives exactly the three candidate
quartics found by the p=5 resultant computation. -/
theorem quartic_classification (A B : ZMod 5) (h : hasseCA A B) :
    quartic A B = U1 ∨ quartic A B = U2 ∨ quartic A B = U3 := by
  fin_cases A <;> fin_cases B <;>
    norm_num [hasseCA, quartic, U1, U2, U3, Polynomial.resultant] at h ⊢

/-- The three classified quartics really do satisfy the Hasse-resultant
conditions. -/
theorem candidates_are_hasseCA :
    hasseCA 1 0 ∧ hasseCA 3 0 ∧ hasseCA 0 4 := by
  have hU1 : quartic 1 0 = U1 := by
    norm_num [quartic, U1] <;> ring
  have hU2 : quartic 3 0 = U2 := by
    norm_num [quartic, U2] <;> ring
  have hU3 : quartic 0 4 = U3 := by
    norm_num [quartic, U3] <;> ring
  constructor
  · change
      (quartic 1 0).resultant (hasseDeriv 1 (quartic 1 0)) = 0 ∧
      (quartic 1 0).resultant (hasseDeriv 2 (quartic 1 0)) = 0 ∧
      (quartic 1 0).resultant (hasseDeriv 3 (quartic 1 0)) = 0
    rw [hU1]
    refine ⟨?_, ?_, ?_⟩
    · exact resultant_eq_zero_of_common_root (x := 1)
        (Or.inl (by norm_num [U1]))
        (by norm_num [U1])
        (by norm_num [Polynomial.hasseDeriv_apply, U1])
    · exact resultant_eq_zero_of_common_root (x := 0)
        (Or.inl (by norm_num [U1]))
        (by norm_num [U1])
        (by norm_num [Polynomial.hasseDeriv_apply, U1])
    · exact resultant_eq_zero_of_common_root (x := 1)
        (Or.inl (by norm_num [U1]))
        (by norm_num [U1])
        (by norm_num [Polynomial.hasseDeriv_apply, U1])
  constructor
  · change
      (quartic 3 0).resultant (hasseDeriv 1 (quartic 3 0)) = 0 ∧
      (quartic 3 0).resultant (hasseDeriv 2 (quartic 3 0)) = 0 ∧
      (quartic 3 0).resultant (hasseDeriv 3 (quartic 3 0)) = 0
    rw [hU2]
    refine ⟨?_, ?_, ?_⟩
    · exact resultant_eq_zero_of_common_root (x := 3)
        (Or.inl (by norm_num [U2]))
        (by norm_num [U2])
        (by norm_num [Polynomial.hasseDeriv_apply, U2])
    · exact resultant_eq_zero_of_common_root (x := 0)
        (Or.inl (by norm_num [U2]))
        (by norm_num [U2])
        (by norm_num [Polynomial.hasseDeriv_apply, U2])
    · exact resultant_eq_zero_of_common_root (x := 3)
        (Or.inl (by norm_num [U2]))
        (by norm_num [U2])
        (by norm_num [Polynomial.hasseDeriv_apply, U2])
  · change
      (quartic 0 4).resultant (hasseDeriv 1 (quartic 0 4)) = 0 ∧
      (quartic 0 4).resultant (hasseDeriv 2 (quartic 0 4)) = 0 ∧
      (quartic 0 4).resultant (hasseDeriv 3 (quartic 0 4)) = 0
    rw [hU3]
    refine ⟨?_, ?_, ?_⟩
    · exact resultant_eq_zero_of_common_root (x := 0)
        (Or.inl (by norm_num [U3]))
        (by norm_num [U3])
        (by norm_num [Polynomial.hasseDeriv_apply, U3])
    · exact resultant_eq_zero_of_common_root (x := 1)
        (Or.inl (by norm_num [U3]))
        (by norm_num [U3])
        (by norm_num [Polynomial.hasseDeriv_apply, U3])
    · exact resultant_eq_zero_of_common_root (x := 0)
        (Or.inl (by norm_num [U3]))
        (by norm_num [U3])
        (by norm_num [Polynomial.hasseDeriv_apply, U3])

end Leinster.CasasAlvero.P5
