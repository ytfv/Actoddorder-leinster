import Mathlib

/-!
# Casas–Alvero: the automatic witness at the translated root

These lemmas formalise the elementary support reduction: in centred normal
form, if the coefficient of x^i is zero, then the i-th Hasse derivative
already vanishes at the translated root 0. Thus only indices in the
coefficient support can impose a nontrivial witness condition.
-/

namespace Leinster.CasasAlvero

open Polynomial

/-- The constant coefficient of the i-th Hasse derivative is the i-th
coefficient of the original polynomial. -/
theorem coeff_zero_hasseDeriv (K : Type*) [Field K]
    (P : Polynomial K) (i : ℕ) :
    (hasseDeriv i P).coeff 0 = P.coeff i := by
  rw [hasseDeriv_coeff]
  simp

/-- If the constant coefficient and the i-th coefficient vanish, then 0
is a common root of P and its i-th Hasse derivative. -/
theorem zero_is_common_hasse_root (K : Type*) [Field K]
    (P : Polynomial K) (i : ℕ)
    (h0 : P.coeff 0 = 0) (hi : P.coeff i = 0) :
    ∃ a : K, eval a P = 0 ∧ eval a (hasseDeriv i P) = 0 := by
  refine ⟨0, ?_, ?_⟩
  · simpa [coeff_zero_eq_eval_zero] using h0
  · rw [← coeff_zero_eq_eval_zero, coeff_zero_hasseDeriv]
    exact hi


/-- In centred normal form, only indices in the nonzero coefficient support
can impose a nontrivial common-root condition. The converse direction uses
the translated root 0 for every index outside the support. -/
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
    have hi_lt : i < P.natDegree := by
      rw [hcenter.2.1]
      omega
    exact h i (Finset.mem_range.mpr hi_lt)
  · intro h i hi
    by_cases hcoeff : P.coeff i = 0
    · exact zero_is_common_hasse_root K P i hcenter.2.2.1 hcoeff
    · have hi_lt : i < P.natDegree := Finset.mem_range.mp hi
      have hi_lt_n : i < n := by
        rw [← hcenter.2.1]
        exact hi_lt
      have hi_pos : 1 ≤ i := by
        by_contra hnot
        have hi_zero : i = 0 := by omega
        subst i
        exact hcoeff hcenter.2.2.1
      have hi_ne : i ≠ n - 1 := by
        intro heq
        subst i
        exact hcoeff hcenter.2.2.2
      have hi_le : i ≤ n - 2 := by omega
      have hi_support : i ∈ CoefficientSupport P n := by
        simp only [CoefficientSupport, Finset.mem_filter]
        exact ⟨Finset.mem_Icc.mpr ⟨hi_pos, hi_le⟩, hcoeff⟩
      exact h i hi_support


/-- Every common-root witness for a supported Hasse derivative is nonzero.
The coefficient at index i is the constant coefficient of the i-th
Hasse derivative, so a zero witness would force that supported coefficient
to vanish. -/
theorem support_witness_ne_zero
    (K : Type*) [Field K] (P : Polynomial K) (n i : ℕ)
    (hi : i ∈ CoefficientSupport P n) (a : K)
    (ha : eval a (hasseDeriv i P) = 0) : a ≠ 0 := by
  intro ha0
  change i ∈ (Finset.Icc 1 (n - 2)).filter (fun j => P.coeff j ≠ 0) at hi
  have hcoeff : P.coeff i ≠ 0 := (Finset.mem_filter.mp hi).2
  have hEval : eval (0 : K) (hasseDeriv i P) = P.coeff i := by
    rw [← coeff_zero_eq_eval_zero, coeff_zero_hasseDeriv]
  rw [ha0] at ha
  rw [hEval] at ha
  exact hcoeff ha

#print axioms support_witness_ne_zero

end Leinster.CasasAlvero
