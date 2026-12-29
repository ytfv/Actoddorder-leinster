import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Tactic

open Polynomial
namespace CasasAlvero.LacunaryRepeatedFactorBound

variable {K : Type*} [Field K] [CharZero K]

/-- Euler derivative preserves the coefficient support. -/
theorem euler_coeff (P : K[X]) (k : ℕ) :
    (X * P.derivative).coeff k = (k:K)*P.coeff k := by
  cases k with
  | zero => simp
  | succ k => rw [coeff_X_mul, coeff_derivative, Nat.cast_succ]; ring

theorem euler_degree (P : K[X]) :
    (X * P.derivative).natDegree ≤ P.natDegree := by
  apply natDegree_le_iff_coeff_eq_zero.mpr
  intro j hj
  rw [euler_coeff, coeff_eq_zero_of_natDegree_lt hj, mul_zero]

noncomputable def wronskian (A B : K[X]) (m : ℕ) : K[X] :=
  (X*A.derivative)*B - A*(X*B.derivative) - C (m:K)*(A*B)

theorem wronskian_degree (A B : K[X]) (m : ℕ) :
    (wronskian A B m).natDegree ≤ A.natDegree+B.natDegree := by
  unfold wronskian
  refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact natDegree_mul_le.trans (Nat.add_le_add_right (euler_degree A) _)
    · exact natDegree_mul_le.trans (Nat.add_le_add_left (euler_degree B) _)
  · calc
      _ ≤ (C (m:K)).natDegree+(A*B).natDegree := natDegree_mul_le
      _ ≤ _ := by rw [natDegree_C,zero_add]; exact natDegree_mul_le

theorem wronskian_top (A B : K[X]) (m : ℕ) :
    (wronskian A B m).coeff (A.natDegree+B.natDegree) =
      ((A.natDegree:K)-(B.natDegree:K)-(m:K))*
      A.coeff A.natDegree*B.coeff B.natDegree := by
  unfold wronskian
  rw [coeff_sub, coeff_sub, coeff_C_mul,
      coeff_mul_add_eq_of_natDegree_le (euler_degree A) le_rfl,
      coeff_mul_add_eq_of_natDegree_le le_rfl (euler_degree B),
      coeff_mul_degree_add_degree, euler_coeff, euler_coeff]
  simp only [← coeff_natDegree]
  ring

theorem wronskian_ne_zero (A B : K[X]) (m : ℕ)
    (hA : A ≠ 0) (hB : B ≠ 0) (hm : A.natDegree<m) :
    wronskian A B m ≠ 0 := by
  intro h
  have ht := wronskian_top A B m
  rw [h, coeff_zero] at ht
  have ha : A.coeff A.natDegree ≠ 0 := by
    rw [coeff_natDegree]; exact leadingCoeff_ne_zero.mpr hA
  have hb : B.coeff B.natDegree ≠ 0 := by
    rw [coeff_natDegree]; exact leadingCoeff_ne_zero.mpr hB
  have hz : ((A.natDegree:K)-(B.natDegree:K)-(m:K)) ≠ 0 := by
    intro h0
    have he : (A.natDegree:K)=((B.natDegree+m:ℕ):K) := by
      push_cast
      linear_combination h0
    have he' : A.natDegree=B.natDegree+m := by exact_mod_cast he
    omega
  exact (mul_ne_zero (mul_ne_zero hz ha) hb) ht.symm

theorem elimination (A B : K[X]) (m : ℕ) :
    let F := X*A+X^(m+1)*B
    X*B*F.derivative-(X*B.derivative+C ((m+1:ℕ):K)*B)*F =
      X*wronskian A B m := by
  dsimp
  unfold wronskian
  rw [derivative_add, derivative_mul, derivative_mul, derivative_X, derivative_pow_succ]
  rw [pow_succ, Nat.cast_add, Nat.cast_one, C_add, C_1, derivative_X]
  ring

/-- Exact characteristic-zero lacunary bound. For F=X*A+X^(m+1)*B,
every common divisor of F and its derivative which is coprime to X
has degree at most deg A+deg B, independently of any prime. -/
theorem repeated_factor_bound (A B H : K[X]) (m : ℕ)
    (hA : A ≠ 0) (hB : B ≠ 0) (hm : A.natDegree<m)
    (hcop : IsCoprime H X)
    (hf : H ∣ X*A+X^(m+1)*B)
    (hder : H ∣ (X*A+X^(m+1)*B).derivative) :
    H.natDegree ≤ A.natDegree+B.natDegree := by
  let F := X*A+X^(m+1)*B
  have hdiv : H ∣ X*wronskian A B m := by
    rw [← elimination]
    exact dvd_sub (dvd_mul_of_dvd_right hder _) (dvd_mul_of_dvd_right hf _)
  exact (natDegree_le_of_dvd (hcop.dvd_of_dvd_mul_left hdiv)
    (wronskian_ne_zero A B m hA hB hm)).trans (wronskian_degree A B m)

#print axioms repeated_factor_bound
end CasasAlvero.LacunaryRepeatedFactorBound

namespace CasasAlvero.LacunaryRepeatedFactorBound
open Polynomial
variable {K : Type*} [Field K] [CharZero K]

/-- The same elimination without forcing a zero at the Taylor center. -/
theorem elimination_plain (A B : K[X]) (m : ℕ) :
    let F := A+X^m*B
    X*B*F.derivative-(X*B.derivative+C (m:K)*B)*F =
      wronskian A B m := by
  cases m with
  | zero =>
    simp [wronskian, derivative_add]
    ring
  | succ m =>
    dsimp
    unfold wronskian
    rw [derivative_add, derivative_mul, derivative_pow_succ]
    rw [pow_succ, Nat.cast_succ, C_add, C_1, derivative_X]
    ring

/-- Every common divisor of a lacunary polynomial and its derivative
has bounded degree, including at the Taylor center. -/
theorem repeated_factor_bound_plain (A B H : K[X]) (m : ℕ)
    (hA : A ≠ 0) (hB : B ≠ 0) (hm : A.natDegree<m)
    (hf : H ∣ A+X^m*B)
    (hder : H ∣ (A+X^m*B).derivative) :
    H.natDegree ≤ A.natDegree+B.natDegree := by
  have hdiv : H ∣ wronskian A B m := by
    rw [← elimination_plain]
    exact dvd_sub (dvd_mul_of_dvd_right hder _) (dvd_mul_of_dvd_right hf _)
  exact (natDegree_le_of_dvd hdiv
    (wronskian_ne_zero A B m hA hB hm)).trans (wronskian_degree A B m)

#print axioms repeated_factor_bound_plain
end CasasAlvero.LacunaryRepeatedFactorBound
