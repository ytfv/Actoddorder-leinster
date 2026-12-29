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
              exact Nat.choose_mul (by omega)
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

open scoped BigOperators

theorem coeff_zero_of_digit_lt (P : Polynomial K) (n p a i k : ℕ)
    [Fact p.Prime] [CharP K p]
    (hn : P.natDegree ≤ n)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hk : k ≤ n) (ha : n < p ^ a) (hi : i < a)
    (hdigit : n / p ^ i % p < k / p ^ i % p) :
    P.coeff k = 0 := by
  have hprod : (∏ j ∈ Finset.range a,
      (n / p ^ j % p).choose (k / p ^ j % p)) = 0 := by
    apply Finset.prod_eq_zero (i := i) (Finset.mem_range.mpr hi)
    exact Nat.choose_eq_zero_iff.mpr hdigit
  have hLucas := Choose.lucas_theorem_nat (n := n) (k := k) (p := p)
    ha (lt_of_le_of_lt hk ha)
  rw [hprod] at hLucas
  have hdiv : p ∣ n.choose k := Nat.modEq_zero_iff_dvd.mp hLucas
  apply coeff_zero_of_choose_zero P n hn hroot k hk
  exact (CharP.cast_eq_zero_iff K p (n.choose k)).2 hdiv

theorem eq_X_pow_of_all_choose_zero (P : Polynomial K) (n : ℕ)
    (hn : P.natDegree = n) (hm : P.Monic) (h0 : P.coeff 0 = 0)
    (hroot : ∀ j : ℕ, 0 < j → j < n →
      ∃ x : K, (Polynomial.hasseDeriv j P).eval x = 0)
    (hchoose : ∀ j : ℕ, 0 < j → j < n → (n.choose j : K) = 0) :
    P = Polynomial.X ^ n := by
  ext j
  by_cases hj : j = n
  · subst j
    rw [Polynomial.coeff_X_pow_self, ← hn, Polynomial.coeff_natDegree]
    exact hm
  · rw [Polynomial.coeff_X_pow, if_neg hj]
    by_cases hj0 : j = 0
    · simpa [hj0] using h0
    by_cases hjn : j < n
    · exact coeff_zero_of_choose_zero P n hn.le hroot j (le_of_lt hjn)
        (hchoose j (by omega) hjn)
    · exact Polynomial.coeff_eq_zero_of_natDegree_lt (by omega)

#print axioms coeff_zero_of_digit_lt
#print axioms eq_X_pow_of_all_choose_zero

end CasasAlvero

