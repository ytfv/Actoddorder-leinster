import Mathlib

open scoped BigOperators
open Polynomial
namespace CasasAlvero.CompanionCertificate
variable {K : Type*} [Field K]

/-- The polynomial logarithmic derivative of a power, with denominators cleared. -/
theorem power_log_eq (P : K[X]) (m : ℕ) :
    P*(P^m).derivative = C (m:K)*P.derivative*P^m := by
  cases m with
  | zero => simp
  | succ m =>
    rw [Polynomial.derivative_pow_succ, pow_succ]
    push_cast
    ring

/-- A common denominator for the logarithmic derivative of a product of powers. -/
theorem product_log_eq {ι : Type*} [Fintype ι] [DecidableEq ι] (P : ι → K[X]) (m : ι → ℕ) :
    (∏ i, P i)*(∏ i, P i^(m i)).derivative =
      (∑ i, C (m i:K)*(P i).derivative*(∏ j ∈ (Finset.univ : Finset ι).erase i, P j)) *
        (∏ i, P i^(m i)) := by
  classical
  rw [Polynomial.derivative_prod_finset, Finset.mul_sum, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  have hP := Finset.prod_erase_mul Finset.univ P hi
  have hG := Finset.prod_erase_mul Finset.univ (fun j => P j ^ m j) hi
  rw [← hP, ← hG]
  calc
    _ = (∏ j ∈ (Finset.univ : Finset ι).erase i, P j) *
        (∏ j ∈ (Finset.univ : Finset ι).erase i, P j^(m j)) *
        (P i*(P i^(m i)).derivative) := by ring
    _ = _ := by rw [power_log_eq]; ring

/-- The degree bound for each factor of the companion numerator. -/
theorem linear_factor_degree (b : K) : (1+C b*X : K[X]).natDegree ≤ 1 := by
  apply Polynomial.natDegree_le_iff_coeff_eq_zero.mpr
  intro n hn
  have hn0 : n ≠ 0 := by omega
  have hn1 : n ≠ 1 := by omega
  simp [Polynomial.coeff_one, hn0, Polynomial.coeff_X_of_ne_one hn1]

/-- Coefficient form of a logarithmic derivative identity. -/
theorem coefficient_log_recurrence (A B G : K[X])
    (h : A*G.derivative=B*G) (k : ℕ) :
    (∑ x ∈ Finset.HasAntidiagonal.antidiagonal k, A.coeff x.1 *
      (G.coeff (x.2+1) * ((x.2+1 : ℕ):K))) =
      ∑ x ∈ Finset.HasAntidiagonal.antidiagonal k, B.coeff x.1 * G.coeff x.2 := by
  have hcoeff := congrArg (fun P : K[X] => P.coeff k) h
  simpa only [Polynomial.coeff_mul, Polynomial.coeff_derivative, Nat.cast_add, Nat.cast_one] using hcoeff

#print axioms power_log_eq
#print axioms product_log_eq
#print axioms linear_factor_degree
#print axioms coefficient_log_recurrence
end CasasAlvero.CompanionCertificate
