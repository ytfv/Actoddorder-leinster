import Mathlib

namespace CasasAlvero
open Polynomial

variable {K : Type*} [Field K]

theorem coeff_zero_of_choose_zero (P : Polynomial K) (n : ℕ)
    (hn : P.natDegree ≤ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (k : ℕ) (hk : k ≤ n) (hc : (n.choose k : K) = 0) :
    P.coeff k = 0 := by
  have aux : ∀ d j : ℕ, n - j = d → j ≤ n →
      (n.choose j : K) = 0 → P.coeff j = 0 := by
    intro d
    refine Nat.strong_induction_on d ?_
    intro d ih j hd hj hz
    have hj0 : 0 < j := by
      by_contra! h
      have h' : j = 0 := by omega
      subst j
      simp at hz
    have hjn : j < n := by
      by_contra! h
      have h' : j = n := by omega
      subst j
      simp at hz
    have hpoly : Polynomial.hasseDeriv j P = Polynomial.C (P.coeff j) := by
      ext m
      by_cases hm : m = 0
      · subst m
        simp [Polynomial.hasseDeriv_coeff]
      · have hzero : (Polynomial.hasseDeriv j P).coeff m = 0 := by
          rw [Polynomial.hasseDeriv_coeff]
          by_cases hbound : m + j ≤ n
          · have hNat : n.choose (m + j) * (m + j).choose j =
                  n.choose j * (n - j).choose ((m + j) - j) := by
              first
              | exact Nat.choose_mul (by omega)
              | exact Nat.choose_mul hbound (by omega)
            have hMul := congrArg (fun z : ℕ => (z : K)) hNat
            simp only [Nat.cast_mul, hz, zero_mul] at hMul
            rcases mul_eq_zero.mp hMul with hb | hb
            · have hcoef := ih (n - (m + j)) (by omega) (m + j) rfl hbound hb
              rw [hcoef, mul_zero]
            · rw [hb, zero_mul]
          · have hcoef : P.coeff (m + j) = 0 :=
              Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)
            rw [hcoef, mul_zero]
        rw [hzero, Polynomial.coeff_C_of_ne_zero hm]
    obtain ⟨x, hx⟩ := hroot j hj0 hjn
    rw [hpoly] at hx
    simpa using hx
  exact aux (n - k) k rfl hk hc

#print axioms coeff_zero_of_choose_zero

end CasasAlvero
