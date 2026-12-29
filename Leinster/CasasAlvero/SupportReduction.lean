import Mathlib
import Leinster.CasasAlvero.Basic

/-!
# Casas–Alvero: automatic witnesses from missing coefficients

In centred normal form the constant coefficient is zero. If the coefficient
of X^i also vanishes, then the origin is automatically a common root of the
polynomial and its i-th Hasse derivative. This formalises the elementary
support reduction used by the resultant-stratum investigation.
-/

namespace Leinster.CasasAlvero

open Polynomial

/-- The constant coefficient of the i-th Hasse derivative is the i-th
coefficient of the original polynomial. -/
theorem hasseDeriv_eval_zero_eq_coeff (K : Type*) [Semiring K]
    (P : Polynomial K) (i : ℕ) :
    eval 0 (hasseDeriv i P) = P.coeff i := by
  rw [← coeff_zero_eq_eval_zero]
  rw [hasseDeriv_coeff]
  simp

/-- If the constant coefficient and the i-th coefficient vanish, then zero
is a common root of P and its i-th Hasse derivative. -/
theorem common_root_at_zero_of_coeff_eq_zero (K : Type*) [Semiring K]
    (P : Polynomial K) (i : ℕ)
    (h0 : P.coeff 0 = 0) (hi : P.coeff i = 0) :
    eval 0 P = 0 ∧ eval 0 (hasseDeriv i P) = 0 := by
  constructor
  · rw [← coeff_zero_eq_eval_zero]
    exact h0
  · rw [hasseDeriv_eval_zero_eq_coeff]
    exact hi

/-- A coefficient outside the support in the centred range is zero. -/
theorem coeff_eq_zero_of_not_mem_support (K : Type*) [Semiring K]
    (P : Polynomial K) (n i : ℕ)
    (hi : i ∈ Finset.Icc 1 (n - 2))
    (h : i ∉ CoefficientSupport P n) :
    P.coeff i = 0 := by
  by_contra hne
  exact h (Finset.mem_filter.mpr ⟨hi, hne⟩)

/-- Missing support indices impose no new Casas–Alvero witness condition:
the translated root zero already witnesses the derivative order. -/
theorem automatic_common_root_for_missing_support_index (K : Type*) [Semiring K]
    (P : Polynomial K) (n i : ℕ)
    (h0 : P.coeff 0 = 0)
    (hi : i ∈ Finset.Icc 1 (n - 2))
    (h : i ∉ CoefficientSupport P n) :
    eval 0 P = 0 ∧ eval 0 (hasseDeriv i P) = 0 :=
  common_root_at_zero_of_coeff_eq_zero K P i h0
    (coeff_eq_zero_of_not_mem_support K P n i hi h)

/-- A nonzero linear coefficient puts index 1 in the centred coefficient support. -/
theorem one_mem_coefficientSupport_of_coeff_one_ne_zero
    (K : Type*) [Semiring K] (P : Polynomial K) (n : ℕ)
    (hn : 3 ≤ n) (h1 : P.coeff 1 ≠ 0) :
    1 ∈ CoefficientSupport P n := by
  classical
  simp only [CoefficientSupport, Finset.mem_filter]
  refine ⟨Finset.mem_Icc.mpr ?_, h1⟩
  constructor <;> omega

/-- In the centred normal form, the full Casas–Alvero witness condition is
equivalent to imposing witnesses only at nonzero supported coefficients.
The top derivative order is automatic from the centred coefficient
condition, and every missing support index is witnessed at zero. -/
theorem hasCasasAlveroRootProp_iff_support
    (K : Type*) [Field K] (P : Polynomial K) (n : ℕ)
    (hcenter : IsCentredNormalForm P n) :
    HasCasasAlveroRootProp P ↔
      ∀ i : ℕ, i ∈ CoefficientSupport P n →
        ∃ a : K, eval a P = 0 ∧ eval a (hasseDeriv i P) = 0 := by
  constructor
  · intro h i hi
    simp only [CoefficientSupport, Finset.mem_filter] at hi
    have hi_Icc := Finset.mem_Icc.mp hi.1
    have hi_pos : 1 ≤ i := hi_Icc.1
    have hi_le : i ≤ n - 2 := hi_Icc.2
    have hi_upper : i ≤ P.natDegree - 1 := by
      rw [hcenter.2.1]
      omega
    exact h i (Finset.mem_Icc.mpr ⟨hi_pos, hi_upper⟩)
  · intro h i hi
    by_cases hcoeff : P.coeff i = 0
    · exact common_root_at_zero_of_coeff_eq_zero K P i
        hcenter.2.2.1 hcoeff
    · have hi_mem := Finset.mem_Icc.mp hi
      have hi_pos : 1 ≤ i := hi_mem.1
      have hi_lt_n : i < n := by
        rw [← hcenter.2.1]
        omega
      have hi_ne : i ≠ n - 1 := by
        intro heq
        subst i
        exact hcoeff hcenter.2.2.2
      have hi_le : i ≤ n - 2 := by omega
      have hi_support : i ∈ CoefficientSupport P n := by
        simp only [CoefficientSupport, Finset.mem_filter]
        exact ⟨Finset.mem_Icc.mpr ⟨hi_pos, hi_le⟩, hcoeff⟩
      exact h i hi_support

/-- In the centred normal form used by the resultant argument, zero is the
common root for derivative order n-1. -/
theorem centred_normal_form_top_order_witness (K : Type*) [Semiring K]
    (P : Polynomial K) (n : ℕ)
    (h : IsCentredNormalForm P n) :
    eval 0 P = 0 ∧ eval 0 (hasseDeriv (n - 1) P) = 0 := by
  rcases h with ⟨_hmonic, _hn, h0, htop⟩
  exact common_root_at_zero_of_coeff_eq_zero K P (n - 1) h0 htop

end Leinster.CasasAlvero
