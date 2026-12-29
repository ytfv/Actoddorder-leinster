import Mathlib

/-!
# Casas–Alvero: formal statement and Hasse derivatives

This file defines the Hasse derivatives and the unrestricted conjecture over
an algebraically closed field of characteristic zero. It deliberately does
not assert the conjecture as an axiom or use sorry.
-/

open scoped BigOperators

namespace CasasAlvero

variable {K : Type*} [Field K] [IsAlgClosed K] [CharZero K]

/-- The k-th Hasse derivative, defined by its coefficient formula. -/
noncomputable def hasseDerivative (k : ℕ) (f : Polynomial K) : Polynomial K :=
  ∑ i ∈ Finset.range (f.natDegree + 1),
    if k ≤ i then
      Polynomial.C (Nat.cast (Nat.choose i k) : K) * Polynomial.C (f.coeff i) *
        Polynomial.X ^ (i - k)
    else 0

/-- Each positive-order Hasse derivative has a common root with f.
The witness is allowed to depend on k, as in the original conjecture. -/
def HasCasasAlveroProperty (f : Polynomial K) : Prop :=
  ∀ k : ℕ, 1 ≤ k → k < f.natDegree →
    ∃ z : K, Polynomial.eval z f = 0 ∧
      Polynomial.eval z (hasseDerivative k f) = 0

/-- The unrestricted characteristic-zero Casas–Alvero statement over an
algebraically closed field. This is a proposition, not a claimed proof. -/
def CasasAlveroConjecture : Prop :=
  ∀ f : Polynomial K, f.Monic → 0 < f.natDegree →
    HasCasasAlveroProperty f →
      ∃ a : K, f = (Polynomial.X - Polynomial.C a) ^ f.natDegree

end CasasAlvero
