import Mathlib

namespace CasasAlvero.FrobeniusTwoTermCertificate

open Polynomial

abbrev K19 := ZMod 19
abbrev K7 := ZMod 7

def A19 : K19[X] := X^6 + X^3
def F19 : K19[X] := X^25 + X^22
def G7 : K7[X] := X^21 - X^14

lemma hasse_eval_zero (P : K19[X]) (j : ℕ) :
    (Polynomial.hasseDeriv j P).eval 0 = P.coeff j := by
  calc
    (Polynomial.hasseDeriv j P).eval 0 =
        (Polynomial.hasseDeriv j P).coeff 0 := by simp
    _ = P.coeff j := by simp [Polynomial.hasseDeriv_coeff]

lemma hasse_A19_three :
    Polynomial.hasseDeriv 3 A19 = X^3 + 1 := by
  ext k
  by_cases h0 : k = 0
  · subst k
    norm_num [A19, Polynomial.hasseDeriv_coeff]
  · by_cases h3 : k = 3
    · subst k
      norm_num [A19, Polynomial.hasseDeriv_coeff]
    · rw [Polynomial.hasseDeriv_coeff]
      have h3' : k + 3 ≠ 3 := by omega
      have h6' : k + 3 ≠ 6 := by omega
      simp [A19, h3', h6']

lemma hasse_F19_22 :
    Polynomial.hasseDeriv 22 F19 = X^3 + 1 := by
  ext k
  by_cases h0 : k = 0
  · subst k
    norm_num [F19, Polynomial.hasseDeriv_coeff]
  · by_cases h3 : k = 3
    · subst k
      norm_num [F19, Polynomial.hasseDeriv_coeff]
    · rw [Polynomial.hasseDeriv_coeff]
      have h22' : k + 22 ≠ 22 := by omega
      have h25' : k + 22 ≠ 25 := by omega
      simp [F19, h22', h25']

theorem A19_hasse_CA :
    ∀ j : ℕ, 1 ≤ j → j < 6 →
      ∃ z : K19, A19.eval z = 0 ∧
        (Polynomial.hasseDeriv j A19).eval z = 0 := by
  intro j hj hjlt
  by_cases h : j = 3
  · subst j
    refine ⟨-1, ?_, ?_⟩
    · norm_num [A19]
    · rw [hasse_A19_three]
      norm_num
  · refine ⟨0, ?_, ?_⟩
    · simp [A19]
    · rw [hasse_eval_zero]
      have hne6 : j ≠ 6 := by omega
      norm_num [A19, h, hne6]

theorem F19_hasse_CA :
    ∀ j : ℕ, 1 ≤ j → j < 25 →
      ∃ z : K19, F19.eval z = 0 ∧
        (Polynomial.hasseDeriv j F19).eval z = 0 := by
  intro j hj hjlt
  by_cases h : j = 22
  · subst j
    refine ⟨-1, ?_, ?_⟩
    · norm_num [F19]
    · rw [hasse_F19_22]
      norm_num
  · refine ⟨0, ?_, ?_⟩
    · simp [F19]
    · rw [hasse_eval_zero]
      have hne22 : j ≠ 22 := h
      have hne25 : j ≠ 25 := by omega
      norm_num [F19, hne22, hne25]

lemma hasse_G7_14 :
    Polynomial.hasseDeriv 14 G7 = 3 * X^7 - 1 := by
  ext k
  by_cases h0 : k = 0
  · subst k
    norm_num [G7, Polynomial.hasseDeriv_coeff]
  · by_cases h7 : k = 7
    · subst k
      norm_num [G7, Polynomial.hasseDeriv_coeff]
    · rw [Polynomial.hasseDeriv_coeff]
      have h14' : k + 14 ≠ 14 := by omega
      have h21' : k + 14 ≠ 21 := by omega
      simp [G7, h14', h21']

theorem no_common_root_G7 (x : K7) (hx : G7.eval x = 0) :
    (Polynomial.hasseDeriv 14 G7).eval x ≠ 0 := by
  have hfactor : x ^ 14 * (x ^ 7 - 1) = 0 := by
    have heval : G7.eval x = x ^ 14 * (x ^ 7 - 1) := by
      simp [G7]
      ring
    rw [heval] at hx
    exact hx
  rw [hasse_G7_14]
  rcases mul_eq_zero.mp hfactor with hzero | hone
  · have hx0 : x = 0 := by
      by_contra hne
      exact (pow_ne_zero 14 hne) hzero
    subst x
    norm_num
  · have hx7 : x ^ 7 = 1 := by linear_combination hone
    norm_num [hx7]

#print axioms A19_hasse_CA
#print axioms F19_hasse_CA
#print axioms no_common_root_G7

end CasasAlvero.FrobeniusTwoTermCertificate
