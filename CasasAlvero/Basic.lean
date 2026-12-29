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


/-! ## Coefficient extraction at the centred root

The identity below is the formal bridge used by the support-reduction
arguments: the constant term of the k-th Hasse derivative is exactly the
coefficient of X^k in the original polynomial.
-/

/-- Evaluating the k-th Hasse derivative at zero extracts the coefficient
of degree k. -/
theorem hasseDerivative_eval_zero (f : Polynomial K) (k : ℕ)
    (hk : k ≤ f.natDegree) :
    Polynomial.eval 0 (hasseDerivative k f) = f.coeff k := by
  classical
  unfold hasseDerivative
  rw [Polynomial.eval_finsetSum]
  rw [Finset.sum_eq_single k]
  · simp
  · intro i hi hik
    by_cases hki : k ≤ i
    · have hpos : 0 < i - k := by omega
      simp [hki, Nat.ne_of_gt hpos]
    · simp [hki]
  · intro hnot
    exact (hnot (Finset.mem_range.mpr (Nat.lt_succ_of_le hk))).elim

/-- If zero is a common root of f and its k-th Hasse derivative, then the
coefficient of X^k vanishes. -/
theorem coeff_eq_zero_of_common_root_zero
    (f : Polynomial K) (k : ℕ) (hk : k ≤ f.natDegree)
    (hf : Polynomial.eval 0 f = 0)
    (hderiv : Polynomial.eval 0 (hasseDerivative k f) = 0) :
    f.coeff k = 0 := by
  rw [← hasseDerivative_eval_zero f k hk] at hderiv
  exact hderiv
