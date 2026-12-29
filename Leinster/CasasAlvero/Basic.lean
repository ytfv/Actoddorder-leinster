import Mathlib

/-!
# Casas–Alvero: Lean interface

This file formalises the root-witness version of the Casas–Alvero property.
The witness may depend on the derivative order. The derivative indices are
exactly 1,...,natDegree P - 1; the zeroth and top-order derivatives are not
included in the definition.
-/

namespace Leinster.CasasAlvero

open Polynomial

/-- Every Hasse derivative of order strictly between zero and the degree
has a common root with the polynomial. The witness may depend on the order. -/
def HasCasasAlveroRootProp {K : Type*} [Field K] (P : Polynomial K) : Prop :=
  ∀ i ∈ Finset.Icc 1 (P.natDegree - 1),
    ∃ a : K, eval a P = 0 ∧ eval a (hasseDeriv i P) = 0

/-- The characteristic-zero Casas–Alvero statement over algebraically
closed fields, expressed using actual common roots. -/
def CasasAlveroConjecture : Prop :=
  ∀ (K : Type*) [Field K] [IsAlgClosed K] [CharZero K]
    (P : Polynomial K),
      P.Monic → HasCasasAlveroRootProp P →
        ∃ a : K, P = (X - C a) ^ P.natDegree

/-- The translated normal form used by the algebraic investigation:
monic, with zero constant and next-to-leading coefficients. -/
def IsCentredNormalForm {K : Type*} [Semiring K]
    (P : Polynomial K) (n : ℕ) : Prop :=
  P.Monic ∧ P.natDegree = n ∧
    P.coeff 0 = 0 ∧ P.coeff (n - 1) = 0

/-- A coefficient support for a centred polynomial. -/
noncomputable def CoefficientSupport {K : Type*} [Semiring K]
    (P : Polynomial K) (n : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 (n - 2)).filter (fun j => P.coeff j ≠ 0)

end Leinster.CasasAlvero
